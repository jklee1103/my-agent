# 에이전트 팀 설계서

**작성자**: 이진권  
**작성일**: 2026-12-24  
**버전**: v0.11 (현재 최종)  
**이전 버전**: v0.1 → `agent_team/_backup/AGENT_TEAM_DESIGN_v0.1.md`  
**목적**: Solar Works 기반 단일 모델 에이전트 팀 구성 전, 폴더 구조와 핵심 템플릿을 먼저 정의  
**참조**: agent_memo.rtf, _wiki 교육 자료, FDE_Agent(참조용·단순화 대상)

---

## 1. 개요

### 1.1 설계 원칙

| 원칙 | 설명 |
|------|------|
| 단일 모델 | Solar Works 하나만 사용. 멀티모델 분기 없음 |
| 단일 프로젝트 | 사업 단위가 아닌, 하나의 주제 에이전트 팀 구성에 집중 |
| FDE 대비 단순화 | AGENTS.md 1개 규칙 파일, 단계 폴더 6개로 축소, 증거 사슬·계산 엔진·중립화 단어 목록 생략 |
| _wiki 반영 | IPVO 구조, 요구사항 7가지, 주제 페이지 7항목, 검수 단위 작업표를 템플릿에 녹임 |
| 교육 콘텐츠 연결 | 각 템플릿 설명에 연관 _wiki 파일 표기 |

### 1.2 에이전트 팀 5개 담당

| 담당 | 주요 역할 | 수행 시기 | 핵심 산출물 |
|------|-----------|-----------|------------|
| **계획** | 주제 인터뷰로 요구사항 7가지 확정, 작업 표 초안 작성, 범위 제안 | Day 2~3 | 인터뷰기록.md, 요구사항정의.md, tasks.md 초안 |
| **개발** | 작업 표 번호별로 하나씩 실행, 앞 작업 보존 | Day 3 | 작업별 결과 파일, step 파일 |
| **리뷰** | 계획·결과물 읽고 반론·고칠 점 3개까지 제시, 직접 수정 안 함 | Day 2~3 | 검토의견.md |
| **평가** | 통과 기준과 결과 건별 비교, 맞음·불일치 표 작성, 고치지 않음 | Day 3~4 | review.md, 채점표 |
| **문서** | 주제 페이지(topic.html)·현황판(index.html) 작성, 매일 갱신, 없는 내용은 '아직' | Day 2~5 | topic.html, index.html, draft.md |

---

## 2. 폴더 구조

```
my_agent_1wk/                    ← 기존 워크스페이스 (변경 없음)
├── agent_memo.rtf               ← 기존 메모 (참조)
├── _wiki/                       ← 기존 교육 위키 (참조)
│   ├── README.md
│   ├── day1/
│   ├── day2/
│   ├── day3/
│   ├── day4/
│   └── precourse/
│
└── agent_team/                  ← ★ 새로 만들 에이전트 팀 워크스페이스
    ├── README.md                ← 팀 개요·담당 목록·현재 상태
    ├── MEMORY.md                ← 대화 이어하기 카드· 진행사항 메모
    │
    ├── 00_착수준비/             ← 착수 전 준비 단계
    │   ├── memo.txt             ← [템플릿] 메모장 (이름, 주제, 현재 방법·시간)
    │   ├── agents-plan.md      ← [템플릿] 에이전트 계획표 (5개 담당 표)
    │   └── status.md            ← [템플릿] 사업 상태 카드
    │
    ├── 10_주제정의/            ← 주제 인터뷰·요구사항 정의 단계
    │   ├── interview.md         ← [템플릿] 주제 인터뷰 기록 (질문·답변·결정)
    │   ├── requirements.md      ← [템플릿] 요구사항 정의서 (7가지 항목)
    │   └── draft.md             ← [템플릿] 주제 초안 (팀이 함께 채움)
    │
    ├── 20_작업설계/            ← 작업 표 설계 단계
    │   ├── tasks.md             ← [템플릿] 작업 표 (번호·작업·입력·출력·통과기준·담당·스킬)
    │   └── interview-criteria.md ← [템플릿] 통과 기준 인터뷰 기록
    │
    ├── 30_실행/                ← 개발 실행 단계
    │   ├── work/                ← 실제 작업 폴더 (작업 번호에 따라 생성)
    │   │   ├── step-1/          ← 작업 1 결과
    │   │   ├── step-2/          ← 작업 2 결과
    │   │   └── ...
    │   └── review.md            ← [템플릿] 검수 결과 (맞음·불일치 표)
    │
    ├── 40_평가/                ← 평가·채점 단계
    │   ├── cases.md             ← [템플릿] 테스트 케이스 목록 (10건)
    │   ├── score.md             ← [템플릿] 채점표 (지표별 점수)
    │   └── eval-summary.md      ← [템플릿] 평가 요약 (지표 해석·개선점)
    │
    ├── 50_문서화/              ← 문서 산출 단계
    │   ├── topic.html           ← [템플릿] 주제 페이지 (7개 항목)
    │   ├── index.html           ← [템플릿] 현황판
    │   └── polish-rules.md      ← [템플릿] 다듬기 규칙 목록
    │
    └── _templates/              ← ★ 핵심 템플릿 정의 저장소
        ├── README.md            ← 템플릿 목록·사용 지침
        ├── tpl_memo.txt        ← 메모장 템플릿 정본
        ├── tpl_plan.md         ← 에이전트 계획표 템플릿 정본
        ├── tpl_interview.md    ← 주제 인터뷰 기록 템플릿 정본
        ├── tpl_requirements.md ← 요구사항 정의서 템플릿 정본
        ├── tpl_draft.md        ← 주제 초안 템플릿 정본
        ├── tpl_tasks.md        ← 작업 표 템플릿 정본
        ├── tpl_review.md       ← 검수 결과 템플릿 정본
        ├── tpl_cases.md        ← 테스트 케이스 템플릿 정본
        ├── tpl_score.md        ← 채점표 템플릿 정본
        ├── tpl_topic.html      ← 주제 페이지 템플릿 정본
        └── tpl_index.html      ← 현황판 템플릿 정본
    └── _skills/                 ← ★ 스킬 정본 저장소 (6종)
        ├── README.md
        ├── skl_interview.md
        ├── skl_plan.md
        ├── skl_tasksplit.md
        ├── skl_review.md
        ├── skl_score.md
        └── skl_polish.md
    └── _backup/                 ← ★ 설계서 버전 관리 (이전 판 보관)
        └── AGENT_TEAM_DESIGN_v0.1.md   ← 이전 설계서 (v0.1)
```

---

## 3. 단계별 수행 구조

### 3.1 단계 개요

