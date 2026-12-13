# 오늘의 뉴스 카드

매일 아침 그날의 핵심 뉴스(국내 정치·경제·생활, 세계)를 카드로 정리한 한 장짜리 페이지입니다.

- `index.html` 하나로 동작합니다. 브라우저로 열면 바로 보입니다.
- 뉴스 내용은 `index.html` 안의 `<script id="news" type="application/json">` 블록에만 들어 있습니다. 매일 아침 이 블록만 새 JSON으로 바뀝니다.
- 업데이트 절차: [RUNBOOK.md](RUNBOOK.md)

## JSON 형식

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
