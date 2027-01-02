# W24 台账：Pray.Chow 的 MacBook Pro 净新增精读与代码级核验

执行机同 W22/W23；输入 W23 的 14 个候选簇与 4 项自撰技能；对照 INDEX（W23 时点 84 卡）。方法：每个候选簇先列代码与测试实物，能实跑的本机实跑并记录通过数，断言逐条锚到 file:line；测试跑不起来或实物不在的如实降级。源目录只读，临时虚拟环境建在 `/tmp`，不写入任何被精读的仓库。全部路径以 `$HOME=/Users/pray` 为根。

## 1. 建卡（7 张原子卡＋3 张供给卡）

| 卡 | 域 | 主题 | 证据态 | 代码锚点（节选） | 本机实跑 |
|---|---|---|---|---|---|
| L-060 | D06 | 数据资产登记簿（sage_data_asset） | IMPL-PART | `_registry/registry.json`（assets 21、自述派生）、`copy-log.json` 1,526 条、`checksums.sha256` 1,562 行 | `shasum -c` 1,562/1,562 OK；仓内无生成/比对脚本与测试 → PART |
| L-061 | D07 | 可执行轻量级本体（lightweight_ontology/ontokit） | IMPL-GATE | `tests/test_zero_shared_logic.py:65`、`independent_checker.py:29/:544/:573`、`mutate_runner.py:576–:662`、`server.py:484–:582`、`ast_probes.py:521` | 临时 venv，34/34 通过 |
| L-062 | D06 | 问答日志信号驱动草稿（kb-nativo） | IMPL-GATE | `experience_drafter.py:27–:31/:329/:453`、`textops.py:59`、`tests/test_experience_drafter.py:80/:112` | 仓内 `.venv`，246/246 通过；草稿 24 张（draft 21／promoted 2／stable 1） |
| L-063 | D07 | 口径冲突台账与 hold 卡隔离（AD-Agent） | IMPL-GATE | `CONFLICTS.md`（C1–C29，两表 55 行）、`kb_bot/kb.py:247`、`kb_audit.py:136/:160`、`tests/test_ontokit_bot_hold_gate.py:35/:65/:81` | 临时 venv，260/260 通过 |
| L-064 | D08 | 外呼配额账本（ST-Workbench） | IMPL-GATE | `live_quota_ledger.py:61/:165/:233/:254/:297/:319`、`tests/unit/test_live_quota_ledger.py:122/:132` | 仓内 `.venv`，15/15 通过 |
| L-065 | D04 | 短视频多智能体流水线（hermes_evo/AI_vedio） | IMPL-PART | `src/graph/pipeline.py:110/:116/:314–:321`、`src/agents/auditor.py:33/:42/:53` | **未实跑**（无 venv，依赖含 torch/transformers）→ PART |
| L-067 | D06 | 受控词表冻结发布与数据回执（ai_nlp_voc） | IMPL-GATE（限卡内三条机制） | `voc_dictionary/release.py:55/:59/:67/:120/:211`、`postgres_deletion_receipts.py:40`、`postgres_audit.py:42/:225` | 仓内 `.venv`，锚定 3 文件 9/9 通过；**全量 2,610 通过／162 失败**（见 §3） |
| S-27 | D08 | 技能运行时契约（KB-For-Agent/50-Skills-Factory） | SPEC-ONLY | 6 份 `*.runtime.yaml`（权限/副作用/审批/证据最低等级/来源哈希/评测位） | 无加载代码与测试；全部 `lifecycle: draft`、`last_run: not_run` |
| S-28 | D10 | Sage 桌面发布与登录排障 | SPEC-ONLY | 裸 SKILL.md ×2；实现指针 `Sage/packaging-sage/scripts/accept-dmg.mjs:614` | 发布链未复跑 |
| S-29 | D09 | 仓库增量巡检与项目日报 | SPEC-ONLY | 裸 SKILL.md ×2；实现指针 `Sage/scripts/patrol-readout.mjs:52`、三个仓的 `tools/lark_daily_report.py` | 巡检/日报流程未复跑 |

编号说明：L-066 预留给 Career_map（C11），本波判定不建卡（见 §2），编号留空不补位。

## 2. 精读后不建卡（登记原因）

