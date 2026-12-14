# 뉴스 카드 업데이트 절차 (하루 두 번: 오전판·오후판)

뉴스는 날짜별 파일로 쌓인다. 지난 날짜 파일은 절대 지우거나 고치지 않는다.
하루에 두 번 돈다. 오전판(`am`, 07시 전후)과 오후판(`pm`, 17시 전후). 오후판은 같은 날짜 파일에 판을 **추가**하고 오전판은 건드리지 않는다.

- `data/YYYY-MM-DD.json`: 그날 카드 데이터 (하루 한 파일, 안에 오전판·오후판)
- `data/index.json`: `{"dates": [...]}` 쌓인 날짜 목록, 오름차순
- `index.html`: 화면. 매번 바꾸지 않는다.
- `tools/feeds.py`: 여러 언론사 RSS를 한 번에 받아 최근 기사 목록을 뽑는 스크립트

같은 파일이 두 곳에 올라간다.
1. GitHub 저장소 `gywn000929-bot/daily-news-cards` (main) → https://gywn000929-bot.github.io/daily-news-cards/
2. Claude 아티팩트 slug `20403a5d-212e-4e89-b1c5-5f3eedc2c14f` → https://claude.ai/artifact/4yz49EryXg63wu2AYzoCJA

## 0. 어느 판인지 정하기
KST 현재 시각이 12시 전이면 `am`(오전판), 12시 이후면 `pm`(오후판). 날짜는 KST 기준 오늘.

## 1. 뉴스 수집 (여러 언론사)
WebFetch는 국내 언론 사이트에서 막힌다. 저장소 안에서 스크립트를 돌린다.
```
python3 -I tools/feeds.py 14 > /tmp/feeds.txt   # 오전판: 최근 14시간
python3 -I tools/feeds.py 10 > /tmp/feeds.txt   # 오후판: 최근 10시간 (오전판 이후)
```
연합뉴스·한겨레·경향신문·조선일보·한국경제·SBS·MBC·JTBC·뉴시스·전자신문·BBC 코리아·BBC 기사가 `[언론사] 시각 | 제목 | 원문URL | 요약` 줄로 나오고, 맨 끝에 Google 뉴스 주요 이슈 제목이 붙는다(여러 언론이 함께 다루는 큰 이슈 파악용, 그 URL은 쓰지 않는다).
기사 내용이 부족하면 같은 이슈를 다룬 다른 언론사 줄을 같이 읽거나 WebSearch(standard)로 보충한다.

## 2. 카드 15~18장 고르기
국내 정치/사회 4~5, 경제·시장 3~4, 생활(날씨·생활정보·IT) 2~3, 세계 4~5, 스포츠/문화 1~2.
부고·단순 경기결과·연예가십·단발성 사건사고는 뺀다. 가장 큰 이슈 1개에 `"top": true`.
**언론사를 골고루 섞는다.** 한 언론사가 전체의 3분의 1을 넘지 않게 하고, 한 판에 최소 6개 언론사가 나오게 한다. 같은 이슈를 여러 곳이 썼다면 내용이 가장 충실한 곳을 고른다.
오후판은 오전판에 없던 새 소식 위주로 고르고, 오전판과 같은 이슈면 그 뒤 바뀐 내용만 쓴다. 전날 파일과 같은 이슈도 마찬가지.

## 3. JSON 형식 (`data/YYYY-MM-DD.json`)
```
{"date":"YYYY-MM-DD",
 "editions":[
  {"ed":"am","updated":"YYYY-MM-DD HH:MM KST","lead":"1~2문장, 핵심 구절 하나만 <b>…</b>","items":[…]},
  {"ed":"pm","updated":"YYYY-MM-DD HH:MM KST","lead":"…","items":[…]}
 ]}
item: {"cat":"국내|경제|생활|세계|스포츠","top":true,"title":"짧은 제목","sum":"2~3문장 사실 요약(기사 속 숫자·주체만, 추측 금지)","why":"왜 중요한지 한 줄(없으면 \"\")","src":"언론사","url":"원문 URL"}
```
- 오전판: 파일을 새로 만들고 `editions`에 `am` 하나만 넣는다.
- 오후판: 그날 파일을 읽어 `editions` 끝에 `pm`을 붙인다(이미 `pm`이 있으면 그것만 바꾼다). `am`은 그대로 둔다. 파일이 없으면 `pm` 하나로 새로 만든다.
- 옛 형식(`editions` 없이 `updated/lead/items`만 있는 파일)은 화면이 오전판 하나로 보여 준다. 오후판을 붙일 때는 기존 내용을 `{"ed":"am",…}`로 감싸 `editions`로 바꾼다.
- `src`는 카드 위에 언론사 이름으로 표시된다. url은 그 언론사 원문 URL(`?utm_…` 같은 꼬리는 떼도 된다). 구글뉴스 URL은 쓰지 않는다.
- 모든 글은 한국어, 쉬운 문장. 저장 전에 python으로 JSON 파싱 확인.
- `data/index.json`의 dates에 오늘 날짜를 추가(중복 없이, 오름차순).

## 4. 게시
1. 저장소: 저장소를 clone(또는 pull)하고 위 두 파일을 main에 바로 커밋·푸시. 커밋 메시지 `뉴스 카드 YYYY-MM-DD 오전` 또는 `… 오후`.
2. 아티팩트: list_files로 현재 파일 목록과 version을 확인한 뒤 publish_files(mode patch, slug 위, base_version)로 `data/YYYY-MM-DD.json`과 `data/index.json` 두 파일만 올린다(`as`는 각각 같은 경로). 파일은 scratchpad에 복사한 경로로 넘긴다. 충돌하면 다시 확인하고 재시도.
3. `/mnt/project-files/news/`에도 같은 data 파일을 복사해 둔다.

## 5. 마무리
어느 판인지, 오늘의 lead와 카드 수, 쓴 언론사 수, 누적 일수를 한 줄로 남긴다.
