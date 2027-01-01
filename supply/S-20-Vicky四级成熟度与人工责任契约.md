---
id: S-20
title: Vicky 能力图谱四级成熟度与人工责任契约（v1.5）
layer: P（候选供给·飞书业务侧）
domain_ref: D05/D09
evidence: SPEC-ONLY
date: 2026-10-01 创建／2026-11-13 更新（v1.5）
source:
  - https://momcozy-in.feishu.cn/wiki/ZRWxwg6RfiCwswkW1KccNiAlnB1（四级成熟度/五类人工确认/不稳定清单/A4 评测口径四节精读＋全目录）
  - /Users/lute/Project/pr-agent/data/processed/pr_intel/eval_history.json（W8 数据复验）
---

# Vicky PR Agent 能力图谱与使用手册 v1.5

> 能力治理契约萃取（非目录登记）：四级成熟度量化门槛＋五类人工确认＋不稳定能力诚实清单＋评测口径数据复验。W6 曾将能力图谱类归「目录文档仅登记」；v1.5 精读发现独有治理契约，按宁缺毋滥升级为卡（其余图谱仍仅登记）。

## 七问工作流（双轨同构）

智能体篇与工作台篇同用七问：今天先处理什么→外部发生了什么→这是不是风险→该联系谁怎么 Pitch→内容怎么写→发出后怎么跟进→做完怎么看结果。三条配合路径：风险识别与处置／Pitch 准备与跟进／周报核对与发布。分工：问 Vicky（对话问数）、开工作台（页面操作）、多群定时推送（发布）各有适用面；**人工仍需决定什么**单列。

## 四级成熟度（量化门槛，原文）

| 等级 | 说明 | 适用条件 |
|---|---|---|
| `stable` | 核心流程验证无阻断，可正常工作流使用 | **14 天内至少 2 次真实成功；问答类别得分 ≥0.70** |
| `usable_with_review` | 功能可用，结果须业务复核后才能对外决策 | 基础功能可达，边界案例有已知失败 |
| `partial` | 部分可用或覆盖不完整 | 评测明显短板或场景缺口 |
| `unavailable` | 未上线或不可达 | 例 report-editor（已实现、未路由） |

**诚实口径区分（范本级）**：workbench 类 0.00 是**智能体问答得分**（2026-09-28 基线，早于工作台 10-09 上线），与页面可用性无关，未重测——基线漂移不冒充现状，与 W5 诚实降级纪律同构。当前 partial：standup 0.12、pitch 0.19。

## 五类必须人工确认（原文）

1. **风险升级决策**：PR 风险是否进危机预案、对外声明口径，业务负责人确认；
2. **对外发送动作**：出群推送须经推送闸门（**ADR-0039**），放行前人工审批；
3. **正式表状态变更**：多维表格增删改须人工操作，**Vicky 本地台账≠正式表**；
4. **内容口径审核**：对外草稿事实准确性/合规性/禁用表述核查人工负责；
5. **能力成熟度判定**：maturity 升降须基于**真实评测证据由决策人拍板，不能依赖 Vicky 自评**。

## 不稳定能力清单（诚实标注，不建议直接依赖）

standup 0.12（极易漏项）／pitch 0.19（需大量人工改写）／workbench 0.00（基线早于上线未重测）／data 0.50（采集可能空窗、覆盖不完整）。

## A4 评测口径＋数据复验（W8）

- 手册记载：2026-09-28T01:04:24，75 题（75 唯一 QA ID、12 类别），总分 0.66，43 满分/13 半分/19 零分；类别得分 opportunity=1.0、comm=1.0、editor=0.94、self=0.86、caliber=0.85、content=0.81、media=0.75、risk=0.75、data=0.5、pitch=0.19、standup=0.12、workbench=0.0；数据源 `data/processed/pr_intel/eval_history.json`。
- **本机复验 PASS**：eval_history.json 实物存在（533KB、20 轮评测记录）；09-28 轮 `at=2026-09-28T01:04:24.926358+00:00, n=75, total=0.66`，12 类别得分与手册 A4 **逐项精确一致**。

## 证据态

**SPEC-ONLY**：治理契约为手册文档级，本机无对应代码门禁；评测数据复验 PASS 是**数据锚点**（证明评测真实发生且手册诚实），不构成实现门禁——按 W5 从严口径不升 IMPL。

## 本机镜像

