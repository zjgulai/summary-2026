# W23 台账：Pray.Chow 的 MacBook Pro 缺口分析

执行机同 W22；输入 `w22-macbookpray-inventory.csv`（净新增 A 39,765／B 23,412）、技能 731 项、Nowledge 元数据；对照 INDEX 84 卡（L-001..L-059、S-01..S-26）。方法：子项目 README 首屏＋docs 目录分布＋代码/测试实物存在性；所有判定附源路径，W24 再下钻到 file:line。只读源目录。

## 1. 净新增主题簇与候选卡（待 W24 精读定稿，宁缺毋滥）

| # | 主题簇 | 源路径（本机） | 2026 规模 | 与既有卡关系 | 候选处置 |
|---|---|---|---|---|---|
| C1 | 十域数据资产标准目录：按 D01–D10 分目录，`ASSET.md` 卡片为事实源，`_registry/copy-log.json` 记录源/目标路径、大小、SHA-256 | `~/project/Sage_hub/sage_data_asset/`（README 阶段 B，2026-12-24；依据文档在 data_achieve/docs/knowledge） | md 402（D02 408／D08 277） | 十域框架的本地落地件，既有卡无对应 | 新卡 L-060（D06，SPEC-ONLY 或 IMPL-PART，视 copy-log 校验脚本有无） |
| C2 | 可执行轻量级本体微内核 `ontokit`：算账公式/毛利底线/合规禁词锁成唯一口径，未登记 SKU 熔断，跨三仓接线 | `~/project/Sage_hub/lightweight_ontology/`：`src/ontokit`、`schemas/ontokit-domain-v1.schema.json`、`sage-l2-semantic-pack-v1.schema.json`、tests 8 个（含 `test_zero_shared_logic.py`、`test_independent_checker_and_probes.py`、`test_compile_and_contracts.py`） | docs 18／src 15／tests 8 | **S-13（飞书轻量级本体方案，SPEC-ONLY）的代码实现就在本机** | 新卡 L-061（D06/D07，IMPL-GATE 候选：file:line＋测试实跑）；S-13 增补实现指针 |
| C3 | AI-Native 知识资产运营平台：卡片＋QA＋术语三件套、BM25＋知识图谱双通道、问答日志/反馈驱动每日蒸馏晋升、飞书 bot/MCP/Web 三入口 | `~/project/Sage_hub/kb-nativo/`（docs/knowledge 152、evals/qa-bot 61、src/kb_ops 18、kb_bot 7、kb_mcp 5、graph_query 2、deploy/mcp 2） | md 232 | 与 L-002/L-003/L-004（知识库分层、九层对象、编译器 P0–P6）同域不同实现 | 新卡 L-062（D06，IMPL-PART/GATE 视 evals 与 kb_ops 门禁代码） |
| C4 | 广告投放知识治理：59 卡/313 原子 QA/996 节点·2039 边本体；CONFLICTS 台账＋飞书裁决台 23 项裁决的三态引用；四个消费面 | `~/project/Sage_hub/AD-Agent/`（docs/knowledge 224、brain/evals 26、src/kb_ops 23、kb_bot 11、ontokit_ad_attribution 3、graph_query 2；git 2026-12-19） | md 1,342 | S-13 已记 AD-KB 裁决台机制（C19–C23）；C3 同源代码（kb_ops/kb_bot/graph_query） | 新卡 L-063（D06/D07，IMPL-PART：裁决台账实物＋代码锚点待核） |
| C5 | 守衡判定台产品化：采集→判定→存疑→人工签核→回流→度量，卡片原地更新，盲区显式「未命中＋为什么」 | `~/project/Sage_hub/Guard_Workbench/`（PMO 791、research/governance 4、deploy/mcp；git 2026-12-25；README.dev.md 含验收命令与自证体系） | md 623 | L-051..L-055 来自 Air 的 audit_multi_content 分析稿；本机为产品仓 | 不新建卡；W24 用本仓代码回填 L-052「未命中≠合规」等卡的代码锚点（原为文档级） |
| C6 | ST-Workbench 双台架构：业务选词台＋工程采集控制台＋统一 FastAPI＋PostgreSQL 单一线性迁移链；三引擎 Provider 与配额熔断账本 | `~/project/Sage_hub/ST-Workbench/`（apps/api 986、docs/playbooks 70、ops 16；git 2026-12-30）；`data_achieve/`（Data Intelligence Hub，meltwater，docs 同构） | md 497／613 | L-013（采集降级链）、L-021（Meltwater 双通道）为 SI-Agent 侧；本机为后继工作台 | 新卡 L-064（D02/D10，IMPL-PART：Provider 熔断账本代码锚点） |
| C7 | Sage 2.0 store 重构：ADR 6／tickets 12／specs 4；Sage 主仓 docs/adr 736、notes 1,025 | `~/project/Sage_hub/Sage-2.0/docs/store-refactor/`、`~/project/Sage_hub/Sage/docs/adr/`（git 2027-01-03 仍活跃） | md 916／2,109 | S-23（Sage×DSH 接入决策簇，SPEC-ONLY，代码源 Mac-mini-bound） | S-23 增补（本机有 Sage 源码，可把决策锚到 ADR 正文与实现）；736 份 ADR 不逐份精读，按 2026-10~12 与 store/sidebars/auth 三主题抽样 |
| C8 | AI 视频流水线与 DSH 分镜 MVP：runbooks 52、pipeline_states、tenants 输出、tests 309/317 | `~/project/hermes_evo/AI_vedio/`、`AI_vedio-dsh-storyboard-mvp/` | md 1,600／1,527 | 既有卡无视频生产流水线 | 新卡 L-065（D04，IMPL-PART/GATE 视 tests 实跑） |
| C9 | Reddit VOC 历史采集审计（2026-07-14，3,195 件）与标签修复/语义审计；脚本与测试在本机 | `~/project/Reddit_VOC/docs/analysis/`、`scripts/audit_insights_dist.py`、`scripts/validate_reddit_site_snapshot.py`、`tests/test_validate_reddit_site_snapshot.py` | md 3,217 | L-020/L-046 合同锚点原在 Mac mini（:1671、:1555/1568/1596/2514） | 不新建卡；W24 在本机复核行号锚点并登记漂移；审计报告簇只登记 |
| C10 | 技能生命周期治理规格库 | `~/project/Sage_hub/sage_skill_mangage/skill管理/docs/specs/` | md 2,998 | L-012（三道质量门禁） | 不逐份读；W24 抽 10 份判是否有净新增门禁范式，否则仅登记 |
| C11 | Career_map 三宝仓：skill-library（tools 18、blind-tests 6）、src/orgmap、deliverables | `~/project/Sage_hub/Career/` | md 14,603（技能正文 27k 已入桶） | 六仓生态成员，既有卡无 Career 域 | 候选 L-066（D05 专家目录与组队：orgmap＋盲测），视 orgmap 代码 |
| C12 | PARA 知识库与技能工厂：Areas/Projects/Skills-Factory（core 260、example 224、contracts 7） | `~/KB-For-Agent/` | md 3,647 | L-005（方法原子萃取法）、S-11（any2skills） | 候选供给卡 S-27（知识库 PARA 组织＋技能工厂合同），视 contracts 内容 |
| C13 | VOC NLP 工程：标签字典 244、tests 244、playbooks 206、research 700 | `~/project/ai_nlp_voc/` | md 2,989 | L-022（VOC 维度体系）、S-13 本体 | 候选 L-067（D06：受控词表→打标 API→增量处理链），视 tests |
| C14 | Sage-Native-soul 本地克隆（灵魂仓：contracts 52、specs 8、governance 6） | `~/project/Sage_hub/Sage-Native-soul/`（git 2027-01-02） | md 79 | 既有卡 soul_ref 对标的权威仓 | 不建卡；W24 用它校对候选卡的 soul_ref，漂移登记 |

