<img src="assets/logo_wide.png" width="170" align="right" alt="오이소창원 로고">

# 오이소창원 — AI 기반 창원 정착 지원 Agent

> 창원에 새로 전입한 청년이 첫 180일 동안 놓치기 쉬운 혜택과 할 일을,
> 나의 조건으로 판정하고 일정으로 만들어 함께 챙겨 주는 코디네이터 Agent
> — 슬로건: **창원에서 너의 내일을 응원해!**

[![검은망고 오이소창원 Lite](https://img.shields.io/badge/MangoMarket-%EC%98%A4%EC%9D%B4%EC%86%8C%EC%B0%BD%EC%9B%90_Lite-FF8A00?style=flat-square)](https://www.mangomarket.ai.kr/service/oiso-changwon?ref=oiso-changwon&utm_source=link&ref_user=ei7kNSZhn0gx3qZf687Z5hKyQM23)

<img src="docs/images/oisochangwon_app_qr.png" width="120" align="right" alt="앱 QR">

- **🔗 배포 앱:** https://oisochangwon-4fuybothxlr78qnnaappqv.streamlit.app/ (QR로 휴대폰 접속)
- **💻 GitHub:** https://github.com/jojunsu98/oiso_changwon
- **📄 완료보고서(제출1):** [보고서 보기(PDF)](deliverables/final_report/1.%EC%98%A4%EC%9D%B4%EC%86%8C%EC%B0%BD%EC%9B%90_%EA%B0%9C%EB%B0%9C%EC%99%84%EB%A3%8C%EB%B3%B4%EA%B3%A0%EC%84%9C.pdf)
- **📋 기획안(최종본):** [기획안 보기](docs/planning/%EC%98%A4%EC%9D%B4%EC%86%8C%EC%B0%BD%EC%9B%90_%EA%B8%B0%ED%9A%8D%EC%95%88_%EC%B5%9C%EC%A2%85%EB%B3%B8_20261004.md)
- **📑 결과보고서(기획안 대응):** [결과보고서 보기](docs/result/%EC%98%A4%EC%9D%B4%EC%86%8C%EC%B0%BD%EC%9B%90_%EA%B2%B0%EA%B3%BC%EB%B3%B4%EA%B3%A0%EC%84%9C_%EC%B5%9C%EC%A2%85%EB%B3%B8_20261005.md)
- **🛠 Streamlit 관리(개발자, 로그인 필요):** https://share.streamlit.io → oisochangwon
- **✉️ 앱 문의:** whwnstn9294@gmail.com

제4회 경남 AI·SW 경진대회 일반부 · 지정주제 01(사회문제 해결형 AI Agent) · 팀 오이소창원(조준수 팀장 · 이혜경 · 이미영)

![첫 화면 — 최종 완료(10/5)](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/01_PC_%ED%99%88.png)

---

## 목차

1. [프로젝트 소개](#1-프로젝트-소개)
2. [해결하려는 문제 (3가지)](#2-해결하려는-문제-3가지)
3. [프로젝트 개요 및 산출물 구성](#3-프로젝트-개요-및-산출물-구성)
4. [폴더 구조](#4-폴더-구조)
5. [기술 스택](#5-기술-스택)
6. [데이터 설명 및 출처](#6-데이터-설명-및-출처)
7. [핵심 기능과 기존 서비스와 다른 점](#7-핵심-기능과-기존-서비스와-다른-점)
8. [전체 작업 순서 (STEP 1-16)](#8-전체-작업-순서-step-1-16)
9. [작업 흐름도 (Agent Workflow)](#9-작업-흐름도-agent-workflow)
10. [AI(GPT-4.1 mini) Agent 연동 구조](#10-aigpt-41-mini-agent-연동-구조)
11. [화면 구성](#11-화면-구성)
12. [저장·알림 기능](#12-저장알림-기능)
13. [로컬 실행 방법](#13-로컬-실행-방법)
14. [배포 방법 및 환경 변수](#14-배포-방법-및-환경-변수)
15. [개발 중 발생한 오류와 해결](#15-개발-중-발생한-오류와-해결)
16. [AI 도구 사용 로그 요약](#16-ai-도구-사용-로그-요약)
17. [테스트 결과와 대회 요구사항 대비 결과](#17-테스트-결과와-대회-요구사항-대비-결과)
18. [결론 및 한계점](#18-결론-및-한계점)
19. [보안 유의사항](#19-보안-유의사항)
20. [정보출처 (출처·AI 활용 신고서)](#20-정보출처-출처ai-활용-신고서)

---

## 1. 프로젝트 소개

경남은 청년 순유출이 계속되는 지역이고, 창원은 그중에서도 순유출이 많은 도시입니다. 막 이사 온 청년은 전입신고·교통·주거 혜택처럼 **기한이 있는 일**을 언제 해야 하는지 모르고 지나치기 쉽고, 정보는 여러 누리집에 흩어져 있습니다.

오이소창원은 **나의 조건(나이·전입일·하는 일·차량 등)**만 입력하면 창원·청년 정책 24건을 실제로 판정해 4단계로 나누고, 전입일 기준 180일 정착 일정과 할 일로 만들어 줍니다. 궁금한 것은 **오이소창원(코디네이터 Agent)**에게 한 문장으로 물으면, AI(GPT-4.1 mini)가 질문을 분석해 팀이 검증한 자료 도구를 골라 쓰고, 답 속 연락처·링크를 검증한 뒤 안내합니다.

- **대상:** 창원에 새로 전입한(또는 전입 예정인) 청년, 시연 페르소나 ‘코디2026’(28세·2026-09-20 전입·직장인·차량 없음)
- **핵심 가치:** 흩어진 정보를 “내 조건 → 판정 → 일정 → 저장”으로 한 번에, 실명·연락처 없이
- **4대 기능 + Agent:** ① 맞춤 혜택 알림 / ② 생활 정보 안내·일정 편성 / ③ 불편사항 접수 안내 / ④ 지역말 번역 + 오이소창원에게 물어보기
- **저장·알림:** 📅 캘린더(.ics, 하루 전 오전 9시 알림) · 📄 정착 리포트 · ✉️ 이메일 알림(선택, 동의 2개)

---

## 2. 해결하려는 문제 (3가지)

1. 전입 청년이 **내 조건으로 받을 수 있는 혜택**을 스스로 찾고 판단하기 어렵다 → 정책 24건 4단계 판정 + 이유 + 지금 할 일
2. 창원에 전입하고 나면 **받을 수 있는 혜택과 해야 할 일에 기한**이 있는데, 언제 무엇을 해야 하는지 놓친다 → 전입일 기준 180일 일정 + 캘린더 알림
3. 낯선 도시에서 **생활 정보·불편 접수 창구·지역말**을 물어볼 곳이 없다 → 검증 자료만 쓰는 Agent가 한 문장 질문에 답하고 근거 링크 제시

---

## 3. 프로젝트 개요 및 산출물 구성

| 항목 | 내용 |
| :---: | --- |
| 과제명 | 오이소창원 — AI 기반 창원 정착 지원 Agent |
| 지정주제 | 01 사회문제 해결형 AI Agent (일반부) |
| 개발 유형 | B형(App + LLM API) + 답변 검증 단계 |
| 팀 역할 | A 조준수(팀장) 전체 검수·UX/UI 개선(10/5)·시연동영상·발표자료 최종 편집 · B 이혜경 기획·데이터 검증·기능 개발 및 테스트·문서·브랜드 로고/QR 제작·온라인 응답 설문 제작 · C 이미영 기능별 화면 점검·개선 리포트·실사용자 섭외·시연동영상 녹화·발표자료 제작 |
| AI | 앱: **LLM(OpenAI GPT-4.1 mini)** — 질문 이해 → 목표·의도 파악 → 도구 선택 → 답변 구성(정책 자격은 규칙 판정) / 개발 보조: Claude Opus 5.5(추론 수준 중간) · ChatGPT(GPT-5.6 Sol · GPT-6 Astra Pro) · OpenAI Codex · Gemini 3.8 Flash |
| 기간 | 2026-09-29 ~ 10-05(개발·검증, 10/5 UX/UI 개선) |
| 제출 | 2026-10-06(화) 낮 12시까지 구글폼(https://forms.gle/FUVSCAtjd8w8ksRg8) — 기본정보 입력 + 산출물 zip 1개 `일반부_10_조준수.zip` |
| 본선 | 발표 및 시연 6분 + 질의응답 2분(시연은 제출한 시연동영상) |

**산출물 구성**

| 산출물 | 형식 | 위치 |
| --- | :---: | --- |
| 웹 앱 | Streamlit, Streamlit Community Cloud 배포 | `app.py`, `src/`, `data/` |
| 기획안(최종본) | md·pdf·docx | `docs/planning/` |
| 결과보고서(기획안 대응) | md·pdf·docx — 기획안 Ⅰ~Ⅸ장별 계획 → 실제 결과 | `docs/result/` |
| 출처·AI 활용 신고서(최종) | pdf (6쪽, 10/15 최종 — 본선 발표자료·시연동영상·로고 제작 반영) | `deliverables/submission/` |
| 1. 완료보고서(제출1) | pdf·docx (별지 4, 5쪽) | `deliverables/final_report/` |
| 2. 기술명세서(제출2) | pdf·docx (별지 1, 2쪽 — 정보출처·작업별 AI 상세 포함) | `deliverables/technical_description/` |
| 3. 소스 및 경로(제출3) | pdf·docx (2쪽) | `deliverables/technical_description/` |
| 4. 시연동영상(제출4) | mp4 (2분 57초) | `deliverables/presentation/video/` |
| 5. 발표자료(제출5) | 5-1 발표자료 pptx · 5-2 발표대본 pdf·docx | `deliverables/presentation/ppt/` |
| 테스트 3종 | 코드·체크리스트·보고서·설문 결과 | `tests/` |
| 증빙 캡처 | PNG·JPG 163장 | `screenshots/` |

---

## 4. 폴더 구조

폴더 이름은 영어로 두었습니다(앱 파일 위치를 바꾸면 배포 주소가 바뀔 수 있어서). 괄호 안이 한글 뜻입니다.

```
oiso_changwon/
├── README.md                    ← 지금 보고 있는 파일
├── app.py (화면·배포 시작 파일)  Streamlit 화면 — 위치 변경 금지
├── requirements.txt (배포 설정)  streamlit · python-dateutil · openai · anthropic
├── .streamlit/ (화면 테마)       남색 #063465 · 주황 #FE6A01
├── assets/ (이미지)              로고
│
├── src/ (처리 로직, 12개 모듈)
│   ├── agent.py                 Agent: 안전 확인 → 도구 선택·호출 → 답변 검증 → 규칙 대체, 실행 기록
│   ├── policy_matcher.py        정책 24건 4단계 판정 · 일정 이벤트
│   ├── policy_engine.py         기업노동자 전입지원금(P01) 판정
│   ├── settlement_engine.py     전입일 기준 정착 일정
│   ├── mission_manager.py       1~6개월 할 일(하는 일별 문구)
│   ├── progress_manager.py      진행률 · 현재 단계
│   ├── state_manager.py         체크·메모 저장(SQLite)
│   ├── schedule_export.py       캘린더(.ics) · 정착 리포트
│   ├── email_alerts.py          동의 기반 이메일 알림(신청·해지·발송)
│   ├── activity_manager.py      생활 정보 60곳 필터
│   ├── naver_map_links.py       네이버 지도 검색 링크
│   └── policy_resource_manager.py  할 일 공식 링크 검증
│
├── data/ (팀 검증 데이터, JSON)  정책 24 · 할 일 26 · 할 일 링크 18 · 생활 정보 60 · 지역말 30+2,223 · 접수 창구 6
│
├── tests/ (테스트 3종)
│   ├── README.md                       테스트 3종 결과(AI 자동 12회 · 팀 자체 38회 · 실사용자 4회)
│   ├── ai_test/ (AI 자동 테스트)        unittest 127개
│   ├── team_self_test/ (팀 자체 테스트)  Test Case · 체크리스트 · 자체평가 테스트보고서
│   └── user_test/ (실사용자 테스트)      오이소창원_사용자테스트_서류양식(설문 Apps Script·평가지) · results_20261004(4명 결과·그래프)
│
├── docs/ (문서)
│   ├── planning/ (기획)          기획안 최종본 · 그림
│   ├── result/ (결과)            기획안 대응 결과보고서
│   └── images/ (그림)            Workflow·QR·실사용자 그래프(문서·README에서 사용)
│
├── deliverables/ (최종 제출물)
│   ├── submission/ (출처·AI 활용 신고서)
│   ├── final_report/ (1. 완료보고서)
│   ├── technical_description/ (2. 기술명세서 · 3. 소스 및 경로)
│   └── presentation/ ── video/ (4. 시연동영상) · ppt/ (5-1 발표자료 · 5-2 발표대본)
│
└── screenshots/ (화면 캡처)
    ├── during_development/ (구현 과정)  ai_test 26장 · work_process 27장 · team_self_test 37장 · ui_update 11장 · deploy_check 15장 · 작업과정_20261004_새디자인 5장 · 작업과정_20261004_최종구현사진 21장
    └── after_development/ (구현 완료)   최종완료사진_1005 — PC 10장 · 휴대폰 11장
```

---

## 용어 설명 (처음 보는 분을 위한 참고)

| 용어 | 쉬운 설명 |
| :---: | --- |
| Agent | 목표를 이해하고, 필요한 도구를 골라 쓰고, 결과를 확인해 다음 행동을 정하는 AI 프로그램 |
| 도구 호출(Tool Use) | AI가 직접 지어내지 않고, 정해진 함수(정책 검색·장소 검색 등)를 불러 결과를 받아 쓰는 방식 |
| 답변 검증 | AI 답 속 전화번호·링크가 도구 결과(검증 DB)에 실제로 있는지 대조하는 단계 |
| 4단계 판정 | 해당 가능 · 조건부 해당 가능 · 직접 확인 필요 · 해당 없음 |
| 전입일 | 새 주소로 전입신고를 한 날. 정착 일정·혜택 신청 시기를 계산하는 기준 |
| .ics | 휴대폰·PC 캘린더에 일정을 넣는 표준 파일 형식 |
| Streamlit | 파이썬만으로 웹 화면을 만드는 도구. 화면과 로직을 같은 언어로 작성 |
| Secrets | API 키·메일 비밀번호를 코드 밖(배포 설정)에 숨겨 두는 저장 공간 |
| SQLite | 파일 하나로 동작하는 작은 데이터베이스. 할 일 체크·메모·이메일 신청 저장 |
| SMTP | 메일을 보내는 표준 방식(Gmail은 앱 비밀번호 필요) |

---

## 5. 기술 스택

| 구분 | 내용 |
| :---: | --- |
| 언어 | Python 3 |
| 화면·배포 | Streamlit 1.64 · Streamlit Community Cloud |
| AI | OpenAI GPT-4.1 mini(Function calling), 대체 연결 코드(Anthropic SDK) |
| 데이터 | JSON(팀 검증 데이터), SQLite(체크·메모·이메일 신청) |
| 날짜 계산 | python-dateutil |
| 내보내기 | iCalendar(.ics) 직접 생성, HTML 정착 리포트 |
| 메일 | Python smtplib(Gmail SMTP 587/465) |
| 테스트 | unittest · Streamlit AppTest · Playwright(화면 캡처) |
| 설문 | Google Forms · Sheets · Apps Script |
| 버전관리 | Git / GitHub |

---

## 6. 데이터 설명 및 출처

**목적:** 혜택·연락처·지역말은 틀리면 바로 피해가 생기므로, 팀이 공식 출처로 확인한 값만 쓰고 확인일·링크를 함께 보여 줍니다. AI는 이 데이터 밖의 값을 만들지 않습니다.

| 데이터 | 규모 | 출처 | 파일 |
| :---: | :---: | --- | --- |
| 정책 | 24건 | 창원시 인구·청년정책 누리집, 창원청년정보플랫폼, 고용노동부·금융위원회·정책브리핑 등 공식 공고 | `data/policies_mvp.json` |
| 정착 할 일 | 26개 · 링크 18 | 창원시·경상남도·창원시설공단·K-패스·1365·경남바로서비스·모다드림 공식 안내 | `data/missions.json`, `data/mission_resources.json` |
| 생활 정보 | 60곳(차량 권장 8) | 대한민국 구석구석, 창원시·창원시설공단·경상남도, 운영 기관 안내 등 대조 | `data/activities_mvp.json` |
| 지역말 | 핵심 30 + 확장 2,223 | 국립국어원 우리말샘(CC BY-SA 2.0 KR)·온라인가나다, 경남방언사전, 디지털창원문화대전 | `data/dialects_core30.json`, `data/dialects_ext.json` |
| 불편 접수 창구 | 6단계 | 창원시 누리집, 국민신문고, 창원시청 통화 확인(2026-09-29), 109, 경남 청년마음단디센터 | `data/complaint_channels.json` |

**데이터 원칙**
- **출처 링크가 없으면 쓰지 않음(10/5):** 사전에 없는 지역말에는 검색 링크를 붙이지 않고 “별도 확인 필요”만 안내, 출처별 공식 링크는 「출처·AI 활용 신고서」 4-1(경남방언사전은 편찬 논문 KCI 링크)
- 정책마다 **최종 확인일·공식 링크** 표시, 대상 여부는 단정하지 않음(최종 판단은 담당 기관)
- 지역말은 **공식 출처 항목만** 사용, 제보 기반 자료 제외, 사전 밖 말은 뜻을 짐작하지 않음
- 생활 정보는 특정 업체 홍보가 아니며, 대중교통으로 가기 어려운 8곳은 ‘차로 가면 좋은 곳’으로 분리

출처별 공식 링크 전체는 아래 [20장 정보출처](#20-정보출처-출처ai-활용-신고서)에 정리했습니다.

---

## 7. 핵심 기능과 기존 서비스와 다른 점

| 기능 | 내용 |
| :---: | --- |
| ① 창원 청년 맞춤형 혜택 알림 | 정책 24건을 4단계로 판정, 판단 이유·지금 할 일·신청 가능 예정일·공식 링크·확인일. 차량이 없으면 K-패스를 먼저, 해당 없음은 신청 안내 없이 이유만 |
| ② 창원 생활 정보 안내 및 일정 편성 | 전입일 기준 5단계 일정(전입한 날·첫 주·정착 1–2개월·3-5개월·6개월 이후) + 1–6개월 할 일 26개(체크·메모 저장), 생활 정보 60곳(지역·분야 필터, 이동 안내, 네이버 지도) |
| ③ 불편사항 행정 접수안내 | 한 문장 상황 → 6단계(긴급·높음·보통·제안·마음 건강·위기) 판단 → 접수 창구. 긴급·위기는 AI 없이 즉시 112·119·109 |
| ④ 창원 지역말 번역 | 2,253개 사전에서 ‘문헌 기준 뜻’, 사전 밖 말은 “별도 확인 필요” (뜻을 짐작하지 않음) |
| 오이소창원에게 물어보기 | 네 기능을 넘나드는 한 문장 질문 → 도구 선택·호출 → 답변 검증 → 답 + 근거 링크 + Agent 실행 기록 |

**기존 서비스와 다른 점:** 창원청년정보플랫폼이 정책 게시·신청 중심이라면, 오이소창원은 **나의 조건으로 실제 판정해 이유와 지금 할 일**을 설명하고, 그 결과를 **📅 내 캘린더·📄 정착 리포트**로 남깁니다. 신청은 플랫폼·공식 사이트로 연결합니다(보완 관계).

---

## 8. 전체 작업 순서 (STEP 1-16)

| STEP | 작업 내용 | 날짜 | 증빙 |
| :---: | --- | :---: | :---: |
| 1 | 온라인 OT, 주제·문제·사용자 확정, 기획안 초안 | 9/29~10/1 | `docs/planning` |
| 2 | 정책·할 일·생활 정보·지역말·접수 창구 데이터 조사·검증(JSON) | 9/29~10/2 | `data/` |
| 3 | 기업노동자 전입지원금 판정 · 전입일 기준 정착 일정 | 10/1 | — |
| 4 | 1~6개월 할 일 저장(SQLite) · 생활 정보 둘러보기 | 10/1 | — |
| 5 | 정책 24건 4단계 판정 · 기능별 화면 분리 | 10/2 | work_process 01-12 |
| 6 | 코디네이터 Agent(GPT-4.1 mini 도구 호출·답변 검증·실행 기록) | 10/2 | work_process 17-26 |
| 7 | 대표 Test Case 6건 PC·모바일 자동 실행 | 10/2 | ai_test 26장 |
| 8 | Streamlit Cloud 배포 · Secrets 설정 | 10/2 | work_process 23, 27 |
| 9 | 📅 캘린더 · 📄 정착 리포트 · ✉️ 동의 기반 이메일 알림 | 10/3 | team_self_test 08-11 |
| 10 | ③ 불편사항 · ④ 지역말 화면 개선 | 10/3 | team_self_test 31-32 |
| 11 | 팀 자체 테스트 — B 이혜경 25회(지적 68건 중 68건 반영), C 이미영 2회(9건 중 9건 반영) | 10/2–10/4 | team_self_test 01-33 |
| 12 | 팀 자체 테스트 — C 이미영 2회(PC·휴대폰) 9건 반영, A 조준수 11회(UX·UI 요청·인증 오류·기능 확인·휴대폰 검수·이메일 점검·10/5 UX/UI 개선 5번) 11건 반영·전체 검수 | 10/2–10/5 | team_self_test 34-37 |
| 13 | 실사용자 4명 테스트·설문 → 의견 반영 | 10/3–10/4 | `tests/user_test/results_20261004` |
| 14 | 첫 화면·전체 UI 다듬기 → 첫 화면·세부 화면 새 디자인(남색 배경·작은 로고·흰 카드) → 10/5 팀장 노트북·휴대폰 검수 후 UX/UI 개선 5번(여백·정렬·카드 높이·입력 폼·질문/답변 배치, 정착 일정 단계 기본 접힘, 기능 변경 없음) | 10/3~10/5 | 구현 과정 ui_update 11장 · 작업과정_20261004_새디자인 5장 · 작업과정_20261004_최종구현사진 21장 → 구현 완료 최종완료사진_1005(PC 10장·휴대폰 11장) |
| 15 | 기획안·결과보고서·완료보고서·기술명세서·신청서·신고서·영상 스크립트·README 작성 | 10/4 | `docs/` · `deliverables/` |
| 16 | 시연동영상 녹화·발표자료 제작(이미영) → 최종 편집(조준수), 최종 제출 | 10/5–10/6 | `deliverables/presentation/` |

---

## 9. 작업 흐름도 (Agent Workflow)

**목적:** 오이소창원은 “규칙 판정(정책·일정)”과 “AI 판단(질문 분석·도구 선택)”이 함께 일합니다. 어느 단계를 규칙이 하고 어느 단계를 AI가 하는지, 그리고 결과가 어떻게 저장·알림까지 이어지는지 한눈에 보이도록 정리했습니다.

![오이소창원 Agent Workflow](docs/images/workflow_20261004.png)

| 단계 | 하는 일 | 누가 |
| :---: | --- | :---: |
| ① 나의 조건 입력 | 닉네임·만 나이·전입일·사는 구·타지역 거주기간·하는 일·차량(실명·연락처 없음) | 사용자 |
| ② 안전 확인·목표 인식 | 긴급(112·119)·위기(109)는 AI 없이 바로 안내, 그 밖의 질문은 분석해 필요한 도구 선정 | 규칙 + GPT-4.1 mini |
| ③ 정책 매칭 | 정책 24건을 4단계로 판정, 이유 표시 | 규칙 |
| ④ 정착 일정 생성 | 전입일 기준 180일 5단계·월별 할 일·혜택 확인일(해당 없음 제외) | 규칙 |
| ⑤ 도구 호출 | get_my_situation · search_policies · search_activities · lookup_dialect · find_complaint_channel | GPT-4.1 mini |
| ⑥ 답변 검증 | 답 속 전화번호·링크를 검증 DB와 대조, 없으면 1회 다시 작성 → 실패 시 규칙 기반 안내 | 규칙 |
| ⑦ 상태 저장·알림 | 할 일 체크·메모(SQLite), 📅 캘린더·📄 정착 리포트, ✉️ 이메일(동의 시) | 사용자 선택 |
| ⑧ 다시 계획 | 체크 결과로 이번 단계 남은 할 일 제시, 같은 닉네임으로 다시 열면 이어서 | 규칙 |

### 9-1. 대표 End-to-End 흐름

```mermaid
flowchart LR
    A["나의 조건 입력<br/>(코디2026)"] --> B["정책 매칭<br/>24건 4단계 판정"]
    B --> C["정착 일정 생성<br/>180일 5단계 + 할 일"]
    C --> D["상태 저장<br/>체크·메모(SQLite)"]
    D --> E["📅 캘린더 · 📄 리포트<br/>✉️ 이메일(동의 시)"]
    D --> F["다시 계획<br/>남은 할 일 제시"]
```

### 9-2. 오이소창원에게 물어보기 요청 시퀀스

```mermaid
sequenceDiagram
    participant U as 사용자
    participant A as 앱(app.py)
    participant G as Agent(agent.py)
    participant L as GPT-4.1 mini
    participant D as 검증 데이터(JSON)

    U->>A: 한 문장 질문
    A->>G: run_agent(질문, 나의 조건)
    G->>G: 안전 확인(긴급·위기면 즉시 112·119·109)
    G->>L: 질문 + 도구 5개 목록
    L-->>G: 도구 선택(예: search_policies)
    G->>D: 도구 실행(나의 판정 포함)
    D-->>G: 검증된 결과
    G->>L: 도구 결과 전달 → 답 작성
    L-->>G: 답 문장
    G->>G: 답변 검증(연락처·링크 대조)
    alt 검증 통과
        G-->>A: 답 + 근거 링크 + 실행 기록
    else 검증 실패·AI 연결 오류
        G-->>A: 규칙 기반 안내(원인은 실행 기록에)
    end
    A-->>U: 답변 표시
```

---

## 10. AI(GPT-4.1 mini) Agent 연동 구조

**LLM(GPT-4.1 mini)** — 자연어 질문 이해 → 목표·의도 파악 → 필요한 도구 선택 → 답변 구성

| 구분 | 맡는 일 |
| --- | --- |
| LLM | 질문 이해 · 의도 파악 · 도구 선택 · 답변 구성 |
| 규칙 | 정책 자격 · 조건 판정 |
| Tool/Data | 정책 · 생활 정보 · 지역말 · 접수 창구 등 검증 자료 활용 |
| 답변 검증 | 공식 연락처 · 링크를 검증 자료와 대조 |
| Memory/State | 할 일 · 메모 · 일정 상태 관리 |

> LLM에게 모든 판단을 맡기지 않고, 정책 자격은 규칙으로 판정하며 공식 연락처와 링크는 검증 자료와 대조합니다.

AI는 `src/agent.py`에서 호출합니다. 키는 Streamlit Secrets에서만 읽습니다.

```python
client = openai.OpenAI(api_key=OPENAI_API_KEY)          # Secrets
response = client.chat.completions.create(model="gpt-4.1-mini", messages=messages, tools=TOOLS)
```

**도구(Tool) 5개**

| 도구 | 하는 일 |
| :---: | --- |
| get_my_situation | 나의 조건·전입 경과·혜택 판정(해당 가능/조건부/해당 없음 목록)·이번 단계 할 일 |
| search_policies | 정책 검색 + 나의 판정(해당 없음은 받을 수 있는 혜택으로 소개하지 않음) |
| search_activities | 생활 정보 60곳 검색(차량 없으면 대중교통 기준, 외곽은 따로) |
| lookup_dialect | 지역말 사전 조회(사전 밖이면 found=false) |
| find_complaint_channel | 불편 단계별 접수 창구 |

**오류 처리**

| 상황 | 처리 |
| --- | --- |
| 긴급·위기 문장 | AI를 거치지 않고 112·119·109 즉시 안내 |
| 키 오류·권한·한도·연결 실패 | 규칙 기반 안내로 자동 전환, 원인(키 값 가림)은 실행 기록에 |
| 도구 호출 방식 미지원 | AI가 JSON으로 도구를 고르는 방식으로 한 번 더 |
| 답 속 값이 검증 DB에 없음 | 1회 다시 작성 → 그래도 없으면 규칙 기반 안내 |
| 도구 반복 | 최대 4회(MAX_TOOL_ROUNDS) |

### 설계 노트

- **혜택 판정은 규칙, 질문 이해는 AI:** 지원 자격처럼 틀리면 피해가 큰 판정은 규칙으로 고정하고, AI는 질문 분석·도구 선택·쉬운 문장 작성에 씁니다. 그래서 AI가 바뀌어도 판정 결과는 같습니다.
- **AI 답과 화면 판정 일치:** 10/3 팀 자체 테스트에서 직장인에게 미취업자 대상 사업이 소개된 문제를 발견해, 도구가 화면과 같은 개인 판정(‘나의 판정’)을 함께 돌려주도록 고쳤습니다.
- **실명 없이 이어 쓰기:** 회원가입 대신 닉네임으로 체크·메모를 저장하고, 오래 보관은 캘린더·리포트 파일로 안내합니다.
- **무료 서버 대기(콜드스타트):** 한동안 접속이 없으면 첫 화면이 뜨는 데 1분 정도 걸릴 수 있습니다.

---

## 11. 화면 구성

10/5 최종 완료 화면입니다(배포 앱, GPT-4.1 mini 연결, 팀장 UX/UI 개선 반영). PC 10장(01–10): [`screenshots/after_development/최종완료사진_1005/`](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/) · 휴대폰 11장(11–21).

**PC (10/5 최종)**

| 첫 화면 | 나의 조건 입력 |
|:---:|:---:|
| ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/01_PC_%ED%99%88.png) | ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/02_PC_%EB%82%98%EC%9D%98%EC%A1%B0%EA%B1%B4.png) |

| ① 맞춤 혜택 4단계 판정 | ② 정착 일정(1~6개월 기본 접힘) |
|:---:|:---:|
| ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/03_PC_%EB%A7%9E%EC%B6%A4%ED%98%9C%ED%83%9D.png) | ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/05_PC_%EC%A0%95%EC%B0%A9%EC%9D%BC%EC%A0%95_1-6%EA%B0%9C%EC%9B%94.png) |

| ② 생활 정보 | ② 차로 가면 좋은 곳 |
|:---:|:---:|
| ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/06_PC_%EC%83%9D%ED%99%9C%EC%A0%95%EB%B3%B4.png) | ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/07_PC_%EC%83%9D%ED%99%9C%EC%A0%95%EB%B3%B4_%EC%B0%A8%EB%A1%9C%EA%B0%80%EB%A9%B4%EC%A2%8B%EC%9D%80%EA%B3%B3.png) |

| ③ 불편사항(GPT-4.1 mini) | ④ 지역말(GPT-4.1 mini) |
|:---:|:---:|
| ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/08_PC_%EB%B6%88%ED%8E%B8%EC%82%AC%ED%95%AD.png) | ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/09_PC_%EC%A7%80%EC%97%AD%EB%A7%90.png) |

| 오이소창원에게 물어보기(검증 통과·실행 기록) | ✉️ 이메일 알림 신청(주소 가림) |
|:---:|:---:|
| ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/10_PC_%EB%AC%BC%EC%96%B4%EB%B3%B4%EA%B8%B0.png) | ![](screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/04_PC_%EC%9D%B4%EB%A9%94%EC%9D%BC%EC%95%8C%EB%A6%BC_%EC%8B%A0%EC%B2%AD.png) |

**휴대폰 (10/5 최종)**

| 첫 화면 | 이렇게 일해요 | 나의 조건 입력 | ① 맞춤 혜택 |
|:---:|:---:|:---:|:---:|
| <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/11_%EB%AA%A8%EB%B0%94%EC%9D%BC_%ED%99%88.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/12_%EB%AA%A8%EB%B0%94%EC%9D%BC_%ED%99%88_%EC%9D%B4%EB%A0%87%EA%B2%8C%EC%9D%BC%ED%95%B4%EC%9A%94.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/13_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EB%82%98%EC%9D%98%EC%A1%B0%EA%B1%B4.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/14_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EB%A7%9E%EC%B6%A4%ED%98%9C%ED%83%9D.jpg" width="200"> |

| ② 정착 일정 | ② 1~6개월(기본 접힘) | ② 생활 정보 이동 안내 | ③ 불편사항 |
|:---:|:---:|:---:|:---:|
| <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/15_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EC%A0%95%EC%B0%A9%EC%9D%BC%EC%A0%95.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/16_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EC%A0%95%EC%B0%A9%EC%9D%BC%EC%A0%95_1-6%EA%B0%9C%EC%9B%94.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/17_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EC%83%9D%ED%99%9C%EC%A0%95%EB%B3%B4_%EC%9D%B4%EB%8F%99%EC%95%88%EB%82%B4.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/18_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EB%B6%88%ED%8E%B8%EC%82%AC%ED%95%AD.jpg" width="200"> |

| ③ 불편사항 결과 | ③ Agent 실행 기록 | ④ 지역말 |
|:---:|:---:|:---:|
| <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/19_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EB%B6%88%ED%8E%B8%EC%82%AC%ED%95%AD_%EA%B2%B0%EA%B3%BC.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/20_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EB%B6%88%ED%8E%B8%EC%82%AC%ED%95%AD_%EC%8B%A4%ED%96%89%EA%B8%B0%EB%A1%9D.jpg" width="200"> | <img src="screenshots/after_development/%EC%B5%9C%EC%A2%85%EC%99%84%EB%A3%8C%EC%82%AC%EC%A7%84_1005/21_%EB%AA%A8%EB%B0%94%EC%9D%BC_%EC%A7%80%EC%97%AD%EB%A7%90.jpg" width="200"> |

---

## 12. 저장·알림 기능

| 기능 | 구현 내용 |
| :---: | --- |
| 📅 캘린더에 저장 | 정착 일정 5 · 월별 할 일 6 · 혜택 확인일(해당 가능·조건부)을 .ics로, 하루 전 오전 9시 알림 |
| 📄 정착 리포트 저장 | 나의 조건 · 할 일 진행 · 다가오는 일정 · 맞는 혜택 4부분 HTML(인쇄하면 PDF), 닉네임·실명 없음 |
| ✉️ 이메일 알림 신청(선택) | 개인정보 수집·이용 + 수신 2개 동의 후 신청 즉시 전체 일정 메일(.ics 첨부), 일정 하루 전 알림, 해지 즉시 삭제 |

| 저장 버튼 3개 | 정착 리포트 |
|:---:|:---:|
| ![](screenshots/during_development/ui_update/20261004/05_%EB%A7%9E%EC%B6%A4%ED%98%9C%ED%83%9D_%EC%A0%80%EC%9E%A5%EB%B2%84%ED%8A%BC_%EC%95%88%EB%82%B4.png) | ![](screenshots/during_development/team_self_test/20261003/09_%EC%A0%95%EC%B0%A9%EB%A6%AC%ED%8F%AC%ED%8A%B8_1.png) |

> 이메일 알림 완성(10/4 22:10): 보내는 계정(팀장 Gmail) 보안 확인·앱 비밀번호 재설정 후, 신청하면 바로 전체 일정 메일(캘린더 파일 첨부)이 오고 일정 하루 전 알림 메일을 보냅니다. 화면은 `screenshots/during_development/작업과정_20261004_최종구현사진/19–21`.

| 이메일 알림 신청 | 신청 완료 | 받은 일정 알림 메일 |
|:---:|:---:|:---:|
| ![](screenshots/during_development/%EC%9E%91%EC%97%85%EA%B3%BC%EC%A0%95_20261004_%EC%B5%9C%EC%A2%85%EA%B5%AC%ED%98%84%EC%82%AC%EC%A7%84/19_PC_%EC%9D%B4%EB%A9%94%EC%9D%BC%EC%95%8C%EB%A6%BC_%EC%8B%A0%EC%B2%AD.png) | ![](screenshots/during_development/%EC%9E%91%EC%97%85%EA%B3%BC%EC%A0%95_20261004_%EC%B5%9C%EC%A2%85%EA%B5%AC%ED%98%84%EC%82%AC%EC%A7%84/20_PC_%EC%9D%B4%EB%A9%94%EC%9D%BC%EC%95%8C%EB%A6%BC_%EC%8B%A0%EC%B2%AD%EC%99%84%EB%A3%8C.png) | ![](screenshots/during_development/%EC%9E%91%EC%97%85%EA%B3%BC%EC%A0%95_20261004_%EC%B5%9C%EC%A2%85%EA%B5%AC%ED%98%84%EC%82%AC%EC%A7%84/21_Gmail_%EC%9D%BC%EC%A0%95%EC%95%8C%EB%A6%BC%EB%A9%94%EC%9D%BC_%EC%88%98%EC%8B%A0.png) |

---

## 13. 로컬 실행 방법

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Windows 기준
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

AI 키가 없어도 실행됩니다(‘기본 안내(키워드 규칙)’로 동작). 테스트:

```powershell
python -m unittest discover -s tests/ai_test -v
```

---

## 14. 배포 방법 및 환경 변수

1. GitHub 저장소를 Streamlit Community Cloud와 연동(New app → `app.py`)
2. **app.py · requirements.txt · .streamlit · src · data 위치를 바꾸지 않기**(배포 주소 유지)
3. Settings → **Secrets**에 아래 값 입력 후 Reboot

| 변수명 | 설명 | 필수 |
| :---: | --- | :---: |
| `OPENAI_API_KEY` | GPT-4.1 mini 호출 키 | 권장(없으면 규칙 기반 안내) |
| `SMTP_USER` | 보내는 Gmail 주소 | 이메일 알림 시 |
| `SMTP_PASSWORD` | Gmail **앱 비밀번호** 16자리(2단계 인증 후 발급) | 이메일 알림 시 |
| `SMTP_HOST` · `SMTP_PORT` · `SMTP_FROM` | Gmail이 아닐 때·보내는 사람 표시 변경 시 | 선택 |

Secrets를 고칠 때 `OPENAI_API_KEY` 줄을 지우지 않도록 주의합니다.

---

## 15. 개발 중 발생한 오류와 해결

| 오류 | 원인 | 해결 | 증빙 |
| --- | --- | --- | :---: |
| AI 연결 오류(AuthenticationError) | API 키 불일치 | Secrets 키 교체 후 앱 재시작, 실패 시 규칙 기반 안내 자동 전환 | work_process 20-25 |
| 야경 추천에 외곽 장소 포함 | 대중교통 조건 미반영 | 차량 없음이면 버스 기준, 외곽 8곳 ‘차로 가면 좋은 곳’ 분리 | work_process 19, 26 |
| 지역말 사전 밖 단어에 시청 전화 안내 | 범위 밖 안내 규칙 | 지역말은 콜센터 안내 없이 “별도 확인 필요”(10/5 검색 링크 제거) | work_process 22 |
| 진해 공식 안내 링크 2번 노출 | 답 아래 링크 버튼 중복 | 링크는 답 문장 속에만 | team_self_test 25-30 |
| 직장인에게 미취업자 사업 소개(J-2) | AI 도구에 개인 판정 없음 | ‘나의 판정’ 추가·해당 없음 소개 금지 | 자동 테스트 |
| 해당 없음 카드에 신청 예정일(D-6) | 제외 판정에도 일정 생성 | 해당 없음은 일정·캘린더 제외 | 자동 테스트 |
| 생활 정보 선택칸·상세 불일치(G-2) | 필터 변경 후 이전 선택 | 첫 장소로 명시 지정 | 자동 테스트 |
| ‘← 처음으로’가 안 눌림 | 투명한 상단 띠가 클릭 가로챔 | 띠 클릭 통과 처리 | 브라우저 확인 |
| 이메일 발송 실패 | Gmail 로그인 단계 연결 끊김 | 587↔465 재시도·단계별 원인 표시 → 팀장 Gmail 보안 확인·앱 비밀번호 재설정으로 해결(10/4 22:10) | team_self_test 33 |


---

## 16. AI 도구 사용 로그 요약

| 사람 | 도구 | 사용 작업 | 검증 방법 |
| :---: | :---: | --- | --- |
| B 이혜경 | Claude Opus 5.5(추론 수준 중간) — 코딩 에이전트 | 코드 작성·수정·디버깅, 자동 테스트, 화면 캡처, 문서 초안 | 자동 테스트 127개 실행, 배포 앱 직접 조작, 팀 자체 테스트 |
| B 이혜경 | ChatGPT(GPT-5.6 Sol) | UX/UI 개선·발표자료 보완 작업 프롬프트 등 | 팀 검토 후 반영 |
| A 조준수 | ChatGPT(GPT-5.6 Sol → GPT-6 Astra Pro) | 목적·범위 정리, 실제 화면 기반 UX/UI 분석·Codex 지시문, 발표자료 최종본(워크플로우 중심 10장)·6분 발표 대본 | 채택·수치 대조는 사람(팀 확정 수치 문서와 대조) |
| A 조준수 | OpenAI Codex(SOL/Light · Astra/Ultra) | 앱 코드 구현·수정, 10/5 UI/UX 수정(여백·정렬·카드·입력 폼·질문/답변 배치, 일정 월별 접힘), 회귀 테스트 실행 보조 | 수정 범위·금지사항(기능 변경 금지)을 사람이 정하고, 노트북·휴대폰 화면 검수와 자동 테스트 127개로 재확인 |
| A 조준수 | Gemini 3.8 Flash | 진행상황·인계 문안 초안, 발표 구성안·시연 시나리오 보조 | 수치는 팀 문서로 재확인 |
| C 이미영 | ChatGPT(GPT 솔라이트 6.1) | 팀 자체 점검 테스트 리포트 작성(10/3, 자체평가 테스트보고서 2차 PC·모바일) | 배포 앱을 PC·휴대폰에서 직접 사용해 확인 |
| 시연동영상 | — | 실제 앱 녹화(이미영) → 컷 편집·자막·속도 조절(조준수), AI로 만든 화면 없음 | 팀 검수 |
| 앱 | LLM GPT-4.1 mini(API) | 질문 이해·의도 파악·도구 선택·답변 구성(정책 자격은 규칙 판정) | 답변 검증 단계(연락처·링크 대조), 실패 시 규칙 기반 |

> AI가 만든 코드·문장은 그대로 쓰지 않고, 자동 테스트·배포 앱 조작·공식 출처 대조로 다시 확인한 뒤 반영했습니다. 정책·연락처·지역말 뜻은 AI가 만들지 않습니다.

---

## 17. 테스트 결과와 대회 요구사항 대비 결과

**테스트 3종 (10/2–10/5 실제 기록) — AI 자동 12회 · 팀 자체 38회 · 실사용자 4회, 총 54회** (상세: [`tests/README.md`](tests/README.md))

| 구분 | 방법 | 결과 |
| :---: | --- | --- |
| AI 자동 테스트 | unittest 127개 · 대표 Test Case 6건 PC·모바일 자동 실행(12회) | 127개 통과(10/5 UX/UI 개선 후 재확인) · 12회 통과(캡처 26장) |
| 팀 자체 테스트 | B 이혜경 25회(웹·모바일, 날짜·시각 기록) · C 이미영 2회(PC·갤럭시 Z Flip3) · A 조준수 11회(10/5 노트북·휴대폰 검수·UX/UI 개선 5번 포함)·전체 검수 | 지적 88건 중 88건 반영(B 68건, C 9건, A 11건 모두), 테스트 결과 `tests/README.md` |
| 실사용자 테스트 | 4명(U01–U04), 8개 과제 + 온라인 설문 | 문항 평균 4.56/5 · 만족도 4.75/5 · 추천 4명 중 4명 |

**실사용자 테스트 그래프** (상세: `tests/user_test/results_20261004/`)

![항목별 평가와 추천 의향](tests/user_test/results_20261004/images/user_test_summary.png)

![과제 수행 결과와 기능별 선호](tests/user_test/results_20261004/images/user_test_tasks_features.png)

가장 낮은 항목은 ‘화면 보기 편함’(4.25/5)이라 첫 화면 디자인을 다시 정리했고, 완료가 가장 적은 단계는 캘린더·리포트 저장(모바일 2/4, PC 0/2)이라 휴대폰에서 파일 여는 법을 안내합니다.

**운영규정 MVP 요건(제18조) 대비**

| 요건 | 구현 | 달성 |
| --- | --- | :---: |
| 문제·대상 사용자 명확 | 창원 전입 청년 첫 180일 | ✅ |
| 핵심기능 3~5개, 80% 이상 시연 | 4개 기능 + Agent, 모두 시연 가능 | ✅ |
| End-to-End Workflow 1개 이상 | 정책 매칭 → 일정 생성 → 상태 저장 | ✅ |
| AI가 판단·추론·추천·계획 | 질문 분석·도구 선택·불편 단계·장소 추천 | ✅ |
| Tool/API/Data/파일 연동 | 도구 5개·검증 JSON·SQLite·.ics·SMTP | ✅ |
| 실행 가능한 UI | Streamlit 배포 앱(PC·모바일) | ✅ |
| 대표 Test Case 5건 이상 | TC 6건 + 체크리스트 | ✅ |
| 3분 이내 시연영상 | 10/5 웹·모바일 촬영·편집 | ✅ |

---

## 18. 결론 및 한계점

### 결론

- 나의 조건만으로 정책 24건을 4단계로 판정하고, 180일 일정·할 일·캘린더로 이어지는 End-to-End 흐름을 배포 앱에서 실제로 동작시켰습니다.
- AI는 질문 분석과 도구 선택에, 판정과 검증은 규칙에 맡겨 **AI 답과 화면 판정이 어긋나지 않도록** 했습니다.
- 실사용자 4명 모두 다시 사용·추천 의향을 밝혔고(만족도 4.75/5), 4명 모두 가장 유용한 기능으로 ① 맞춤 혜택을 꼽았습니다.

### 한계점

- 혜택 판정은 공개 공고 기반 규칙이라 **최종 자격은 담당 기관 확인**이 필요합니다(소득 등 일부 조건은 ‘조건부’로 안내).
- 회원가입이 없어 화면을 닫으면 조건이 초기화됩니다(체크·메모는 닉네임으로 이어짐, 서버 재시작 시 초기화 가능).
- 이메일 알림은 앱 서버가 깨어 있을 때 보내져 늦어질 수 있어, 정확한 알림은 캘린더 파일을 함께 쓰도록 안내합니다.
- 실사용자 4명은 통계적으로 일반화하기 어려운 표본입니다(1명은 창원 비거주). 4명 모두 ② 생활 정보를 가장 개선이 필요한 기능으로 꼽아 안내·목록 이동을 보완했습니다.

---

## 19. 보안 유의사항

- **키 관리:** `OPENAI_API_KEY`·메일 앱 비밀번호는 Streamlit Secrets에만 둡니다. 코드·GitHub·문서·단톡방에 붙이지 않습니다.
- **실행 기록:** 오류 메시지 속 키 값은 가려서 표시합니다(`sk-xxxx…`).
- **개인정보:** 실명·연락처를 받지 않고, 이메일은 동의한 경우에만 저장 후 해지·마지막 알림 뒤 즉시 삭제합니다.
- **공개 저장소:** 설문 관리자 링크는 제거했고, 제출 전 키·개인정보를 다시 점검합니다.

---

## 20. 정보출처 (출처·AI 활용 신고서)

「출처·AI 활용 신고서」의 생성형 AI·오픈소스·데이터 출처를 그대로 옮겼습니다. 항목별 세부 링크는 `data/` 폴더의 각 JSON 파일에도 기록돼 있습니다.

### 20-1. 생성형 AI 활용

| 도구 | 사용한 사람 | 어디에 | 무엇을 했나 | 사람이 한 일 |
| --- | --- | --- | --- | --- |
| OpenAI GPT-4.1 mini(API) — 모델 ID `gpt-4.1-mini` | 앱 기능(사용자) | 앱 안 ‘오이소창원에게 물어보기’·③·④ | 자연어 질문 이해 → 목표·의도 파악 → 필요한 도구 선택 → 답변 구성(정책 자격·조건 판정은 Python 규칙 엔진, 할 일·메모 저장은 앱 상태 관리). OpenAI API는 이혜경 개인 API 계정으로 연동 | 도구·검증 DB 설계, 답의 연락처·링크를 도구 결과와 대조하는 검증 단계, 실패 시 규칙 기반 안내 |
| Claude Opus 5.5(추론 수준 중간)(Anthropic) — AI 코딩 에이전트 | B 이혜경 | 개발 전 과정 | 코드 작성·수정·디버깅, 자동 테스트 작성·실행, 화면 캡처, 문서 초안(README·체크리스트·설문 스크립트·시연영상 스크립트·보고서 초안) | 기획·요구사항 결정, 데이터 조사·검증, 화면 확인과 수정 지시, 업로드 승인, 최종 검수 |
| ChatGPT — GPT-5.6 Sol(OpenAI, 업그레이드 전) | A 조준수(팀장) | 기획·검토, 10/5 UX/UI 개선 | 목적·대상·핵심 기능·작업 범위 정리, 실제 PC·모바일 캡처 기반 UX/UI 분석, Codex 작업 지시문 작성, 오류·테스트 결과 검토, 인계·제출 서류 정리 보조 | 노트북·휴대폰으로 실제 화면을 보고 채택 여부와 수정 범위를 결정 |
| ChatGPT — GPT-6 Astra Pro(OpenAI, 업그레이드 후) | A 조준수(팀장) | 발표자료(제출5) 최종본 | GitHub 발표 스크립트·앱 코드·실제 캡처를 대조해 워크플로우 중심 10장 PPT·PDF 제작, 6분 발표 대본(Word·PDF) 작성, 용어·수치 불일치와 과장 표현 점검, 시연영상 재생 링크 연결 | 최종본 채택, 숫자를 팀 확정 수치 문서와 대조(공식 통계 원자료 재검증이 아닌 재인용) |
| OpenAI Codex — SOL/Light 설정 | A 조준수(팀장) | 코딩 단계 | Python·Streamlit 앱 코드 구현·수정, 오류 수정, 컴파일·자동 테스트 실행, Git 커밋·푸시 보조 | 수정 범위 지정, 결과 재검토 |
| OpenAI Codex — Astra/Ultra 설정 | A 조준수(팀장) | 10/5 최종 UX/UI | 헤더 간격·카드 높이·버튼 정렬·폼 여백, 물어보기·지역말 화면 배치(PC 좌우·모바일 한 열), 정착 일정 월별 기본 접힘, 기능·저장·판정 로직 보존 확인(자동 테스트 127개) | 승인한 범위만 수정하도록 지정(기능 변경 금지), 결과 재검토 |
| Google Gemini — Gemini 3.8 Flash | A 조준수(팀장) | 문서·구성안 보조 | 마감 실행 브리핑·진행상황·인계 문안 초안, 테스트 결과·수치 비교 정리, 발표 구성안·슬라이드 초안·시연 시나리오 보조, Google Drive 자료 분류 | 수치는 팀 문서로 재확인 |
| ChatGPT — GPT-5.6 Sol(OpenAI) | B 이혜경 | 기획·문서 | UX/UI 개선·발표자료 보완 작업 프롬프트 작성 보조 | 개선안 채택 여부 결정, 결과 검수 |
| ChatGPT(GPT 솔라이트 6.1)(OpenAI) | C 이미영 | 팀 자체 점검 테스트(10/3) | 팀 자체 점검 테스트 리포트(자체평가 테스트보고서 2차 PC·모바일) 작성 보조 | 배포 앱을 PC·휴대폰에서 직접 사용해 확인, 지적 사항 판단 |
| OpenAI 이미지 생성 모델(gpt-image-2) · ChatGPT(OpenAI) | B 이혜경 | 브랜드 로고 제작(10/2) | gpt-image-2로 로고 시안 15건 생성(색 조합·심볼 비교), ChatGPT로 채택 로고의 가로형·세로형 PNG 파일 제작 | 디자인 방향 제시·시안 비교, 인피니티(∞) 모티브 네이비·오렌지 시안 채택(파랑=창원, 주황=청년), 문구 확인 |
| Google NotebookLM(Gemini 기반) | C 이미영 | 본선 발표 PPT | 제출 서류·발표 내용을 바탕으로 본선 발표 PPT 제작 | 결과물 검수·채택 |
| Google NotebookLM(Gemini 기반) | C 이미영 | 본선 시연동영상 1번 영상(PPT 삽입) | 1번 영상 단독 제작 | 결과물 검수·채택 |
| ChatGPT(GPT 솔라이트 6.1)(OpenAI) | C 이미영 | 본선 시연동영상 2번 영상 | 썸네일·엔딩 이미지 제작 | 결과물 검수·채택 |
| 비디오스튜(VideoStew) | B 이혜경 | 본선 시연동영상 2번 영상 | 썸네일 이미지·녹화 영상(2분 57초)·엔딩 이미지 3개를 하나로 합치고 배경음악(BGM) 추가, 장면 전환(자동) 적용 | 결과물 검수·채택 |

역할 구분: 기획·지시·검토(ChatGPT) / 코드 실행·수정(Codex) / 서비스 안 모델(GPT-4.1 mini) / 문서·구성안 보조(Gemini) / 실제 촬영·최종 편집·채택 판단(사람). 단위 테스트 127개 통과는 앱 개발 때 기록이며 발표자료 제작 중 새로 실행한 검사가 아닙니다.

AI가 쓴 예시 문장은 기획안에 “[AI 작성 예시 - 사람 검수 필요]”로 표시했습니다. 정책·연락처·지역말 뜻은 AI가 만들지 않고 팀이 공식 출처로 확인한 데이터만 씁니다.

### 20-2. 오픈소스·외부 API

| 이름 | 용도 | 라이선스·이용 조건 |
| --- | --- | --- |
| Python | 개발 언어 | PSF License |
| Streamlit 1.64.0 | 웹 화면·배포(Streamlit Community Cloud) | Apache-2.0 |
| python-dateutil 2.9.0 | 전입일 기준 날짜 계산 | Apache-2.0 / BSD-3-Clause |
| openai 3.23.0(Python SDK) | GPT-4.1 mini 호출 | Apache-2.0, OpenAI 이용약관 |
| OpenAI GPT-4.1 mini(외부 API 모델) | 모델 ID `gpt-4.1-mini`, 출처 OpenAI(https://platform.openai.com/docs/models), 활용 범위: 질문 분석·도구 선택·답 문장 작성 | OpenAI API 이용약관(Services Agreement·Usage Policies). 공개 API 모델이라 가중치는 제출하지 않음(대회 안내) |
| anthropic 1.11.0(Python SDK) | 대체 LLM 연결 코드(배포는 OpenAI 사용) | MIT |
| SQLite(Python 표준 라이브러리) | 할 일 체크·기록, 이메일 신청 저장 | Public Domain |
| Gmail SMTP | 이메일 알림 발송(사용자 동의 시). 신청 즉시 일정 메일(캘린더 파일 첨부)·하루 전 알림 메일, 10/4 22:10 발송·수신 확인 | Google 이용약관, 계정 정보는 Streamlit Secrets에만 보관 |
| 네이버 지도 검색 링크 | 장소 검색 화면으로 연결(링크만, API 미사용) | 네이버 이용약관 |
| Playwright(개발용) | 자동 화면 캡처·Test Case 자동 실행 | Apache-2.0, 배포 앱에는 포함 안 됨 |
| Google Apps Script·Forms·Sheets | 실사용자 설문·자동 분석 | Google 이용약관 |
| 비디오스튜(VideoStew) | 본선 2번 영상 합치기·배경음악·전환 | 비디오스튜 이용약관 |
| 배경음악(본선 2번 영상) | 노래 : 광고프레젠테이션음악\|Advertisement / 아티스트 : BGMmaester | 라이센스 제공자 : SellBuyMusic https://www.sellbuymusic.com |

### 20-3. 데이터 출처

| 데이터 | 건수 | 출처 | 비고 |
| --- | :---: | --- | --- |
| 정책 | 24 | 창원시 인구정책·청년정책 누리집, 창원청년정보플랫폼, 「혜택만 콕! 2026」, 「한눈에 보는 2026 창원시 청년정책」, 경남바로서비스, 고용노동부·금융위원회·정책브리핑 등 공식 공고 | 항목마다 공식 링크·최종 확인일을 앱에 표시 |
| 정착 할 일 | 26 (링크 18) | 창원시·경상남도 누리집, 창원시설공단, K-패스, 1365자원봉사포털, 경남바로서비스, 모다드림 등 공식 안내 | 할 일 문구는 팀 작성, 링크는 공식 사이트 |
| 생활 정보 | 60 | 한국관광공사 대한민국 구석구석, 창원시·창원시설공단·경상남도 누리집, 운영 기관 안내, 카카오맵·다이닝코드·언론 보도 등 공개 정보를 팀이 대조 | 앱에는 공공·운영기관 공식 링크만 표시하고 위치는 네이버 지도 검색으로 연결, 특정 업체 홍보 아님 |
| 지역말 | 30 + 2,223 | 국립국어원 우리말샘(CC BY-SA 2.0 KR)·지역어 듣기·온라인가나다, 경남방언사전(2017), 디지털창원문화대전 | 공식 출처 항목만 사용, 제보 기반 자료 제외 |
| 불편 접수 창구 | 6 | 창원시 누리집, 국민신문고, 2026-09-29 창원시청 인구정책담당관 통화(팀 확인), 보건복지부 자살예방상담전화 109, 경남 청년마음단디센터 | 단계 구분은 서비스 기획 기준 |
| 문제 정의 통계 | 12 | 국가데이터처 국내인구이동통계, 창원시 인구정책, 국무조정실 청년 삶 실태조사, 국립국어원 언어 의식 조사, 언론 보도 | 지표별 출처·링크는 아래 20-3-2 |

#### 20-3-1. 출처별 공식 링크

항목별 세부 링크는 저장소 data/ 폴더의 각 JSON 파일(policies_mvp·mission_resources·activities_mvp·complaint_channels)에 함께 기록했습니다.

| 데이터 | 기관·자료 | 공식 링크 |
| --- | --- | --- |
| 정책 · 할 일 · 생활 정보 · 접수 창구 | 창원시 누리집 | https://www.changwon.go.kr |
| 정책 | 창원청년정보플랫폼 | https://www.changwon.go.kr/youth/05085/05105/05105.web |
| 정책 · 할 일 | 경남바로서비스 | https://baro.gyeongnam.go.kr |
| 정책 | 고용노동부 | https://www.moel.go.kr |
| 정책 | 금융위원회 | https://fsc.go.kr |
| 정책 | 정책브리핑 | https://www.korea.kr |
| 정책 | 「혜택만 콕! 2026」·「한눈에 보는 2026 창원시 청년정책」 책자 | https://www.changwon.go.kr/youth/05084/05217.web?idx=1359&amode=view |
| 할 일 · 생활 정보 | 경상남도 누리집 | https://www.gyeongnam.go.kr |
| 할 일 · 생활 정보 | 창원시설공단 | https://www.cwsisul.or.kr |
| 할 일 | K-패스 | https://www.korea-pass.kr |
| 할 일 | 1365자원봉사포털 | https://www.1365.go.kr |
| 할 일 | 모다드림 | https://www.modadream.kr |
| 생활 정보 | 한국관광공사 대한민국 구석구석 | https://korean.visitkorea.or.kr |
| 생활 정보 | 네이버 지도(위치 검색 연결) | https://map.naver.com/p/ |
| 지역말 | 국립국어원 우리말샘 | https://opendict.korean.go.kr |
| 지역말 | 국립국어원 지역어 듣기 | https://www.korean.go.kr/front/page/pageView.do?page_id=P000052 |
| 지역말 | 국립국어원 온라인가나다 | https://korean.go.kr/front/onlineQna/onlineQnaList.do?mn_id=216 |
| 지역말 | 국립국어원 「2021년 세대별·지역별 언어 다양성 조사」 | https://dialect.korean.go.kr/dialect/board/disk/view/38 |
| 지역말 | 경남방언사전(2017, 경상남도 발간) — 편찬 논문 「경남방언과 방언사전」(KCI) | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002302749 |
| 지역말 | 디지털창원문화대전 | https://changwon.grandculture.net/changwon |
| 접수 창구 | 국민신문고 | https://www.epeople.go.kr |
| 접수 창구 | 보건복지부 자살예방상담전화 109(보건복지상담센터) | https://www.129.go.kr/109 |
| 접수 창구 | 경남 청년마음단디센터 | http://minddandi.or.kr/main/main.php |
| 문제 정의 통계 | 국가데이터처 국내인구이동통계(통계 설명) | https://www.mods.go.kr/statDesc.es?act=view&mid=a10501010000&sttr_cd=S001003 |

#### 20-3-2. 문제 정의 통계 출처(기획안 Ⅰ장)

| 지표 | 값 | 출처 | 링크 |
| --- | --- | --- | --- |
| 경남 청년(19~39세) 순유출 | 10,112명(2025) | 국가데이터처 2025 국내인구이동통계 — 스트레이트뉴스(2026.1.29) | https://www.straightnews.co.kr/news/articleView.html?idxno=293656 |
| 경남 20대 순유출 · 창원 순유출 | 9,129명 · 6,616명(2025) | 같은 통계 — 경남도민일보(2026.2.1) | https://www.idomin.com/news/articleView.html?idxno=955452 |
| 국내인구이동통계(통계 설명) | — | 국가데이터처 | https://www.mods.go.kr/statDesc.es?act=view&mid=a10501010000&sttr_cd=S001003 |
| 창원 총인구(외국인 포함) | 1,009,003명(2026.8) | 창원시 데이터 포털 「2026년 8월말 인구 현황」(주민등록인구·외국인) | https://bigdata.changwon.go.kr/portal/statUse/stat/cwStat.do?menuDiv=02 |
| 창원 청년(19~39세) 인구(주민등록인구, 외국인 제외) | 241,329명(2023.12) → 221,641명(2026.8, 주민등록인구 985,013명의 22.5%) | 창원시 데이터 포털 연령별 인구현황(2023.12·2026.8, 19~39세 합산) | https://bigdata.changwon.go.kr/portal/statUse/stat/cwStat.do?menuDiv=02 |
| 창원 전입-전출 | -810명(2026.8, 7월 말 대비) | 창원시 인구정책 브리핑 2026.9월호(창원시 인구정책 누리집) | https://www.changwon.go.kr/ingu/main.do |
| 25~29세 순유출률 | -3.48%(2015) → -8.47%(2024) | 창원시정연구원 보고서 — 서울경제(2026.9.20) | https://m.sedaily.com/article/20093104 |
| 첫 직장 관심 청년의 이주 계획 | 57.9%(178명 중 103명) | 경남도민일보 「창원 청년에게 ‘경력 사다리’가 없다」(2026.9.13) | https://www.idomin.com/news/articleView.html?idxno=2014885 |
| 맞는 정책을 찾기 어려움 | 39.3%(청년 281명) | 열고닫기 청년데이터연구소 — 아시아경제(2026.9.18) | https://view.asiae.co.kr/article/2026091808415254712 |
| 청년 이동은 삶의 질·생활 인프라 문제 | 지역 청년 1,000명 | 청년재단 조사 — 서울신문(2026.4.3) | https://www.seoul.co.kr/news/economy/2026/04/03/20260403500045 |
| ‘거의 집에만 있는’ 청년 | 5.2%(2024) · 2.4%(2022) | 국무조정실 2024 청년 삶 실태조사 — 서울신문(2025.3.11) | https://www.seoul.co.kr/news/society/2025/03/11/20250311500270 |
| 지역 방언 유지·보존 필요 | 59.2% | 국립국어원 2025 국민의 언어 의식 조사 — 뉴스핌(2026.1.27) | https://www.newspim.com/news/view/20260127001003 |

**유의사항**

- 지역말: 국립국어원 우리말샘(CC BY-SA 2.0 KR) 등 공식 출처만 쓰고 출처를 표시합니다. 출처 링크가 없으면 쓰지 않습니다.
- 정책·할 일·접수 창구: 각 기관 공식 누리집·공고(확인일 기준), 최종 판단은 담당 기관입니다.
- 생활 정보: 공공·운영 기관 공식 안내 위주이며 특정 업체 홍보가 아닙니다.
- 앱 AI 모델 OpenAI GPT-4.1 mini는 외부 API 모델이라 가중치는 제출하지 않습니다(대회 안내).
- 본 서비스의 안내는 참고용이며 법률·행정 판단을 대신하지 않습니다.
