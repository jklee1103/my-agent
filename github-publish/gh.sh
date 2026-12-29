#!/usr/bin/env bash
# github-publish 도우미: GitHub API를 부르는 일만 맡는다. git, curl, sed, awk만 쓴다.
# 토큰은 이 스킬 폴더 안의 .cred 파일(git credential-store 형식)에만 두고 화면에 찍지 않는다.
# 에이전트 앱의 셸은 작업 폴더 밖(홈 폴더, 임시 폴더, 키체인)에 쓰지 못할 수 있어서 임시 파일도 이 폴더 안에 만든다.
# 이 폴더(github-publish/)는 start가 .gitignore에 적으므로 GitHub에 올라가지 않는다.
#
# 사용: bash github-publish/gh.sh <명령>
#   save-token <토큰>    토큰이 맞는지 확인하고 github-publish/.cred 에 넣는다
#   whoami               저장된 토큰의 계정 이름을 보여 준다
#   start [저장소 이름]  저장소가 없으면 공개로 만들고 이 폴더를 그 저장소에 잇는다 (기본 이름: 폴더 이름)
#   check                업로드 전 검사: 올라갈 파일 가운데 토큰이나 키가 든 파일 이름을 찾는다
#   pages                Pages를 켜고 공개 주소를 보여 준다
#   colleague add|edit   연습용: 동료가 GitHub에서 README.md를 고친 상황을 만든다
set -u
API="https://api.github.com"
export GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=false
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
CRED="$SKILL_DIR/.cred"
TMPD="$SKILL_DIR/.tmp"
trap 'rm -rf "$TMPD"' EXIT
tmpf() { mkdir -p "$TMPD" || die "임시 파일을 만들지 못했습니다."; printf '%s/%s.%s' "$TMPD" "$1" "$$"; }

say() { printf '%s\n' "$*"; }
die() { printf '%s\n' "$*" >&2; exit 1; }

# 저장된 토큰: 먼저 이 폴더의 .cred, 없으면 PC의 git 자격 증명 저장소(터미널에서 직접 쓸 때)
cred_file() { [ -f "$CRED" ] && printf 'protocol=https\nhost=github.com\n\n' | git credential-store --file "$CRED" get 2>/dev/null; }
cred_sys() { printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null; }
stored_token() {
  local t
  t="$(cred_file | tr -d '\r' | sed -n 's/^password=//p' | head -1)"
  [ -n "$t" ] || t="$(cred_sys | tr -d '\r' | sed -n 's/^password=//p' | head -1)"
  printf '%s' "$t"
}
# 이 폴더의 git 명령(push, pull)이 .cred 만 쓰게 한다. 다른 도우미(키체인, 로그인 창)는 부르지 않는다.
use_cred() { git config --local --replace-all credential.helper "" && git config --local --add credential.helper "store --file='$CRED'"; }

# api <METHOD> <경로> [JSON 본문]  →  응답 본문은 $BODY 파일, 머리말은 $HDR 파일, 상태 코드는 $CODE
api() {
  local method="$1" path="$2" data="${3:-}"
  BODY="$(tmpf body)"; HDR="$(tmpf hdr)"; : > "$BODY"; : > "$HDR"
  if [ -n "$data" ]; then
    CODE=$(curl -sS -o "$BODY" -D "$HDR" -w '%{http_code}' -X "$method" \
      -H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json" \
      -H "X-GitHub-Api-Version: 2022-11-28" -d "$data" "$API$path" 2>/dev/null) || CODE=000
  else
    CODE=$(curl -sS -o "$BODY" -D "$HDR" -w '%{http_code}' -X "$method" \
      -H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json" \
      -H "X-GitHub-Api-Version: 2022-11-28" "$API$path" 2>/dev/null) || CODE=000
  fi
}
# 응답 맨 바깥의 글자 값과 숫자 값을 꺼낸다 (GitHub는 맨 바깥 항목을 공백 두 개로 들여 쓴다)
field() { sed -n "s/^  \"$1\": \"\(.*\)\",\{0,1\}\$/\1/p" "$BODY" | head -1; }
number() { sed -n "s/^  \"$1\": \([0-9][0-9]*\),\{0,1\}\$/\1/p" "$BODY" | head -1; }

need_token() {
  TOKEN="$(stored_token)"
  [ -n "$TOKEN" ] || die "토큰이 저장돼 있지 않습니다. 토큰을 다시 저장해야 합니다."
}

who() {
  api GET /user
  case "$CODE" in
    200) LOGIN="$(field login)"; USERID="$(number id)" ;;
    401) die "토큰이 맞지 않거나 기간이 끝났습니다. 토큰을 다시 저장해야 합니다." ;;
    *)   die "GitHub에 연결하지 못했습니다(응답 $CODE). 인터넷 연결을 확인해 주세요." ;;
  esac
  [ -n "$LOGIN" ] || die "계정 이름을 읽지 못했습니다."
}

