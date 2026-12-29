# AX 교육 위키 (IPVO 정리)

**목적**: 향후 프로젝트 수행 시, 본 교육 내용의 절차·프롬프트·체크 사항을 참조하기 위한 기초 자료

**정리 기준**: FDE 컨설턴트 수행 방법론 관점의 IPVO (Input-Process-Prompt-Output-Validate)

**작성일**: 2026-12-24  
**대상**: 새싹 AX 컨설턴트 2기 Pre-Course·본 수업 참여자, 강사, 프로젝트 수행자

---

## 목차

### 본 수업 (1주차 Day 1~6)

| 일자 | 과목 | 파일 |
|------|------|------|
| Day 1 | AX 컨설턴트가 현장에서 하는 일 (직무 특강) | [day1/01-ax-consultant.md](day1/01-ax-consultant.md) |
| Day 1 | Solar Works 온보딩 | [day1/02-solar-works.md](day1/02-solar-works.md) |
| Day 2 | 주제 선정과 에이전트 팀 | [day2/03-topic.md](day2/03-topic.md) |
| Day 3 | 검수 단위로 나눠 맡기기 | [day3/04-build.md](day3/04-build.md) |
| Day 4 | 평가 지표 | [day4/05-eval.md](day4/05-eval.md) |
| Day 5 | GitHub에 올리고 발표 준비 | [day5/06-github-prep.md](day5/06-github-prep.md) |
| Day 6 | 발표와 마무리 | [day6/07-presentation.md](day6/07-presentation.md) |

### Pre-Course 교육 (IPOV 방법론)

| 단원 | 강의 ID | 파일 |
|------|---------|------|
| AX Literacy | pc-001 | [precourse/pc-001-ax-literacy.md](precourse/pc-001-ax-literacy.md) |
| Domain Deep-dive | pc-002 | [precourse/pc-002-domain-deepdive.md](precourse/pc-002-domain-deepdive.md) |
| AI Product Lifecycle Ch.01 | pc-003 | [precourse/pc-003-lifecycle-01.md](precourse/pc-003-lifecycle-01.md) |
| AI Product Lifecycle Ch.02 | pc-004 | [precourse/pc-004-lifecycle-02.md](precourse/pc-004-lifecycle-02.md) |
| AI Product Lifecycle Ch.03 | pc-005 | [precourse/pc-005-lifecycle-03.md](precourse/pc-005-lifecycle-03.md) |
| AI Product Lifecycle Ch.04 | pc-006 | [precourse/pc-006-lifecycle-04.md](precourse/pc-006-lifecycle-04.md) |
| AI Product Lifecycle Ch.05 | pc-007 | [precourse/pc-007-lifecycle-05.md](precourse/pc-007-lifecycle-05.md) |
| AI Product Lifecycle Ch.06 | pc-008 | [precourse/pc-008-lifecycle-06.md](precourse/pc-008-lifecycle-06.md) |
| AI Product Lifecycle Ch.01(제품 기획) | pc-009 | [precourse/pc-009-lifecycle-01-product.md](precourse/pc-009-lifecycle-01-product.md) |
| AI Product Lifecycle Ch.02(모델 요구사항) | pc-010 | [precourse/pc-010-lifecycle-02-model.md](precourse/pc-010-lifecycle-02-model.md) |
| AI Product Lifecycle Ch.03(양질의 데이터) | pc-011 | [precourse/pc-011-lifecycle-03-data.md](precourse/pc-011-lifecycle-03-data.md) |
| AI Product Lifecycle Ch.04(평가/서빙 준비) | pc-012 | [precourse/pc-012-lifecycle-04-eval.md](precourse/pc-012-lifecycle-04-eval.md) |
| AI Product Lifecycle Ch.05(모델 서비스) | pc-013 | [precourse/pc-013-lifecycle-05-serving.md](precourse/pc-013-lifecycle-05-serving.md) |
| AI Product Lifecycle Ch.06(서비스 장애/모니터링) | pc-014 | [precourse/pc-014-lifecycle-06-monitoring.md](precourse/pc-014-lifecycle-06-monitoring.md) |
| AI Product Lifecycle Ch.07(지속 발전/멘탈모델) | pc-015 | [precourse/pc-015-lifecycle-07-mentaltmodel.md](precourse/pc-015-lifecycle-07-mentaltmodel.md) |
| AI 생태계·역할 | pc-016 | [precourse/pc-016-ecosystem.md](precourse/pc-016-ecosystem.md) |
| AI Product Lifecycle Ch.02(직군과 역할) | pc-017 | [precourse/pc-017-roles.md](precourse/pc-017-roles.md) |
| AI Product Lifecycle Ch.03(Engineering 역할) | pc-018 | [precourse/pc-018-engineering.md](precourse/pc-018-engineering.md) |
| Wrap Up·체크리스트 통합 | pc-019 | [precourse/pc-019-wrapup.md](precourse/pc-019-wrapup.md) |

---

## IPVO 프레임워크 개요

### 개념

- **Input**: 작업에 들어가는 입력값, 요구사항, 전제 조건
- **Process**: 입력을 받아 처리하는 절차·프롬프트·활동
- **Prompt**: 실제 실행 시 사용하는 프롬프트 (명령문)
- **Output**: 처리 결과물로 나오는 산출물
- **Validate**: 출력물이 올바른지 검증하는 기준·체크리스트

### 적용 방식

- 각 교육 내용별로 IPVO 구조로 정리
- 실습이 있는 경우 실제 사용된 프롬프트를 Prompt 항목에 기록
- 체크리스트가 있는 경우 Validate 항목에 검증 기준으로 정리
- 교육 자료에 없는 기준은 `[제안]` 또는 `[가정]`으로 표시

---

## 표준 산출물 연결

| 단계 | 주요 산출물 | 연관 교육 |
|------|------------|-----------|
| 0단계 | 교육 정리·위키 저장·교육-단계 연결표 | 전체 Pre-Course |
| 1단계 | As-Is 프로세스 맵, 업무·역할 목록 | Domain Deep-dive, AX Literacy |
| 2단계 | 세분화된 작업 목록, 입력→행동→판단→출력 정리 | Domain Deep-dive |
| 3단계 | HITL 맵, Human 경계·책임·보안 설계 | AX Literacy, 데이터 윤리 |
| 4단계 | Pain Point 목록, 반복·복붙 구간 식별 | Domain Deep-dive |
| 5단계 | Top 2 우선순위, Sweet Spot, Impact-Effort Matrix | Domain Deep-dive |
| 6단계 | Agent 전환 설계, 서빙·모니터링 설계 | Domain Deep-dive, Lifecycle Ch.05~07 |

---

*이 위키는 교육 자료를 기반으로 재구성한 참조용 문서입니다. 실제 컨설팅 실행은 별도의 승인과 검토 절차를 따릅니다.*
