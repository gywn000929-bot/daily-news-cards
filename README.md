# 오늘의 뉴스 카드

하루 두 번(오전 7시·오후 5시 전후) 여러 언론사의 핵심 뉴스(국내 정치·경제·생활, 세계)를 카드로 정리한 한 장짜리 페이지입니다.

- 페이지: https://gywn000929-bot.github.io/daily-news-cards/
- 뉴스는 `data/YYYY-MM-DD.json`에 하루 한 파일씩 쌓이고, `data/index.json`이 날짜 목록입니다. 화면 위 **달력**에서 지난 날짜를 고르면 그날 카드를 볼 수 있습니다(`#YYYY-MM-DD`, 오후판은 `#YYYY-MM-DD-pm` 주소로 바로 열기도 가능). 하루 안에는 **오전/오후** 버튼으로 판을 바꿔 봅니다.
- 파일을 직접 열면(file://) 데이터를 못 읽으니, 로컬에서는 `python3 -m http.server`로 띄워 보세요.
- 업데이트 절차: [RUNBOOK.md](RUNBOOK.md)

## JSON 형식

[RUNBOOK.md](RUNBOOK.md)의 3번을 보세요. 하루 파일 안에 `editions` 배열로 오전판(`am`)과 오후판(`pm`)이 들어갑니다.
