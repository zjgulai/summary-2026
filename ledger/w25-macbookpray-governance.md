# W25 台账｜第四机治理收口（MacBook Pro pray，2027-01-03）

执行机：Pray.Chow 的 MacBook Pro（`$HOME=/Users/pray`）。输入：W22 技能盘点（731 项）、W23 缺口分析、W24 精读结果、本机 Sage-Native-soul 克隆（commit b676f4e）。方法：soul_ref 逐卡对照灵魂仓 108 项能力目录；同名技能漂移取 5 项与既有卡相关者在两台机器上逐文件哈希比对；B 级子项目 README 扫读，有独立方法且有门禁测试实物的升级建卡；Nowledge 差额用只读接口继续枚举。所有源目录只读；测试在 `/tmp/ok-venv` 临时环境运行。

## 1. soul_ref 校对（66 张域卡 → 68 张）

对照物：`~/project/Sage_hub/Sage-Native-soul/drafts/analysis/tri-repo-master-audit-20261221/w6-capability-matrix.csv`（108 项能力，含 capability_id 与 capability_name）。本机克隆与 CHARTER 所指灵魂仓同一谱系（D01–D10 编码一致），但克隆内无 `contracts/` 目录，W23 所记「contracts 52」应更正为 `docs/contracts/`（2 份）。

| 结论 | 数量 | 说明 |
|---|---|---|
| 卡引用的子模块编码全部存在于灵魂仓目录 | 18/18 | D01-02/06/09/11、D03-05、D04-02、D07-02、D08-01/02/03/06/10、D09-01/04、D10-02/03/04/05 |
| 域级名称一致 | 10/10 | 与本仓 README 十域表一致 |
| 误标 | 1 | L-049 原标「D07-02 技能供给契约」，灵魂仓 D07-02 实为「证据血缘追踪与同源敞口披露器」；已改为 D08-10 能力登记准入，并注明灵魂仓无「技能契约测试」对应项 |
| 域级→子模块升级 | 6 | L-060→D06-04（SHA-256 锚定）、L-061→D07-01（同源维度）、L-062→D06-05（候选审核发布）、L-063→D07-03+D07-04（分歧记录＋不可篡改）、L-064→D08-05（预留/消耗/释放账本）、L-067→D06-01（冻结权分离） |
| 保持域级 | 1 | L-065 短视频流水线在灵魂仓无同构能力项，保持 D04 域级对标 |

供给卡 29 张按惯例不设 soul_ref（0/29），validator 不要求。

## 2. 同名技能漂移比对（5 项）

比对方法：两机分别对技能目录逐文件 SHA-256（取前 8 位）并统计行数/字节数/mtime。Mac mini 副本只读枚举，未复制到本机。

| 技能 | pray 副本 | Mac mini 副本 | 差异性质 |
|---|---|---|---|
| skill-creator（↔S-06 技能设计标准化） | `.agents` 21 文件／`.claude` 19 文件，SKILL.md 480 行，mtime 2026-03-26/05-02，带 `.openskills.json`（来源 anthropics/claude-plugins-official） | `.agents`＝`.claude` 18 文件，SKILL.md 486 行，mtime 2026-08-12 | **同源不同版本**：14 文件哈希相同，4 文件不同（LICENSE.txt、SKILL.md、scripts/improve_description.py、scripts/run_loop.py）；mini 版更新（晚 3～4 个月） |
| find-skills（↔S-17 DSH 插件获取闭环） | `.claude` 1 文件＋`.magpie-library` 标记，5,446 B／143 行，mtime 2026-10-14 | `.agents`＝`.claude` 1 文件，5,472 B／142 行，mtime 2026-08-12 | **同源小改**：章节结构（14 个标题）完全一致，字节数差 26、行数差 1；未做行级 diff（跨机） |
| company-research（↔S-02 公司深度调研） | `~/技能库/skills-genspark/` 单文件 9,133 B／372 行，version 1.0.0，author claude-office-skills，mtime 2026-09-24 | `.agents`＝`.claude` 17 文件／49,590 B，SKILL.md 113 行，带 eval-reports／references／scripts／tests，mtime 2026-09-16 | **不同谱系同名**：一方是通用尽调单文件技能，另一方是 p2s 多文件技能（含评测报告与红用例）；不可互为版本 |
| code-review（↔S-11 Agent 工程六技能） | `.claude` 3 文件，SKILL.md 6,422 B／88 行明文（双轴 Standards/Spec 审查），mtime 2026-10-14 | `.agents`＝`.claude` 2 文件，SKILL.md 10,518 B **二进制（`file` 判为 data）**，mtime 2026-09-01；`agents/openai.yaml` 描述「按规范和 spec 审查 diff」 | **Mac mini 副本损坏/非明文**；从 openai.yaml 描述看为同一技能 |
| tdd | `.claude` 3,697 B 明文，mtime 2026-10-14 | `.agents` 7,550 B **二进制**，mtime 2026-09-01 | 同上 |

