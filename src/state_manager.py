import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


DB_PATH = Path(__file__).resolve().parents[1] / "storage" / "progress.sqlite3"
KOREA_TIMEZONE = ZoneInfo("Asia/Seoul")
# Streamlit은 스크립트를 다시 실행할 때마다 다른 스레드에서 함수를 부를 수 있고,
# 여러 사용자가 동시에 저장하면 SQLite 쓰기 잠금이 겹친다. 바로 실패하지 않고
# 잠금이 풀릴 때까지 기다리도록 넉넉한 시간을 둔다.
SQLITE_TIMEOUT_SECONDS = 30


def _normalize_identifier(value, field_name):
    if not isinstance(value, str):
        raise TypeError(f"{field_name} must be a string")

    normalized = value.strip()
    if not normalized:
        raise ValueError(f"{field_name} must not be empty")
    return normalized


def _table_columns(connection):
    return {
        row[1]
        for row in connection.execute("PRAGMA table_info(mission_progress)")
    }


def _ensure_schema(connection):
    """테이블이 없거나 예전 스키마일 때만 만들고 고친다.

    평소 호출(특히 읽기)은 쓰기 잠금을 잡지 않도록, 이미 준비된 DB면 읽기만 하고 끝낸다.
    스키마를 바꿀 때는 BEGIN IMMEDIATE로 먼저 잠금을 잡아 여러 연결이 동시에
    테이블을 만들거나 같은 열을 두 번 추가하는 경쟁을 막는다.
    """
    if "note" in _table_columns(connection):
        return

    connection.execute("BEGIN IMMEDIATE")
    try:
        # 잠금을 기다리는 동안 다른 연결이 먼저 스키마를 만들었을 수 있어 다시 확인한다.
        columns = _table_columns(connection)
        if not columns:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS mission_progress (
                    nickname TEXT NOT NULL,
                    mission_id TEXT NOT NULL,
                    completed INTEGER NOT NULL CHECK (completed IN (0, 1)),
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    note TEXT NOT NULL DEFAULT '',
                    PRIMARY KEY (nickname, mission_id)
                )
                """
            )
        elif "note" not in columns:
            connection.execute(
                "ALTER TABLE mission_progress ADD COLUMN note TEXT NOT NULL DEFAULT ''"
            )
        connection.commit()
    except BaseException:
        connection.rollback()
        raise


def _connect(db_path=None):
    path = DB_PATH if db_path is None else Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        str(path),
        timeout=SQLITE_TIMEOUT_SECONDS,
        check_same_thread=False,
    )
    try:
        connection.execute(f"PRAGMA busy_timeout = {SQLITE_TIMEOUT_SECONDS * 1000}")
        _ensure_schema(connection)
    except BaseException:
        # 초기화 중 오류가 나면 커넥션이 열린 채 남지 않도록 바로 닫는다.
        connection.close()
        raise
    return connection


@contextmanager
def _db(db_path=None):
    """연결을 열고, 정상 종료면 커밋·예외면 롤백한 뒤 항상 닫는다."""
    connection = _connect(db_path)
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def load_mission_states(nickname, db_path=None):
    normalized_nickname = _normalize_identifier(nickname, "nickname")
    with _db(db_path) as connection:
        rows = connection.execute(
            """
            SELECT mission_id, completed
            FROM mission_progress
            WHERE nickname = ?
            """,
            (normalized_nickname,),
        ).fetchall()

    return {mission_id: bool(completed) for mission_id, completed in rows}


def save_mission_state(nickname, mission_id, completed, db_path=None):
    normalized_nickname = _normalize_identifier(nickname, "nickname")
    normalized_mission_id = _normalize_identifier(mission_id, "mission_id")
    if not isinstance(completed, bool):
        raise TypeError("completed must be a bool")

    with _db(db_path) as connection:
        connection.execute(
            """
            INSERT INTO mission_progress (
                nickname, mission_id, completed, updated_at, note
            )
            VALUES (?, ?, ?, ?, '')
            ON CONFLICT (nickname, mission_id) DO UPDATE SET
                completed = excluded.completed,
                updated_at = excluded.updated_at
            """,
            (
                normalized_nickname,
                normalized_mission_id,
                int(completed),
                _korea_timestamp(),
            ),
        )


def load_mission_notes(nickname, db_path=None):
    normalized_nickname = _normalize_identifier(nickname, "nickname")
    with _db(db_path) as connection:
        rows = connection.execute(
            """
            SELECT mission_id, note
            FROM mission_progress
            WHERE nickname = ?
            """,
            (normalized_nickname,),
        ).fetchall()

    return {mission_id: note for mission_id, note in rows}


def load_mission_timestamps(nickname, db_path=None):
    normalized_nickname = _normalize_identifier(nickname, "nickname")
    with _db(db_path) as connection:
        rows = connection.execute(
            """
            SELECT mission_id, updated_at
            FROM mission_progress
            WHERE nickname = ?
            """,
            (normalized_nickname,),
        ).fetchall()

    return {mission_id: updated_at for mission_id, updated_at in rows}


def save_mission_group(nickname, progress, db_path=None):
    """Save one stage's completion and note values in a single transaction."""
    normalized_nickname = _normalize_identifier(nickname, "nickname")
    if not isinstance(progress, dict) or not progress:
        raise ValueError("progress must be a non-empty mapping")

    saved_at = _korea_timestamp()
    rows = []
    for mission_id, values in progress.items():
        normalized_mission_id = _normalize_identifier(mission_id, "mission_id")
        if not isinstance(values, dict):
            raise TypeError("each progress value must be a mapping")
        completed = values.get("completed")
        note = values.get("note", "")
        if not isinstance(completed, bool):
            raise TypeError("completed must be a bool")
        if not isinstance(note, str):
            raise TypeError("note must be a string")
        rows.append(
            (
                normalized_nickname,
                normalized_mission_id,
                int(completed),
                saved_at,
                note,
            )
        )

    with _db(db_path) as connection:
        connection.executemany(
            """
            INSERT INTO mission_progress (
                nickname, mission_id, completed, updated_at, note
            )
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT (nickname, mission_id) DO UPDATE SET
                completed = excluded.completed,
                updated_at = excluded.updated_at,
                note = excluded.note
            """,
            rows,
        )

    return saved_at


def format_korea_timestamp(value):
    if not isinstance(value, str) or not value:
        return None

    try:
        timestamp = datetime.fromisoformat(value)
    except ValueError:
        return None

    if timestamp.tzinfo is None:
        timestamp = timestamp.replace(tzinfo=timezone.utc)
    return timestamp.astimezone(KOREA_TIMEZONE).strftime("%Y-%m-%d %H:%M")


def _korea_timestamp():
    return datetime.now(KOREA_TIMEZONE).isoformat(timespec="minutes")
