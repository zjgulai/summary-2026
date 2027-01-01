# W12 净新增精读＋代码级核验台账（MacBook Pro 626）

> 波次：W12 | 日期：2027-01-01 | 执行机：lute的MacBook Pro (626)
> 上游：W11 缺口分析（用户确认「继续」后进波）
> 产物：7 张新卡（S-22..S-25、L-046/L-047/L-048）＋S-19/S-20 增补＋三 README 表更新＋INDEX/llms.txt 重建（48 域卡＋24 供给卡＝72）

## 1. 建卡清单与证据态判定

| 卡 | 域 | 证据态 | 核心锚点（本机实测） | 不升 GATE 的原因 |
|---|---|---|---|---|
| S-22 思维模型工具箱 | D06/D04 | IMPL-PART | ch-00..12 models/ 精确计数 **2288**；mind-router 全文（五态/23 路由/4 熔断词表）；arena-01 对抗协议；chain 四阶段＋回环≤3 | 纯 prompt 级体系，无运行代码/门禁测试；装配门脚本未找到 |
| S-23 Sage×DSH 接入决策 | D10/D08 | SPEC-ONLY | nmem 记忆 #30/40/45/46/47 只读；降熵 HTML（基线 79f839a7/480 文件/136,607 行/每批闭环）；Gap Analysis P0–P8 矩阵 | Sage/DSH 代码源不在本机（Mac-mini-bound） |
| S-24 经验蒸馏双门 | D06/D07 | IMPL-PART | verify_handbook.py 六道检查 :14/:27/:43/:49/:61/:76 **实跑 exit=0**（17 卡/23 books）；prepublish_scan.py :14/:20 sk- 误报治理 | 蒸馏管线脚本不在仓；复现门 ≥70% 未重跑 |
| S-25 DTC 大营销体系 | D01/D04 | SPEC-ONLY | 00-汇报摘要/02-能力地图逐层下沉五段式；git 8523eea（2026-09-04） | 纯方案文档无代码；7 Agent 节奏为计划态 |
| L-046 Echo 六层合同 | D07 | IMPL-PART | 飞书分层规格 L1–L6 正文逐节精读（31 条合同＋验收）；PRD §0/4.4/5/8 | 实现代码锚点在 Mac mini（S-19 W8 已核验）；noHardcodedJudgements 等测试本机未见 |
| L-047 机器可读决策账本 | D07 | IMPL-PART | ~/Desktop/坑/2026-09-18-agent-readable-adr-ledger.md 全文（四段齐全）；门禁名 adr-agent-records＋selftest | decisions.json 与门禁代码在 Magpie-Horch（Mac-mini-bound）；正文无 json 块实物 |
| L-048 侧边栏挂载竞态 | D10 | IMPL-PART | ~/Desktop/坑/2026-09-19-boot-blackout-triage-retrospective.md 全文（根因/三方轨迹/三处修复/验证记录） | sidebar-entry-core.ts 源码 Mac-mini-bound |

## 2. 增补（不新建卡）

- **S-19**：§0 修订动因／§4.4 CON-01..09 九类结论＋证据链／§5 dem 状态／§8 追溯；L1–L6 合同按「一条事实一个家」拆归 L-046。
- **S-20**：A1 七能力 ID×成熟度×Skill 映射／A2 15 页＋5 写能力映射（TP11 首版只读、report-editor degraded）／一页看懂状态改真（10-09 上线、11-13 推送 Phase 0/1）／A5 v1.0→v1.5＋飞书同步两要领（bot 无权限须 --as user；overwrite 重置标题须补 update-title）。证据态维持 SPEC-ONLY。

## 3. 修正与归域变更（诚实登记）

1. **模型计数修正**：W11 台账「2196」为口算误，W12 逐目录 `ls models/*.md` 精确计数 **2288**（ch-00 596/ch-01 20/ch-02 247/ch-03 68/ch-04 85/ch-05 258/ch-06 172/ch-07 231/ch-08 189/ch-09 192/ch-10 75/ch-11 140/ch-12 15）；W11 台账已同步修正。卡面自称数与实际漂移（595→596、257→258）如实登记。
2. **L-047 归域 D10→D07**：W11 暂记 D10；W12 按 MECE 修正——核心机制是「读 ADR 正文的独立复核门禁」（D07），清场射程是其应用实例。
3. **L-048 与 L-036 不合并**：同产品（DSH Desktop）不同根因（DOM 挂载竞态 vs profile 重复注册）的两起事故，交叉引用。

## 4. Mac-mini-bound 挂起项（本机不可核验，不降级既有卡）

- Echo verify_daily_run.py 缺失漂移（S-19 维持）；anb-reusable 未找到（维持）；Run 契约 run_type/collection_methods 漂移（维持）。
- DR-T7 七道门禁 G1–G7／Worker 边界／Staleness 级联（记忆 #5–17）：app/evaluation、followups.py、staleness.py 本机 mdfind 零命中 → 仅台账登记不建卡。
- Magpie-Horch decisions.json／adr-agent-records 门禁／sidebar-entry-core.ts：源仓不在本机。
- S-20 A4 eval_history.json 数据复验为 W8 Mac mini 实测，本机未重跑（历史记录保留）。

## 5. 验收

- validate PASS（101 md／72 卡）；INDEX 48+24、llms.txt 同步；三 README 表更新。
- 敏感零入库：业务数值样例（品牌健康分/VOC 量）未入 L-046；内部产品清单未入 S-25；记忆正文零 dump；个人材料目录未登记。
- 断点：W12 完成 → W13 治理收口（根 README 计数/证据态分布、timeline、EXECUTION-PLAN W10–W12 节、HANDOFF 基线更新、终扫 push）。
