# Data and ledger schema

## Master data file: `ai-top1-data.json`

A JSON array. One object per tracked month. Keep exactly one Top 1 item per month. Sort is handled by the build script, but storing rows in month order is recommended.

```json
{
  "month": "2026-11",
  "title_cn": "中文内容标题",
  "title_en": "English content title",
  "speaker": "Speaker / Source",
  "date": "2026-11-17",
  "discussion": 5,
  "professional": 4,
  "spread": 4,
  "influence": 5,
  "summary_cn": "中文核心概述",
  "summary_en": "English core summary",
  "url": "https://example.com/original"
}
```

Field rules:

- `month`: `YYYY-MM`; the month in which the content was **first published**.
- `date`: ISO `YYYY-MM-DD`; must fall inside `month`.
- `title_cn` / `title_en`: same content, translated. Do not mix languages across the two workbooks.
- `summary_cn` / `summary_en`: 1–3 sentences describing the concrete method, not the marketing claim.
- Four scores: integers 1–5. Re-evaluate all rows on every monthly review.
- `url`: original source link. Avoid aggregator links when the original is reachable.

Legacy single-language files using `title` and `summary` are accepted by the build script as fallbacks for both languages.

## Ledger: `.workbuddy/ai-top1-ledger.md`

Append-only. Minimum format:

```markdown
# AI Monthly Top 1 — Pushed Content Ledger

| Published | Title | Link |
| --- | --- | --- |
| 2026-11-17 | Head of Instagram Reveals How the Top 1% Actually Work With AI | https://www.youtube.com/watch?v=CN8c1edTCew |
```

Rules:

- Never edit or delete a previous row.
- Check both title and URL when de-duplicating; a re-upload with a new URL is still a duplicate if the content is the same.
- Append the newly selected item only after it has been written into the master data file.

## Rebuild rules

- The master JSON is the source of truth. Rebuild both workbooks from it rather than hand-editing cells.
- The build script backs up existing workbooks to `.ai-top1-backups/<timestamp>/` before overwriting.
- Total score (column I) and overall rank (column J) are formulas. Never write literal values into them.
- Row order is month ascending. Rebuilding never reorders rows by rank.
