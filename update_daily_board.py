#!/usr/bin/env python3
"""skl_daily_board 기준 Day # 현황판(index.html) 갱신 프로그램.

동작:
1. Day #와 그날 입력(한일/막힌일/도움/결과물 링크)을 읽는다.
2. 내부 LLM API(OpenAI 호환 chat/completions)로 3~5번 섹션 내용을 만든다.
3. index.html의 해당 Day 블록과 '전체 누적' 항목을 교체하고, 새 날이면 Day6 블록을 추가한다.
4. 로컬 링크 존재 여부와 태그 짝을 확인하고, 외부 링크는 경고로 알려준다.

API 키는 코드/로그에 쓰지 않고 환경변수 또는 키 파일에서 읽는다.
  export LLM_API_KEY=...                                       (환경변수 방식)
  python3 update_daily_board.py --api-key-file /path/key.rtf   (파일 방식, RTF 지원)
  export LLM_BASE_URL=http://host/v1   (기본값 https://api.upstage.ai/v1, Upstage 호스팅)
  export LLM_MODEL=모델명              (필수: 표시 이름이 아니라 API에 등록된 ID)
"""

import argparse
import json
import os
import re
import stat
import sys
import urllib.error
import urllib.request
from datetime import date as Date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_INDEX = ROOT / "index.html"
DEFAULT_BASE_URL = "https://api.upstage.ai/v1"
SUPPORTED_DAYS = (2, 3, 4, 5, 6)
DEFAULT_DATES = {2: "2026-12-22", 3: "2026-12-23", 4: "2026-12-24", 5: "2026-12-28"}
STATUS_CLASS = {"완료": "done", "예정": "todo", "아직": "hold"}
SECTIONS = ("오늘", "한일", "막힌일", "도움이 필요한 것", "결과물 링크")


class UpdateError(Exception):
    pass


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Day # 입력을 내부 LLM으로 정리해 index.html 현황판을 갱신합니다."
    )
    parser.add_argument("--day", type=int, required=True, help="Day 번호 (2~6)")
    parser.add_argument("--date", help="날짜 YYYY-MM-DD (생략 시 입력에 적힌 날짜, 없으면 기존 날짜)")
    parser.add_argument("--content", help="입력 텍스트 경로 (생략 시 day{N}.txt, 없으면 day.txt, 없으면 표준입력)")
    parser.add_argument("--source", default=str(DEFAULT_INDEX), help="읽을 index.html 경로")
    parser.add_argument("--output", default=str(DEFAULT_INDEX), help="쓸 index.html 경로")
    parser.add_argument("--status", choices=tuple(STATUS_CLASS), help="상태 (생략 시 날짜로 판단)")
    parser.add_argument("--base-url", default=os.environ.get("LLM_BASE_URL", DEFAULT_BASE_URL), help="LLM API 기본 주소 (기본값: Upstage 호스팅)")
    parser.add_argument("--model", default=os.environ.get("LLM_MODEL", ""), help="API에 등록된 모델 ID (표시 이름 'Solar Mini 4.5'와 다를 수 있음)")
    parser.add_argument("--api-key-env", default="LLM_API_KEY")
    parser.add_argument("--api-key-file", default=os.environ.get("LLM_API_KEY_FILE", ""), help="API 키가 든 텍스트/RTF 파일 경로")
    parser.add_argument("--ask-key", action="store_true", help="실행할 때 API 키를 숨김 입력으로 받아요")
    parser.add_argument("--dry-run", action="store_true", help="LLM 호출만 하고 파일은 쓰지 않음")
    return parser.parse_args(argv)


def parse_input(text):
    """스킬 입력 형식(오늘/한일/막힌일/도움이 필요한 것/결과물 링크)을 읽는다."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    sections = {name: [] for name in SECTIONS}
    current = None

    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        matched = None
        for name in SECTIONS:
            if line.startswith(name + ":"):
                matched = name
                break
        if matched:
            current = matched
            value = line.split(":", 1)[1].strip()
            if value:
                sections[current].append(value)
            continue
        if current is not None:
            sections[current].append(line)

    today = " ".join(sections["오늘"]) or ""
    day_match = re.search(r"Day\s*(\d+)", today)
    day = int(day_match.group(1)) if day_match else None
    date_match = re.search(r"(\d{4}-\d{2}-\d{2})", today)
    day_date = date_match.group(1) if date_match else None

    tasks = []
    for line in sections["한일"]:
        cleaned = re.sub(r"^[-*•\u2022]\s*", "", line).strip()
        if cleaned and cleaned not in ("...", "–"):
            tasks.append(cleaned)

    def joined(name):
        return " ".join(sections[name]).strip()

    return {
        "day": day,
        "date": day_date,
        "tasks": tasks,
        "blockers": joined("막힌일") or "아직",
        "help": joined("도움이 필요한 것") or "아직",
        "links": joined("결과물 링크") or "아직",
    }


def resolve_content(path, day):
    if path:
        return Path(path).read_text(encoding="utf-8")
    for candidate in (ROOT / f"day{day}.txt", ROOT / "day.txt"):
        if candidate.exists():
            return candidate.read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    raise UpdateError(
        "입력 내용이 없습니다. --content 로 입력 파일을 주거나 표준입력으로 보내세요.\n"
        f"예: python3 update_daily_board.py --day {day} --content day{day}.txt"
    )


def build_prompt(day, day_date, data):
    tasks = "\n".join(f"- {t}" for t in data["tasks"]) or "- (입력에 없어 아직)"
    date_text = day_date or "날짜 미기재"
    prompt = """너는 강의 일별 현황판(index.html)의 문서 담당이다. 아래 입력만으로 Day __DAY__ (__DATE__) 섹션을 만들어라.
