# 部落冲突（Clash of Clans）数据工具

三个东西：

1. **TH8–TH19 + 夜世界 全量数据页** — `部落冲突_TH8-TH19_全数据.html`，单文件、离线可用。主世界 173 个可升级项目 / 2724 条等级数据（含城墙免费 Lv1）；建筑大师基地（夜世界）BH1–BH10 共 48 个项目 / 511 条等级数据；1024 张游戏原图全部内联。按大本营筛选（TH8 起 / BH1 起）、按分类/资源/名称过滤，点任意一行展开逐级明细和各级外观图。资源建筑（收集器/矿井/储存罐/宝石矿井）显示当前等级的单座容量与产量，逐级明细含每一级的容量/产量列。
   - 顶栏「世界」切换 **主世界（家乡）** 与 **建筑大师基地（夜世界）**，两套数据、分类、资源、进度完全隔离，互不混淆。
   - 包含「数据表」「我的进度」「资源计算器」三种模式；手动填写数据自动保存在当前浏览器本地（单份进度，无多账号与导入/导出功能）。
   - 控制区采用方案 A 双层排版：上层为非吸顶导航条（主世界/夜世界分段按钮 + 数据表/我的进度/资源计算器/全部等级表分段按钮 + 重置筛选与搜索），向下滚动即收起；工人与药水设置仅在进度/计算器模式下显示于非吸顶区。「全部等级表」归属模式组而非大本营行。
   - 吸顶区仅保留两行：大本营按钮（TH8–TH19 等分单行不换行，右端为资源筛选；窄屏等宽横滑）+ 分类图标条（单行横向滑动不换行，选中分类自动横滚入视野）。吸顶高度约 86px（桌面）。
   - 向下滚动表格时列标题行（项目 / 等级 / 费用…）像 Excel 冻结行一样固定在吸顶筛选条正下方，列宽逐列复制原表像素宽度，展开明细、窄屏横向滚动时仍对齐。
   - 「资源计算器」：输入「当前等级（0 = 未建造）→ 目标等级 + 数量」添加多行项目（同种建筑不同等级可分行），实时汇总金币/圣水/暗黑重油/矿石、总工时（全页金额与属性数值小于 1 万保持原样，1 万–1 亿以「万」精确换算显示（去末尾 0），≥1 亿以「亿」显示（最多两位小数去末尾 0））、按工人数并行后的预计完工天数（与「我的进度」队列口径一致）及最高所需大本营（超当前大本营标红）；每行可展开单座逐级费用明细，清单、黄金令牌档位与城墙支付方式存于 `coc_calc_plan_v1`（主世界与夜世界清单分开保存，令牌档位与城墙开关共用；每行支持可选 `note` 来源标签）。
   - 「资源计算器 · 城墙与跨本批量生成」：城墙 Lv1 新建免费瞬时（`build_official.py` 保留 `Wall` Lv1 的 0 费 0 时间记录），升到 Lv5 起可金币或圣水 1:1 同价替代（`altRes: '圣水'`），Lv2–4 只能金币；计算器提供「城墙 Lv5+ 用金币 / 用圣水」开关，汇总卡在金币与圣水卡副标分别标出「城墙可改圣水 / 城墙圣水刷墙」金额，数据表明细也标注「或圣水同价」。「按大本营跨度批量生成」选择项目、`从本营 → 到本营`、存量老建筑当前 Lv/数量、另有未建数量与目标方式（各阶段本满级 / 统一固定 Lv），实时预览并自动拆行：存量组从指定等级逐本推进；每本 `availCountAt(th) − availCountAt(th−1)` 的官方可建数量增量自动从 Lv0（含 Lv1 建造）升到该本目标；「另有未建数量」从 Lv0 直接升到终点目标（用于人已在目标本、新增建筑尚未买）。同种建筑现状等级参差不齐可分多次生成累加。
   - 「资源计算器 · 黄金令牌」：可分别选建筑工人加成 / 研究加成 `0%（未解锁）/ 10% / 15% / 20%`，或一键切「无折扣」「满档 20% 参考」。买令牌不会立即给 20%——两种加成在月度奖励路线按 10%→15%→20% 分档解锁，只到当月月底，下月重置，具体积分档位随赛季调整。计算器按所选当前档位对清单各级静态生效：建筑工人加成作用于建筑/陷阱/城墙资源费/英雄，研究加成作用于实验室（含星空实验室）与宠物；英雄装备矿石、宝石、城墙戒指数量不打折。费用逐级向上取整后乘数量；时间 <30 分按秒向上取整、30 分–1 天向下取整 10 分钟、>1 天向下取整到小时，再叠加实验室研究药水与工人并行。
   - 「我的进度」按手动填写的当前等级计算剩余资源与工期：主世界为工人线（建筑+陷阱+英雄）÷ 工人数、实验室与宠物小屋各自单线程，取最慢一条；主世界实验室还支持按每周突袭奖章商店兑换的研究药水折算（200 奖章/瓶、每周限 3 瓶，每瓶 24 倍速 1 小时 ≈ 省 23 小时；「药水」栏 0–3 瓶/周，卡片同时显示原时长与药水后时长）；夜世界为工人线（建筑+陷阱+英雄，BH6 起 2 个工人：建筑大师 + 奥托；BH1–5 只有 1 个）与星空实验室（兵种单线程），取最慢一条。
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

