#!/usr/bin/env python3
"""Build paired Chinese/English monthly Top 1 tracker workbooks from a master JSON file."""

import json
import shutil
import sys
from datetime import date, datetime
from pathlib import Path

try:
    import openpyxl
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

RANK_END = 500


def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value


XL_HEADER = xl_color("#4472C4")
XL_HEADER_TEXT = xl_color("#FFFFFF")
XL_TITLE = xl_color("#2F5597")
XL_INPUT = xl_color("#D9E2F3")
XL_CALC = xl_color("#F2F2F2")
XL_BORDER = xl_color("#BFBFBF")
XL_TEXT = xl_color("#1A1A1A")
XL_LINK = xl_color("#0563C1")
XL_GOOD_FILL = xl_color("#C6EFCE")
XL_GOOD_TEXT = xl_color("#006100")

BORDER = Border(*[Side(style="thin", color=XL_BORDER)] * 4)

CN_HEADERS = [
    "月份", "内容标题", "讲者/来源", "发布日期",
    "讨论热度", "专业评分", "转发传播", "影响力",
    "总分", "总排名", "核心内容概述", "原文链接",
]
EN_HEADERS = [
    "Month", "Content Title", "Speaker / Source", "Published",
    "Discussion Heat", "Professional Rating", "Shares / Spread", "Influence",
    "Total Score", "Overall Rank", "Core Summary", "Original Link",
]
CN_TITLE = "AI 高效使用月度 TOP1 追踪表｜按月份依次追加；每月回顾更新评分，总分与总排名自动重算"
EN_TITLE = "AI Effective Use — Monthly Top 1 Tracker | Rows appended by month; scores reviewed monthly; totals and ranks recalculated automatically"


def field(item, key, fallback=None):
    return item.get(key, item.get(fallback, "")) if fallback else item.get(key, "")


def build(items, output_path: Path, lang: str) -> None:
    is_cn = lang == "cn"
    wb = Workbook()
    wb.properties.title = "AI高效使用月度TOP1追踪表" if is_cn else "AI Effective Use Monthly Top 1 Tracker"
    ws = wb.active
    ws.title = "月度TOP1" if is_cn else "Monthly Top1"

    headers = CN_HEADERS if is_cn else EN_HEADERS
    title = CN_TITLE if is_cn else EN_TITLE

    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=12)
    c = ws.cell(row=1, column=1, value=title)
    c.fill = PatternFill("solid", fgColor=XL_TITLE)
    c.font = Font(bold=True, size=13, color=XL_HEADER_TEXT)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    for col, name in enumerate(headers, start=1):
        c = ws.cell(row=2, column=col, value=name)
        c.fill = PatternFill("solid", fgColor=XL_HEADER)
        c.font = Font(bold=True, color=XL_HEADER_TEXT)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[2].height = 24

    rows = sorted(items, key=lambda x: str(x.get("month", "")))
    data_end = 2 + len(rows)
    reserve_end = data_end + 5

    for offset, item in enumerate(rows):
        r = 3 + offset
        values = [
            item.get("month", ""),
            field(item, "title_cn" if is_cn else "title_en", "title"),
            item.get("speaker", ""),
            date.fromisoformat(str(item.get("date", "1970-01-01"))[:10]),
            int(item.get("discussion", 0)),
            int(item.get("professional", 0)),
            int(item.get("spread", 0)),
            int(item.get("influence", 0)),
            None, None,
            field(item, "summary_cn" if is_cn else "summary_en", "summary"),
            item.get("url", ""),
        ]
        for col, value in enumerate(values, start=1):
            ws.cell(row=r, column=col, value=value)

    for r in range(data_end + 1, reserve_end + 1):
        for col in range(1, 13):
            ws.cell(row=r, column=col, value=None)

    for r in range(3, RANK_END + 1):
        ws.cell(row=r, column=9, value=f'=IF(COUNT(E{r}:H{r})<4,"",SUM(E{r}:H{r}))')
        ws.cell(row=r, column=10, value=f'=IF(I{r}="","",RANK(I{r},$I$3:$I${RANK_END},0))')

    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    dv.error = "Scores must be whole numbers from 1 to 5"
    dv.errorTitle = "Score out of range"
    ws.add_data_validation(dv)
    dv.add(f"E3:H{RANK_END}")

    ws.conditional_formatting.add(
        f"J3:J{RANK_END}",
        FormulaRule(formula=["J3=1"],
                    fill=PatternFill("solid", fgColor=XL_GOOD_FILL),
                    font=Font(bold=True, color=XL_GOOD_TEXT)),
    )

    for r in range(3, reserve_end + 1):
        for col in range(1, 13):
            c = ws.cell(row=r, column=col)
            c.border = BORDER
            c.font = Font(color=XL_TEXT)
            c.alignment = Alignment(vertical="top", wrap_text=col in (2, 3, 11, 12))
            if col in (5, 6, 7, 8):
                c.fill = PatternFill("solid", fgColor=XL_INPUT)
                c.alignment = Alignment(horizontal="center", vertical="center")
            elif col in (9, 10):
                c.fill = PatternFill("solid", fgColor=XL_CALC)
                c.alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(row=r, column=4).number_format = "YYYY-MM-DD"
        ws.cell(row=r, column=4).alignment = Alignment(horizontal="center", vertical="center")
        for col in (5, 6, 7, 8, 9, 10):
            ws.cell(row=r, column=col).number_format = "0"
        link = ws.cell(row=r, column=12)
        if link.value:
            link.hyperlink = link.value
            link.font = Font(color=XL_LINK, underline="single")

    widths = {"A": 12, "B": 40, "C": 30, "D": 14,
              "E": 16, "F": 18, "G": 16, "H": 12,
              "I": 12, "J": 12, "K": 58, "L": 44}
    for col, width in widths.items():
        ws.column_dimensions[col].width = width

    ws.freeze_panes = "E3"
    ws.auto_filter.ref = f"A2:L{reserve_end}"
    ws.sheet_view.showGridLines = False
    wb.save(output_path)


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: create_trackers.py <data.json> <output_dir>", file=sys.stderr)
        sys.exit(2)
    data_path = Path(sys.argv[1]).resolve()
    out_dir = Path(sys.argv[2]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    with data_path.open("r", encoding="utf-8") as f:
        items = json.load(f)
    if not isinstance(items, list):
        raise ValueError("Master data must be a JSON array of item objects")

    targets = [
        out_dir / "AI高效使用月度TOP1追踪表.xlsx",
        out_dir / "AI_Effective_Use_Top1_Tracker_EN.xlsx",
    ]
    existing = [p for p in targets if p.exists()]
    if existing:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = out_dir / ".ai-top1-backups" / stamp
        backup_dir.mkdir(parents=True, exist_ok=True)
        for p in existing:
            shutil.copy2(p, backup_dir / p.name)

    build(items, targets[0], "cn")
    build(items, targets[1], "en")
    print("Generated:")
    for p in targets:
        print(p)
    if existing:
        print(f"Backups: {backup_dir}")


if __name__ == "__main__":
    main()