| 단계 | 폴더 | 목적 | 주요 담당 | 연관 _wiki |
|------|------|------|-----------|------------|
| 0단계 | 00_착수준비 | 워크스페이스 생성, 메모장 작성, 에이전트 계획표 작성 | 계획, 문서 | day2/03-topic.md (실습①②) |
| 1단계 | 10_주제정의 | 주제 인터뷰로 요구사항 7가지 확정, 초안 작성 | 계획(주관), 리뷰·문서 보조 | day2/03-topic.md (실습⑤⑥⑦), precourse/pc-009 |
| 2단계 | 20_작업설계 | 작업 표 작성, 통과 기준 인터뷰, 작업 3~4개 분할 | 계획(주관), 개발·리뷰 보조 | day3/04-build.md (실습①②⑦), precourse/pc-002 |
| 3단계 | 30_실행 | 작업 번호별 실행, 검수, 수정·재검수 반복 | 개발(주관), 평가·리뷰 보조 | day3/04-build.md (실습③~⑥⑧~⑨) |
| 4단계 | 40_평가 | 테스트 케이스 10건 생성, 채점, 지표 해석 | 평가(주관), 계획 보조 | day4/05-eval.md, precourse/pc-012 |
| 5단계 | 50_문서화 | 주제 페이지·현황판 작성, 다듬기, 범위 조정 | 문서(주관), 리뷰 보조 | day2/03-topic.md (실습⑧⑨), day3/04-build.md (실습⑩) |

### 3.2 단계별 진입·종료 조건

| 단계 | 진입 조건 | 종료 조건 |
|------|-----------|-----------|
| 0단계 | 새 주제 할당 | agents-plan.md 작성 완료, 에이전트 5개 정의 완료 |
| 1단계 | 0단계 종료 | requirements.md에 요구사항 7가지 중 '아직' 2개 이하, draft.md 존재 |
| 2단계 | 1단계 종료 | tasks.md에 작업 3~4개, 각 작업 통과 기준 1~3개 명시 |
| 3단계 | 2단계 종료 | 모든 작업 step 파일 생성, review.md 불일치 0건 |
| 4단계 | 3단계 종료 | cases.md 10건 존재, score.md 채점 완료, 지표 해석 기록 |
| 5단계 | 4단계 종료 | topic.html 7개 항목 채워짐, index.html 현황판 완성 |

---

## 4. 핵심 템플릿 정의 (우선)

각 템플릿은 `_templates/`에 정본을 두고, 단계 폴더에는 복사본 또는 링크를 둔다.

### 4.1 템플릿 목록

| 템플릿 이름 | 파일명 | 단계 | 목적 | 연관 _wiki |
|-------------|--------|------|------|------------|
| **tpl_memo** | `tpl_memo.txt` | 0단계 | 작업자 정보·주제·현재 방법 기록 | day2/03-topic.md (실습①) |
| **tpl_plan** | `tpl_plan.md` | 0단계 | 5개 담당 이름·맡는 일·쓰는 날·규칙 한 줄 | day2/03-topic.md (실습②) |
| **tpl_interview** | `tpl_interview.md` | 1단계 | 주제 인터뷰 질문·답변·결정 기록 | day2/03-topic.md (실습⑥), day4/05-eval.md (실습⑥) |
| **tpl_requirements** | `tpl_requirements.md` | 1단계 | 요구사항 7가지(사용자·목적·입력·출력·제약조건·성공기준·제외범위) 정의 | day2/03-topic.md (실습⑦), precourse/pc-009 |
| **tpl_draft** | `tpl_draft.md` | 1단계 | 팀이 함께 채우는 주제 초안, 없는 내용은 '아직' | day2/03-topic.md (실습⑤) |
| **tpl_tasks** | `tpl_tasks.md` | 2단계 | 작업 표: 번호·작업·입력·출력·통과기준·담당·스킬 | day3/04-build.md (실습②⑦) |
| **tpl_review** | `tpl_review.md` | 3단계 | 검수 결과: 작업번호·기준·맞음/불일치·이유 | day3/04-build.md (실습④⑨) |
| **tpl_cases** | `tpl_cases.md` | 4단계 | 테스트 케이스 10건 목록 (입력·기대결과·유형) | day4/05-eval.md (실습⑥) |
| **tpl_score** | `tpl_score.md` | 4단계 | 채점표: 지표별 점수·맞음/틀림·해석 | day4/05-eval.md (실습②③) |
| **tpl_topic** | `tpl_topic.html` | 5단계 | 주제 페이지: 사용자·목적·입력·출력·제약조건·성공기준·제외범위 7항목 | day2/03-topic.md (실습⑦) |
| **tpl_index** | `tpl_index.html` | 5단계 | 현황판: 단계별 진행 상태·점수·링크 | day2/03-topic.md (실습⑩) |

### 4.2 템플릿 상세 정의

#### tpl_memo (`tpl_memo.txt`)
```
메모장
1. 나(이름과 하는 일): 〔 〕
2. 이번 주에 AI로 바꿀 내 일상 한 가지: 〔 〕
3. 지금 하는 방법과 드는 시간: 〔 〕
```
- 출처: day2/03-topic.md 실습①
- 규칙: 세 항목을 모두 채워야 다음 단계로 진행

#### tpl_plan (`tpl_plan.md`)
```
# 에이전트 계획표

| 이름 | 맡는 일 | 쓰는 날 | 규칙 한 줄 |
|------|---------|---------|------------|
| 계획 담당 | 〔요구사항 7가지를 질문으로 정하고 작업을 3~4개로 나눈다. 만들지 않는다〕 | Day 2, Day 3 | 질문은 한 번에 하나만 하고 추천 답을 붙인다 |
| 개발 담당 | 〔작업 표에서 시킨 작업 하나만 만든다. 앞 작업은 그대로 둔다〕 | Day 3 | 시킨 작업 하나만 만들고 앞 작업은 그대로 둔다 |
| 리뷰 담당 | 〔계획과 결과물을 읽고 반론과 고칠 점을 낸다. 직접 고치지 않는다〕 | Day 2, Day 3 | 반론과 고칠 점은 3개까지 내고 직접 고치지 않는다 |
| 평가 담당 | 〔결과를 입력과 건마다 비교해 맞음과 불일치를 표로 낸다. 고치지 않는다〕 | Day 3, Day 4 | 건마다 맞음과 불일치를 표로 내고 고치지 않는다 |
| 문서 담당 | 〔주제 페이지와 현황판을 만들고 날마다 고친다. 없는 내용은 '아직'으로 둔다〕 | Day 2~5 | 정해진 항목만 채우고 없는 내용은 '아직'으로 둔다 |
```
- 출처: day2/03-topic.md 실습②
- 규칙: 5개 줄, 각 줄에 이름·맡는 일·쓰는 날·규칙 한 줄