# origin 주소에서 계정과 저장소 이름을 읽는다
remote_repo() {
  local url
  url="$(git remote get-url origin 2>/dev/null)" || die "이 폴더는 아직 저장소에 이어져 있지 않습니다. 먼저 첫 업로드를 합니다."
  url="${url%.git}"
  REPO="${url##*/}"; url="${url%/*}"; OWNER="${url##*/}"
}

cmd_save_token() {
  local t="${1:-}"
  [ -n "$t" ] || die "사용: bash github-publish/gh.sh save-token <토큰>"
  TOKEN="$t"; api GET /user
  case "$CODE" in
    200) ;;
    401) die "토큰이 맞지 않습니다. 토큰을 다시 확인해 주세요. (저장하지 않았습니다)" ;;
    *)   die "GitHub에 연결하지 못했습니다(응답 $CODE). 인터넷 연결을 확인해 주세요. (저장하지 않았습니다)" ;;
  esac
  LOGIN="$(field login)"
  [ -n "$LOGIN" ] || die "계정 이름을 읽지 못했습니다. (저장하지 않았습니다)"
  # classic 토큰이면 권한 목록이 머리말에 온다. repo가 없으면 저장소를 만들 수 없다.
  local scopes
  scopes="$(grep -i '^x-oauth-scopes:' "$HDR" | tr -d '\r' | sed 's/^[^:]*: *//')"
  if grep -qi '^x-oauth-scopes:' "$HDR" && ! printf '%s' ",$scopes," | tr -d ' ' | grep -q ',repo,'; then
    die "토큰에 repo 권한이 없습니다. 토큰을 지우고 repo에 체크해서 다시 발급해 주세요. (저장하지 않았습니다)"
  fi
  ( umask 077; : > "$CRED" ) 2>/dev/null || die "토큰을 저장하지 못했습니다. github-publish 폴더에 파일을 만들 수 없습니다."
  printf 'protocol=https\nhost=github.com\nusername=%s\npassword=%s\n\n' "$LOGIN" "$t" | git credential-store --file "$CRED" store
  local back
  back="$(cred_file | tr -d '\r' | sed -n 's/^password=//p' | head -1)"
  [ "$back" = "$t" ] || die "토큰을 저장하지 못했습니다."
  if git rev-parse --git-dir >/dev/null 2>&1; then use_cred; fi
  say "내 GitHub 계정: $LOGIN"
}

cmd_whoami() { need_token; who; say "내 GitHub 계정: $LOGIN"; }

cmd_start() {
  need_token; who
  local name="${1:-$(basename "$PWD")}"
  case "$name" in
    ""|*[!A-Za-z0-9._-]*) die "저장소 이름은 영어, 숫자, -, _ 로만 짓습니다. 예: bash github-publish/gh.sh start hello" ;;
  esac
  api GET "/repos/$LOGIN/$name"
  case "$CODE" in
    200) say "저장소가 이미 있습니다: https://github.com/$LOGIN/$name" ;;
    404)
      api POST /user/repos "{\"name\":\"$name\",\"private\":false}"
      [ "$CODE" = 201 ] || die "저장소를 만들지 못했습니다(응답 $CODE)."
      say "저장소를 만들었습니다(공개): https://github.com/$LOGIN/$name" ;;
    *) die "저장소를 확인하지 못했습니다(응답 $CODE)." ;;
  esac
  [ -d .git ] || git init -q
  if git rev-parse --verify -q HEAD >/dev/null 2>&1; then
    git branch -M main
  else
    git symbolic-ref HEAD refs/heads/main
  fi
  git config user.name "$LOGIN"
  git config user.email "${USERID}+${LOGIN}@users.noreply.github.com"
  git config pull.rebase false
  if [ -f "$CRED" ]; then use_cred; fi
  git config core.quotepath false
  touch .gitignore
  local p
  for p in "github-publish/" ".env" "*.mp4" "*.mov" ".DS_Store"; do
    grep -qxF "$p" .gitignore || printf '%s\n' "$p" >> .gitignore
  done
  if git remote get-url origin >/dev/null 2>&1; then
    git remote set-url origin "https://github.com/$LOGIN/$name.git"
  else
    git remote add origin "https://github.com/$LOGIN/$name.git"
  fi
  say "이 폴더를 저장소에 이었습니다. 올리지 않는 파일은 .gitignore에 적었습니다."
}

