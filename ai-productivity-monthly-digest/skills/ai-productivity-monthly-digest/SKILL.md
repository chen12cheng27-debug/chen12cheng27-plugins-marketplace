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

## Resources

- `scripts/create_trackers.py` — generates the paired Chinese/English workbooks from a master JSON data file.
- `references/ranking-rubric.md` — definitions and scoring anchors for the four dimensions.
- `references/data-schema.md` — master data schema, ledger format, and rebuild rules.
- `assets/example_data.json` — starter data with three bilingual sample rows.