#### tpl_interview (`tpl_interview.md`)
```
# 주제 인터뷰 기록

## 기본 정보
- 인터뷰 대상: 〔계획 담당 / 평가 담당 중 하나〕
- 인터뷰 목적: 〔요구사항 확정 / 통과 기준 확정 / 평가 방법 확정 중 하나〕
- 진행 일시: 〔YYYY-MM-DD HH:MM〕

## 질문·답변 기록

| 번호 | 질문 | 추천 답 | 답변 | 결정 사항 |
|------|------|---------|------|-----------|
| 1 | 〔질문〕 | 〔추천 답〕 | 〔답변〕 | 〔결정〕 |
| 2 | 〔질문〕 | 〔추천 답〕 | 〔답변〕 | 〔결정〕 |

## 인터뷰 종료 조건
- '아직' 항목이 2개 이하로 줄었을 때
- "인터뷰 끝" 발언 확인 시
```
- 출처: day2/03-topic.md 실습⑥, day4/05-eval.md 실습⑥
- 규칙: 질문은 한 번에 하나만, 추천 답과 함께, 5개 안에 종료

#### tpl_requirements (`tpl_requirements.md`)
```
# 요구사항 정의서

| 항목 | 내용 | 상태 |
|------|------|------|
| 1. 사용자 | 누가 쓰는지 | 〔정함 / 아직〕 |
| 2. 목적 | 무엇을 줄이거나 높이려는지 | 〔정함 / 아직〕 |
| 3. 입력 | 무엇이, 어디서, 어떤 형식으로 들어오는지 | 〔정함 / 아직〕 |
| 4. 출력 | 무엇을, 어떤 형식으로, 누구에게 내는지 | 〔정함 / 아직〕 |
| 5. 제약조건 | 쓸 수 없는 자료와 지켜야 할 것 | 〔정함 / 아직〕 |
| 6. 성공 기준 | 지표 · 지금 값 · 목표 값 · 재는 방법 (표로) | 〔정함 / 아직〕 |
| 7. 제외 범위 | 이번 주에 하지 않는 것 | 〔정함 / 아직〕 |

## 주제 범위
- 입력 한 건을 넣으면 결과 화면 하나가 나오는 크기로 좁힘
- 입력은 가상 자료로 함
```
- 출처: day2/03-topic.md 실습⑦, precourse/pc-009
- 규칙: 각 항목은 '정함' 또는 '아직'으로 표기, '아직'은 다음 단계에서 채움

#### tpl_draft (`tpl_draft.md`)
```
# 주제 초안 (draft.md)

아래 항목은 팀이 함께 채웁니다. 정해지지 않은 내용은 '아직'으로 둡니다.

1. 사용자: 〔 〕
2. 목적: 〔 〕
3. 입력: 〔 〕
4. 출력: 〔 〕
5. 제약조건: 〔 〕
6. 성공 기준: 〔 〕
7. 제외 범위: 〔 〕

## 아직 정리
- 〔'아직'으로 둔 항목과 사유〕
```
- 출처: day2/03-topic.md 실습⑤
- 규칙: 없는 내용은 '아직'으로 둠, 지어내지 않음

#### tpl_tasks (`tpl_tasks.md`)
```
# 작업 표

| 번호 | 작업 | 입력 | 출력 | 통과 기준 (1~3개, 눈으로 확인 가능) | 담당 | 스킬 |
|------|------|------|------|-------------------------------------|------|------|
| 1 | 〔작업 설명〕 | 〔입력 파일/자료〕 | 〔출력 파일명〕 | 1) 〔기준〕 2) 〔기준〕 | 〔담당 이름〕 | 〔스킬명 / 없음〕 |
| 2 | 〔작업 설명〕 | 〔입력 파일/자료〕 | 〔출력 파일명〕 | 1) 〔기준〕 | 〔담당 이름〕 | 〔스킬명 / 없음〕 |
| 3 | 〔작업 설명〕 | 〔입력 파일/자료〕 | app/index.html | 1) 〔기준〕 2) 〔기준〕 3) 〔기준〕 | 개발 담당 | 〔스킬명 / 없음〕 |

## 작업 분할 원칙
- 작업은 3~4개가 적정 (5행 이상이면 너무 잘게 나뉨)
- 마지막 작업 출력은 app/index.html 하나
- 통과 기준은 화면에서 눈으로 확인할 수 있게 작성
```
- 출처: day3/04-build.md 실습②⑦
- 규칙: 작업 3~4개, 통과 기준 1~3개, 마지막 출력은 app/index.html

#### tpl_review (`tpl_review.md`)
```
# 검수 결과 (review.md)

## 작업 번호: 〔번호〕

| 통과 기준 | 판정 | 불일치 이유 |
|-----------|------|------------|
| 1) 〔기준〕 | 맞음 / 불일치 | 〔이유〕 |
| 2) 〔기준〕 | 맞음 / 불일치 | 〔이유〕 |

## 이력
- 작업 번호: 〔번호〕, 검수 일시: 〔일시〕, 판정: 모두 맞음 / 불일치 N건
- 불일치 수정 후 재검수: 〔일시〕, 결과: 모두 맞음 / 여전히 불일치
```
- 출처: day3/04-build.md 실습④⑨
- 규칙: 기준마다 맞음/불일치 표로 기록, 불일치 이유 반드시 기재, 직접 수정하지 않음

#### tpl_cases (`tpl_cases.md`)
```
# 테스트 케이스 (10건)

## 평가 방법 분류
이 작업이 다음에 해당하는지 먼저 판단:
- 〔 〕 정답이 하나인 일
- 〔 〕 정답이 여럿인 일
- 〔 〕 결과를 사람이 읽고 판단하는 일

## 케이스 목록

| 번호 | 입력 | 기대 결과 | 유형 | 비고 |
|------|------|-----------|------|------|
| 1 | 〔입력 내용〕 | 〔기대 결과〕 | 〔유형〕 | 〔비고〕 |
| 2 | 〔입력 내용〕 | 〔기대 결과〕 | 〔유형〕 | 〔비고〕 |
| ... | ... | ... | ... | ... |
| 10 | 〔입력 내용〕 | 〔기대 결과〕 | 〔유형〕 | 〔비고〕 |

## 케이스 작성 원칙
- 틀리기 쉬운 입력을 우선 포함
- 3건 → 10건 → 30건 순서로 확장
- 정답이 하나인 일은 기대 결과를 명확히, 정답이 여럿인 일은 허용 범위 명시
```
- 출처: day4/05-eval.md 실습⑥
- 규칙: 10건 존재, 유형별 분류 기록

