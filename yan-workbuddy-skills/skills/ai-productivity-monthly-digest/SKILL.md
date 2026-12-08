---
name: ai-productivity-monthly-digest
description: This skill should be used when setting up or running a recurring monthly digest that identifies the single most valuable content newly published in the previous month about using AI effectively, ranks it across discussion heat, professional rating, sharing/spread and influence, maintains paired Chinese/English dynamic tracking spreadsheets without overwriting earlier months, and delivers the two spreadsheets plus separate Chinese and English Top 1 summaries. Triggers include monthly AI productivity digest, 每月 AI 高效使用 Top1, 月度 AI 内容追踪, 中英文动态表单, and deduplicated monthly AI content rankings.
agent_created: true
---

# AI Productivity Monthly Digest

## Overview

This skill runs a monthly, deduplicated ranking of newly published content about using AI effectively. It produces two paired dynamic spreadsheets (Chinese and English) and a standalone bilingual Top 1 summary. The master data file is the single source of truth; both spreadsheets are regenerated from it, so earlier months are never overwritten and ranking updates automatically.

## When to use

Use this skill when a user asks to:

- Set up a monthly push of the most popular new AI-effectiveness content.
- Track monthly Top 1 content in Chinese and English spreadsheets.
- Re-score and re-rank previously tracked content on a monthly review.
- Avoid repeating content that has already been pushed.

## Non-negotiable rules

1. **Monthly-new only.** Top 1 means the highest-ranked content **first published in the previous calendar month**. It is never the historical cumulative leader. Never fill the slot with older or previously pushed content.
2. **Strict de-duplication.** Read the ledger before selecting. Exclude every title and URL already recorded there. Append the newly selected item after delivery.
3. **Four scoring dimensions.** Discussion heat, professional rating, sharing/spread, and influence, each scored 1–5. On every monthly review, re-evaluate **all existing rows**, not just the new one.
4. **Paired dynamic spreadsheets.** Chinese and English workbooks have identical months, dates, scores, and links; titles and summaries differ by language only. Rows are ordered by month ascending. Total score and overall rank are formula columns; never hard-code them.
5. **Fixed deliverable set.** Each push contains (a) the two updated spreadsheets, (b) a standalone Chinese Top 1 summary paragraph, and (c) a standalone English Top 1 summary paragraph. The summaries must not exist only inside the spreadsheets.

## Why these rules

These are not formatting preferences. Each rule prevents a specific failure that would make the digest useless.

1. **Monthly-new only** — a "Top 1" that is really the all-time leader tells the reader nothing about this month, and lets one famous old talk occupy the slot forever. The digest exists to answer "what changed this month", so eligibility is tied to first publication date, not cumulative score.
2. **Strict de-duplication** — a monthly push that repeats last month's item destroys trust immediately. The ledger is checked before selection and appended after delivery, so the same title or URL can never be pushed twice.
3. **Four scoring dimensions** — popularity alone rewards marketing budget, not substance. Discussion heat, professional rating, sharing/spread and influence capture different signals. Using all four, and re-scoring every row rather than freezing old scores, keeps rankings comparable across months.
4. **Paired dynamic spreadsheets** — one language per workbook keeps titles and summaries honest; identical months, dates, scores and links keep the two tables auditable. Formula columns recalculate ranks after re-scoring, so a hand-edited rank can never go stale.
5. **Fixed deliverable set** — the spreadsheets are the record, but the two standalone paragraphs are what a reader actually consumes. Putting the summary only inside a cell forces the reader to open a workbook; delivering it as text makes the digest usable on its own.

## Workflow

### Step 1: Establish paths

Choose or confirm a working directory. Define these paths:

- Master data: `<workspace>/ai-top1-data.json`
- Ledger: `<workspace>/.workbuddy/ai-top1-ledger.md`
- Outputs: `<workspace>/AI高效使用月度TOP1追踪表.xlsx` and `<workspace>/AI_Effective_Use_Top1_Tracker_EN.xlsx`

If the master data file does not exist, copy `assets/example_data.json` to the path and let the user replace the sample rows. If the ledger does not exist, create it with the header from `references/data-schema.md`.