> 升级类条目错位修正（2026-12-28 全量审计）：兵种 / 法术 / 英雄 / 宠物 / 英雄装备（含夜世界兵种、英雄）在 ClashKing 里的 `upgrade_cost` / `upgrade_time` 是「从本级升到下一级」，最后一级为 0。`build_official.py` 与 `build_bb.py` 现按 `upgrade=True` / `shift=True` 错位一格记到目标等级并保留源数据最高级——此前每项的每一级费用与用时都提前了一级、最高级还少一级（野蛮人之王 114 级而非 115 级，TH18 显示 `Lv 101 → 110` 时明细里的费用其实是 102–111 级的）。`required_townhall` 仍是「本级所需大本营」，不错位（野蛮人之王 Lv1 = TH4，Lv2 起 = TH7）。
>
> 建筑数量修正：`build_official.py` 的 `UNLOCK` 改用大本营自身 `level` 累计 `unlocks`（原先用 `required_townhall`，所有建筑数量提前了一个 TH：TH8 箭塔算 6 而非 5、加农炮 6 而非 5、金币库 4 而非 3，TH9 X 连弩 3 而非 2）。城墙数量改以 Wiki `NumberAvailable` 为准：TH12/13 = 300、TH18 = 325、TH19 = 350。
>
> 夜世界：兵种 / 英雄等级编号按游戏内从解锁等级起算（`LV_OFF`：Beta Minion 3–20、Boxer Giant 3、Bomber 5、Power P.E.K.K.A 13、Cannon Cart 7、Drop Ship 11、Baby Dragon 5、Night Witch 9、Hog Glider 15、Electrofire Wizard 17、Battle Copter 15–35），同样错位并保留最高级；译名 Firecrackers → 防空火炮、Air Bombs → 空中炸弹发射器、B.O.B Control → 小博控制室。
>
> 少量单独勘误（`FIX`）：野蛮人 Lv2 研究 30 分钟、狂暴野蛮人 Lv2 30 秒、战争机器 Lv1 900,000 / 12 小时、战斗直升机 Lv15 2,500,000；源数据缺的铁匠铺 11 级（2026-12-08 加入）用 `EXTRA` 补录：31,000,000 圣水 / 15 天 12 小时 / TH18。
>
> 已知差异：逐级对比 Fandom Wiki 时，地狱之塔 Lv5（本页 4,000,000 / Wiki 4,200,000）、飓风陷阱 Lv1（1,000,000 / 1,800,000）、炸弹 Lv4 用时（30 分 / 40 分）、搜空地雷 Lv3 用时（12 小时 / 1 天）保留 ClashKing 客户端值——Revenge Tower Lv2 用时已证明 Wiki 表格会滞后（表格 14 天、Wiki 更新记录与 ClashKing 均为 11 天）。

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
  fetch_official.py  官方 API 拉取玩家档案 → official_*.json（独立脚本，全量数据页不导入）
  fetch_icons.py     图标抓取（base64 内联）
  village_demo.json  示例村庄（#DEMO0000，刚升 8 本）
```

## 官方 API 拉取脚本（独立工具，数据页不导入）

`部落冲突_TH8-TH19_全数据.html` 已移除导入功能（只用「数据表」和手动填写的「我的进度」）。以下 `tracker/` 脚本仅作独立拉取工具保留。

拉取官方 API 时要注意：**官方 API 只有大本营、英雄、兵种（含宠物、攻城器械）、法术、英雄装备的等级；建筑、陷阱、城墙等级和工人数永远拿不到**——这是 Supercell 接口本身的限制，ClashAlly 之类只输标签的 App 也只能拿到这些。建筑/城墙的完整进度仍需游戏内导出。

纯静态网页也没法直接调官方 API（key 绑定 IP 白名单，接口也不返回 CORS 头），所以用本地脚本拉取再拖进页面：

```bash
# 1. developer.clashofclans.com 注册 → 创建 API Key（IP 白名单填当前公网 IP；
#    不想绑自己 IP 就填 45.79.218.79 并加 --royale-proxy）→ 复制 JWT
python tracker/fetch_official.py "#R8RUGRQ08" --token "eyJ..."
# 也可以先 set COC_API_TOKEN=...，或不传 --token 让脚本提示输入（不回显）
# 输出 official_R8RUGRQ08.json（保存在本地，不导入全量数据页）
```

- 只覆盖 API 返回的项目；建筑 / 陷阱 / 城墙等级和工人数拿不到。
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

全量数据页的「我的进度」只需在等级框手动填数字，自动存入浏览器 `localStorage`（键名 `coc_manual_prog_v1`），刷新或重开页面不丢失。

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
