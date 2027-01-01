# W16 台账：MacBook Air (7) 全量盘点

执行机：MacBook Air (7)，`$HOME=/Users/lute`；扫描日期 2027-01-01。只读源目录。口径与 W10/W15 一致，脚本 `scripts/build_w16_inventory.py`（文档类）、`scripts/build_w15_media_inventory.py air`（媒体与数据）、`nmem` CLI 元数据（Nowledge 本机实例）。

## 1. 文档类成果（`w16-air-inventory.csv`）

- 候选总数 **8443**（mtime 在 2026 年或文件名含 2026 锚点；文档/代码/表格/矢量扩展名白名单）。
- 与 MacBook Pro (626) 台账字节级相同（sha8 命中）**201**；与 Mac mini 台账同名同体积 **358**；**净新增 7884**。
- 扩展名：.md 2560、.txt 1514、.json 1289、.py 1120、.html 954、.svg 672、.pdf 162、.sh 97。

| 二级目录 | 候选 | 镜像(626/mini) | 净新增 |
|---|---:|---:|---:|
| Project/audit_multi_content | 6490 | 420 | 6070 |
| Project/Knowledge | 876 | 17 | 859 |
| Project/mas_router_method | 450 | 93 | 357 |
| Project/Brand_agent | 223 | 3 | 220 |
| Desktop/workflows | 145 | 1 | 144 |
| Project/PMO | 139 | 17 | 122 |
| Project/test | 57 | 1 | 56 |
| Project/mcp-setup | 10 | 0 | 10 |
| Project/trainning | 8 | 0 | 8 |
| Documents/arch-diagrams | 7 | 0 | 7 |
| Documents/kimi | 6 | 0 | 6 |
| Project/audit_brand_content_dirty_backup_20261216-105623 | 5 | 4 | 1 |
| Project/Design | 4 | 0 | 4 |
| Desktop/626-skills分类 | 2 | 1 | 1 |

### 体量桶（不入明细，只记数量/体积，`w16-air-bulk.csv`）

| 桶 | 文件数 | 体积 MB | 说明 |
|---|---:|---:|---|
| bulk:run-dump | 46114 | 2348.8 | 运行/检查流水导出与数据湖分析输出（原始数据不入仓） |
| bulk:skills-mirror | 5470 | 69.7 | 第三方技能正文镜像与分类副本（正文不入仓） |
| bulk:zip-snapshot | 582 | 16.2 | Downloads 中项目仓的早期解压快照（以 Project 下现行副本为准） |
| bulk:third-party-source | 358 | 3.5 | 为源码阅读解压的第三方仓正文；用户自撰挖掘报告保留在 core |

排除说明：`~/Project/PMO/lute_job_sum` 为个人述职类目录，整目录不登记；`.pem/.key` 等凭据文件按扩展名与关键字双重排除。

## 2. 媒体与数据资产（W15 口径，`w15-media-inventory-air.csv` / `w15-media-summary-air.csv`）

- 2026 年媒体/数据文件 **18134** 个，约 **9.69 GB**（明细 1389 行，目录粒度折叠）。
- 类型分布：视频 386 个 / 6795 MB、图片(位图) 5507 个 / 2943 MB、数据表 1140 个 / 130 MB、数据JSON 10196 个 / 49 MB、图片(矢量) 905 个 / 3 MB。
- 用途分布：数据集/样本 13832 个 / 7301 MB、品牌/图标资产 1458 个 / 96 MB、文档配图 1152 个 / 341 MB、生成/渲染产物 657 个 / 6 MB、截图/过程件 508 个 / 1077 MB、其他 420 个 / 1060 MB、其他数据 107 个 / 39 MB。

> 用途判定为路径正则启发式；本次修正了 `Brand_Data_Lake` 被误判为「品牌资产」的规则（新增数据湖规则优先），抓取素材现归「数据集/样本」。完整类型×用途交叉见 `w15-media-summary-air.csv`。