#### tpl_score (`tpl_score.md`)
```
# 채점표 (score.md)

## 작업/앱 이름: 〔이름〕

## 지표별 점수

| 지표 | 계산식 | 값 | 해석 |
|------|--------|-----|------|
| Accuracy | (TP+TN)/전체 | 〔값〕 | 〔해석〕 |
| Precision | TP/(TP+FP) | 〔값〕 | 〔해석〕 |
| Recall | TP/(TN+FN) | 〔값〕 | 〔해석〕 |
| F1 | Precision·Recall 조화평균 | 〔값〕 | 〔해석〕 |

## 건별 판정 (필요 시)

| 케이스 번호 | 실제 | 판정 | TP/FN/FP/TN | 비고 |
|------------|------|------|-------------|------|
| 1 | 〔실제 결과〕 | 〔판정〕 | 〔구분〕 | 〔비고〕 |

## 지표 해석 원칙
- 놓치면 안 되는 일 → Recall 우선
- 잘못 걸러 내면 안 되는 일 → Precision 우선
- Accuracy만 보지 않고 Precision·Recall 함께 확인
```
- 출처: day4/05-eval.md 실습②③, precourse/pc-012
- 규칙: 지표별 계산식과 값·해석 기록, 건별 판정 필요 시 추가

#### tpl_topic (`tpl_topic.html`)
```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>주제 페이지</title>
<style>
body { font-family: "Malgun Gothic", "Apple SD Gothic Neo", sans-serif; }
.yield { font-size: 1.2em; font-weight: bold; margin-bottom: 1em; }
.summary { background: #f0f4f8; padding: 1em; margin: 1em 0; }
.summary ol { margin: 0; padding-left: 1.5em; }
table { border-collapse: collapse; width: 100%; margin: 1em 0; }
th, td { border: 1px solid #ccc; padding: 0.5em; text-align: left; }
th { background: #e8eef4; }
.note { color: #888; font-style: italic; }
</style>
</head>
<body>

<p class="yield">무엇을 넣으면 무엇이 나온다 — 〔한 문장〕</p>

<div class="summary">
<strong>핵심 수치 요약</strong>
<ol>
<li>〔가장 중요한 수치 1〕</li>
<li>〔중요 수치 2〕</li>
<li>〔중요 수치 3〕</li>
</ol>
</div>

<h1>주제 페이지</h1>

<table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>1. 사용자</td><td>〔누가 쓰는지〕</td></tr>
<tr><td>2. 목적</td><td>〔무엇을 줄이거나 높이려는지〕</td></tr>
<tr><td>3. 입력</td><td>〔무엇이, 어디서, 어떤 형식으로 들어오는지〕</td></tr>
<tr><td>4. 출력</td><td>〔무엇을, 어떤 형식으로, 누구에게 내는지〕</td></tr>
<tr><td>5. 제약조건</td><td>〔쓸 수 없는 자료와 지켜야 할 것〕</td></tr>
<tr><td>6. 성공 기준</td>
<td>
<table>
<tr><th>지표</th><th>지금 값</th><th>목표 값</th><th>재는 방법</th></tr>
<tr><td>〔지표〕</td><td>〔지금〕</td><td>〔목표〕</td><td>〔방법〕</td></tr>
</table>
</td></tr>
<tr><td>7. 제외 범위</td><td>〔이번 주에 하지 않는 것〕</td></tr>
</table>

<h2>별첨</h2>
<p>〔7개 항목 밖의 내용〕</p>

</body>
</html>
```
- 출처: day2/03-topic.md 실습⑦⑨
- 규칙: 7개 항목 순서 고정, 없는 항목은 '아직', 외부 라이브러리 없이 단일 HTML 파일, 맨 위 한 문장 + 핵심 수치 요약

#### tpl_index (`tpl_index.html`)
```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>현황판</title>
<style>
body { font-family: "Malgun Gothic", "Apple SD Gothic Neo", sans-serif; }
.tab { display: inline-block; margin: 0.5em; padding: 0.5em 1em; border: 1px solid #ccc; cursor: pointer; }
.tab.active { background: #ddd; }
.content { display: none; margin-top: 1em; padding: 1em; border: 1px solid #ccc; }
.content.active { display: block; }
.status { margin: 0.5em 0; }
.done { color: green; }
.pending { color: orange; }
</style>
</head>
<body>

<h1>현황판</h1>

<div>
<span class="tab active" onclick="showTab('overview')">개요</span>
<span class="tab" onclick="showTab('phase0')">0단계</span>
<span class="tab" onclick="showTab('phase1')">1단계</span>
<span class="tab" onclick="showTab('phase2')">2단계</span>
<span class="tab" onclick="showTab('phase3')">3단계</span>
<span class="tab" onclick="showTab('phase4')">4단계</span>
<span class="tab" onclick="showTab('phase5')">5단계</span>
</div>

<div class="content active" id="overview">
<h2>전체 진행</h2>
<div class="status">현재 단계: <span class="pending">〔현재 단계명〕</span></div>
<div class="status">주제: <a href="10_주제정의/topic.html">topic.html</a></div>
</div>

<div class="content" id="phase0">
<h2>0단계 · 착수준비</h2>
<div class="status done">☐ memo.txt 작성</div>
<div class="status done">☐ agents-plan.md 작성</div>
</div>

<div class="content" id="phase1">
<h2>1단계 · 주제정의</h2>
<div class="status">☐ 인터뷰 진행</div>
<div class="status">☐ requirements.md 작성</div>
<div class="status">☐ draft.md 초안</div>
</div>

<div class="content" id="phase2">
<h2>2단계 · 작업설계</h2>
<div class="status">☐ 통과 기준 인터뷰</div>
<div class="status">☐ tasks.md 작성</div>
</div>

<div class="content" id="phase3">
<h2>3단계 · 실행</h2>
<div class="status">☐ 작업 1 실행·검수</div>
<div class="status">☐ 작업 2 실행·검수</div>
<div class="status">☐ 작업 3 실행·검수</div>
</div>

<div class="content" id="phase4">
<h2>4단계 · 평가</h2>
<div class="status">☐ 테스트 10건 생성</div>
<div class="status">☐ 채점 수행</div>
<div class="status">☐ 지표 해석</div>
</div>

<div class="content" id="phase5">
<h2>5단계 · 문서화</h2>
<div class="status">☐ topic.html 작성</div>
<div class="status">☐ 주제 페이지 다듬기</div>
<div class="status">☐ index.html 현황판 완성</div>
</div>

<script>
function showTab(name) {
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.content').forEach(c => c.classList.remove('active'));
  document.getElementById(name).classList.add('active');
  event.target.classList.add('active');
}
</script>

</body>
</html>
```
- 출처: day2/03-topic.md 실습⑩
- 규칙: 탭으로 단계 구분, 각 단계 체크리스트 상태 표시, topic.html 링크 포함

---

## 5. 템플릿 간 관계

```
memo.txt ──→ agents-plan.md ──→ interview.md ──→ requirements.md ──→ draft.md
                                                │
                                                ↓
                                         tasks.md ←── interview-criteria.md
                                                │
                                                ↓
                                        work/step-N/ ──→ review.md
                                                │
                                                ↓
                                         cases.md ──→ score.md ──→ eval-summary.md
                                                │
                                                ↓
                                        topic.html ←── draft.md
                                        index.html ←── status 정보
```

