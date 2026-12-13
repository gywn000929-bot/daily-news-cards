# 매일 아침 뉴스 카드 업데이트 절차

대상 페이지: claude-artifacts slug `20403a5d-212e-4e89-b1c5-5f3eedc2c14f` ("오늘의 뉴스 카드", https://claude.ai/artifact/4yz49EryXg63wu2AYzoCJA).
페이지 디자인과 스크립트는 그대로 두고, `<script id="news" type="application/json"> ... </script>` 안의 JSON만 바꾼다. 원본 템플릿: `/mnt/project-files/news/index.html`.

## 1. 뉴스 수집
WebFetch는 국내 언론 사이트에서 robots로 막히는 경우가 많다. Bash에서 curl로 RSS를 받는다.
- https://www.yna.co.kr/rss/news.xml, /rss/politics.xml, /rss/economy.xml, /rss/market.xml
- https://news.google.com/rss?hl=ko&gl=KR&ceid=KR:ko (여러 언론이 공통으로 다루는 이슈 파악용)
- https://feeds.bbci.co.uk/news/world/rss.xml (세계)
필요하면 WebSearch(standard)로 보충. 최근 24시간 기사만.

## 2. 카드 10~12장 고르기
국내 정치/사회 3~4, 경제·시장 2~3, 생활(날씨·생활정보) 1~2, 세계 3~4, 필요하면 스포츠/문화 1.
부고·단순 경기결과·연예가십·단발성 사건사고는 뺀다. 가장 큰 이슈 1개에 `"top": true`.

## 3. JSON 형식
```
{"date":"YYYY-MM-DD","updated":"YYYY-MM-DD HH:MM KST","lead":"1~2문장, 핵심 구절 하나만 <b>…</b>",
 "items":[{"cat":"국내|경제|생활|세계|스포츠","top":true,"title":"짧은 제목","sum":"2~3문장 사실 요약(기사 속 숫자·주체만, 추측 금지)","why":"왜 중요한지 한 줄(없으면 \"\")","src":"언론사","url":"원문 URL"}]}
```
- url은 구글뉴스 리다이렉트 대신 연합뉴스·BBC 등 원문 URL 우선.
- 문자열 안 큰따옴표는 이스케이프. 게시 전에 python으로 JSON 파싱 확인.
- 모든 글은 한국어, 쉬운 문장.

## 4. 게시
get_artifact로 현재 version → edit_version으로 데이터 블록 전체 교체(old_text는 `<script id="news" type="application/json">`부터 그 블록의 `</script>`까지).
충돌하면 read_artifact로 다시 읽고 재시도. 게시 후 `/mnt/project-files/news/index.html`도 같은 내용으로 갱신.

GitHub 저장소 `gywn000929-bot/daily-news-cards`(프로젝트에 연결됨)의 `index.html`도 같은 내용으로 바꿔 main에 바로 커밋·푸시한다(커밋 메시지: `뉴스 카드 YYYY-MM-DD`). 데이터 블록 외에는 건드리지 않는다.

## 5. 마무리
오늘의 lead와 카드 수를 한 줄로 남긴다.