cmd_check() {
  git rev-parse --git-dir >/dev/null 2>&1 || die "이 폴더는 아직 저장소에 이어져 있지 않습니다. 먼저 첫 업로드를 합니다."
  local bad=0 list t
  touch .gitignore; grep -qxF "github-publish/" .gitignore || printf '%s\n' "github-publish/" >> .gitignore
  if git ls-files --error-unmatch github-publish >/dev/null 2>&1; then git rm -r -q --cached github-publish >/dev/null 2>&1; fi
  t="$(stored_token)"
  if [ -n "$t" ] && git remote -v | grep -qF "$t"; then
    say "걸림: 원격 주소에 토큰이 들어 있습니다."; bad=1
  fi
  # 올라갈 파일(.gitignore에 적힌 것은 빠진다)에서 키와 토큰 모양을 찾는다. 파일 이름만 보여 준다.
  list="$(git ls-files -co --exclude-standard -z | xargs -0 grep -IlE 'up_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(^|[^A-Za-z0-9_-])sk-[A-Za-z0-9]{20,}' 2>/dev/null)"
  if [ -n "$list" ]; then
    say "걸림: 키나 토큰으로 보이는 글자가 든 파일입니다. 올리지 않습니다."; say "$list"; bad=1
  fi
  if [ "$bad" = 0 ]; then say "검사 통과: 올라갈 파일에 토큰과 키가 없습니다."; fi
  return "$bad"
}

cmd_pages() {
  need_token; remote_repo
  local first=0 url status
  api GET "/repos/$OWNER/$REPO/pages"
  if [ "$CODE" = 404 ]; then
    api POST "/repos/$OWNER/$REPO/pages" '{"source":{"branch":"main","path":"/"}}'
    case "$CODE" in
      201) first=1 ;;
      409) ;;
      *) die "Pages를 켜지 못했습니다(응답 $CODE). 저장소에 올린 파일이 있는지, 저장소가 공개인지 확인합니다." ;;
    esac
    api GET "/repos/$OWNER/$REPO/pages"
  fi
  [ "$CODE" = 200 ] || die "공개 주소를 읽지 못했습니다(응답 $CODE)."
  url="$(field html_url)"; status="$(field status)"
  say "공개 주소: $url"
  case "$status" in
    built) say "게시 상태: 열립니다" ;;
    *)     say "게시 상태: 준비 중입니다. 1~2분 뒤에 주소를 엽니다." ;;
  esac
  if [ "$first" = 1 ]; then say "Pages를 처음 켰습니다."; fi
}

cmd_colleague() {
  local mode="${1:-add}" url tmp msg
  url="$(git remote get-url origin 2>/dev/null)" || die "이 폴더는 아직 저장소에 이어져 있지 않습니다. 먼저 첫 업로드를 합니다."
  need_token
  tmp="$TMPD/colleague.$$"; rm -rf "$tmp"; mkdir -p "$tmp" || die "임시 폴더를 만들지 못했습니다."
  git -c credential.helper= -c "credential.helper=store --file='$CRED'" clone -q "$url" "$tmp/c" || die "저장소를 받지 못했습니다."
  [ -f "$tmp/c/README.md" ] || die "저장소에 README.md가 없습니다. 먼저 첫 업로드를 합니다."
  case "$mode" in
    add)
      printf '\n동료 이도윤이 GitHub에서 이 줄을 더했습니다.\n' >> "$tmp/c/README.md"
      msg="동료: README에 한 줄 추가" ;;
    edit)
      awk 'NR==1{print "# 동료 이도윤이 고친 제목"; next} {print}' "$tmp/c/README.md" > "$tmp/c/README.new" \
        && mv "$tmp/c/README.new" "$tmp/c/README.md"
      msg="동료: README 제목 수정" ;;
    *) die "사용: bash github-publish/gh.sh colleague add 또는 colleague edit" ;;
  esac
  git -C "$tmp/c" -c user.name="동료 이도윤" -c user.email="colleague@users.noreply.github.com" commit -qam "$msg" \
    || die "동료의 기록을 만들지 못했습니다."
  git -C "$tmp/c" -c credential.helper= -c "credential.helper=store --file='$CRED'" push -q origin HEAD:main || die "동료의 기록을 올리지 못했습니다."
  say "동료가 GitHub에 있는 README.md를 고쳤습니다. 내 폴더는 아직 그대로입니다."
  say "동료의 기록: $msg"
}

cmd="${1:-}"; [ $# -gt 0 ] && shift
case "$cmd" in
  save-token) cmd_save_token "$@" ;;
  whoami)     cmd_whoami ;;
  start)      cmd_start "$@" ;;
  check)      cmd_check ;;
  pages)      cmd_pages ;;
  colleague)  cmd_colleague "$@" ;;
  *) die "사용: bash github-publish/gh.sh save-token <토큰> | whoami | start [저장소 이름] | check | pages | colleague add|edit" ;;
esac