### Step 2: Determine the target month

Use the previous calendar month relative to the current date. Only content whose original publication date falls in that month is eligible.

### Step 3: Research, de-duplicate, and rank

- Read the ledger and collect all previously pushed titles and URLs.
- Research candidate content published in the target month using web search and, for broad cross-source comparisons, deep research.
- Exclude anything already in the ledger, any re-upload of an older talk, and any item without a verifiable original link.
- Score candidates across the four dimensions using `references/ranking-rubric.md`.
- Select the single highest-scoring eligible item. Note that a high cumulative score from an older item is irrelevant.

### Step 4: Re-score all existing rows

Update the four dimension scores for every item already in the master data file using data current at the review date. Keep month, date, title, summary, and URL stable unless a correction is required. Rank is recalculated by formulas, not written by hand.

### Step 5: Add the new item and rebuild the spreadsheets

Append the selected item to the master data file using the schema in `references/data-schema.md`, then run:

```bash
python3 scripts/create_trackers.py <data_file> <output_dir>
```

The script regenerates both workbooks from the master data, keeps rows in month order, restores the total-score and rank formulas, and creates timestamped backups of any existing workbooks. Do not manually append rows to the workbooks; the master data file is authoritative.

### Step 6: Update the ledger

Append the selected item's title, publication date, and URL to the ledger.

### Step 7: Deliver

Present both workbooks, then output the three required parts in this order:

1. Two updated dynamic spreadsheets.
2. **本月 Top 1 内容概述（中文）** — one standalone paragraph.
3. **Top 1 Summary (English)** — one standalone paragraph.

State explicitly that the Top 1 is the leader among newly published content of that month, not the cumulative leader, and that no previously pushed item was reused.

## When NOT to use

Do not use this skill when the request is:

- **A cumulative or all-time ranking.** This skill only considers content first published in the previous calendar month. If the user asks for "the most influential AI talk ever" or "top AI content of 2025", say so and stop instead of substituting a monthly winner.
- **A single how-to question.** "How do I use X to do Y" is a tutorial question, not a ranking task. Answer it directly.
- **A different topic.** This skill tracks content about using AI effectively. AI news, funding rounds, model releases and general tech headlines are out of scope.
- **A single-language deliverable.** The skill always produces paired Chinese and English workbooks plus two standalone summaries. If the user wants only one language, answer directly instead of running the full workflow.
- **A one-off report.** This skill maintains a ledger across months. For a one-time research request, skip the ledger and the master data file.
- **A review of an existing tracker with a different scoring rule.** Do not overwrite someone else's ranking system with this one.

## Known failure modes

- **Old content resurfaces as new.** A 2024 talk gets re-uploaded, translated or recirculated and looks like this month's content. Verify the original publication date and canonical link; "trending now" is not evidence of first publication.
- **De-duplication misses translated or retitled versions.** The ledger stores one title and URL. The same session under a different headline or language can slip through. Check both fields and treat translations of the same source as one item.
- **Scores drift toward 5.** Without anchors, every candidate scores 4–5 and ranking loses meaning. Apply the rubric's 1–5 anchors and record the evidence for each score.
- **Re-scoring silently changes fixed fields.** While updating scores, month, date, title, summary and URL must stay stable. Only the four scores and the formula-driven rank may change.
- **Rows appended directly to the workbooks.** A hand-added row breaks the formula columns and the pairing with the master file. Always edit `ai-top1-data.json` and rerun `scripts/create_trackers.py`.
- **The two workbooks drift apart.** One gets a new row but the other does not, or a summary exists only inside a spreadsheet. Regenerate both from the master file and deliver two standalone paragraphs.
- **No qualifying item this month.** If no candidate meets the rules, say so explicitly. Do not lower the bar to fill the slot.

## Resources

- `scripts/create_trackers.py` — generates the paired Chinese/English workbooks from a master JSON data file.
- `references/ranking-rubric.md` — definitions and scoring anchors for the four dimensions.
- `references/data-schema.md` — master data schema, ledger format, and rebuild rules.
- `assets/example_data.json` — starter data with three bilingual sample rows.