### 2.1 附带发现：Mac mini 上 10 个 SKILL.md 为二进制

扫描 `~/.agents/skills/*/SKILL.md` 与 `~/.claude/skills/*/SKILL.md`，以下 10 个技能的 SKILL.md 前 200 字节无 `name:` 且 `file` 判为 data：code-review、implement、loopx、macos-harness、setup-matt-pocock-skills、tdd、to-spec、to-tickets、wechat-video-skill、agent-reach（agent-reach 两个库副本哈希不同，其余 9 个两库副本相同）。mtime 集中在 2026-08-17～10-15。本机（pray）同名技能为明文。**原因未查明**（可能是同步/加密工具产物，与 L-044 密文工作树处置同类现象，但未证实）。建议：从明文机器重新安装这 10 个技能；本轮未改动 Mac mini 任何文件。

### 2.2 漂移口径更正

W22 台账「同名漂移 87 项」按行计；按技能名去重后为 76 个技能名（93 行，含 `.agents` 与 `.claude` 双库）。其中 `deep-research` 等在 Mac mini 上不存在，其漂移对象是 W10 的 MacBook Air 台账而非 Mac mini。本轮只比对 5 项，其余 71 项登记不展开。

## 3. B 级子项目 README 扫读

| 子项目 | 扫读结论 | 处置 |
|---|---|---|
| medical_audit | 面向单院 HIS 数据的医疗/医保审计产品；git 815 次提交（2026-05-31～08-09）；85 个测试文件（knowledge_query 61／agent_runtime 15／contract_audit 9）；两条机制有代码锚点且门禁测试可实跑 | **升级建卡** L-068（案件正式报告门禁，3/3）、L-069（索引版本激活与回滚，2/2） |
| xpert | 1,179 题零售电商评测答案资产库；门禁脚本 `tmp/qa_package.py` 451 行＋G0–G8 文档；脚本对真实数据可实跑 | **升级建卡** S-30（评测答案包质量门禁，IMPL-GATE） |
| hot_article | 小红书/知乎 AI 内容生产工作台；项目测试 136 个文件（backend/tests 49 等）；README 偏部署状态，DESIGN 为 UI 设计契约 | 只登记；产品型应用，本轮未见独立于既有卡的方法 |
| stock_markting_ana | 投资研究资料库（00–90 十一阶段目录），无 README；28 个 test 文件 | 只登记 |
| ecom_ana_overview | 母婴跨境电商数据分析项目，README 63 行；9 个 test 文件 | 只登记 |
| data_ana | 数据分析问题资料库，README 21 行；6 个 test 文件 | 只登记 |
| business_insight | 商业计划书/路演材料，无测试 | 只登记 |
| 其余（Documents/Codex 等） | 未扫读 | 留待后续机器或放弃 |

## 4. 测试实物与复算命令

临时环境 `/tmp/ok-venv`（Python 3.14.7；本轮补装 sqlalchemy、aiosqlite、psycopg[binary]、greenlet、numpy，未写入任何源目录）。

