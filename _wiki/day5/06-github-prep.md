# Day 5 · GitHub에 올리고 발표 준비

**교육 내용**: GitHub 등록/연결, commit/push/pull, PR/revert/restore, Pages 공개 확인, 발표 준비
**출처**: 현황판 index.html Day 5 요약(3-1·3-2·3-4, 5-1~5-4)
**교육 일자**: 2026-12-28
**상태**: 절차 정리는 완료, 실제 GitHub 등록/push/pull/revert/restore는 아직

---

## IPVO 정리

### I - Input (입력)

| 구분 | 내용 |
|------|------|
| 작업 입력 | Day 5 입력: GitHub 등록/연결 확인, commit/push/pull 절차 정리, PR/revert/restore/Pages 준비 |
| 참조 | github-publish/SKILL.md, github-publish/gh.sh, agent_team/50_문서화/poc-design-v0.11.md, agent_team/_skills/skl_daily_board.md, agent_team/MEMORY.md |
| 도구 | GitHub, gh.sh(start/check/pages), git |

### P - Process (처리 절차)

| 단계 | 내용 |
|------|------|
| 1. 저장소 연결 | <code>gh.sh start</code> 또는 <code>git remote add origin</code>. 토큰은 <code>github-publish/.cred</code>에만 두고 원격 주소에 넣지 않음. <code>check</code>로 확인 |
| 2. 제외 파일 정리 | <code>.gitignore</code>에 올라가지 않아야 할 파일을 먼저 정리 |
| 3. commit/push | <code>git add -A</code> → <code>git commit</code> → <code>git push origin main</code>. push가 거절되면 pull 후 다시 push |
| 4. 충돌 처리 | CONFLICT가 나면 임의로 고치지 않고 두 내용을 보여 주고 사용자에게 확인 |
| 5. PR | PR(풀 리퀘스트)은 GitHub의 변경/리뷰/병합 흐름으로 확인. PB는 PR로 이해해 정리 |
| 6. revert/restore | <code>revert</code>는 이미 올린 기록을 취소하는 새 기록(지난 기록은 지우지 않음). <code>restore</code>는 아직 commit하지 않은 변경을 마지막 기록으로 복구. 새 파일(<code>??</code>)은 지우지 않고 확인 |
| 7. Pages/공개 | <code>gh.sh pages</code> 또는 Settings → Pages로 공개 주소 확인. 준비 중이면 1~2분 뒤 열린다고 안내 |

### P - Prompt (프롬프트)

Day 5에는 재사용할 프롬프트 없이, 위 작업 순서와 주의 규칙을 그대로 적용했어요.

### Validate (검증)

| 확인 | 기준 | 결과 |
|------|------|------|
| <code>.gitignore</code> | 제외 파일 정리 | 확인 |
| <code>git status</code> | 변경/무시 상태 확인 | 확인 |
| <code>gh.sh check</code> | 연결·토큰·제외 확인 | 확인 |
| <code>push</code> | main에 반영 | 실제 작업 0 (아직) |
| PR | 변경/리뷰/병합 흐름 확인 | 1 (정리) |
| Pages | 공개 주소 확인 | 1 (정리) |
| 실제 등록/push/pull/revert/restore | 실행 | 아직 |

---

## 5-1. 주제별 정리

| 주제 | 핵심 정리 | 상세 자료 |
|------|----------|----------|
| GitHub 등록/연결 | 저장소를 만들고 로컬 폴더와 연결, 토큰/제외 파일 관리, <code>check</code> 통과 확인 | [SKILL.md](../../github-publish/SKILL.md), [gh.sh](../../github-publish/gh.sh) |
| commit/push/pull | commit 후 push, 거절되면 pull 후 다시 push, pull 충돌은 확인 후 정리 | [poc-design-v0.11.md](../../agent_team/50_문서화/poc-design-v0.11.md) |
| PR/revert/restore/Pages | PR/리뷰/병합, revert는 이미 올린 기록 취소, restore는 미커밋 변경 복구, Pages 공개 주소 확인 | [skl_daily_board.md](../../agent_team/_skills/skl_daily_board.md), [MEMORY.md](../../agent_team/MEMORY.md) |

## 5-2. 위키 등록 후보

| 순위 | 주제 | 내용 | 참조 데이터 | 등록 대상 md |
|------|------|------|-------------|-------------|
| 1 | GitHub 등록/push/pull | 저장소 연결, 토큰/제외 파일, commit/push/pull/충돌 확인 | SKILL.md, gh.sh | 아직 |
| 2 | PR/revert/restore | PR/리뷰/병합, revert, restore, 새 파일 보존 규칙 | SKILL.md, MEMORY.md | 아직 |
| 3 | Pages/발표 준비 | Pages 공개 주소, 발표 자료/결과 링크 | poc-design-v0.11.md | 아직 |

## 5-3. 기타 참조 정보

| 파일 | 링크 | 내용 |
|------|------|------|
| GitHub 게시 스킬 | [SKILL.md](../../github-publish/SKILL.md) | 등록/토큰/check/push/pull/충돌/revert/restore/Pages 규칙 |
| 게시 도우미 | [gh.sh](../../github-publish/gh.sh) | start/check/pages/colleague 명령 |
| PoC 설계서 | [poc-design-v0.11.md](../../agent_team/50_문서화/poc-design-v0.11.md) | Day 5 GitHub/발표, 공개 주소, 요구 7 기준 |
| 현황판 업데이트 스킬 | [skl_daily_board.md](../../agent_team/_skills/skl_daily_board.md) | Day 5 현황판 갱신과 누적 구조 기준 |
| 진행 메모 | [MEMORY.md](../../agent_team/MEMORY.md) | 진행 상태와 이어하기 카드 |
| 에이전트 계획표 | [agents-plan.md](../../agent_team/00_착수준비/agents-plan.md) | 다섯 담당의 역할과 규칙 |

## 5-4. GitHub 링크

| 구분 | 주소 | 설명 |
|------|------|------|
| 저장소 | https://github.com/jklee1103/my-agent | Day 5에서 연결하고 push한 my-agent 저장소 |
| 공개 페이지 | https://jklee1103.github.io/my-agent/ | GitHub Pages로 공개된 현황판 주소 |
| 결과 화면 | https://jklee1103.github.io/my-agent/app/ | 결과 화면(앱) 주소 |

---

*이 문서는 현황판 index.html의 Day 5 기록과 입력 파일을 기준으로 정리한 참조용 문서예요. 확인되지 않은 내용은 '아직'으로 두었어요.*