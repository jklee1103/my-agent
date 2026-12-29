#!/usr/bin/env python3
"""테스트용 가짜 LLM 서버. /v1/chat/completions에 고정 JSON을 돌려준다."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

RESPONSE = {
    "short_title": "발표와 마무리 확인",
    "summary_31": [
        "발표 자료를 최종 확인했어요.",
        "리허설 1회를 진행했어요.",
        "질의응답 대응을 정리했어요.",
    ],
    "summary_32": [
        {"label": "발표", "value": "1"},
        {"label": "리허설", "value": "1"},
        {"label": "질의응답", "value": "5"},
        {"label": "수정", "value": "0"},
    ],
    "summary_33_title": "3-3. index 작성 방법",
    "summary_33_text": "Day 6은 발표 내용으로 3-1/3-2를 채우고, 5-1/5-2/5-3에 실제 자료만 연결하는 방식으로 갱신했어요.",
    "section_34": {
        "title": "3-4. 발표 준비 흐름",
        "caption": "발표 준비 단계와 확인 사항이에요.",
        "headers": ["단계", "확인 내용", "주의"],
        "rows": [
            ["리허설", "발표 흐름 확인", "시간 초과는 조정해요"],
            ["질의응답", "예상 질문 정리", "모르는 것은 확인 후 답해요"],
            ["마무리", "결과 링크 정리", "링크는 실제 파일만"],
        ],
        "points": ["리허설은 1회 이상 해요.", "발표 후 다음 주 일정을 확인해요."],
    },
    "blockers_41": ["없음"],
    "blockers_42": ["발표 자료 최종 검토는 아직"],
    "preview_summary": "Day 6 (12-29): 발표 자료 최종 확인, 리허설 1회, 질의응답 정리.",
    "preview_blockers": "막힘 없음. 발표 자료 최종 검토는 아직.",
    "preview_links": "5-1 발표/리허설/질의응답 3개, 5-2 위키 후보 3개(등록 md 아직), 5-3 참조 링크.",
    "all": {
        "p31": "발표 자료 최종 확인, 리허설 1회, 질의응답 정리.",
        "p32": "발표 1 · 리허설 1 · 질의응답 5 · 수정 0.",
        "p33": "발표 내용으로 3-1/3-2를 채우고 5-1/5-2/5-3에 실제 자료만 연결했어요.",
    },
    "links_51": [
        {"topic": "발표 자료 최종 확인", "summary": "발표 흐름과 슬라이드 순서를 확인했어요.", "sources": ["talk/roadmap.html"]},
        {"topic": "리허설 1회", "summary": "발표 시간을 재며 흐름을 점검했어요.", "sources": []},
        {"topic": "질의응답 대응", "summary": "예상 질문과 답을 정리했어요.", "sources": []},
    ],
    "links_52": [
        {"rank": 1, "topic": "발표 자료", "content": "최종 발표 자료와 리허설 기록", "refs": ["talk/roadmap.html"]},
        {"rank": 2, "topic": "질의응답 정리", "content": "예상 질문과 답변", "refs": []},
        {"rank": 3, "topic": "마무리 체크", "content": "결과 링크와 다음 일정", "refs": []},
    ],
    "links_53": [
        {"file": "발표 로드맵", "link": "talk/roadmap.html", "desc": "발표 순서와 준비 항목이에요."},
        {"file": "현황판 업데이트 스킬", "link": "agent_team/_skills/skl_daily_board.md", "desc": "Day 6 갱신 기준이에요."},
    ],
    "all_links": {
        "p51": "발표 자료/리허설/질의응답 3개.",
        "p52": "위키 후보 3개(등록 md 아직).",
        "p53": "참조: talk/roadmap.html, skl_daily_board.md 등.",
    },
}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        self.rfile.read(length)
        body = json.dumps({"choices": [{"message": {"content": json.dumps(RESPONSE, ensure_ascii=False)}}]}, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
