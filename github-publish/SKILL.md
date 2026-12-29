---
name: github-publish
description: 지금 작업 폴더를 GitHub 저장소로 올리고(commit, push), 바뀐 내용을 받고(pull), 충돌을 정리하고, 이전 기록으로 복구하고, Pages 공개 주소를 만든다. "github-publish 스타일로", "GitHub에 올려 줘", "토큰 저장해 줘", "받아 줘", "공개 주소 만들어 줘", "기록 목록 보여 줘", "복구해 줘" 같은 요청에 쓴다.
---

# github-publish

지금 작업 폴더가 곧 GitHub 저장소다. 명령은 모두 작업 폴더에서 실행한다.

## 쓰는 도구

- `git` 명령과 `bash github-publish/gh.sh` 두 가지만 쓴다.
- `gh` 명령은 쓰지 않는다. 이 PC에는 `gh`가 없다. `gh`를 설치하라고 안내하지도 않는다.
- GitHub 커넥터는 조회만 되므로 쓰지 않는다.

## 토큰 규칙

- 토큰은 `github-publish/.cred` 파일 한 곳에만 둔다. `gh.sh`가 만들고 꺼내 쓴다. 이 폴더는 `.gitignore`에 있어 GitHub에 올라가지 않는다.
- `.cred` 파일을 열어 보거나 다른 곳에 복사하지 않는다. 토큰을 답변, 다른 파일, 원격 주소, 기록 메시지 어디에도 적지 않는다.
- git push와 pull은 저장된 토큰을 알아서 쓴다. 로그인 창을 띄우거나 키체인을 쓰는 명령은 실행하지 않는다.
- `gh.sh`가 "토큰을 다시 저장해야 합니다"라고 하면 멈추고 그 말만 전한다.

## 답하는 방식

- 첫 줄에 결과를 한 문장으로 쓴다.
- 그다음에 실행한 일을 한 줄씩 쓴다. 용어는 처음 나올 때 괄호로 풀이한다.
  - commit: 변경 사항을 모아 기록해 둔 메모장
  - push: 내 폴더의 기록을 GitHub 저장소로 올린다
  - pull: GitHub 저장소의 바뀐 내용을 내 폴더로 받는다
  - 충돌: 같은 줄을 두 사람이 다르게 고쳐서 git이 고르지 못한 상태
- 명령이 실패하면 같은 명령을 세 번 넘게 되풀이하지 않는다. 실패한 이유를 한 줄로 알린다.

## 1. 토큰 저장

사용자가 토큰(`ghp_`로 시작)을 주면 아래 한 줄을 실행한다. `<토큰>`만 바꾼다.

```
bash github-publish/gh.sh save-token <토큰>
```

- "내 GitHub 계정: 이름" 한 줄이 나오면 그 줄만 보여 준다. 토큰은 다시 적지 않는다.
- 저장된 계정을 확인할 때는 `bash github-publish/gh.sh whoami` 를 쓴다.
- 다른 말이 나오면 그 말을 그대로 전하고 멈춘다.

## 2. 첫 업로드

1. `bash github-publish/gh.sh start` 를 실행한다. 저장소 이름은 폴더 이름과 같다. 저장소가 없으면 공개로 만들고 이 폴더를 그 저장소에 잇는다.
2. `README.md`가 없으면 만든다. 첫 줄은 `# 폴더 이름`, 한 줄 띄우고 이 폴더가 무엇인지 한 문장을 적는다.
3. `git add -A` 다음 `git status --short` 로 올라갈 파일 목록을 사용자에게 보여 준다. 저장소가 공개라서 누구나 볼 수 있다고 알리고, 빼고 싶은 파일이 있는지 묻는다. 여기서 멈추고 답을 기다린다.
4. 빼 달라는 파일은 `.gitignore`에 한 줄씩 더하고 `git rm --cached -r <파일>` 로 목록에서 뺀 뒤 `git add .gitignore` 를 실행한다. 파일 자체는 지우지 않는다.
5. `bash github-publish/gh.sh check` 를 실행한다. "걸림"이 나오면 올리지 말고 나온 파일 이름만 알린다.
6. `git commit -m "첫 업로드"` 다음 `git push -u origin main` 을 실행한다.
7. 저장소 주소 `https://github.com/계정/저장소` 와 올린 파일 목록을 알린다.

push가 "rejected"로 거절되면 저장소에 이미 다른 기록이 있는 것이다. `git pull origin main --allow-unrelated-histories --no-edit` 을 실행한 뒤 다시 push한다.

## 3. 수정 후 업로드

1. `git status --short` 로 바뀐 파일을 본다. 바뀐 것이 없으면 "올릴 변경이 없습니다"라고 알린다. 사용자가 올릴 파일 목록을 먼저 보여 달라고 했으면 목록을 보여 주고 멈춰서 답을 기다린다.
2. `git add -A` 다음 `bash github-publish/gh.sh check` 를 실행한다. "걸림"이 나오면 올리지 않는다.
3. `git commit -m "<무엇을 고쳤는지 한국어 한 줄>"`
4. `git push origin main`
5. push가 "rejected"로 거절되면 GitHub 저장소에 내가 아직 받지 않은 기록이 있는 것이다. 4절(pull)을 한다. pull이 충돌 없이 끝나면 다시 push한다. "CONFLICT"가 나오면 push하지 말고 5절로 간다.
6. 기록 메시지와 올린 파일을 알린다.

## 4. pull

