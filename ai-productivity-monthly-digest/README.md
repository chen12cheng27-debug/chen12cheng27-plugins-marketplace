# AI 高效使用月度精选 / AI Productivity Monthly Digest

每月筛选**上月新出现**的 AI 高效使用方法 Top 1，按讨论热度、专业评价、转发传播、影响力四维评分，维护中英双语动态追踪表，并推送中英文内容概述。严格去重，不覆盖历史月份，不拿累计榜首补位。

A WorkBuddy plugin that produces a deduplicated monthly digest of the best newly published content on using AI effectively, with paired Chinese/English tracking spreadsheets and standalone bilingual summaries.

## 组件 / Components

- **技能 / Skill**: `ai-productivity-monthly-digest`
- 连接器 / Connectors: 无 / none
- 命令行工具 / CLI: 无 / none
- 首次使用无需授权 / No authorization needed on first use.

## 触发方式 / Trigger phrases

- `每月 AI 高效使用 Top1`
- `月度 AI 内容追踪`
- `AI productivity digest`
- `monthly AI Top 1`

## 交付物 / Deliverables

- `AI高效使用月度TOP1追踪表.xlsx`（sheet 月度TOP1）
- `AI_Effective_Use_Top1_Tracker_EN.xlsx`（sheet Monthly Top1）
- 本月 Top 1 中文概述 + 独立英文概述 / standalone CN + EN summaries

## 安装 / Install

从市场安装 / Install from the marketplace:

```
/plugin install ai-productivity-monthly-digest@workbuddy-plugins-local
```

若从 GitHub 源码安装，先添加市场再安装 / From source:

```
/plugin marketplace add <owner>/ai-productivity-monthly-digest
/plugin install ai-productivity-monthly-digest@<marketplace-name>
```

## 依赖 / Requirements

- Python 3 + openpyxl（建表脚本）
- 主数据文件 `<workspace>/ai-top1-data.json`
- 去重清单 `<workspace>/.workbuddy/ai-top1-ledger.md`

详见技能目录内 `skills/ai-productivity-monthly-digest/README.md`。