| 簇 | 判定 | 处置 |
|---|---|---|
| C5 Guard_Workbench（守衡判定台产品仓） | 机制已被 L-051..L-055 覆盖，本机为同一产品仓的另一份工作树 | 在 L-052 追加「W24 本机复验」：六处行号锚点逐行一致，守卫 123 项 · 0 红，回归 2/2 通过；登记守卫文件行数（1,251 vs Air 1,258）与扫描/白名单计数（258/5 vs 260/6）漂移 |
| C7 Sage-2.0 store 重构与 Sage ADR | 决策文本实物，不是新机制 | 在 S-23 追加增补：Sage 主仓 ADR 744 份（W23 时点 736，净增 8）、Sage-2.0 ADR-001–006 与 12 张票据；仅登记标题，证据态不变 |
| C9 Reddit_VOC 脚本 | 既有卡锚点复核，无新机制 | L-046 引用的 `audit_insights_dist.py:1671`（`reddit_voc_current_release_v2`）与 L-020 引用的 `validate_reddit_site_snapshot.py:1555/:1568/:1596/:2514`（`product_entity_resolution`）在本机逐行核对一致，不登记漂移 |
| C10 技能生命周期规格库（2,998 份 md） | `docs/specs/` 本机顶层仅 1 个条目，无法按 W23 设想抽 10 份 | 只登记，不抽样 |
| C11 Career_map | orgmap 为前端可视化（JS），blind-tests 为投标评审数据，未见可独立复用的机制代码与测试 | 不建卡；仓根目录含 `.pem` 文件一枚（未读取、未入库），建议迁出仓外 |
| C14 Sage-Native-soul 本地克隆 | 用于校对 soul_ref，无新机制 | 本波未逐卡校对，留 W25 |
| B 级子项目（ecom_ana_overview、stock_markting_ana、business_insight、hot_article、data_ana、medical_audit、xpert 等） | 本波未扫读 README | 留 W25 决定是否补扫 |
| 技能漂移 87 项中的 5 项版本比对 | 未执行 | 留 W25 |

## 3. 漂移登记

- **kb-nativo 回归集无执行记录**：`evals/qa-bot/README.md` 要求每周或大改后跑一轮，`results/` 为空。
- **ai_nlp_voc 全量测试不绿**：2,610 通过／162 失败（8 分 05 秒）。W24 只读到输出末尾 5 条失败用例名，162 条未逐条归因；失败不在 L-067 锚定的三个测试文件内。L-067 的 IMPL-GATE 限定于卡内三条机制。
- **Skills-Factory 评测未跑**：6 份契约 `evaluation.last_run: not_run`，`evals/` 仅 1 份套件；W23 台账「contracts 7」系把评测文件计入，以 6 为准。
- **Sage ADR 数量**：736 → 744。
- **L-052 守卫文件**：行数与扫描计数两机不同，结论相同。
- **hermes_evo 分叉**：`AI_vedio-dsh-storyboard-mvp` 与 `AI_vedio` 差异文件 6,131 个，未精读。
- **W23 体量口径**：`ai_nlp_voc` 测试文件 W23 记 244，W24 `find` 为 506（含子目录）；不影响判定。

## 4. Nowledge 差额复核（W23 未决项）

- `nmem stats` 本轮：active 2,058／archived 463／stored 2,521，线程 1,289（W23 时点 1,286）。
- `nmem fs ls /memories/by-date`：仅 26 个日期目录，全部落在 2026-10-28～11-30；逐目录计数合计 1,406，且多个目录恰为 201（列表上限）。`/memories/2026`、`/memories/2025` 返回「目录未移植」。
- 结论：文件系统视图只覆盖 2026-10/11 且被截断，**815 vs 2,058 的差额 1,243 仍未解释**；不 dump 正文，保留为未决项交 W25。

## 5. 运行环境备注

- 系统无满足 `requires-python >=3.11` 且带依赖的 Python；lightweight_ontology 与 AD-Agent 无 `.venv`，统一用 `/tmp/ok-venv`（Python 3.14）安装依赖后以 `PYTHONPATH=src` 或仓内配置实跑。kb-nativo／ST-Workbench api／Guard_Workbench／ai_nlp_voc 仓内自带 `.venv`（3.12）。
- macOS 无 `timeout` 命令；长测试用工具级超时。
- 全部被精读仓库未写入任何文件（pytest 关闭 cacheprovider，venv 在 `/tmp`）。

## 6. 复算命令

```bash
cd ~/project/Sage_hub/lightweight_ontology && PYTHONPATH=src /tmp/ok-venv/bin/python -m pytest tests -q -p no:cacheprovider
cd ~/project/Sage_hub/AD-Agent && /tmp/ok-venv/bin/python -m pytest tests -q -p no:cacheprovider
cd ~/project/Sage_hub/kb-nativo && .venv/bin/python -m pytest tests -q -p no:cacheprovider
cd ~/project/Sage_hub/ST-Workbench/apps/api && .venv/bin/python -m pytest tests/unit/test_live_quota_ledger.py tests/unit/test_tikhub_transport.py -q -p no:cacheprovider
cd ~/project/Sage_hub/sage_data_asset && shasum -a 256 -c _registry/checksums.sha256 | grep -vc ': OK$'
cd ~/project/Sage_hub/Guard_Workbench && .venv/bin/python tools/verify_decision_table.py
cd ~/project/ai_nlp_voc && .venv/bin/python -m pytest tests/test_freeze_tag_dictionary_release.py tests/service/test_postgres_deletion_receipt_store.py tests/service/test_postgres_audit_log.py -q -p no:cacheprovider
nmem fs ls /memories/by-date
```
