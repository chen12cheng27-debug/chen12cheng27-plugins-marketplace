# chen12cheng27-plugins-marketplace — 个人插件市场

一个 WorkBuddy 个人插件市场仓库。当前包含插件 `yan-workbuddy-skills`（阿琰的个人技能集合，内含「AI 高效使用月度精选」）：每月筛选上月新出现的 AI 高效使用方法 Top 1，四维评分，维护中英双语动态追踪表，并推送中英文内容概述。

以后新增插件时，在本仓库加一个插件目录，并在 `.codebuddy-plugin/marketplace.json` 的 `plugins[]` 里加一条记录即可，无需新建仓库。

## 安装

```bash
# 1. 添加本仓库为插件市场
/plugin marketplace add chen12cheng27-debug/chen12cheng27-plugins-marketplace

# 2. 安装插件
/plugin install yan-workbuddy-skills@chen12cheng27-plugins-marketplace
```

添加后可用 `/plugin` 的 Discover 标签浏览，`/reload-plugins` 重载。

## 仓库结构

```
.
├── .codebuddy-plugin/
│   └── marketplace.json                # 市场清单（本文件定义可用插件）
└── yan-workbuddy-skills/               # 插件本体（个人技能集合）
    ├── .codebuddy-plugin/plugin.json   # 插件清单
    ├── ai.workbuddy/assets/icon.svg    # 图标
    ├── skills/ai-productivity-monthly-digest/
    │   ├── SKILL.md
    │   ├── README.md
    │   ├── scripts/create_trackers.py
    │   ├── references/
    │   └── assets/example_data.json
    └── README.md
```

## 更新

- 插件改代码：改 `yan-workbuddy-skills/` 内的文件，提升 `.codebuddy-plugin/plugin.json` 的 `version`，再更新市场清单里的 `version`。
- 只更新市场条目：改 `marketplace.json` 后提交。
- 用户侧：`/plugin update` 或在市场开启自动更新。

## 说明

- 依赖 Python 3 + openpyxl（建表脚本）。
- 无需任何连接器或授权。
- 插件内容与独立技能包 `dist/ai-productivity-monthly-digest.zip` 一致；本仓库额外提供市场分发能力。
