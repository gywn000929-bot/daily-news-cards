#!/usr/bin/env python3
"""여러 언론사 RSS를 한 번에 받아 최근 기사 목록을 출력한다.

사용: python3 -I tools/feeds.py [시간=14] > /tmp/feeds.txt
출력 한 줄: [언론사] 시각(KST) | 제목 | 원문 URL | 요약 앞부분
마지막에 Google 뉴스 첫 화면 제목(여러 언론이 함께 다루는 이슈)을 붙인다.
"""
import re, subprocess, sys, html
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree as ET

KST = timezone(timedelta(hours=9))
FEEDS = [
    ("연합뉴스", "https://www.yna.co.kr/rss/news.xml"),
    ("연합뉴스", "https://www.yna.co.kr/rss/economy.xml"),
    ("한겨레", "https://www.hani.co.kr/rss/"),
    ("경향신문", "https://www.khan.co.kr/rss/rssdata/total_news.xml"),
    ("조선일보", "https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml"),
    ("한국경제", "https://www.hankyung.com/feed/all-news"),
    ("SBS", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=01"),
    ("SBS", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=02"),
    ("SBS", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=03"),
    ("SBS", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=07"),
    ("MBC", "https://imnews.imbc.com/rss/google_news/narrativeNews.rss"),
    ("JTBC", "https://fs.jtbc.co.kr/RSS/newsflash.xml"),
    ("뉴시스", "https://www.newsis.com/RSS/sokbo.xml"),
    ("전자신문", "https://rss.etnews.com/Section901.xml"),
    ("BBC 코리아", "https://feeds.bbci.co.uk/korean/rss.xml"),
    ("BBC", "https://feeds.bbci.co.uk/news/world/rss.xml"),
]
GOOGLE = "https://news.google.com/rss?hl=ko&gl=KR&ceid=KR:ko"


def get(url):
    try:
        return subprocess.run(["curl", "-sL", "-m", "20", "-A", "Mozilla/5.0", url],
                              capture_output=True, timeout=30).stdout
    except Exception:
        return b""


def clean(s, n=None):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n] if n else s


def when(s):
    if not s:
        return None
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        try:
            d = datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
        except Exception:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=KST)
    return d.astimezone(KST)


def items(raw):
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return
    for it in root.iter():
        if not it.tag.endswith("item"):
            continue
        f = {c.tag.split("}")[-1]: (c.text or "") for c in it}
        yield f


def main():
    hours = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    since = datetime.now(KST) - timedelta(hours=hours)
    seen, rows, counts = set(), [], {}
    for name, url in FEEDS:
        n = 0
        for f in items(get(url)):
            d = when(f.get("pubDate") or f.get("date"))
            t = clean(f.get("title"))
            link = (f.get("link") or "").strip()
            if not t or (d and d < since) or link in seen:
                continue
            seen.add(link)
            rows.append((d or since, name, t, link, clean(f.get("description"), 400)))
            n += 1
        counts[name] = counts.get(name, 0) + n
    rows.sort(key=lambda r: r[0], reverse=True)
    print("# 언론사별 기사 수:", ", ".join(f"{k} {v}" for k, v in counts.items()))
    for d, name, t, link, desc in rows:
        print(f"[{name}] {d:%m-%d %H:%M} | {t} | {link} | {desc}")
    print("\n# Google 뉴스 주요 이슈 (여러 언론 공통 화제 확인용, URL은 쓰지 말 것)")
    for f in items(get(GOOGLE)):
        print("-", clean(f.get("title")))


if __name__ == "__main__":
    main()