---

## 6. FDE_Agent 대비 단순화 포인트

| 구분 | FDE_Agent | 이 설계 |
|------|-----------|---------|
| 규칙 파일 | AGENTS.md 1개 + 다수 스킬·방법론 파일 | README.md + MEMORY.md + 템플릿 11개 |
| 모델 | Claude + Codex + Gemini (멀티모델) | Solar Works 단일 모델 |
| 단계 폴더 | 000~900 (9개 단계) | 00~50 (6개 단계) |
| 증거 사슬 | SRC→EVD→CAL→CLM 추적, 해시 검증 | 생략 (주제 페이지·검수 중심으로 축소) |
| 계산 엔진 | fde_calc.py 별도 | 생략 (지표 계산은 템플릿 표로 충분) |
| 중립화 단어 | neutral_words.csv 관리 | 생략 |
| 지식 위키 | _llm_wiki/ 공용 온톨로지 기반 | 생략 (필요 시 _wiki/ 참조로 대체) |
| 사업 관리 | STATUS.md, MEMORY.md, 사업 번호 P{연월}-{순번} | MEMORY.md 간단 상태 카드만 유지 |
| 판 관리 | v0.1, v0.2... bump 명령, _backup/ 자동 이동 | 초안→수정→확정 수동 기록, 필요시 _backup/ 수동 이동 |
| 스킬 시스템 | _system/skill/ 31개 공통 스킬, my-skill, promote, deploy | 템플릿 11개로 시작, 필요시 SKILL.md 유사 파일로 확장 |

---

## 6.5 공통 스킬 구성 권장사항

### 6.5.1 스킬 폴더 구조

템플릿 외에 재사용 가능한 업무 절차(스킬)를 별도 관리한다. 스킬은 `_skills/`에 두고, 필요 시 단계 폴더에 복사해 쓴다.

```
agent_team/
├── ...
└── _skills/                    ← ★ 스킬 정본 저장소
    ├── README.md               ← 스킬 목록·사용 지침·버전 관리
    ├── skl_interview.md        ← 인터뷰 스킬 (질문 순서·추천 답·종료 규칙)
    ├── skl_plan.md             ← 계획표 작성 스킬 (5개 담당 표 생성 규칙)
    ├── skl_tasksplit.md        ← 작업 분할 스킬 (3~4개 분할·통과 기준 작성)
    ├── skl_review.md           ← 검수 스킬 (맞음·불일치 표·이유 기재 규칙)
    ├── skl_score.md            ← 채점 스킬 (지표별 계산·해석·건별 판정)
    └── skl_polish.md           ← 다듬기 스킬 (topic.html 스타일·규칙 적용)
```

### 6.5.2 5개 담당과 스킬 관계

| 담당 | 주 사용 스킬 | 스킬이 하는 일 |
|------|------------|---------------|
| 계획 | skl_interview, skl_plan, skl_tasksplit | 인터뷰 질문 순서·추천 답 제공, 계획표 형식 유지, 작업 3~4개 분할 규칙 적용 |
| 개발 | (스킬 직접 사용 안 함) | 작업 표 번호 지정 → 실행. 개발 담당은 스킬을 보지 않고 작업 지시만 따름 |
| 리뷰 | (스킬 직접 사용 안 함) | 리뷰 담당은 결과물을 읽고 반론만 제시, 별도 스킬 없이 규칙 한 줄로 동작 |
| 평가 | skl_review, skl_score | 통과 기준과 결과 건별 비교 형식 유지, 지표 계산·해석 규칙 적용 |
| 문서 | skl_polish | topic.html 스타일 규칙(줄바꿈·글꼴·표·별첨·핵심 수치·강조) 일관 적용 |

### 6.5.3 공통 스킬 vs 사업 스킬 구분

| 구분 | 위치 | 용도 | 수정 권한 |
|------|------|------|----------|
| 공통 스킬 | `_skills/` | 여러 주제에서 재사용 가능한 기본 절차 | 최초 작성 후 내용 변경 시 `_skills/README.md`에 이력 기록 |
| 사업 스킬 | 단계 폴더 내 `skills/` (예: `30_실행/skills/`) | 특정 주제에 맞춘 변형 절차 | 해당 사업의 계획·문서 담당이 작성, 공통 스킬을 복사해 시작 |

### 6.5.4 sub-agent(담당) 구성 방식

Solar Works에서 5개 담당을 만들 때 각 담당 파일에 다음을 포함한다.

```
에이전트 파일 구성 (예시)

1. 이름: 〔담당 이름〕
2. 맡는 일: 〔담당별 역할 한 줄 — agents-plan.md에서 가져옴〕
3. 규칙: 〔담당별 규칙 한 줄 — agents-plan.md에서 가져옴〕
4. 작업 전 읽을 파일: memo.txt, topic.html (없으면 draft.md)
5. 사용할 스킬 (해당 시): _skills/스킬명.md 또는 skills/스킬명.md
```

- 모든 담당은 작업 전에 `memo.txt`와 `topic.html`(또는 `draft.md`)을 먼저 읽음
- 계획·평가·문서 담당은 필요 시 `_skills/` 또는 `skills/`에서 해당 스킬을 읽음
- 리뷰·개발 담당은 스킬을 직접 사용하지 않고 규칙 한 줄로 동작

---

## 7. 스킬 정의 목록과 사용 단계

### 7.1 스킬 목록

| 스킬 이름 | 파일명 | 유형 | 주 사용 단계 | 사용 담당 | 연관 _wiki |
|-----------|--------|------|------------|----------|------------|
| **인터뷰** | `skl_interview.md` | 공통 | 1단계, 2단계, 4단계 | 계획, 평가 | day2/03-topic.md (실습⑥), day4/05-eval.md (실습⑥) |
| **플랜작성** | `skl_plan.md` | 공통 | 0단계 | 계획, 문서 | day2/03-topic.md (실습②) |
| **작업분할** | `skl_tasksplit.md` | 공통 | 2단계 | 계획 | day3/04-build.md (실습②⑦) |
| **검수** | `skl_review.md` | 공통 | 3단계 | 평가 | day3/04-build.md (실습④⑨) |
| **채점** | `skl_score.md` | 공통 | 4단계 | 평가 | day4/05-eval.md (실습②③), precourse/pc-012 |
| **다듬기** | `skl_polish.md` | 공통 | 5단계 | 문서 | day2/03-topic.md (실습⑨) |

### 7.2 스킬 상세 정의

#### skl_interview (`_skills/skl_interview.md`)