W24 精读名单（按价值密度排序）：C2 → C1 → C3/C4 → C5 回填 → C6 → C7 抽样 → C8 → C9 复核 → C11/C12/C13 → C10 抽样。其余 B 级子项目（ecom_ana_overview、stock_markting_ana、business_insight、hot_article、data_ana、medical_audit、xpert、Documents/Codex 等）在 W24 只做 README 扫读，有独立方法才升级。

## 2. Mac-mini-bound / Air-bound 项在本机的可解性

| 既有卡锚点 | 本机结果 | 处置 |
|---|---|---|
| L-046/L-020：`audit_insights_dist.py`、`validate_reddit_site_snapshot.py` | **找到**（`~/project/Reddit_VOC/scripts/`，另有 tests） | W24 复核原行号锚点，登记漂移 |
| L-048：`sidebar-entry-core.ts` | 仅在 `~/产品库/Sanbao/repository-snapshot/`（仓库快照 3 份），非活跃源 | 可作快照级复核，证据态不升级 |
| Echo `verify_daily_run.py`、`eval_history.json`；DR-T7 `followups.py`/`staleness.py`；`run_daily_t1_pipeline.py`；`audit_guardrails.py`；`anb-reusable` | **未找到** | 维持原归属机绑定，不降级既有卡 |

