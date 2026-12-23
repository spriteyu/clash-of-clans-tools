# 部落冲突（Clash of Clans）数据工具

三个东西：

1. **TH8–TH19 + 夜世界 全量数据页** — `部落冲突_TH8-TH19_全数据.html`，单文件、离线可用。主世界 173 个可升级项目 / 2601 条等级数据；建筑大师基地（夜世界）BH1–BH10 共 48 个项目 / 511 条等级数据；1024 张游戏原图全部内联。按大本营筛选（TH8 起 / BH1 起）、按分类/资源/名称过滤，点任意一行展开逐级明细和各级外观图。资源建筑（收集器/矿井/储存罐/宝石矿井）显示当前等级的单座容量与产量，逐级明细含每一级的容量/产量列。
   - 顶栏「世界」切换 **主世界（家乡）** 与 **建筑大师基地（夜世界）**，两套数据、分类、资源、进度完全隔离，互不混淆。
   - 顶部「账号」可添加多个账号（如 TH8 3 工人 / TH9 4 工人），各自独立保存主世界大本营、工人数、各项目等级、村庄快照，以及夜世界的 BH 等级、夜世界进度和夜世界快照；导入只写入当前选中账号。
   - 「村庄数据」列出导入后对应世界的全部项目（同级合并、混级分行），显示升级中剩余时间与后续还需。导入游戏导出的 JSON 时，主世界（`buildings` 等）与夜世界（`buildings2 / traps2 / units2 / heroes2`）分别保存，不再把夜世界当作“排除项”。
   - 「我的进度」按账号计算剩余资源与工期：主世界为工人线（建筑+陷阱+英雄）÷ 工人数、实验室与宠物小屋各自单线程，取最慢一条；主世界实验室还支持按每周突袭奖章商店兑换的研究药水折算（200 奖章/瓶、每周限 3 瓶，每瓶 24 倍速 1 小时 ≈ 省 23 小时；「药水」栏 0–3 瓶/周，卡片同时显示原时长与药水后时长）；夜世界为工人线（建筑+陷阱+英雄，BH6 起 2 个工人：建筑大师 + 奥托；BH1–5 只有 1 个）与星空实验室（兵种单线程），取最慢一条。
2. **村庄进度追踪器** — `demo.html`，单文件、离线可用。读取你从游戏内「设置 → 更多设置 → 数据导出」复制的 JSON，算出各建筑的剩余升级、资源缺口、以及按工人/实验室/英雄三条线的完工时间。
3. **数据流水线** — `coc_data/`，把上面两个页面生成出来。

## 为什么需要它

官方 API 只给兵种、法术、英雄等级，**建筑等级永远拿不到**。2025-06 起游戏内支持导出村庄 JSON，才有了完整数据的可能。这份代码就是基于那个导出口径做的。

## 数据从哪来