```
# 인터뷰 스킬

## 목적
계획 담당 또는 평가 담당이 주제·통과 기준·평가 방법을 질문으로 확정할 때 사용

## 인터뷰 진행 순서

1. 인터뷰 목적과 대상 확인 (요구사항 확정 / 통과 기준 확정 / 평가 방법 확정)
2. 질문을 한 번에 하나만 제시 (추천 답 포함)
3. 답변 수신: "네" / "아직" / 다른 답(한 줄)
4. 결정 사항 기록
5. '아직'이 2개 이하인지 확인 → 아니면 질문 계속
6. "인터뷰 끝" 발언 시 종료

## 질문 제한
- 최대 5개 질문 안에 종료
- 질문은 한 번에 하나만
- 추천 답은 항상 함께 제시

## 종료 조건
- '아직' 항목이 2개 이하로 줄었을 때
- "인터뷰 끝" 발언 확인 시

## 답변 규칙 (인터뷰 대상자에게 안내)
- 맞으면 "네", 다르면 내 답을 한 줄로 씀
- "아직"이라고 답하면 그 항목은 비워 둠
- "주 30분쯤"처럼 대략이라도 숫자로 답함
- "여기까지만 하고 인터뷰를 끝내 주세요"라고 보냄

## 결과 기록
- interview.md 또는 interview-criteria.md에 질문·답변·결정 사항 기록
- 인터뷰 일시, 대상, 목적 함께 기록

---
출처: day2/03-topic.md 실습⑥, day4/05-eval.md 실습⑥
연관 템플릿: tpl_interview.md
```

#### skl_plan (`_skills/skl_plan.md`)

```
# 계획표 작성 스킬

## 목적
0단계에서 5개 담당의 이름·맡는 일·쓰는 날·규칙 한 줄을 agents-plan.md로 작성할 때 사용

## 작성 순서

1. memo.txt 읽기 (작업자·주제·현재 방법 확인)
2. 5개 담당 이름과 역할 결정
   - 계획 담당: 요구사항 7가지 질문, 작업 3~4개 분할, 범위 제안
   - 개발 담당: 작업 표 번호별 실행, 앞 작업 보존
   - 리뷰 담당: 반론·고칠 점 3개까지, 직접 수정 안 함
   - 평가 담당: 맞음·불일치 표, 고치지 않음
   - 문서 담당: topic.html·index.html 작성, 없는 내용 '아직'
3. 쓰는 날 지정 (Day 2~5 범위 내)
4. 규칙 한 줄 작성 (담당별 핵심 제약)
5. agents-plan.md에 표로 기록

## 5개 담당 표 형식 (고정)

| 이름 | 맡는 일 | 쓰는 날 | 규칙 한 줄 |
|------|---------|---------|------------|
| 계획 담당 | ... | Day 2, Day 3 | 질문은 한 번에 하나만, 추천 답 붙인다 |
| 개발 담당 | ... | Day 3 | 시킨 작업 하나만, 앞 작업 그대로 |
| 리뷰 담당 | ... | Day 2, Day 3 | 반론·고칠 점 3개까지, 직접 수정 안 함 |
| 평가 담당 | ... | Day 3, Day 4 | 맞음·불일치 표, 고치지 않음 |
| 문서 담당 | ... | Day 2~5 | 정해진 항목만, 없는 내용은 '아직' |

## 품질 체크포인트
- 5개 줄이 모두 채워졌는가?
- 각 줄에 이름·맡는 일·쓰는 날·규칙 한 줄이 모두 있는가?
- 규칙 한 줄이 담당의 핵심 제약을 담고 있는가?

---
출처: day2/03-topic.md 실습②
연관 템플릿: tpl_plan.md
```

#### skl_tasksplit (`_skills/skl_tasksplit.md`)

```
# 작업 분할 스킬

## 목적
2단계에서 주제 작업을 3~4개로 나누고 통과 기준을 작성할 때 사용

## 작업 분할 순서

1. topic.html과 requirements.md 읽기 (입력·출력·성공 기준 확인)
2. 통과 기준 인터뷰 (skl_interview 사용, 목적: 통과 기준 확정)
3. 작업 3~4개로 분할
   - 작업은 3~4개가 적정 (5행 이상이면 너무 잘게 나뉨)
   - 각 작업은 독립적으로 앞 작업을 망가뜨리지 않아야 함
   - 마지막 작업 출력은 app/index.html 하나
4. 각 작업에 통과 기준 1~3개 작성 (눈으로 확인 가능한 기준)
5. tasks.md에 표로 기록

## tasks.md 표 형식 (고정)

| 번호 | 작업 | 입력 | 출력 | 통과 기준 (1~3개) | 담당 | 스킬 |
|------|------|------|------|-------------------|------|------|
| 1 | ... | ... | ... | 1) ... 2) ... | ... | 없음 |
| 2 | ... | ... | ... | 1) ... | ... | 없음 |
| 3 | ... | ... | app/index.html | 1) ... 2) ... 3) ... | 개발 담당 | 없음 |

## 통과 기준 작성 원칙
- 화면에서 눈으로 확인할 수 있게 작성
- 작업마다 1~3개
- topic.html의 성공 기준에서 시작

## 품질 체크포인트
- 작업이 3~4개인가? (5개 이상이면 재분할)
- 각 작업에 통과 기준이 1~3개 있는가?
- 마지막 작업 출력이 app/index.html인가?
- 앞 작업을 망가뜨리지 않는가?

---
출처: day3/04-build.md 실습②⑦
연관 템플릿: tpl_tasks.md, tpl_interview.md
```

#### skl_review (`_skills/skl_review.md`)

```
# 검수 스킬

## 목적
3단계에서 작업 결과를 통과 기준과 비교해 맞음·불일치를 표로 기록할 때 사용

## 검수 순서

1. tasks.md에서 해당 작업 번호와 통과 기준 확인
2. 작업 결과 파일과 통과 기준 대조
3. 기준마다 판정: 맞음 / 불일치
4. 불일치 시 이유 기재 (반드시)
5. 앞 작업도 함께 확인 (새 작업이 앞 작업을 망가뜨리지 않았는지)
6. review.md에 표로 기록

## review.md 표 형식 (고정)

| 통과 기준 | 판정 | 불일치 이유 |
|-----------|------|------------|
| 1) 〔기준〕 | 맞음 / 불일치 | 〔이유〕 |
| 2) 〔기준〕 | 맞음 / 불일치 | 〔이유〕 |

## 검수 후 처리

- 모두 맞음 → step 파일로 복사 저장 (step-작업번호.html 또는 step-작업번호.csv 등)
- 불일치 있음 → 개발 담당에게 불일치 번호만 전달, 직접 수정하지 않음
- 개발 담당 수정 후 재검수 → 모두 맞음 시 step 파일 저장

## 품질 체크포인트
- 기준마다 판정이 표로 기록되었는가?
- 불일치 이유가 기재되었는가?
- 앞 작업이 망가졌는지 확인했는가?
- 직접 수정하지 않았는가? (검수자는 수정하지 않음)

---
출처: day3/04-build.md 실습④⑨
연관 템플릿: tpl_review.md
```

#### skl_score (`_skills/skl_score.md`)

