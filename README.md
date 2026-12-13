# 오늘의 뉴스 카드

매일 아침 그날의 핵심 뉴스(국내 정치·경제·생활, 세계)를 카드로 정리한 한 장짜리 페이지입니다.

- 페이지: https://gywn000929-bot.github.io/daily-news-cards/
- 뉴스는 `data/YYYY-MM-DD.json`에 하루 한 파일씩 쌓이고, `data/index.json`이 날짜 목록입니다. 화면 위 **달력**에서 지난 날짜를 고르면 그날 카드를 볼 수 있습니다(`#YYYY-MM-DD` 주소로 바로 열기도 가능).
- 파일을 직접 열면(file://) 데이터를 못 읽으니, 로컬에서는 `python3 -m http.server`로 띄워 보세요.
- 업데이트 절차: [RUNBOOK.md](RUNBOOK.md)

## JSON 형식 (`data/YYYY-MM-DD.json`)

```json
{
  "date": "YYYY-MM-DD",
  "updated": "YYYY-MM-DD HH:MM KST",
  "lead": "오늘 흐름 1~2문장, 핵심 구절 하나만 <b>…</b>",
  "items": [
    {"cat": "국내|경제|생활|세계|스포츠", "top": true, "title": "제목", "sum": "2~3문장 사실 요약", "why": "왜 중요한지 한 줄", "src": "언론사", "url": "원문 URL"}
  ]
}
```