| 内容 | 来源 |
|---|---|
| 费用、用时、所需大本营 | [ClashKing](https://assets.clashk.ing/static_data) 解析的客户端静态数据（`buildings/troops/heroes/pets/spells/traps/equipment.json`），每个等级的 `build_cost` / `build_time` / `required_townhall` 都是原始值 |
| 夜世界（BH1–BH10） | 同一份静态数据里 `village: "builderBase"` 的建筑 / 陷阱 / 兵种 / 英雄；数量与城墙数按 `Builder Hall` 各级 `unlocks` 累计 |
| 资源建筑容量 / 产量 | Clash of Clans 社区 Wiki 资源建筑等级表（`coc_data/wiki_assets/`，2026-12-21 抓取；按等级号注入 `cap` / `prod`） |
| 城墙数量 | 主世界取自 Clash of Clans 社区 Wiki 的 `NumberAvailable` 模板 |
| 各等级外观图、图标、资源图标 | ClashKing 资源库 `assets.clashk.ing` |
| 游戏 Logo | 官方社区 Wiki |

静态数据是干数据，缺中文名、缺图；Wiki 有中文和排版但没有结构化字段。所以两边各取一半：**数值用客户端静态数据，名称和图片用 Wiki/CDN**。

> 法术解锁大本营已修正：`sd_spells.json` 的 `required_townhall` 只按实验室等级算（1 级多为 TH3），`build_official.py` 取 max(实验室所需 TH, 法术工厂 / 暗黑法术工厂在该法术 `production_building_level` 所需 TH)：闪电 TH5、治疗 TH6、狂暴 TH7、毒药/地震 TH8、跳跃/冰冻/急速/骷髅 TH9、克隆/蝙蝠 TH10、隐形 TH11、疯长 TH12、召回 TH13、冰块 TH14、复活/愤怒 TH15、图腾 TH16、英勇 TH17。

## 目录

```
coc_data/
  fetch_cats.py      拉取 Wiki 分类成员 → cats.json
  fetch_pages.py     批量抓 Wiki 页面 wikitext → pages_all.json
  fetch_assets.py    按 manifest 下载全部等级图片 → assets_all.json
  compress_assets.py 图片缩到 96px / webp q72 → assets_min.json
  build_official.py  ★ 用官方静态数据构建条目 → final_all.json
  fetch_icons_official.py  按官方条目名补齐图标
  build_final.py     汇总 + logo → page_data.json
  build_bb.py        ★ 构建夜世界数据集（含图标下载/缓存 bb_icons_store.json）→ bb_data.json
  build_res_caps.py  注入资源建筑逐级容量/产量（读 wiki_assets/）→ page_data.json / bb_data.json / res_caps.json
  wiki_assets/       Wiki 资源建筑页原始 JSON（Elixir Collector / Gold Mine / Storage / Drill / Gem Mine）
  gen_page.py        ★ 生成 TH8–TH19 + 夜世界 全数据页
  # 以下为早期 Wiki 解析路线（TH8–TH11 表格用）
  core.py / build.py / final.py / generate.py / gen_html.py / xlsxw.py
  fetch.py           抓取抓 Wiki 页面 → raw_main.json
tracker/
  gen_ninja.py       生成追踪器页面
  make_demo.py       把真实导出洗成示例档案（压等级、清 tag）
  fetch_official.py  官方 API 拉取玩家档案 → official_*.json（供数据页导入）
  fetch_icons.py     图标抓取（base64 内联）
  village_demo.json  示例村庄（#DEMO0000，刚升 8 本）
```

## 官方 API 导入（可选）

数据页支持导入官方 API 的玩家档案，但**官方 API 只有大本营、英雄、兵种（含宠物、攻城器械）、法术、英雄装备的等级；建筑、陷阱、城墙等级和工人数永远拿不到**——这是 Supercell 接口本身的限制，ClashAlly 之类只输标签的 App 也只能拿到这些。建筑/城墙的完整进度仍需游戏内导出。

纯静态网页没法直接调官方 API（key 绑定 IP 白名单，接口也不返回 CORS 头），所以用本地脚本拉取再拖进页面：

```bash
# 1. developer.clashofclans.com 注册 → 创建 API Key（IP 白名单填当前公网 IP；
#    不想绑自己 IP 就填 45.79.218.79 并加 --royale-proxy）→ 复制 JWT
python tracker/fetch_official.py "#R8RUGRQ08" --token "eyJ..."
# 也可以先 set COC_API_TOKEN=...，或不传 --token 让脚本提示输入（不回显）
# 输出 official_R8RUGRQ08.json → 拖进数据页「我的进度」即可
```

- 只覆盖 API 返回的项目；建筑 / 陷阱 / 城墙 / 工人数保留当前填写内容，要补全再导入游戏内导出文件。
- 文件名和格式也兼容直接粘贴 `/players/{tag}` 的原始响应 JSON。
- token 和生成的 `official_*.json` 只在本机使用，后者已加入 `.gitignore`。

## 用法

```bash
# 1. 重新生成全量数据页（需要能访问外网，脚本内走 127.0.0.1:7897 代理）
python coc_data/build_official.py
python coc_data/fetch_icons_official.py   # 首次慢，之后走 icons_store.json 缓存
python coc_data/build_final.py
python coc_data/build_bb.py              # 夜世界：下载/合并图标 → coc_data/bb_data.json
python coc_data/build_res_caps.py        # 注入资源建筑逐级容量/产量（主世界 + 夜世界）
python coc_data/gen_page.py               # → 部落冲突_TH8-TH19_全数据.html

# 2. 生成自己的追踪器页面（先把导出存成 tracker/village.json）
python tracker/gen_ninja.py tracker/village.json 我的村庄.html

# 3. 早期 Wiki 路线（TH8–TH11 表格）
cd coc_data && python generate.py && python gen_html.py
```

`build_official.py` 只依赖 `sd_*.json`（已随仓库提交）和 `assets_min.json`（体积大，已 gitignore，需要先跑 `fetch_assets.py` + `compress_assets.py` 重建）。

数据页「我的进度」的导入有三种方式：选文件（不限后缀）、把文件拖进页面、点「粘贴导入」直接粘文本（自动去 BOM、截取最外层 `{...}`）。如果选文件没反应，用「粘贴导入」即可。

## 数据口径

- 每行代表「升到该等级」的一次升级，费用和用时取该等级的值。
- 小计 = 单次花费 × 该大本营可建数量；数量按大本营解锁记录逐级累加。
- 英雄装备消耗矿石（闪耀/流光/星辉），不占工人也不占实验室，无等待时间。
- 工期口径：工人线（建筑、陷阱、英雄升级都占工人，总工时 ÷ 工人数并行）、实验室（兵种/法术/攻城器械，单线程）、宠物小屋（单线程，不占工人也不占实验室）三条队列并行，整体完工取最慢的一条；城墙与英雄装备瞬时完成。
- 资源建筑容量/产量为**单座**数值（与生命值口径一致），取自 Wiki 等级表；圣水收集器/金矿/暗黑重油钻井按「/时」，宝石矿井按「/天」（产量为小数，容量为一次可收取上限）。
- 小队兵种（Squad Barracks，最新版本新增系统）暂未收录，其等级 1 的数值与解锁大本营不匹配，待官方稳定后再补。
- 夜世界：建筑大师大本营的 `required_townhall` 为空，按「升到 LvN 需要 BH(N-1)」对齐主世界口径；`Army Camp`（1 级、0 费用）、`B.O.T.O's Shack` 等一次性建筑仅用于导入识别；`Reinforcement Camp`、`B.O.B Control` 的解锁 BH 以 Builder Hall 的 unlocks 为准。部分兵种/英雄的最高等级在源数据里 `upgrade_cost/upgrade_time` 为 0（显示 —、统计按 0）。工人数：BH1–5 为 1 人，BH6 起 2 人（建筑大师 + 奥托）；兵种在星空实验室单线程升级；城墙与部分即时升级不耗时间。

## 免责

本项目与 Supercell 无关联。游戏图片版权归 Supercell 所有，仅供个人学习与数据整理使用，请勿商用。
