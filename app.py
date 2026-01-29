"""
키워드로 구글 뉴스 10건 검색 및 요약 챗봇 API
"""
import re
import urllib.parse
from datetime import datetime

import feedparser
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# 구글 뉴스 RSS 검색 URL (한국어)
GOOGLE_NEWS_RSS = "https://news.google.com/rss/search"
DEFAULT_PARAMS = {"hl": "ko", "gl": "KR", "ceid": "KR:ko"}
MAX_ITEMS = 10


def fetch_news(keyword: str) -> list[dict]:
    """키워드로 구글 뉴스 RSS에서 최대 10건 가져오기"""
    query = urllib.parse.urlencode({"q": keyword, **DEFAULT_PARAMS})
    url = f"{GOOGLE_NEWS_RSS}?{query}"
    feed = feedparser.parse(url)

    items = []
    for entry in feed.entries[:MAX_ITEMS]:
        source = ""
        if hasattr(entry, "source"):
            s = entry.source
            source = getattr(s, "title", "") if hasattr(s, "title") else (s.get("title", "") if isinstance(s, dict) else "")
        # published 파싱
        published = ""
        if hasattr(entry, "published_parsed") and entry.published_parsed:
            try:
                published = datetime(*entry.published_parsed[:6]).strftime("%Y-%m-%d %H:%M")
            except (TypeError, ValueError):
                published = getattr(entry, "published", "") or ""

        # description에서 HTML 태그 제거
        summary = ""
        if hasattr(entry, "summary"):
            summary = re.sub(r"<[^>]+>", "", entry.summary).strip()

        items.append({
            "title": entry.get("title", ""),
            "link": entry.get("link", ""),
            "source": source,
            "published": published,
            "summary": summary or "(요약 없음)",
        })

    return items


def make_summary(keyword: str, items: list[dict]) -> str:
    """10건 뉴스에 대한 한글 요약문 생성"""
    if not items:
        return f"'{keyword}'에 대한 뉴스를 찾지 못했습니다."

    lines = [f"📌 '{keyword}' 관련 최근 뉴스 {len(items)}건 요약\n"]
    for i, item in enumerate(items, 1):
        lines.append(f"{i}. [{item['source']}] {item['title']}")
        if item.get("summary") and item["summary"] != "(요약 없음)":
            snippet = item["summary"][:80] + "..." if len(item["summary"]) > 80 else item["summary"]
            lines.append(f"   → {snippet}")
    return "\n".join(lines)


@app.route("/api/news", methods=["GET", "POST"])
def news():
    """키워드로 뉴스 검색 및 요약 반환"""
    keyword = None
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        keyword = (data.get("keyword") or "").strip()
    else:
        keyword = (request.args.get("keyword") or "").strip()

    if not keyword:
        return jsonify({
            "ok": False,
            "error": "keyword를 입력해주세요.",
            "news": [],
            "summary": "",
        }), 400

    try:
        news_items = fetch_news(keyword)
        summary = make_summary(keyword, news_items)
        return jsonify({
            "ok": True,
            "keyword": keyword,
            "news": news_items,
            "summary": summary,
            "count": len(news_items),
        })
    except Exception as e:
        return jsonify({
            "ok": False,
            "error": str(e),
            "news": [],
            "summary": "",
        }), 500


@app.route("/")
def index():
    """챗봇 페이지 서빙"""
    from flask import send_file
    return send_file("static/index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