```
# 채점 스킬

## 목적
4단계에서 테스트 결과를 지표로 채점하고 해석할 때 사용

## 채점 순서

1. 테스트 케이스 10건 실행 (cases.md 기준)
2. 건별 결과 기록 (실제 결과 vs 기대 결과)
3. TP/FN/FP/TN 구분
4. 지표별 계산
   - Accuracy = (TP+TN)/전체
   - Precision = TP/(TP+FP)
   - Recall = TP/(TP+FN)
   - F1 = Precision·Recall 조화평균
5. 점수 해석
   - 놓치면 안 되는 일 → Recall 우선
   - 잘못 걸러 내면 안 되는 일 → Precision 우선
   - Accuracy만 보지 않고 Precision·Recall 함께 확인 (F1 사용)
6. score.md에 기록

## score.md 표 형식 (고정)

| 지표 | 계산식 | 값 | 해석 |
|------|--------|-----|------|
| Accuracy | (TP+TN)/전체 | 〔값〕 | 〔해석〕 |
| Precision | TP/(TP+FP) | 〔값〕 | 〔해석〕 |
| Recall | TP/(TP+FN) | 〔값〕 | 〔해석〕 |
| F1 | 조화평균 | 〔값〕 | 〔해석〕 |

## 지표 선택 원칙
- train → valid → test 순서로 검증
- test 점수는 규칙 고친 뒤 한 번만 확인 (test 점수 보고 규칙 고치면 신뢰도 낮음)
- 3건 → 10건 → 30건 순서로 확장 (3건에서 틀린 이유를 읽어 둬야 10건 점수를 믿을 수 있음)

## 품질 체크포인트
- 지표별 계산식이 정확한가?
- TP/FN/FP/TN 구분이 올바른가?
- 지표 해석이 업무 특성(놓치면 안 되는 일 vs 잘못 걸러 내면 안 되는 일)에 맞는가?
- test 점수를 규칙 고친 뒤 한 번만 확인했는가?

---
출처: day4/05-eval.md 실습②③, precourse/pc-012
연관 템플릿: tpl_score.md, tpl_cases.md
```

#### skl_polish (`_skills/skl_polish.md`)

```
# 다듬기 스킬

## 목적
5단계에서 topic.html의 모양을 다듬을 때 사용 (내용은 바꾸지 않고 스타일만 적용)

## 다듬기 규칙 (6개)

1. 줄바꿈: 한국어 단어가 중간에서 끊기지 않게 함
2. 글꼴: 맑은 고딕 한 가지로 고정 (없으면 Apple SD Gothic Neo)
3. 표: 같은 모양으로 되풀이되는 내용은 표로 정리
4. 별첨: 7개 항목 밖의 내용은 맨 아래 별첨으로 뺌
5. 핵심 수치 요약: 맨 위 한 문장 아래에 중요 수치 2~3개를 번호로 모음, 가장 중요한 것 1번
6. 강조: 색은 한 가지만 쓰고 핵심 수치만 굵게

## 적용 순서

1. topic.html 읽기 (7개 항목 내용 확인)
2. 규칙 1~6을 순서대로 적용
3. 적용 결과 1줄씩 보고
4. 페이지에 더 맞는 규칙이 있으면 2개까지 제안

## 품질 체크포인트
- 줄바꿈이 한국어 단어 중간에서 끊기지 않는가?
- 글꼴이 한 가지로 고정되었는가?
- 반복되는 내용이 표로 정리되었는가?
- 7개 항목 밖 내용이 별첨으로 빠졌는가?
- 핵심 수치 요약이 맨 위 한 문장 아래 번호로 모였는가?
- 강조 색이 한 가지이고 핵심 수치만 굵은가?

---
출처: day2/03-topic.md 실습⑨
연관 템플릿: tpl_topic.html
```

### 7.3 스킬 사용 단계 매핑 (요약)

```
0단계 (착수준비)
  ├─ skl_plan         → agents-plan.md 작성
  │
1단계 (주제정의)
  ├─ skl_interview    → 주제 인터뷰 (요구사항 7가지 확정)
  │
2단계 (작업설계)
  ├─ skl_interview    → 통과 기준 인터뷰
  ├─ skl_tasksplit    → 작업 3~4개 분할, tasks.md 작성
  │
3단계 (실행)
  ├─ skl_review       → 작업별 검수 (맞음·불일치 표)
  │
4단계 (평가)
  ├─ skl_interview    → 평가 방법 인터뷰 (테스트 10건 생성)
  ├─ skl_score        → 채점 (지표별 점수·해석)
  │
5단계 (문서화)
  ├─ skl_polish       → topic.html 다듬기
```

---

## 8. 스킬 품질 유지 방안

### 8.1 SKILL.md 구조 (스킬 파일 공통 형식)

모든 스킬 파일은 아래 구조로 작성해 일관성을 유지한다.

```
# 〔스킬 이름〕 스킬

## 목적
〔이 스킬을 언제·왜 쓰는지 한 줄〕

## 사용 순서
〔단계별 절차〕

## 형식·표 (해당 시)
〔고정 표 형식 — 예시 포함〕

## 규칙·원칙
〔스킬 사용 시 지켜야 할 규칙〕

## 품질 체크포인트
〔스킬 적용 후 확인할 항목〕

## 결과 기록 위치
〔스킬 적용 결과를 어느 파일에 기록하는지〕

---
출처: 〔연관 _wiki 파일〕
연관 템플릿: 〔연관 템플릿 파일〕
버전: v1.0 (최초 작성)
```

### 8.2 스킬 적용 순서 원칙

1. **스킬 먼저 확인**: 담당이 작업을 시작하기 전에 관련 스킬이 있는지 `_skills/` 또는 `skills/`에서 확인
2. **스킬 읽기**: 있으면 스킬 파일 전체를 읽고 순서·형식·체크포인트를 파악
3. **스킬 따라 실행**: 스킬의 순서·형식대로 작업 수행
4. **체크포인트 확인**: 작업 완료 후 스킬에 명시된 품질 체크포인트 확인
5. **결과 기록**: 스킬에 지정된 파일에 결과 기록

### 8.3 스킬 버전 관리

| 상황 | 처리 방법 |
|------|----------|
| 새 스킬 최초 작성 | `_skills/`에 파일 생성, `README.md` 스킬 목록에 추가, 버전 v1.0 표기 |
| 스킬 내용 수정 (공통) | `_skills/` 파일 직접 수정, `README.md`에 수정 이력 기록 (v1.0 → v1.1 등) |
| 특정 주제에 맞춘 변형 필요 | 해당 사업 `skills/` 폴더에 공통 스킬 복사, 사업 폴더에서만 수정 |
| 공통 스킬을 사업에 반영한 후 다른 주제에도 유용하다고 판단 | 공통 스킬 업데이트 검토 (사람 판단) |