입력에 없는 내용을 추측해서 쓰지 말고, 비었거나 확인되지 않으면 '아직' 또는 '없음'으로 두어라.

[입력]
오늘: Day __DAY__ (__DATE__)
한일:
__TASKS__
막힌일: __BLOCKERS__
도움이 필요한 것: __HELP__
결과물 링크: __LINKS__

[작성 규칙]
- 3-1 진행한 일: 입력의 한일을 3~6개 불릿으로 요약한다. 세부가 없으면 확인된 범위만 쓴다.
- 3-2 핵심 숫자: 라벨/값 4개. 숫자/횟수/기준만 쓰고, '한일 수 4', '리허설 1회', '위키 후보 3개', '발표 5분 이내'처럼 셀 수 있는 값으로 쓴다. 네 번째는 5-2 후보가 0이면 '아직', 1~3이면 그 수를 쓴다. 링크 경로는 값으로 쓰지 않는다. 없으면 '아직'.
- 3-3 index 작성 방법: 제목은 반드시 "3-3 index 작성 방법"으로 쓰고, 문서 담당이 이 현황판을 어떤 기준으로 만들었는지 1문단.
- 3-4: 입력에 흐름/리허설/질의응답/마무리 같은 준비 흐름이 있으면 제목은 "3-4. 발표 준비 흐름"으로 하고, 3~4행 표로 채운다. 각 행은 단계, 확인 내용, 주의다. points는 비워 둔다. 없으면 null.
- 4-1 막힌 것: 없으면 ['없음'].
- 4-2 도움이 필요한 것: 없으면 ['아직'].
- 5-1 주제별 정리: 주제 3개(없으면 확인된 만큼)와 각 핵심 정리/상세 자료 경로.
- 5-2 위키 등록 후보: 3개로 채운다. '등록 대상 md'는 항상 '아직'이고, 실제 등록은 다음 단계에서 확정해요.
- 5-3 기타 참조: 실제 참조 파일. 확실하지 않으면 '아직'.
- 링크는 로컬 상대 경로만 쓴다. http/https 링크와 추측 경로는 쓰지 않는다.
- 전체 누적 문구는 짧게, Day __DAY__ 기준으로 요약한다.

