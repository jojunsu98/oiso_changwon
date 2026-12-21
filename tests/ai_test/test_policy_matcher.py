import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import unittest
from datetime import date

from policy_matcher import (
    LEVELS,
    STATUS_LABELS,
    effective_status,
    evaluate_policy,
    load_policies,
    match_policies,
    policies_checked_at,
)

PERSONA = {"age": 28, "move_in_date": date(2026, 9, 20), "previous_residence_years": 2, "employed_in_changwon": True}
TODAY = date(2026, 10, 2)


def by_id(results):
    return {r["id"]: r for r in results}


class PolicyMatcherTests(unittest.TestCase):
    def test_excluded_policy_has_no_apply_date_or_events(self):
        # 10/3 팀 자체 테스트 D-6: 자영업은 기업노동자 전입지원금 해당 없음 → 신청 예정일·일정 안내 없음
        p01 = by_id(match_policies({**PERSONA, "job_type": "자영업"}, TODAY))["P01"]
        self.assertEqual(p01["level"], "해당 없음")
        self.assertEqual((p01["schedule"], p01["events"], p01["eligible_date"]), ([], [], None))
        worker = by_id(match_policies({**PERSONA, "job_type": "직장인"}, TODAY))["P01"]
        self.assertTrue(worker["events"])

    def test_all_23_policies_get_one_of_four_levels_sorted(self):
        results = match_policies(PERSONA, TODAY)
        self.assertEqual(len(results), len(load_policies()))
        self.assertTrue(all(r["level"] in LEVELS for r in results))
        ranks = [LEVELS.index(r["level"]) for r in results]
        self.assertEqual(ranks, sorted(ranks))
        self.assertTrue(all(r["link"].startswith("https://") for r in results))

    def test_persona_core_results(self):
        results = by_id(match_policies(PERSONA, TODAY))
        self.assertEqual(results["P01"]["level"], "조건부 해당 가능")
        self.assertEqual(results["P01"]["eligible_date"], "2027-03-20")
        self.assertIn("180일 이후", results["P01"]["schedule"][0])
        self.assertEqual(results["P06"]["level"], "해당 가능")
        self.assertEqual(results["P07"]["level"], "해당 없음")  # 미취업 대상
        self.assertEqual(results["P05"]["level"], "해당 없음")  # 2025.7.1 이후 계속 거주 미충족
        self.assertNotIn("미취업", " ".join(results["P19"]["reasons"]))  # '무관' 정책

    def test_age_and_unknown_inputs(self):
        older = by_id(match_policies(dict(PERSONA, age=45), TODAY))
        self.assertEqual(older["P03"]["level"], "해당 없음")
        blank = by_id(match_policies({}, TODAY))
        self.assertEqual(blank["P03"]["level"], "직접 확인")
        self.assertEqual(blank["P01"]["level"], "직접 확인")

    def test_job_type_split(self):
        worker = by_id(match_policies(dict(PERSONA, job_type="직장인"), TODAY))
        owner = by_id(match_policies(dict(PERSONA, job_type="자영업", employed_in_changwon=True), TODAY))
        student = by_id(match_policies(dict(PERSONA, job_type="학생", employed_in_changwon=False), TODAY))
        other = by_id(match_policies(dict(PERSONA, job_type="기타", employed_in_changwon=False), TODAY))
        # 기업노동자 전입지원금: '근무하는 노동자' 대상(창원시 공고) → 직장인만 판정 대상, 자영업(사업주)·학생·기타는 해당 없음
        self.assertEqual(worker["P01"]["level"], "조건부 해당 가능")
        self.assertEqual(owner["P01"]["level"], "해당 없음")
        self.assertIn("자영업", " ".join(owner["P01"]["reasons"]))
        self.assertEqual(student["P01"]["level"], "해당 없음")
        self.assertEqual(other["P01"]["level"], "해당 없음")
        # '재직' 대상 사업에서 자영업은 기관 확인, 미취업 대상 사업에서 학생은 재학생 여부 확인
        self.assertEqual(owner["P09"]["level"], "직접 확인")
        self.assertEqual(student["P07"]["level"], "직접 확인")
        self.assertNotEqual(other["P07"]["level"], "해당 없음")

    def test_transfer_student_support_p32(self):
        student = by_id(match_policies(dict(PERSONA, job_type="학생", employed_in_changwon=False), TODAY))
        worker = by_id(match_policies(dict(PERSONA, job_type="직장인"), TODAY))
        short = by_id(match_policies(dict(PERSONA, job_type="학생", employed_in_changwon=False, previous_residence_years=0), TODAY))
        self.assertEqual(student["P32"]["level"], "해당 가능")
        self.assertEqual(worker["P32"]["level"], "해당 없음")
        self.assertEqual(short["P32"]["level"], "해당 없음")
        self.assertEqual(by_id(match_policies(PERSONA, TODAY))["P32"]["level"], "직접 확인")

    def test_no_vehicle_puts_k_pass_first(self):
        results = match_policies(dict(PERSONA, vehicle="없음"), TODAY)
        self.assertEqual(results[0]["id"], "P21")
        self.assertIn("차량이 없어", results[0]["reasons"][0])

    def test_planning_idea_marker_never_shown(self):
        for policy in load_policies():
            result = evaluate_policy(policy, PERSONA, TODAY)
            self.assertNotIn("[서비스 기획 아이디어]", str(result))

    def test_apply_end_before_today_is_calculated_as_closed(self):
        base = next(p for p in load_policies() if p["ID"] == "P06")
        policy = {**base, "status_code": "open", "apply_end": "2026-11-30"}
        # 마감일 다음 날부터(Asia/Seoul 기준) 자동으로 closed로 계산한다
        closed = evaluate_policy(policy, PERSONA, date(2026, 12, 1))
        self.assertEqual(closed["status_code"], "closed")
        self.assertEqual(closed["status"], STATUS_LABELS["closed"])
        self.assertIn(STATUS_LABELS["closed"], closed["reasons"])
        # 마감 당일은 아직 열려 있다
        last_day = evaluate_policy(policy, PERSONA, date(2026, 11, 30))
        self.assertEqual(last_day["status_code"], "open")
        self.assertEqual(last_day["status"], STATUS_LABELS["open"])
        self.assertNotIn(STATUS_LABELS["closed"], last_day["reasons"])
        self.assertEqual(effective_status(policy), "closed")

    def test_policy_data_is_current_as_of_2026_12_21(self):
        self.assertEqual(policies_checked_at(), "2026-12-21")
        results = by_id(match_policies(PERSONA, date(2026, 12, 21)))
        for policy_id in ("P07", "P08", "P10", "P19"):
            self.assertEqual(results[policy_id]["status_code"], "closed", policy_id)
            self.assertEqual(results[policy_id]["status"], STATUS_LABELS["closed"], policy_id)
        for policy_id in ("P18", "P20"):
            self.assertEqual(results[policy_id]["status_code"], "open", policy_id)
            self.assertEqual(results[policy_id]["status"], STATUS_LABELS["open"], policy_id)
        # 12/31 마감 건은 다음 해 1/1부터 자동으로 마감 처리된다
        after = by_id(match_policies(PERSONA, date(2027, 1, 1)))
        for policy_id in ("P18", "P20"):
            self.assertEqual(after[policy_id]["status_code"], "closed", policy_id)
            self.assertEqual(after[policy_id]["status"], STATUS_LABELS["closed"], policy_id)


if __name__ == "__main__":
    unittest.main()
