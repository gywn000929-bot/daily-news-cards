# 매일 아침 뉴스 카드 업데이트 절차

뉴스는 날짜별 파일로 쌓인다. 지난 날짜 파일은 절대 지우거나 고치지 않는다.

- `data/YYYY-MM-DD.json`: 그날 카드 데이터 (하루 한 파일)
- `data/index.json`: `{"dates": [...]}` 쌓인 날짜 목록, 오름차순
- `index.html`: 화면. 매일 바꾸지 않는다.

같은 파일이 두 곳에 올라간다.
1. GitHub 저장소 `gywn000929-bot/daily-news-cards` (main) → https://gywn000929-bot.github.io/daily-news-cards/
2. Claude 아티팩트 slug `20403a5d-212e-4e89-b1c5-5f3eedc2c14f` → https://claude.ai/artifact/4yz49EryXg63wu2AYzoCJA

## 1. 뉴스 수집
WebFetch는 국내 언론 사이트에서 robots로 막히는 경우가 많다. Bash에서 curl로 RSS를 받는다.
- https://www.yna.co.kr/rss/news.xml, /rss/politics.xml, /rss/economy.xml, /rss/market.xml
- https://news.google.com/rss?hl=ko&gl=KR&ceid=KR:ko (여러 언론이 공통으로 다루는 이슈 파악용)
- https://feeds.bbci.co.uk/news/world/rss.xml (세계)
필요하면 WebSearch(standard)로 보충. 최근 24시간 기사만.

## 2. 카드 10~12장 고르기
국내 정치/사회 3~4, 경제·시장 2~3, 생활(날씨·생활정보) 1~2, 세계 3~4, 필요하면 스포츠/문화 1.
부고·단순 경기결과·연예가십·단발성 사건사고는 뺀다. 가장 큰 이슈 1개에 `"top": true`.
전날 파일과 같은 이슈라면 새로 바뀐 내용만 쓴다.

## 3. JSON 형식 (`data/YYYY-MM-DD.json`)
```
{"date":"YYYY-MM-DD","updated":"YYYY-MM-DD HH:MM KST","lead":"1~2문장, 핵심 구절 하나만 <b>…</b>",
 "items":[{"cat":"국내|경제|생활|세계|스포츠","top":true,"title":"짧은 제목","sum":"2~3문장 사실 요약(기사 속 숫자·주체만, 추측 금지)","why":"왜 중요한지 한 줄(없으면 \"\")","src":"언론사","url":"원문 URL"}]}
```
- url은 구글뉴스 리다이렉트 대신 연합뉴스·BBC 등 원문 URL 우선.
- 모든 글은 한국어, 쉬운 문장. 저장 전에 python으로 JSON 파싱 확인.
- `data/index.json`의 dates에 오늘 날짜를 추가(중복 없이, 오름차순).

## 4. 게시
1. 저장소: 저장소를 clone(또는 pull)하고 위 두 파일을 main에 바로 커밋·푸시. 커밋 메시지 `뉴스 카드 YYYY-MM-DD`.
2. 아티팩트: list_files로 현재 파일 목록과 version을 확인한 뒤 publish_files(mode patch, slug 위, base_version)로 `data/YYYY-MM-DD.json`과 `data/index.json` 두 파일만 올린다(`as`는 각각 같은 경로). 파일은 scratchpad에 복사한 경로로 넘긴다. 충돌하면 다시 확인하고 재시도.
3. `/mnt/project-files/news/`에도 같은 data 파일을 복사해 둔다.

## 5. 마무리
오늘의 lead와 카드 수, 누적 일수를 한 줄로 남긴다.