[출력] 아래 키만 가진 JSON 객체 하나만 출력한다. 코드펜스와 설명 없이 JSON만 출력.
{
  "short_title": "Day 제목 (10자 내외)",
  "summary_31": ["...", "..."],
  "summary_32": [{"label": "...", "value": "..."} x 4],
  "summary_33_title": "3-3 제목",
  "summary_33_text": "1문단",
  "section_34": null 또는 {"title": "...", "caption": "...", "headers": ["..."], "rows": [["...", "..."]], "points": []},
  "blockers_41": ["..."],
  "blockers_42": ["..."],
  "preview_summary": "한 줄",
  "preview_blockers": "한 줄",
  "preview_links": "한 줄",
  "all": {"p31": "...", "p32": "...", "p33": "..."},
  "links_51": [{"topic": "...", "summary": "...", "sources": ["경로", "..."]} x 3],
  "links_52": [{"rank": 1, "topic": "...", "content": "...", "refs": ["경로", "..."]} x 3],
  "links_53": [{"file": "...", "link": "경로 또는 아직", "desc": "..."}],
  "all_links": {"p51": "...", "p52": "...", "p53": "..."}
}
"""
    return (
        prompt.replace("__DAY__", str(day))
        .replace("__DATE__", date_text)
        .replace("__TASKS__", tasks)
        .replace("__BLOCKERS__", data["blockers"])
        .replace("__HELP__", data["help"])
        .replace("__LINKS__", data["links"])
    )


def read_api_key_file(path):
    """키 파일(텍스트/RTF)에서 API 키 하나를 읽는다. 키 값은 절대 출력하지 않는다."""
    key_path = Path(path).expanduser()
    if not key_path.is_file():
        raise UpdateError(f"API 키 파일을 찾지 못했어요: {path}")
    if key_path.stat().st_mode & (stat.S_IRGRP | stat.S_IROTH):
        print(f"경고: {key_path}가 다른 사용자도 읽을 수 있어요. `chmod 600`을 권장해요.", file=sys.stderr)
    try:
        raw = key_path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise UpdateError(f"API 키 파일을 읽지 못했어요: {exc}") from exc

    candidates = re.findall(r"up_[A-Za-z0-9]{16,}", raw)
    if not candidates:
        for line in raw.splitlines():
            if re.search(r"api\s*key|secret|token|passw", line, re.I):
                found = re.findall(r"[A-Za-z0-9_-]{16,}", line)
                if found:
                    candidates = found
                    break
    unique = list(dict.fromkeys(candidates))
    if len(unique) == 1:
        return unique[0]
    if len(unique) > 1:
        raise UpdateError("API 키 파일에서 키를 여러 개 찾았어요. 키 하나만 있는 파일로 정리해 주세요.")
    raise UpdateError("API 키 파일에서 키를 찾지 못했어요. `up_...` 형태의 키가 들어 있는 파일을 지정해 주세요.")


def call_llm(prompt, base_url, model, api_key):
    if not model:
        raise UpdateError("LLM 모델 ID가 없습니다. --model 또는 LLM_MODEL에 API에 등록된 모델 ID를 넣으세요. 'Solar Mini 4.5'는 표시 이름일 수 있으니 AI 모델/모델 선택 화면의 정확한 ID를 확인하세요.")
    if not api_key:
        raise UpdateError(
            "LLM API 키가 없습니다. 환경변수 LLM_API_KEY를 설정하세요. 키는 코드나 로그에 남기지 않습니다."
        )
    url = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "너는 한국어 현황판 작성 보조다. 입력과 규칙만 따르고, JSON만 출력한다.",
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.2,
        "max_tokens": 4000,
    }
    request = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:500]
        raise UpdateError(f"LLM API 오류 HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise UpdateError(f"LLM API에 연결할 수 없습니다: {exc.reason}") from exc

    try:
        content = body["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise UpdateError("LLM 응답 형식이 예상과 다릅니다.") from exc
    return extract_json(content)


def extract_json(content):
    text = content.strip()
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\n?", "", text)
        text = re.sub(r"\n?```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise UpdateError(f"LLM 응답을 JSON으로 읽지 못했습니다: {exc}") from exc


def as_items(value, default=None):
    """객체/문자열 목록을 그대로 유지한다."""
    if value is None:
        return default if default is not None else []
    if isinstance(value, list):
        return [item for item in value if item not in ("", None)]
    if isinstance(value, dict):
        return [value]
    text = str(value).strip()
    return [text] if text else (default or [])


def as_text_list(value, default=None):
    items = as_items(value, default)
    return [item if isinstance(item, str) else json.dumps(item, ensure_ascii=False) for item in items]


def require_string(data, key):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise UpdateError(f"LLM 응답에 '{key}'가 없거나 비어 있습니다.")
    return value.strip()


def build_day_data(day, day_date, llm):
    if not isinstance(llm, dict):
        raise UpdateError("LLM 응답이 객체가 아닙니다.")

    summary_31 = as_text_list(llm.get("summary_31"))[:6]
    if not summary_31:
        raise UpdateError("LLM 응답의 summary_31이 비어 있습니다.")

    summary_32 = []
    for item in as_items(llm.get("summary_32"))[:4]:
        if not isinstance(item, dict):
            raise UpdateError("LLM 응답의 summary_32 항목은 객체여야 합니다.")
        summary_32.append(
            {
                "label": str(item.get("label", "")).strip() or "항목",
                "value": str(item.get("value", "")).strip() or "아직",
            }
        )
    if len(summary_32) != 4:
        raise UpdateError("LLM 응답의 summary_32는 4개 항목이어야 합니다.")

    section_34 = llm.get("section_34")
    if section_34 is not None and not isinstance(section_34, dict):
        raise UpdateError("LLM 응답의 section_34가 객체가 아니거나 null이어야 합니다.")

    links_51 = as_items(llm.get("links_51"))
    if not links_51:
        raise UpdateError("LLM 응답의 links_51이 비어 있습니다.")
    links_52 = as_items(llm.get("links_52"))
    if not links_52:
        raise UpdateError("LLM 응답의 links_52가 비어 있습니다.")

    short_title = re.sub(rf"^Day\s*{day}\s*", "", require_string(llm, "short_title")).strip() or f"Day {day}"

    return {
        "day": day,
        "date": day_date,
        "short_title": short_title,
        "summary_31": summary_31,
        "summary_32": summary_32,
        "summary_33_title": require_string(llm, "summary_33_title"),
        "summary_33_text": require_string(llm, "summary_33_text"),
        "section_34": section_34,
        "blockers_41": as_text_list(llm.get("blockers_41"), ["없음"]) or ["없음"],
        "blockers_42": as_text_list(llm.get("blockers_42"), ["아직"]) or ["아직"],
        "preview_summary": require_string(llm, "preview_summary")[:300],
        "preview_blockers": require_string(llm, "preview_blockers")[:300],
        "preview_links": require_string(llm, "preview_links")[:300],
        "all": llm.get("all") if isinstance(llm.get("all"), dict) else {},
        "links_51": links_51,
        "links_52": links_52,
        "links_53": as_items(llm.get("links_53")),
        "all_links": llm.get("all_links") if isinstance(llm.get("all_links"), dict) else {},
    }


def local_link(path, label=None):
    """존재하는 로컬 파일만 링크로 만든다. 외부/없는 경로는 None."""
    text = str(path or "").strip()
    if not text or text == "아직":
        return None
    if text.startswith(("http://", "https://", "#")):
        return None
    target = (ROOT / text).resolve()
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        return None
    if not target.is_file():
        return None
    name = label or Path(text).name
    return f'<a href="{escape(text, quote=True)}">{escape(name)}</a>'


def link_cell(paths):
    links = [link for link in (local_link(path) for path in as_text_list(paths)) if link]
    return ", ".join(links) if links else "<span class=\"pill hold\">아직</span>"


def ol(items):
    return "<ol>\n" + "\n".join(f"            <li>{escape(item)}</li>" for item in items) + "\n          </ol>"


def ul(items):
    return "<ul>\n" + "\n".join(f"            <li>{escape(item)}</li>" for item in items) + "\n          </ul>"


def ul_raw(items):
    """이미 안전한 HTML을 포함한 목록을 만들 때 쓴다."""
    return "<ul>\n" + "\n".join(f"            <li>{item}</li>" for item in items) + "\n          </ul>"


def numbers(items):
    cells = "\n".join(
        "            <div class=\"number\"><span class=\"label\">"
        + escape(item.get("label", ""))
        + "</span><span class=\"value\">"
        + escape(item.get("value", ""))
        + "</span></div>"
        for item in items
    )
    return '<div class="numbers">\n' + cells + "\n          </div>"


def table(caption, headers, rows, numeric_first=False):
    head = ""
    for index, header in enumerate(headers):
        klass = ' class="num"' if numeric_first and index == 0 else ""
        head += f'<th scope="col"{klass}>{escape(header)}</th>'
    body = ""
    for row in rows:
        cells = ""
        for index, cell in enumerate(row):
            klass = ' class="num"' if numeric_first and index == 0 else ""
            cells += f"<td{klass}>{cell}</td>"
        body += "              <tr>" + cells + "</tr>\n"
    return (
        '<div class="tablewrap">\n            <table>\n'
        + f"              <caption>{escape(caption)}</caption>\n"
        + "              <thead>\n"
        + f"                <tr>{head}</tr>\n"
        + "              </thead>\n"
        + f"              <tbody>\n{body}              </tbody>\n"
        + "            </table>\n          </div>"
    )


def build_summary_block(day, data):
    parts = [f'        <div id="day{day}Summary">']
    parts.append("          <h3>3-1. 진행한 일</h3>")
    parts.append(ol(data["summary_31"]))
    parts.append("")
    parts.append("          <h3>3-2. 핵심 숫자</h3>")
    parts.append(numbers(data["summary_32"]))
    parts.append("")
    parts.append(f"          <h3>{escape(data['summary_33_title'])}</h3>")
    parts.append(f"          <p>{escape(data['summary_33_text'])}</p>")

    section_34 = data.get("section_34")
    if section_34:
        parts.append("")
        parts.append(f"          <h3>{escape(section_34.get('title', '3-4. 방법'))}</h3>")
        if section_34.get("caption"):
            parts.append(f"          <p>{escape(section_34['caption'])}</p>")
        headers = section_34.get("headers") or ["항목", "내용"]
        rows = section_34.get("rows") or []
        parts.append(table(section_34.get("caption", "방법 · 내용"), headers, rows))
        points = as_text_list(section_34.get("points"))
        if points:
            parts.append("")
            parts.append(ul(points))

    parts.append("        </div>")
    return "\n".join(parts)


def build_blockers_block(day, data):
    blocker_items = data["blockers_41"] or ["없음"]
    help_items = data["blockers_42"] or ["아직"]
    return "\n".join(
        [
            f'        <div id="day{day}Blockers">',
            '          <div class="twocol">',
            '            <div class="box block">',
            "              <h3>4-1. 막힌 것</h3>",
            ul(blocker_items),
            "            </div>",
            '            <div class="box help">',
            "              <h3>4-2. 도움이 필요한 것</h3>",
            ul(help_items),
            '              <p class="note" style="margin: 10px 0 0;">자료에 없는 내용은 추측하지 않고 \'아직\'으로 두었어요.</p>',
            "            </div>",
            "          </div>",
            "        </div>",
        ]
    )


def build_links_block(day, data):
    parts = [f'        <div id="day{day}Links">']
    parts.append("          <h3>5-1. 1) 오늘 수업한 주제별 정리</h3>")
    parts.append("          <p>그날 다룬 주제와 핵심 정리, 상세 자료 링크예요.</p>")

    rows = []
    points = []
    for item in data["links_51"]:
        if not isinstance(item, dict):
            item = {"topic": str(item), "summary": "", "sources": []}
        rows.append(
            [
                f"<strong>{escape(item.get('topic', ''))}</strong>",
                escape(item.get("summary", "")),
                link_cell(item.get("sources", [])),
            ]
        )
        points.append(
            f"<strong>{escape(item.get('topic', ''))}:</strong> {escape(item.get('summary', ''))}"
        )
    parts.append(table("주제 · 핵심 정리 · 상세 자료", ["주제", "핵심 정리", "상세 자료"], rows))
    parts.append("")
    parts.append("          <p><strong>주제별 핵심 포인트</strong></p>")
    parts.append(ul_raw(points))

    parts.append("")
    parts.append("          <h3>5-2. 2) 위키 등록 대상 목록</h3>")
    parts.append("          <p>그날 내용 중 위키에 등록할 후보예요. 실제 위키 핵심 md는 아직 만들지 않아서 등록 대상 md는 '아직'으로 두었어요.</p>")
    wiki_rows = []
    for index, item in enumerate(data["links_52"]):
        if not isinstance(item, dict):
            item = {"topic": str(item), "content": "", "refs": []}
        refs = ", ".join(as_text_list(item.get("refs", []))) or "—"
        wiki_rows.append(
            [
                str(item.get("rank", index + 1)),
                f"<strong>{escape(item.get('topic', ''))}</strong>",
                escape(item.get("content", "")),
                escape(refs),
                "<span class=\"pill hold\">아직</span>",
            ]
        )
    parts.append(
        table(
            "위키 등록 후보 · 주제 · 내용 · 참조 데이터 · 등록 대상 md",
            ["순위", "주제", "내용", "참조 데이터", "등록 대상 md"],
            wiki_rows,
            numeric_first=True,
        )
    )
    parts.append('          <p class="note">위키 등록은 다음 단계에서 확정해요. 지금은 후보와 참조 자료만 정리했어요.</p>')

    parts.append("")
    parts.append("          <h3>5-3. 3) 기타 참조 정보</h3>")
    parts.append("          <p>이 밖에 참조할 파일은 다음과 같아요. 5번의 핵심 내용을 뒷받침하는 참조용 정보예요.</p>")
    ref_rows = []
    for item in data["links_53"]:
        if not isinstance(item, dict):
            item = {"file": str(item), "link": "아직", "desc": ""}
        ref_rows.append(
            [
                escape(item.get("file", "")),
                local_link(item.get("link"), label=item.get("file")) or "<span class=\"pill hold\">아직</span>",
                escape(item.get("desc", "")),
            ]
        )
    parts.append(table("기타 참조 파일 · 링크 · 내용", ["파일", "링크", "내용"], ref_rows))
    parts.append("        </div>")
    return "\n".join(parts)


def div_tag_span(html, div_id, start=0):
    """<div id="..."> 태그의 시작(공백 포함)과 끝(> 다음) 위치를 돌려준다."""
    marker = f'<div id="{div_id}"'
    pos = html.find(marker, start)
    if pos == -1:
        return -1, -1
    line_start = html.rfind("\n", 0, pos) + 1
    if html[line_start:pos].strip():
        line_start = pos
    end = html.find(">", pos) + 1
    return line_start, end


def replace_section(html, open_id, next_id, new_block):
    start, start_end = div_tag_span(html, open_id)
    if start == -1:
        raise UpdateError(f"index.html에서 <div id=\"{open_id}\">를 찾지 못했습니다.")
    next_start, _ = div_tag_span(html, next_id, start_end)
    if next_start == -1:
        raise UpdateError(f"index.html에서 다음 블록 <div id=\"{next_id}\">를 찾지 못했습니다.")
    close = html.rfind("</div>", start_end, next_start)
    if close == -1:
        raise UpdateError(f"index.html에서 <div id=\"{open_id}\">의 닫는 태그를 찾지 못했습니다.")
    return html[:start] + new_block + "\n\n        " + html[next_start:]


def insert_before(html, div_id, block):
    start, _ = div_tag_span(html, div_id)
    if start == -1:
        raise UpdateError(f"index.html에서 삽입 위치 <div id=\"{div_id}\">를 찾지 못했습니다.")
    return html[:start] + block + "\n\n        " + html[start:]


def ensure_day_blocks(html, day, summary, blockers, links):
    if day == 6:
        if 'id="day6Summary"' not in html:
            html = insert_before(html, "placeholderSummary", summary)
            html = insert_before(html, "placeholderBlockers", blockers)
            html = insert_before(html, "placeholderLinks", links)
        else:
            html = replace_section(html, "day6Summary", "placeholderSummary", summary)
            html = replace_section(html, "day6Blockers", "placeholderBlockers", blockers)
            html = replace_section(html, "day6Links", "placeholderLinks", links)
        return html

    def next_block(suffix):
        candidate = f"day{day + 1}{suffix}"
        return candidate if f'id="{candidate}"' in html else f"placeholder{suffix}"

    html = replace_section(html, f"day{day}Summary", next_block("Summary"), summary)
    html = replace_section(html, f"day{day}Blockers", next_block("Blockers"), blockers)
    html = replace_section(html, f"day{day}Links", next_block("Links"), links)
    return html


def js_preview_block(day, data, status):
    pill = STATUS_CLASS[status]
    label = {"완료": "완료", "예정": "예정", "아직": "아직"}[status]
    return (
        "      } else if (isDay"
        + str(day)
        + ") {\n"
        + "        dayHead.textContent = "
        + json.dumps(f"Day {day} ({data['date']}) — {data['short_title']}", ensure_ascii=False)
        + ";\n"
        + "        dayStatus.className = 'pill "
        + pill
        + "';\n"
        + "        dayStatus.textContent = '"
        + label
        + "';\n"
        + "        previewSummary.textContent = "
        + json.dumps(data["preview_summary"], ensure_ascii=False)
        + ";\n"
        + "        previewBlockers.textContent = "
        + json.dumps(data["preview_blockers"], ensure_ascii=False)
        + ";\n"
        + "        previewLinks.textContent = "
        + json.dumps(data["preview_links"], ensure_ascii=False)
        + ";\n"
    )


def patch_js(html, day, data, status, is_new_day):
    if is_new_day:
        if "var day6Summary" not in html:
            html = html.replace(
                "    var day5Links = document.getElementById('day5Links');",
                "    var day5Links = document.getElementById('day5Links');\n"
                "    var day6Summary = document.getElementById('day6Summary');\n"
                "    var day6Blockers = document.getElementById('day6Blockers');\n"
                "    var day6Links = document.getElementById('day6Links');",
                1,
            )
            html = html.replace(
                "      var isDay5 = day === 5;\n      var isAll = viewMode === 'all';",
                "      var isDay5 = day === 5;\n      var isDay6 = day === 6;\n      var isAll = viewMode === 'all';",
                1,
            )
            old_visibility = (
                "      day5Summary.hidden = !(isDay5 && !isAll);\n"
                "      placeholderSummary.hidden = isAll || (!isDay2 && !isDay3 && !isDay4 && !isDay5);\n"
                "      day2Blockers.hidden = !(isDay2 && !isAll);\n"
                "      day3Blockers.hidden = !(isDay3 && !isAll);\n"
                "      day4Blockers.hidden = !(isDay4 && !isAll);\n"
                "      day5Blockers.hidden = !(isDay5 && !isAll);\n"
                "      placeholderBlockers.hidden = isAll || (!isDay2 && !isDay3 && !isDay4 && !isDay5);\n"
                "      day2Links.hidden = !(isDay2 && !isAll);\n"
                "      day3Links.hidden = !(isDay3 && !isAll);\n"
                "      day4Links.hidden = !(isDay4 && !isAll);\n"
                "      day5Links.hidden = !(isDay5 && !isAll);\n"
                "      placeholderLinks.hidden = isAll || (!isDay2 && !isDay3 && !isDay4 && !isDay5);"
            )
            new_visibility = (
                "      day5Summary.hidden = !(isDay5 && !isAll);\n"
                "      day6Summary.hidden = !(isDay6 && !isAll);\n"
                "      placeholderSummary.hidden = isAll || isDay2 || isDay3 || isDay4 || isDay5 || isDay6;\n"
                "      day2Blockers.hidden = !(isDay2 && !isAll);\n"
                "      day3Blockers.hidden = !(isDay3 && !isAll);\n"
                "      day4Blockers.hidden = !(isDay4 && !isAll);\n"
                "      day5Blockers.hidden = !(isDay5 && !isAll);\n"
                "      day6Blockers.hidden = !(isDay6 && !isAll);\n"
                "      placeholderBlockers.hidden = isAll || isDay2 || isDay3 || isDay4 || isDay5 || isDay6;\n"
                "      day2Links.hidden = !(isDay2 && !isAll);\n"
                "      day3Links.hidden = !(isDay3 && !isAll);\n"
                "      day4Links.hidden = !(isDay4 && !isAll);\n"
                "      day5Links.hidden = !(isDay5 && !isAll);\n"
                "      day6Links.hidden = !(isDay6 && !isAll);\n"
                "      placeholderLinks.hidden = isAll || isDay2 || isDay3 || isDay4 || isDay5 || isDay6;"
            )
            if old_visibility not in html:
                raise UpdateError("JS의 Day5 표시 조건을 찾지 못했습니다.")
            html = html.replace(old_visibility, new_visibility, 1)
            branch = js_preview_block(day, data, status)
            if "      } else {\n        var dateLabel" not in html:
                raise UpdateError("JS의 기본 분기를 찾지 못했습니다.")
            html = html.replace("      } else {\n        var dateLabel", branch + "      } else {\n        var dateLabel", 1)
            html = html.replace(
                "var DAY_DATES = { 2: '2026-12-22', 3: '2026-12-23', 4: '2026-12-24', 5: '2026-12-28' };",
                "var DAY_DATES = { 2: '2026-12-22', 3: '2026-12-23', 4: '2026-12-24', 5: '2026-12-28', 6: '" + data["date"] + "' };",
                1,
            )
            html = html.replace("setDay(5, false);", "setDay(6, false);", 1)
        return html

    pattern = re.compile(r"      \} else if \(isDay" + str(day) + r"\) \{.*?\n      \} else \{", re.S)
    if not pattern.search(html):
        raise UpdateError(f"JS의 Day {day} 미리보기 분기를 찾지 못했습니다.")
    html = pattern.sub(js_preview_block(day, data, status) + "      } else {", html, count=1)

    match = re.search(r"var DAY_DATES = \{[^}]*\};", html)
    if match:
        entries = dict((int(key), value) for key, value in re.findall(r"(\d): '([^']*)'", match.group(0)))
        entries[day] = data["date"]
        rendered = ", ".join(f"{key}: '{value}'" for key, value in sorted(entries.items()))
        html = html.replace(match.group(0), "var DAY_DATES = { " + rendered + " };", 1)
    return html


def patch_chips(html, day, data):
    for number in range(2, 7):
        selected = number == day
        pressed = "true" if selected else "false"
        if number == day and data.get("date"):
            label = f"Day{number} ({data['date'][5:]})"
        elif number == 6:
            label = "Day6 (날짜 미기재)"
        else:
            label = f"Day{number} ({DEFAULT_DATES.get(number, '날짜 미기재')[5:]})"
        pattern = re.compile(
            r'<button type="button" class="day-chip" data-day="'
            + str(number)
            + r'" aria-pressed="[a-z]+">[^<]*</button>'
        )
        replacement = (
            '<button type="button" class="day-chip" data-day="'
            + str(number)
            + f'" aria-pressed="{pressed}">{label}</button>'
        )
        html, count = pattern.subn(replacement, html, count=1)
        if count != 1:
            raise UpdateError(f"날짜 칩 Day{number}를 찾지 못했습니다.")
    return html


def patch_hero(html, day, data):
    html = re.sub(r"지금은 Day \d 현황판을 갱신했어요\.", f"지금은 Day {day} 현황판을 갱신했어요.", html, count=1)
    html = re.sub(r"· \d{4}-\d{2}-\d{2} · Day \d 갱신", f"· {data['date']} · Day {day} 갱신", html, count=1)
    return html


def patch_roadmap(html, day, data, status):
    pattern = re.compile(r"<tr>\s*<td>Day " + str(day) + r" \(.*?</tr>", re.S)
    match = pattern.search(html)
    if not match:
        raise UpdateError(f"로드맵의 Day {day} 행을 찾지 못했습니다.")
    row = match.group(0)
    pill = f'<span class="pill {STATUS_CLASS[status]}">{status}</span>'
    new_row = re.sub(r'<span class="pill [a-z]+">[^<]*</span>', pill, row, count=1)
    label = re.search(r"<td>Day \d+ \([^)]*\) — ([^<]*)</td>", new_row, re.S)
    title = label.group(1).strip() if label else ""
    new_row = re.sub(
        r"<td>Day \d+ \([^)]*\) — [^<]*</td>",
        f"<td>Day {day} ({data['date']}) — {escape(title)}</td>",
        new_row,
        count=1,
    )
    return html[: match.start()] + new_row + html[match.end() :]


def patch_intro(html, day, data, statuses):
    done = [d for d in range(2, 7) if statuses.get(d) == "완료"]
    todo = [d for d in range(2, 7) if statuses.get(d) != "완료"]
    done_txt = "/".join(f"Day{d}" for d in done) or "없음"
    todo_txt = "/".join(f"Day{d}" for d in todo) or "없음"
    phrase = f"지금은 {done_txt} 완료, {todo_txt} 예정이에요."
    return re.sub(
        r"지금은 Day2/Day3/Day4가 완료이고, Day5는 예정이에요\.",
        phrase,
        html,
        count=1,
    )


def patch_note(html, day, data):
    if day == 6:
        return re.sub(
            r"Day 2~4는 교육 자료의 날짜 기준이고,.*?두었어요\.",
            f"Day 2~4는 교육 자료의 날짜 기준이고, Day 5는 2026-12-28이에요. Day 6은 {data['date']}이에요.",
            html,
            count=1,
        )
    return re.sub(r"Day \d는 [0-9-]+이에요", f"Day {day}는 {data['date']}이에요", html, count=1)


def patch_current_bullet(html, day, statuses):
    unset = [d for d in range(2, 7) if statuses.get(d) == "아직"]
    text = f"기본은 Day {day}"
    if unset:
        text += "이고, " + "/".join(f"Day{d}" for d in unset) + "은 '아직'"
    text += "이에요. 새 날을 만들면 누적돼요."
    return re.sub(
        r"<li><strong>현재</strong> — [^<]*</li>",
        f"<li><strong>현재</strong> — {text}</li>",
        html,
        count=1,
    )


def patch_previews(html, data):
    for element_id, text in (
        ("previewSummary", data["preview_summary"]),
        ("previewBlockers", data["preview_blockers"]),
        ("previewLinks", data["preview_links"]),
    ):
        pattern = re.compile(r'(<p id="' + element_id + r'">).*?(</p>)', re.S)
        html, count = pattern.subn(lambda m: m.group(1) + escape(text) + m.group(2), html, count=1)
        if count != 1:
            raise UpdateError(f"미리보기 #{element_id}를 찾지 못했습니다.")
    return html


def patch_all_previews(html, statuses):
    done = [d for d in range(2, 7) if statuses.get(d) == "완료"]
    todo = [d for d in range(2, 7) if statuses.get(d) != "완료"]
    left = "/".join(f"Day{d}" for d in done) or "없음"
    later = "/".join(f"Day{d}" for d in todo) or "없음"
    html = re.sub(
        r"previewSummary\.textContent = '[^']*';",
        "previewSummary.textContent = '전체 누적: " + left + " 완료, " + later + " 예정.';",
        html,
        count=1,
    )
    html = re.sub(
        r"previewBlockers\.textContent = '[^']*';",
        "previewBlockers.textContent = '전체 누적: 막힌 것은 각 날 자료를 확인하고, 예정은 아직이에요.';",
        html,
        count=1,
    )
    html = re.sub(
        r"previewLinks\.textContent = '[^']*';",
        "previewLinks.textContent = '전체 누적: 각 날의 5-1/5-2/5-3을 순서대로 봐요.';",
        html,
        count=1,
    )
    return html


def build_all_summary(day, data, status):
    pill = f'<span class="pill {STATUS_CLASS[status]}">{status}</span>'
    all_data = data.get("all") or {}
    p31 = all_data.get("p31") or " ".join(data["summary_31"][:2])
    p32_parts = [f"{item.get('label', '')} {item.get('value', '')}" for item in data["summary_32"]]
    p32 = all_data.get("p32") or " · ".join(p32_parts)
    p33 = all_data.get("p33") or data["summary_33_text"][:200]
    return (
        "            <details>\n"
        + f"              <summary>Day {day} ({data['date']}) — {escape(data['short_title'])} {pill}</summary>\n"
        + '              <div class="accordion-body">\n'
        + f"                <p><strong>3-1.</strong> {escape(p31)}</p>\n"
        + f"                <p><strong>3-2.</strong> {escape(p32)}</p>\n"
        + f"                <p><strong>3-3.</strong> {escape(p33)}</p>\n"
        + '              </div>\n'
        + "            </details>"
    )


def build_all_blockers(day, data, status):
    pill = f'<span class="pill {STATUS_CLASS[status]}">{status}</span>'
    blocker = escape(data["blockers_41"][0] if data["blockers_41"] else "없음")
    help_text = escape(" / ".join(data["blockers_42"][:2]) if data["blockers_42"] else "아직")
    return (
        "                <tr>\n"
        + f"                  <td>Day {day} ({data['date']})</td>\n"
        + f"                  <td>{blocker}</td>\n"
        + f"                  <td>{help_text}</td>\n"
        + f"                  <td>{pill}</td>\n"
        + f'                  <td><button type="button" class="day-select" data-day="{day}" data-switch="false">보기</button></td>\n'
        + "                </tr>"
    )


def build_all_links(day, data, status):
    pill = f'<span class="pill {STATUS_CLASS[status]}">{status}</span>'
    all_links = data.get("all_links") or {}
    return (
        "            <details>\n"
        + f"              <summary>Day {day} ({data['date']}) — {escape(data['short_title'])} {pill}</summary>\n"
        + '              <div class="accordion-body">\n'
        + f"                <p><strong>5-1.</strong> {escape(all_links.get('p51') or '주제별 정리.')}</p>\n"
        + f"                <p><strong>5-2.</strong> {escape(all_links.get('p52') or '위키 후보 3개(등록 md 아직).')}</p>\n"
        + f"                <p><strong>5-3.</strong> {escape(all_links.get('p53') or '참조 파일.')}</p>\n"
        + '              </div>\n'
        + "            </details>"
    )


def replace_details(html, container_id, day, new_details):
    start = html.find(f'<div id="{container_id}"')
    if start == -1:
        raise UpdateError(f"index.html에서 <div id=\"{container_id}\">를 찾지 못했습니다.")
    end = html.find("</section>", start)
    if end == -1:
        end = len(html)
    section = html[start:end]
    pattern = re.compile(
        r"<details>\s*<summary>\s*Day " + str(day) + r" \(.*?</summary>\s*<div class=\"accordion-body\">.*?</div>\s*</details>",
        re.S,
    )
    if not pattern.search(section):
        raise UpdateError(f"{container_id}의 Day {day} 항목을 찾지 못했습니다.")
    return html[:start] + pattern.sub(new_details, section, count=1) + html[end:]


def replace_row(html, container_id, day, new_row):
    start = html.find(f'<div id="{container_id}"')
    if start == -1:
        raise UpdateError(f"index.html에서 <div id=\"{container_id}\">를 찾지 못했습니다.")
    end = html.find("</section>", start)
    if end == -1:
        end = len(html)
    section = html[start:end]
    pattern = re.compile(r"<tr>\s*<td>Day " + str(day) + r" \(.*?</tr>", re.S)
    if not pattern.search(section):
        raise UpdateError(f"{container_id} 표의 Day {day} 행을 찾지 못했습니다.")
    return html[:start] + pattern.sub(new_row, section, count=1) + html[end:]


def verify_html(html):
    problems = []
    warnings = []
    for tag in ("div", "section", "table", "details", "ul", "ol"):
        opened = len(re.findall(r"<" + tag + r"[ >]", html))
        closed = len(re.findall(r"</" + tag + r">", html))
        if opened != closed:
            problems.append(f"<{tag}> 열림 {opened} / 닫힘 {closed}")
    external = re.findall(r'href="(https?://[^"]+)"', html)
    if external:
        warnings.append(f"기존 외부 링크 {len(external)}개는 그대로 유지돼요: " + ", ".join(external[:3]))
    missing = []
    for href in set(re.findall(r'href="([^"#][^"]*)"', html)):
        if href.startswith(("http://", "https://", "#")):
            continue
        clean = href.split("#")[0].split("?")[0]
        if not (ROOT / clean).exists():
            missing.append(href)
    if missing:
        problems.append("없는 로컬 링크: " + ", ".join(sorted(missing)[:5]))
    return problems, warnings


def main(argv=None):
    args = parse_args(argv)
    if args.day not in SUPPORTED_DAYS:
        raise UpdateError(f"Day {args.day}은 지원하지 않아요. 이 페이지의 구조는 Day2~Day6까지예요.")

    content = parse_input(resolve_content(args.content, args.day))
    if content["day"] is not None and content["day"] != args.day:
        raise UpdateError(f"입력의 Day{content['day']}와 --day {args.day}가 달라요.")
    day = args.day
    day_date = args.date or content["date"] or DEFAULT_DATES.get(day, "날짜 미기재")
    try:
        Date.fromisoformat(day_date)
    except ValueError as exc:
        raise UpdateError(f"날짜 형식이 올바르지 않아요: {day_date}") from exc

    if args.status:
        status = args.status
    else:
        today = Date.today()
        status = "완료" if Date.fromisoformat(day_date) <= today else "예정"

    source = Path(args.source)
    if not source.exists():
        raise UpdateError(f"index.html을 찾지 못했습니다: {source}")
    html = source.read_text(encoding="utf-8")

    llm_input = {
        "day": day,
        "date": day_date,
        "tasks": content["tasks"],
        "blockers": content["blockers"],
        "help": content["help"],
        "links": content["links"],
    }
    prompt = build_prompt(day, day_date, llm_input)
    if args.api_key_file:
        api_key = read_api_key_file(args.api_key_file)
    elif args.ask_key:
        import getpass

        api_key = getpass.getpass("LLM API key: ")
    else:
        api_key = os.environ.get(args.api_key_env, "")
    llm = call_llm(prompt, args.base_url, args.model, api_key)
    data = build_day_data(day, day_date, llm)

    is_new_day = f'id="day{day}Summary"' not in html
    summary, blockers, links = build_summary_block(day, data), build_blockers_block(day, data), build_links_block(day, data)
    html = ensure_day_blocks(html, day, summary, blockers, links)

    statuses = {2: "완료", 3: "완료", 4: "완료", 5: "예정", 6: "예정"}
    statuses[day] = status

    html = patch_js(html, day, data, status, is_new_day)
    html = patch_chips(html, day, data)
    html = patch_hero(html, day, data)
    html = patch_roadmap(html, day, data, status)
    html = patch_intro(html, day, data, statuses)
    html = patch_note(html, day, data)
    html = patch_current_bullet(html, day, statuses)
    html = patch_previews(html, data)
    html = patch_all_previews(html, statuses)

    html = replace_details(html, "allSummary", day, build_all_summary(day, data, status))
    html = replace_row(html, "allBlockers", day, build_all_blockers(day, data, status))
    html = replace_details(html, "allLinks", day, build_all_links(day, data, status))

    problems, warnings = verify_html(html)
    for warning in warnings:
        print(f"경고: {warning}", file=sys.stderr)
    if problems:
        raise UpdateError("검증에서 문제가 발견되어 쓰지 않았어요:\n- " + "\n- ".join(problems))

    if args.dry_run:
        print(f"[dry-run] Day {day} ({day_date}) / 상태 {status}")
        print(f"[dry-run] 3-1 {len(data['summary_31'])}개, 5-1 {len(data['links_51'])}개, 5-2 {len(data['links_52'])}개")
        return 0

    Path(args.output).write_text(html, encoding="utf-8")
    print(f"Day {day} ({day_date}) / 상태 {status} → {args.output}")
    print(
        f"3-1 {len(data['summary_31'])}개, 3-2 {len(data['summary_32'])}개, "
        f"5-1 {len(data['links_51'])}개, 5-2 {len(data['links_52'])}개, 5-3 {len(data['links_53'])}개"
    )
    print("검증: 태그 짝/로컬 링크 통과" + (" (외부 링크 경고 포함)" if warnings else ""))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except UpdateError as exc:
        print(f"오류: {exc}", file=sys.stderr)
        sys.exit(1)