| 项目 | 2026 文件数 | 体积 MB |
|---|---:|---:|
| Brand_agent | 13888 | 7342.5 |
| audit_multi_content-main | 1739 | 2302.5 |
| audit_multi_content | 1015 | 110.3 |
| Knowledge | 1090 | 73.5 |
| PMO | 110 | 60.3 |
| test | 32 | 8.7 |
| 31-agt-031-绘影-视觉视频与素材生产 | 14 | 5.0 |
| 49-agt-048-积知-知识技能与Playbook治理 | 2 | 3.8 |
| MinMax | 1 | 3.0 |
| medicube-real-execution | 1 | 2.3 |

设计源文件 0；Photos/Movies 按用户选择未扫。

## 3. 技能目录去重

- `~/.claude/skills` 147 项：137 项 SKILL.md 与 W7 台账字节级相同；6 项漂移待 W17 处理；4 项名称不在台账：design-md-report-ppt-pipeline、grill-me、magpie-skills、prove-empty-conclusions。
- `~/.agents/skills`：design-md-report-ppt-pipeline、prove-empty-conclusions 两项（均不在 W10 台账），另有 `.nowledge-mem` 目录与 2 个 loopx 配置文件。
- `~/Desktop/626-skills分类`：625 个技能的分类副本，内含 51 个岗位类目（agt-001..050 + 待确认）；技能正文按第三方正文不入仓，分类体系与两份分类明细 HTML 入 core 待评估。

## 4. Nowledge Mem 本机实例（`w16-air-nowledge.csv`，仅元数据，零正文）

- 服务：CLI/Server v0.10.125，local 模式，status ok。
- 记忆 **282** 条（2026-10：105，2026-11：177）；来源 agent 231 / opencode 24 / cli 11 / library 8 / ai-now 8。
- 线程 **397** 条，消息 **99,901** 条（中位 9，最大 4,052）；来源 claude-code 303 / opencode 82 / kimi-work 8 / AI Now 2 / codex 2；项目分布 evals 110、audit_multi_content 105、mas_router_method 93、PMO 16、未标注 56。
- 与 W9（Mac mini 实例 9,553 条记忆）关系：W9 台账无内容哈希，无法做字节级去重；按标题关键词与 W9 82 个簇名比对，重合 51 条（仅作弱参考）。本机实例按独立设备实例登记。

| unit_type | 条数 | 平均重要度 | 与 W9 簇名关键词重合 | 主要月份 |
|---|---:|---:|---:|---|
| fact | 46 | 0.68 | 7 | 2026-11 |
| plan | 45 | 0.7 | 4 | 2026-11 |
| procedure | 43 | 0.7 | 11 | 2026-10 |
| event | 41 | 0.7 | 7 | 2026-11 |
| learning | 41 | 0.73 | 11 | 2026-11 |
| decision | 35 | 0.84 | 7 | 2026-11 |
| context | 23 | 0.78 | 4 | 2026-11 |
| preference | 8 | 0.7 | 0 | 2026-11 |

## 5. W17 候选入口（待精读与代码级核验）

- `~/Project/audit_multi_content`（内容治理/Guard 项目：ADR 26、contracts 13、tests 34、research/governance 证据链、research/distill 写作规范与 verify_citations.py、Guard 交接材料）：本机独有项目，W10 台账 0 命中。
- `~/Project/mas_router_method`（docs 91、scripts 33、skills 180、reports 18：ANB 路由方法实验）：本机独有。
- `~/Project/Brand_agent`（品牌营销 MAS：PRD/OGSM/多品牌矩阵报告，数据湖本体已分桶）与 `~/Project/PMO`（OGSM 72、pr_all_in_one_analysis 等）。
- `~/Desktop/workflows`（ad-tvc / drama-series / mv 工作流，AUTHORING.md）、`~/Documents/arch-diagrams`（medicube / monid 执行图）、`~/Project/Knowledge`（FastGPT 多租户部署与隔离 CVE 证据）。
- `~/.claude/skills` 4 项净新增与 6 项漂移；`Downloads/SOP_Nowledge_Mem_…规范.md`（与 W9 S-21 同源，待哈希比对）。
