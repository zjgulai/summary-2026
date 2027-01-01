---
id: S-21
title: Nowledge Mem 智能体记忆底座：4D 治理与六步落地（双 Agent 代码门禁）
layer: P（候选供给·本机系统＋代码锚定）
domain_ref: D06
evidence: IMPL-GATE
date: 2026-10-26（SOP v2.0）／2026-10-27（ADR-0118 ACCEPTED）
source:
  - /Users/lute/Project/pr-agent/docs/sop/SOP_Nowledge_Mem_智能体记忆系统与知识图谱构建规范.md（v2.0 全文精读）
  - /Users/lute/Project/SI-Agent/docs/ADR-0118-nowledge-mem-multi-phase-knowledge-graph-ingestion.md（全文精读）
  - /Users/lute/Project/pr-agent/tools/pr_intel/vicky_context.py:450/394（recall 函数与运行时调用点）
  - /Users/lute/Project/pr-agent/tests/test_vicky_nmem_recall.py、/Users/lute/Project/SI-Agent/tests/test_si_agent_nmem_recall.py
  - nmem CLI 运行实例只读回读（2027-01-01，v0.10.118 local mode）
---

# Nowledge Mem 智能体记忆底座（W9 萃取）

> 系统侧萃取：SOP v2.0 方法论＋SI 四阶段摄入应用＋运行实例 CLI 回读＋双 Agent 代码门禁。内容侧（9553 记忆/523 会话/62 成果）盘点与净新增判定见 ledger/w9-nowledge-inventory.md。

## 运行实例规模（2027-01-01 CLI 只读回读）

- **6 空间全部 strict 隔离**：default 2367 记忆/255 会话、pr-agent 815/24、si-agent 5764/214、kb-consultant-agent 100/3、source-agent 386/23、any2skills 121/4——合计 9553/523 与 stats 逐项守恒；各空间均配 Working Memory。
- **7 Agent 身份**注册（pr_guardian/global_social_lead/data_platform_steward/skill-pipeline-steward 等角色）。
- **规则 203 条＝12 active＋191 draft**：active＝5 人格内核（priority 100）＋5 仓库物理边界（priority 90）＋1 口径纪律（80）＋1 冒烟规则；draft 为蒸馏出的口径/避坑候选待晋升——规则生命周期治理在役。
- **本体 revision 66，10739 实体，open world**：12 活跃类型（CONCEPT 2985/PROCESS 1412/METHOD 1090/SYSTEM 932/DOCUMENT 917/DATASET 690/TOOL 668/TERM 637/PRODUCT 343/PROJECT 218/PLATFORM 171/COMPETITOR 26）；**词表外 5 类型如实显示**（EVENT 249/ORGANIZATION 91/PERSON 91/TEAM 46/MEDIA 38）＝开放世界漂移检测。
- 成果 Library 62 sources（6 空间）；图谱状态 degraded（attention pending reviews，诚实登记）。

## 4D 治理方法论（SOP v2.0 核心）

1. **物理隔离**：每业务 Agent 专属 Memory Space（strict 检索模式），物理阻断跨项目污染；业务口径单源维护，禁存矛盾/未获批临时结论。
2. **认知金字塔四层赋权**：核心准则 Importance 1.0 Timeless（decision：人格/决策优先级/红线，随 Context 必注入）→业务口径 0.9（fact）→避坑实证 0.85（learning）→沉淀纪要 0.7（context：聚类归纳画像，**坚决过滤低价值流水碎语**）。
3. **实体关系网**：objectTypes＋linkTypes 建图谱，支持多跳因果联想（Editor→MediaChannel→Brand→Competitor）。
4. **读写自闭环**：开机即唤醒（环境变量固化身份＋今日 Working Memory）；读侧轻量 Recall 异步检索**≤3 秒超时＋try/except 全捕获优雅降级**，绝不阻塞主交互；写侧监听真源变更增量蒸馏。

**unit_type 8 合法枚举铁律**：fact/preference/decision/plan/procedure/learning/context/event；自定义字符串报错（rule→decision、insight→learning/fact、guide→procedure）。

## 六步落地法（SOP 原文，可直接照搬）

①spaces create --retrieval-mode strict＋agents enroll 身份绑定；②rules upsert 人格内核（priority 100，决策优先级「事实>信誉>叙事>安全>流量」）＋仓库物理边界（90）；③working-memory edit（## Focus Areas＋## Briefing 标准段）＋library add 真源归档；④四层记忆批量蒸馏脚本（tools/dev/distill_memories_to_nmem.py 模板）；⑤ontology patch JSON（objectTypes/linkTypes）apply；⑥环境变量 NMEM_SPACE/NMEM_AGENT_ID 固化进 .claude/settings.local.json＋运行时 Recall 插件。

## Recall 生命线与零调用点事故（代码级证据）