### 8.4 스킬 품질 체크리스트 (스킬 자체 검증)

새 스킬을 만들거나 수정할 때 아래 항목을 확인한다.

| 체크 항목 | 확인 내용 |
|----------|-----------|
| 목적 명시 | 이 스킬을 언제·왜 쓰는지 한 줄로 적혀 있는가 |
| 순서 명확 | 단계별 절차가 따라 하기 쉽게 나열되었는가 |
| 형식 고정 | 표·양식 등 고정 형식이 예시로 제시되었는가 |
| 규칙 명시 | 스킬 사용 시 지켜야 할 규칙이 명사형으로 적혔는가 |
| 체크포인트 | 적용 후 확인할 품질 항목이 나열되었는가 |
| 출처 표기 | 연관 _wiki 파일과 템플릿 파일이 표기되었는가 |
| 버전 기록 | 파일 하단에 버전(v1.0 등)이 표기되었는가 |

### 8.5 담당별 스킬 의존성 요약

| 담당 | 의존 스킬 | 스킬 없을 때 대체 방법 |
|------|----------|----------------------|
| 계획 | skl_interview, skl_plan, skl_tasksplit | _wiki의 해당 실습 프롬프트를 직접 참조 (day2/03-topic.md, day3/04-build.md) |
| 개발 | 없음 | 작업 표(tasks.md)의 번호·작업·출력 정보만 보고 실행 |
| 리뷰 | 없음 | 규칙 한 줄("반론·고칠 점 3개까지, 직접 수정 안 함")만으로 동작 |
| 평가 | skl_review, skl_score | _wiki의 검수·채점 실습 프롬프트 참조 (day3/04-build.md, day4/05-eval.md) |
| 문서 | skl_polish | topic.html 다듬기 규칙 6개를 agents-plan.md 또는 MEMORY.md에 기록해 사용 |

---

## 8.6 설계서 버전 관리

### 8.6.1 버전 표기 규칙

설계서 헤더에 버전을 표기한다.

```
**버전**: v{주버전}.{부버전} (현재 최종)
**이전 버전**: v{주버전}.{부버전} → `agent_team/_backup/AGENT_TEAM_DESIGN_v{주버전}.{부버전}.md`
```

- 주버전: 구조·설계 방향이 크게 바뀔 때 올림 (v0.x → v1.0 등)
- 부버전: 템플릿·스킬 추가, 표현 수정, 오탈자 정정 등 작은 변경 (v0.1 → v0.2 등)

### 8.6.2 버전 기록 위치

| 위치 | 내용 |
|------|------|
| 설계서 헤더 | 현재 버전(v0.11)과 이전 버전 경로 명시 |
| `_backup/` 폴더 | 이전 버전 파일 보관 (`AGENT_TEAM_DESIGN_v{버전}.md`) |
| MEMORY.md | 버전 변경 이력과 변경 사유를 간단히 기록 |

### 8.6.3 버전 변경 절차

1. 기존 설계서를 `_backup/AGENT_TEAM_DESIGN_v{현재버전}.md`로 복사
2. 현재 설계서 헤더의 버전을 새로운 버전으로 수정
3. MEMORY.md에 변경 내역 기록 (버전, 날짜, 변경 사유)
4. `_backup/` 폴더 안의 파일은 수정하지 않고, 지우지도 않음 (판 비교용)

### 8.6.4 백업 폴더 역할

```
agent_team/_backup/
└── AGENT_TEAM_DESIGN_v0.1.md   ← 이전 설계서 (v0.1)
```

- `_backup/`은 설계서 이전 판 보관용
- 새 버전 작성 전 항상 이전 판을 `_backup/`에 복사
- `_backup/` 안의 파일은 수정·삭제하지 않음
- 판 비교는 v0.1과 v0.11처럼 소수점으로 구분 (v0.2 < v0.21 < v0.3)

### 8.6.5 현재 버전 이력

| 버전 | 날짜 | 변경 내용 |
|------|------|-----------|
| v0.1 | 2026-12-24 | 초기 설계서: 폴더 구조·템플릿 11종 정의, FDE_Agent 대비 단순화 |
| v0.11 | 2026-12-24 | 공통 스킬 구성 권장사항 추가, 스킬 6종 정의, 스킬 품질 유지 방안, 설계서 버전 관리 지침 추가 |

---

## 9. 다음 단계 (상세 분석 시 진행)

1. 각 템플릿의 실제 채워진 예시 1개씩 작성 (가상 주제 기준)
2. 계획 담당 주제 인터뷰 시나리오 상세화 (질문 5개 세트 2종류)
3. 작업 표 분할 사례 정리 (게임용·실제 주제용 각각)
4. 평가 담당 채점 시나리오 (정답 하나/여럿/정성 평가 유형별)
5. 문서 담당 다듬기 규칙 적용 전후 예시
6. Solar Works 에이전트 파일 정의 형식 확정 ( agents-plan.md 기반 )
7. **스킬 파일 6종 실제 작성** (`_skills/`에 skl_interview~skl_polish 정본 생성)

---

## 10. 폴더 구조 최종 (스킬 포함)

```
agent_team/
├── README.md
├── MEMORY.md
├── 00_착수준비/
│   ├── memo.txt
│   ├── agents-plan.md
│   └── status.md
├── 10_주제정의/
│   ├── interview.md
│   ├── requirements.md
│   └── draft.md
├── 20_작업설계/
│   ├── tasks.md
│   └── interview-criteria.md
├── 30_실행/
│   ├── work/
│   │   ├── step-1/
│   │   ├── step-2/
│   │   └── step-3/
│   ├── review.md
│   └── skills/              ← 사업 스킬 저장 (선택)
├── 40_평가/
│   ├── cases.md
│   ├── score.md
│   └── eval-summary.md
├── 50_문서화/
│   ├── topic.html
│   ├── index.html
│   └── polish-rules.md
├── _templates/              ← 템플릿 정본 11개
│   ├── README.md
│   ├── tpl_memo.txt
│   ├── tpl_plan.md
│   ├── tpl_interview.md
│   ├── tpl_requirements.md
│   ├── tpl_draft.md
│   ├── tpl_tasks.md
│   ├── tpl_review.md
│   ├── tpl_cases.md
│   ├── tpl_score.md
│   ├── tpl_topic.html
│   └── tpl_index.html
└── _skills/                 ← ★ 스킬 정본 6종 (신규)
    ├── README.md
    ├── skl_interview.md
    ├── skl_plan.md
    ├── skl_tasksplit.md
    ├── skl_review.md
    ├── skl_score.md
    └── skl_polish.md
```

---

*이 설계서는 에이전트 파일 생성 전 폴더 구조·템플릿·스킬 정의를 확정한 문서입니다. 상세 템플릿 구성(실제 내용 채우기, 예시 작성)과 스킬 파일 실제 작성은 별도 상세 분석에서 진행합니다.*
