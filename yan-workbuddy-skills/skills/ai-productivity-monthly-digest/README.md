# AI Productivity Monthly Digest

A [WorkBuddy](https://www.workbuddy.cn/) skill for a recurring monthly digest of the best **newly published** content on how to use AI effectively.

> **Important:** "Top 1" means the highest-ranked item that **first appeared in the previous calendar month** — not the historical cumulative leader. Previously pushed items are never repeated.

## What it does

Each month it:

1. Researches content published in the previous month about using AI effectively (videos, talks, podcasts, long interviews).
2. Scores candidates on four dimensions (1–5): discussion heat, professional rating, sharing/spread, influence.
3. Selects the single highest-scoring **new** item, excluding everything already in the deduplication ledger.
4. Re-scores **all** previously tracked rows and lets formula columns recalculate totals and ranks.
5. Updates two paired spreadsheets (Chinese + English), appending a new row by month without overwriting older rows.
6. Delivers the two spreadsheets plus a standalone Chinese summary and a standalone English summary.

## Install

No plugin packaging is needed — a WorkBuddy skill is just a folder.

```bash
git clone <https://github.com/chen12cheng27-debug/chen12cheng27-plugins-marketplace/blob/main/yan-workbuddy-skills/skills/ai-productivity-monthly-digest/SKILL.md> ~/.workbuddy/skills/ai-productivity-monthly-digest
```

Or copy this folder into `~/.workbuddy/skills/` manually. On Windows the path is `C:\Users\<you>\.workbuddy\skills\`.

## Trigger phrases

- `monthly AI Top 1`
- `AI productivity digest`
- `每月 AI 高效使用 Top1`
- `月度 AI 内容追踪`
- `中英文动态表单`

## Deliverables

| Item | File |
| --- | --- |
| Chinese tracker | `AI高效使用月度TOP1追踪表.xlsx` (sheet `月度TOP1`) |
| English tracker | `AI_Effective_Use_Top1_Tracker_EN.xlsx` (sheet `Monthly Top1`) |
| Chinese summary | standalone paragraph in the reply |
| English summary | standalone paragraph in the reply |

Both workbooks have identical months, dates, scores and links. Titles and summaries are localized. Rows are ordered by month ascending, not by rank. Columns `I` (total score) and `J` (overall rank) are formulas that recalculate automatically.

## Repository layout

```
ai-productivity-monthly-digest/
├── SKILL.md                     # skill definition and workflow
├── scripts/
│   └── create_trackers.py       # rebuilds both workbooks from master JSON
├── references/
│   ├── ranking-rubric.md        # four scoring dimensions and anchors
│   └── data-schema.md           # master data and ledger formats
└── assets/
    └── example_data.json        # starter data with sample rows
```

## Data and scoring

Replace `assets/example_data.json` (or copy it to your workspace as `ai-top1-data.json`) with your own entries. The schema is documented in `references/data-schema.md`; scoring anchors are in `references/ranking-rubric.md`.

The deduplication ledger lives at `<workspace>/.workbuddy/ai-top1-ledger.md`. Read it before selecting, append after delivery.

## Requirements

- Python 3 with `openpyxl`
- WorkBuddy with skill support

## License

MIT. See [LICENSE](https://github.com/chen12cheng27-debug/chen12cheng27-plugins-marketplace/blob/main/LICENSE).