- **函数实体**：vicky_context.py:450 `recall_durable_memories(query, limit=2, min_score=0.5, ...)`——NMEM_SPACE 环境变量解析（:467）、subprocess timeout=3、score<min_score 过滤、失败/离线/无匹配静默返回空串。
- **运行时调用点**：:394 `block = recall_durable_memories(q)`。
- **零调用点事故（高价值教训，代码注释如实记录）**：:31「recall_durable_memories 写好了、单测也过了，但**运行时没有任何调用点**」；:419「此前该函数只有单测在调，运行时零调用点」——**单测全绿≠运行时已接线**，与 W5「选择器可见≠registry 已装载」纪律同构；修复＝补主干调用点。
- **门禁测试双 Agent**：test_vicky_nmem_recall.py（pr-agent）＋test_si_agent_nmem_recall.py（SI）实物存在（W5c 已引 vicky 侧；本轮未重跑，诚实标注）。

## 写侧蒸馏家族与 MIME 陷阱

- **蒸馏脚本家族（pr-agent 7 件实物）**：distill_memories_to_nmem.py／distill_team_qa_memories_to_nmem.py／distill_sop_memories_to_nmem.py／distill_macro_sentiment_memories_to_nmem.py／chat_distill.py／cron_chat_distill.py／sync_bitable_to_nmem_graph.py＋nmem_client.py；SI 侧 distill_memories_to_nmem.py＋export_nmem_space_backup.py（空间备份导出）。
- **蒸馏纪律（复盘教训）**：拒绝全量灌入——523 条编辑记录按机构聚合为 207 家核心媒体画像＋tier_s/priority_p0/traffic_tier1 高频打标，单条置信度 0.99（聚合＋打标＞逐行碎片）。
- **MIME 陷阱铁律**：nmem-server 对 .md 误判 application/octet-stream 拒解析；统一转 **.markdown/.txt** 后缀传入→100% text/markdown 切片索引。

## SI 四阶段摄入（ADR-0118，2026-10-27 ACCEPTED）

背景诊断：17 份核心策略手册未入图／8 大需求包未关联／一线纠错与口径资产沉睡／7 项 SOP 未 Procedure 化。四阶段：**P0** 品牌信息屋与人群痛点（BrandTone/AudiencePersona/MessagePillar/UserPainPoint）→**P1** 需求包与竞对型号（ProductModel/ContentBrief/HookVariant/ModelLevelComparison）→**P2** 专家纠错实证与权威口径（Imp 0.90）→**P3** 核心 SOP 与沟通台账（OperatingProcedure/WorkflowGovernance）。本体 v3 增 5 关系类型：TARGETS_AUDIENCE/SUPPORTS_PILLAR/SOLVES_PAIN/HAS_MODEL/GOVERNED_BY。防御四铁律：MIME 转后缀／8 枚举／≤3s 降级／本地 docs/kb/config 单源驱动严禁手写矛盾。验收含 test_si_agent_nmem_recall.py 全绿（实物已核验）。

## 验收基线 8 条核验状态（诚实表）

| # | 基线 | 本轮核验 |
|---|---|---|
| 1 | spaces list strict | ✓ 6 空间全 strict |
| 2 | agents list 身份 | ✓ 7 Agent |
| 3 | context bundle 完整输出 | 未验证（本轮未跑） |
| 4 | library 全 indexed 零错误 | 部分（state 已回读；错误数未逐空间审计） |
| 5 | ⌘5 图谱可视化 | 未验证（GUI） |
| 6 | 检索 Top1≥0.70 | ✓ 实测 0.868（si-agent「口径 冻结 词表」） |
| 7 | test_<agent>_nmem_recall.py 全绿 | 实物×2 存在；本轮未重跑 |
| 8 | 约定式 Git Commit | ✓（e383fdb0 等） |

## 证据态与边界

**IMPL-GATE**：核心机制（读侧 recall 生命线＋空间隔离＋写侧蒸馏）代码锚定 file:line＋双 Agent 门禁测试实物＋生产实例 CLI 回读守恒。诚实边界：金字塔权重为 SOP 标准，实际 importance 分布未全量审计（样本见 0.8/0.85）；验收③⑤未验证；191 draft 规则未晋升（治理进行中）；图谱 degraded 状态如实登记。

## 本机镜像

- **L-026**（记忆所有权三层/五层模型 ADR-0084）＝所有权治理侧；本卡＝底座工程侧；test_vicky_nmem_recall.py 为两卡交集实物。
- **L-003**（九层知识对象）↔本体 12 类型；**L-006**（词表冻结）↔open world 漂移检测；**L-040**（口径唯一真源）↔空间单源纪律；**S-14**（KB L1–L4 分层）↔认知金字塔四层赋权。
- 两份 2026-10-26 落地方案 v1.0（pr-agent/PMO/任务计划）为设计谱系，被 SOP v2.0 同日升级取代，仅台账登记不建卡。

## 复用边界

任何垂类 Agent 记忆冷启动可直接照搬六步法＋8 条验收；接入生产前过 L-012 三道门禁。记忆内容含个人/业务数据，**本卡只萃取方法论与契约，不搬任何记忆正文**。