说明：本机盘点白名单原未含 `.ts/.tsx/.js`，W23 已发现并补入（见 §6），复核 TS 锚点时以实际 `ls`/`grep` 为准。

## 3. 技能目录净新增 602 项判定

| 类别 | 项数（约） | 判定 |
|---|---|---|
| 第三方市场/导出包（英文描述，2026-10-14 批量安装、skills-genspark 186 项 Genspark 官方导出） | ≈ 527 | C 级仅台账（CHARTER：第三方技能正文不入仓） |
| 中文第三方包（getnote×5、qws×3、dws、workctl、superset×2、container-script-deploy、coze、linpingzhi、godot 等） | ≈ 40 | C 级；其中与本机项目无关联 |
| **本机自撰、项目绑定** | **≈ 12** | W24 精读候选：`sage-release-dmg`、`sage-login-debug`（Sage 桌面发布与登录排障，2026-12）、`patrol-incremental-repo-drift`、`generate-daily-project-report`（仓库增量巡检与日报，2026-12-31）、`voc-nlp-enrichment`、`voc-labeling-api-sop`（两库各有副本）、`obsidian-gbrain-vault-governance`（绑定本机路径）→ 合并为供给卡候选 **S-28（Sage 桌面发布/排障）** 与 **S-29（仓库增量巡检＋日报）**；VOC 两项并入 C13 |
| 同名漂移 87 项 | 87 | W24 对 5 项与既有卡相关者（如 company-research 类）比对版本，其余登记 |

## 4. Nowledge 本机实例

- 列表接口 815 条 vs 统计 active 2,058（archived 463，stored 2,521）：默认空间 `default`（strict）列表 total 同为 815，**差额 1,243 未解释**（可能为其他空间或列表过滤），登记为未决；W20 时用 `nmem fs find` 按日期目录核实，不 dump 正文。
- 社区（stats 59，list 返回 20）主题：Sage.app 打包/DMG 签名与 179/179 交付矩阵审计反驳、仓库增量巡检硬约束（pnpm gate、800 行上限）、ADR-0409/0412、nmem Markdown 后缀规范与四维治理、ai_nlp_voc 打标与 BI 数据链、mas-router MKG-13/14（Air W17 已覆盖）、Sanbao 状态矩阵验收修正、ABI-Shopify 部署与恢复、数据接入 90 天路线图与 10 级私有门禁链。
- 与 W9（Mac mini）、W20（Air）比对：mas-router 簇重合；**Sage.app 发布/巡检/ADR-04xx、Sanbao 状态矩阵、ABI-Shopify 为净新增簇**，与 §3 自撰技能（S-28/S-29）同源，W24 合并精读。

## 5. 飞书 owner 维度复查

- `lark-cli drive +search --owned-by-me --as user` 翻页 7 页、去重 123 个对象，与 W6 时点数量一致；111 个在 `feishu-inventory.csv`，其余 12 个即 W6 登记的敏感排除项（凭据 1／个人数据 6／组织架构 3／未命名 2）。**净新增 0**，无需续读；W21 未读节清零状态维持。

## 6. 盘点口径修正

- 扩展名白名单补入 `.ts/.tsx/.js/.mjs/.jsx`（本机为 TS 产品仓主机），重跑 `build_w22_inventory.py` 后再跑 `grade_w22_inventory.py`；计数以重跑后 CSV 为准（见 §7）。
- 体量桶新增：`sage_workflow/xpert-skills`、`skill管理/library-backup-writeback-*`（技能副本）入 skill-corpus；`repository-snapshot`（仓库快照）入 run-dump；路径含 `archive` 段入 archive 桶。

## 7. 复算命令

```bash
cd ~/summary-2026
python3 scripts/build_w22_inventory.py && python3 scripts/grade_w22_inventory.py
python3 scripts/build_w22_skills_inventory.py && python3 scripts/build_w22_nowledge_inventory.py
lark-cli drive +search --query "" --owned-by-me --no-summary --format json --page-size 20 --as user   # 翻页至 has_more=false，与 ledger/feishu-inventory.csv 比对
ls ~/project/Sage_hub/lightweight_ontology/tests ~/project/Sage_hub/sage_data_asset/_registry
```