```bash
cd ~/project/medical_audit && PYTHONPATH=src /tmp/ok-venv/bin/python -m pytest -q \
  tests/knowledge_query/test_cli_index_activation.py \
  tests/knowledge_query/test_case_review_report_gate.py \
  tests/contract_audit/test_confirmation.py tests/contract_audit/test_output_v3.py tests/contract_audit/test_result_store.py \
  -p no:cacheprovider
# 结果：86 passed, 2 skipped（confirmation 2 项跳过）
cd ~/project/xpert && python3 -B tmp/qa_package.py answers/<首个题包目录>   # 27 FAIL, 3 WARN
for T in $(ls -d answers/7* | head -40); do python3 -B tmp/qa_package.py "$T" | tail -1; done   # 40/40 有 FAIL
```

未实跑：medical_audit 的 4 个 `*_api.py` 测试（缺 `pymupdf`，未安装）、agent_runtime 15 个文件、knowledge_query 其余 59 个文件；xpert 全量 1,179 包。

## 5. Nowledge 差额复查

| 口径 | 数值 | 来源 |
|---|---|---|
| stats active | 2,058 | `nmem stats` |
| 列表接口 total | 815 | `nmem memories list -n 5000 -j`；全部 `space_id=default`；创建时间 **2026-10-28～2026-11-17（20 天）** |
| 按类型求和 | 815 | fact 177／preference 23／decision 56／plan 36／procedure 137／learning 75／context 171／event 140 |
| fs by-date 求和 | ≥1,406 | 26 个日期目录（至 2026-11-30），其中 3 个目录在 201 条处截断 |
| instance-stats memory_count | 2,058 | `nmem instance-stats`（message_count 236,290，source_count 1,733） |

结论：**差额部分解释、整体仍无法闭合**。列表接口只暴露 2026-10-28～11-17 的 815 条，而 fs by-date 覆盖到 11-30 且合计已 ≥1,406，说明至少 591 条差额是列表接口可见窗口之外的条目；剩余 ≥652 条（含 3 个被截断的日期目录）用现有只读接口无法枚举，`/memories/2026`、`/memories/2025` 目录不存在。登记为**未解释**，不 dump 正文，不再追加尝试。

## 6. 漂移与未决登记

- W23 所记 Sage-Native-soul「contracts 52」更正：本机克隆为 `docs/contracts/` 2 份＋`docs/specs/` 8 份＋`docs/governance/` 6 份。
- Mac mini 10 个 SKILL.md 二进制化，原因未查明（§2.1）。
- Nowledge 差额 ≥652 条未解释（§5）。
- xpert README 所述「178 题可作业池中 96 题直通门禁」未复算；本轮前 40 包 0 直通。
- medical_audit 真实 PostgreSQL 路径、agent_runtime 测试未实跑。
- `ai_nlp_voc` 全量 162 项失败未逐条归因（继承 W24）。
- `~/project/Sage_hub/Career/` 根目录 `.pem` 文件未动（继承 W24，已告知用户）。
- W22 盘点明细约 18.8 MB 入仓体积，未向用户提出是否瘦身（继承）。

## 7. 本轮写入

- 新卡：`domains/D07/L-068-审计案件正式报告门禁.md`、`domains/D06/L-069-知识库索引版本激活与回滚.md`、`supply/S-30-评测答案包质量门禁.md`。
- soul_ref 修订 7 卡：L-049（误标校正）、L-060、L-061、L-062、L-063、L-064、L-067。
- 索引与综述：INDEX.md（+3 行）、domains/D06 与 D07 README（各 +1 行）、supply/README.md（W25 节）、README.md（卡数与证据态计数按文件实数刷新：68 域卡＝IMPL-GATE 43／IMPL-PART 19／SPEC-ONLY 3／DESIGN 3；29 供给卡＝SPEC-ONLY 14／IMPL-PART 8／IMPL-GATE 7）。
- EXECUTION-PLAN.md §十二 新增 Wave 25；HANDOFF-PROMPT.md 新增 §11。
