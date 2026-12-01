# 部落冲突（Clash of Clans）数据工具

两个东西：

1. **村庄进度追踪器** — `demo.html`，单文件、离线可用。读取你从游戏内「设置 → 更多设置 → 数据导出」复制的 JSON，算出各建筑的剩余升级、资源缺口、以及按工人/实验室/英雄三条线的完工时间。
2. **TH8–TH11 升级数据流水线** — `coc_data/`，从 Fandom Wiki 抓 wikitext 自己解析，产出逐等级的费用/时长数据（`items.json` / `final.json`），可再生成 Excel 和网页版数据表。

## 为什么需要它

官方 API 只给兵种、法术、英雄等级，**建筑等级永远拿不到**。2025-06 起游戏内支持导出村庄 JSON，才有了完整数据的可能。这份代码就是基于那个导出口径做的。

## 目录

```
coc_data/
  fetch.py        抓取 Wiki 页面（MediaWiki API）→ raw_main.json
  core.py         表格解析核心（rowspan 展开、列偏移检测）
  build.py        条目清单 + 选列 → items.json
  final.py        生成 final.json（逐等级明细、城墙、各 TH 墙数）
  generate.py     → xlsx
  gen_html.py     → 网页版数据表
  xlsxw.py        手写的最小 xlsx writer（不依赖 openpyxl）
tracker/
  gen_ninja.py    生成追踪器页面
  make_demo.py    把真实导出洗成示例档案（压等级、清 tag）
  fetch_icons.py  图标抓取（ClashKing CDN，base64 内联）
  village_demo.json  示例村庄（#DEMO0000，刚升 8 本）
```

## 用法

```bash
# 1. 生成自己的追踪器页面（需要先把自己的导出存成 tracker/village.json）
python tracker/gen_ninja.py tracker/village.json 我的村庄.html

# 2. 重新生成数据表（脚本用相对路径，必须在 coc_data 目录下跑）
cd coc_data
python generate.py    # → xlsx
python gen_html.py    # → html
```

## 数据来源与免责

- 数值来自 [Clash of Clans Wiki](https://clashofclans.fandom.com)（Fandom），交叉校验过 Clash.Ninja。
- 图标来自 ClashKing 公共 CDN（`assets.clashk.ing`）与 Fandom 静态资源，版权归 Supercell 所有。
- 本项目与 Supercell 无关联，仅供个人学习与数据整理使用。