- pr-agent 推送 spec 双闸门（ADR-0039）↔ 五类人工确认②；**L-039**（单变量评测）↔ A4 评测口径与 eval_history 数据链；**L-001**（证据分级）↔ 四级成熟度；**S-18** PB-008（独立复核/能力版本化）↔ 成熟度判定不得自评；W5 诚实降级 ↔ workbench 0.00 基线漂移标注范本。
- 复用边界：四级门槛＋五类人工确认可直接作 Agent 能力治理 SOP；成熟度升降必须挂真实评测证据，接入生产前过 L-012 三道门禁。
## W12 补读增补（2027-01-01，MacBook Pro 626，飞书跨机续读）

W8 未读节本轮补齐（一页看懂/A1/A2/A5）：

- **A1 能力 ID×Skill 映射**：7 个能力 ID——agent-priority（partial）、agent-external-change / agent-risk-escalation / agent-content-claims / agent-followup-collaboration / agent-results-learning（均 usable_with_review）、agent-media-pitch（partial）；各映射到 Vicky 群内助手/项目总控/数据采集/媒体编辑/竞品风险/舆情监控/人格与守门人/推送分发/数据治理/周报运营等 Skill。
- **A2 页面与写能力映射**：工作台 15 页 TP1–TP15 全 live（TP6/TP7/TP11 partial，余 usable_with_review）；**TP11 首版只读，产品媒体过滤与写动作残留**；report-editor degraded（已实现未上线，unavailable）；5 个 write_capability：standup-decision/T-pitch-draft-write（partial）、T-followup-archive/T-result-evaluate/T-result-sediment（usable_with_review）。
- **一页看懂状态改真**：工作台 2026-10-09 已上线生产（15 业务页+首页共 16 路由）；多群定时推送 2026-11-13 Phase 0/1 已接线（每日媒体早报双卡/每周洞察/舆情 VOC 摘要；P0 打标自动进群，同 event_key 24h 去重，私发 PR 负责人副本；外部/测试群走安全套餐）；周决策卡/竞品记者动态/月度复盘等 builder 仍灰度。**推送不是问答，不能靠群内一句话临时触发**。
- **A5 发布记录 v1.0→v1.5**：v1.2（10-09）工作台状态改真＋澄清 workbench=0.00 是问答得分非页面可用性（核实 rg "<Route" web/src/App.tsx 15 条、生产 curl /api/content/drafts→404）；v1.3（10-11）TP11 草稿接口 A 路线随生产 5a00d1f 上线，维持 partial 不升 stable；v1.4/v1.5（11-13）本地更新未重跑 199 问验收、#76 全量未绿、不升 stable。
- **飞书同步两条操作要领（可复用）**：①bot 身份对该文档无权限（3380004），必须 `--as user`；②`docs +update --command overwrite` 会把文档标题重置，覆盖后须补 `drive +update-title`。v1.2 当日两次同步 revision 8→15→23，回读 113 标题无截断、无 comments sidecar（无损覆盖）。
- 证据态维持 **SPEC-ONLY**：A1/A2 为手册文档级映射，本机无代码门禁；生产 curl/rg 核实记录转引自手册 A5（Mac-mini-bound）。


## W21 补读增补（2027-01-01，MacBook Air，飞书续读：第三篇 三条配合路径 ＋ 附录 A1–A3）

来源：Vicky 图谱 https://momcozy-in.feishu.cn/wiki/ZRWxwg6RfiCwswkW1KccNiAlnB1。

- **三条端到端接力路径**（风险识别与处置／Pitch 准备与跟进／内容产出）：每条路径用「步骤｜执行者｜工具｜结果落点」四列表出；落点只有三类——Vicky 回复（临时上下文）／工作台只读／本地台账；**正式表与对外发送永远是人工步骤**。
- **写能力落点表（A2）**：5 个写能力（站会办结、Pitch 草稿、跟进归档、结果评估、结果沉淀）全部 live，但落点均为本地台账，不回写多维表格；TP11 为首版只读；report-editor 已实现未路由。
- **能力 ID 与技能映射（A1）**：7 个能力 ID 各映射到一组技能，成熟度 partial 2 个、usable_with_review 5 个。
- **成熟度适用条件**：stable 要求 14 天内至少 2 次真实成功且问答类别得分不低于 0.70；低分能力列表明示 standup／pitch／workbench／data 四类与各自风险。
- 证据态维持 **SPEC-ONLY**（文档级映射，本机无代码门禁）。