1. 기록하지 않은 변경이 있으면(`git status --short`에 줄이 있으면) 먼저 3절의 2~3번으로 commit한다.
2. `git pull origin main --no-edit`
3. "CONFLICT"가 나오면 5절로 간다.
4. `git log -3 --pretty=format:'%h | %an | %s'` 로 받은 기록을 확인하고, 누가(가운데 값) 무엇을 바꿨는지 알린다.

## 5. 충돌 정리

pull에서 "CONFLICT"가 나오면 같은 줄을 양쪽에서 다르게 고친 것이다.

1. `git status --short` 에서 `UU`로 시작하는 파일이 충돌한 파일이다.
2. 그 파일을 열면 `<<<<<<<` 와 `=======` 사이가 내 폴더의 내용, `=======` 와 `>>>>>>>` 사이가 GitHub 저장소의 내용이다.
3. 두 내용을 사용자에게 나란히 보여 주고 "내 것, 저장소 것, 둘 다 가운데 무엇을 남길까요?"라고 묻는다. 여기서 멈추고 답을 기다린다. 스스로 고르지 않는다.
4. 답대로 파일을 고친다. `<<<<<<<`, `=======`, `>>>>>>>` 가 든 줄은 모두 지운다.
5. `git add <파일>` 다음 `git commit -m "충돌 정리: <남긴 쪽>"` 다음 `git push origin main`
6. 어느 쪽을 남겼는지와 올린 것을 알린다.

## 6. 공개 주소 (Pages)

1. 기록하지 않은 변경이 있으면 3절로 먼저 올린다.
2. `bash github-publish/gh.sh pages`
3. 나온 공개 주소를 알린다. "준비 중"이면 1~2분 뒤에 열린다고 알린다.
4. 그 뒤로는 push할 때마다 공개 주소의 화면도 1~2분 안에 바뀐다.

## 7. 기록 목록

`git log --date=format:'%m/%d %H:%M' --pretty=format:'%h | %ad | %an | %s' -15` 를 실행해 표로 보여 준다. 열은 번호(맨 위가 1), 기록 이름(앞의 영문 · 숫자 7자), 시각, 누가, 메시지다. 맨 위가 가장 최근 기록이다.

## 8. 복구 A: 아직 commit하지 않은 변경을 버린다

복구 요청을 받으면 먼저 `git status --short` 를 실행한다. 줄이 하나라도 나오면(아직 commit하지 않은 변경이 있으면) 이 절을 쓴다. 아무 줄도 없으면 9절을 쓴다.

1. 바뀐 파일 목록을 보여 준다.
2. `M`이 붙은 파일(고친 파일)은 `git restore --staged --worktree <파일>` 로 마지막 기록의 내용으로 복구한다.
3. `??`로 시작하는 파일(새로 생긴 파일)은 지우지 않는다. 이름만 알리고 지울지 묻는다.
4. 복구한 파일을 알린다.

## 9. 복구 B: 이미 올린 기록을 취소한다

복구 요청을 받았는데 `git status --short` 에 아무 줄도 없을 때(이미 commit했을 때) 쓴다.

1. `git log --oneline -3` 으로 취소할 기록(맨 위)을 사용자에게 보여 준다.
2. `git revert --no-edit HEAD` 를 실행한다. 맨 위 기록이 바꾼 내용을 거꾸로 적용한 새 기록이 생긴다. 지난 기록은 지워지지 않는다. 맨 위 기록이 "Merge"로 시작하면 `git revert --no-edit -m 1 HEAD` 를 쓴다.
3. `git push origin main`
4. 취소한 기록과 새로 생긴 기록을 알린다. 공개 주소가 있으면 1~2분 뒤에 화면도 복구된다고 알린다.

더 앞의 기록으로 가려면 취소할 기록마다 최근 것부터 `git revert --no-edit <기록 이름>` 을 실행한다.

## 10. 연습: 동료가 고친 상황

수업 연습용이다. 사용자가 "동료가 고친 상황"이나 "충돌 연습 준비"를 요청할 때만 쓴다.

- pull 연습: `bash github-publish/gh.sh colleague add` (동료가 GitHub의 README.md 맨 아래에 한 줄을 더한다)
- 충돌 연습: `bash github-publish/gh.sh colleague edit` (동료가 GitHub의 README.md 첫 줄 제목을 고친다)

실행한 뒤에는 "동료가 GitHub에 있는 README.md를 고쳤습니다. 내 폴더는 아직 그대로입니다"라고만 알린다. pull은 사용자가 요청할 때 한다.

## API가 막힐 때

`gh.sh start` 나 `gh.sh pages` 가 같은 이유로 두 번 실패하면 더 부르지 않고 웹으로 안내한다. git 명령은 그대로 쓴다.

- 저장소: "github.com 오른쪽 위 + → New repository에서 이름을 폴더 이름으로, Public으로 두고 나머지는 그대로 둔 채 Create repository를 눌러 주세요. 다 되면 알려 주세요." 그 뒤 `git remote add origin https://github.com/계정/저장소.git` 로 잇는다.
- Pages: "저장소의 Settings → Pages에서 Branch를 main, 폴더를 / (root)로 고르고 Save를 눌러 주세요. 잠시 뒤 같은 화면 위쪽에 주소가 나옵니다."

## 하지 말 것

- `git push --force`, `git reset --hard`, `git clean`, `git rebase` 는 쓰지 않는다. 기록이나 파일이 사라질 수 있다.
- 저장소를 지우지 않는다. 다른 사람의 저장소에 올리지 않는다.
- 사용자가 빼 달라고 한 파일과 `.gitignore`에 적힌 파일은 올리지 않는다.
- 사용자의 파일을 지우지 않는다.
