#!/usr/bin/env python3
"""기사 원문 본문을 받아 앞부분을 출력한다 (RSS 요약만으로는 내용이 얇을 때 사용).

사용: python3 -I tools/article.py URL [URL ...] [-n 글자수=1500]
연합·경향·한겨레·뉴시스·전자신문·한경·조선·SBS·JTBC·BBC 등에서 동작. 실패하면 og:description만 나온다.
"""
import re, subprocess, sys, html, json

def get(url):
    try:
        return subprocess.run(["curl", "-sL", "-m", "20", "-A", "Mozilla/5.0", url],
                              capture_output=True, timeout=30).stdout.decode("utf-8", "ignore")
    except Exception:
        return ""

def txt(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def body(raw):
    # 1) JSON-LD articleBody (조선 등)
    for m in re.finditer(r'"articleBody"\s*:\s*"((?:[^"\\]|\\.)*)"', raw):
        try:
            t = json.loads('"' + m.group(1) + '"')
            if len(t) > 200:
                return txt(t)
        except Exception:
            pass
    raw = re.sub(r"(?is)<(script|style|noscript|figure|figcaption|aside|nav|header|footer)[^>]*>.*?</\1>", " ", raw)
    # 2) 흔한 본문 컨테이너
    for pat in [r'itemprop="articleBody"', r'id="article-view-content-div"', r'class="[^"]*(?:article_txt|article-body|articleView|article_body|text_area|story-news|article_view|news_text|article-text|art_txt|viewContent|article_con)[^"]*"', r'id="(?:articleBody|articleBodyContents|textBody|content|article_body|articleTxt)"', r'class="main_text"']:
        m = re.search(pat + r"[^>]*>(.*)", raw, re.S)
        if m:
            t = txt(m.group(1)[:60000])
            if len(t) > 300:
                return t
    # 3) <p> 모음
    ps = [txt(p) for p in re.findall(r"(?is)<p[^>]*>(.*?)</p>", raw)]
    t = " ".join(p for p in ps if len(p) > 40)
    return t

def main():
    args = sys.argv[1:]
    n = 1500
    if "-n" in args:
        i = args.index("-n"); n = int(args[i + 1]); del args[i:i + 2]
    for u in args:
        raw = get(u)
        og = re.search(r'property="og:description"\s+content="([^"]*)"', raw) or re.search(r'content="([^"]*)"\s+property="og:description"', raw)
        b = body(raw)
        print("####", u)
        print(b[:n] if len(b) > 200 else "(본문 못 읽음) " + (html.unescape(og.group(1)) if og else ""))
        print()

if __name__ == "__main__":
    main()
