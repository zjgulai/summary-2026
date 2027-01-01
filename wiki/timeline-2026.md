# 2026 时间线（记忆层）

> 本机成果的关键决策、事故、评测与里程碑；每条挂源路径，可按图索骥。只收 2026 年锚点事件。

## Q2–Q3：基建与契约期

| 日期 | 事件 | 源 |
|---|---|---|
| 2026-06-19 | kb 项目 Agent 纪律建立（证据分级/来源追溯/版权边界） | Project/kb/AGENTS.md |
| 2026-07-07 | Echo Reddit VOC 数据契约+对抗审计（A1–A10）；Codex 早期 social-agent 包（MESSAGE_HOUSE/CLAIM_GUARDRAILS，后演进入 SI/pr-agent） | Echo docs；Documents/Codex/2026-09-07 |
| 2026-08-09/10 | Meltwater 数据整合验收（137 来源 617,126 occurrences 守恒）与生产发布双门禁 | meltwater docs/production |
| 2026-08-12 | VOC 平台维度表 v1.0 + 业务价值澄清文档（价值锚点） | VOC-Agent/docs |
| 2026-08-17 | pr-agent 口径注册表 v1.0（D1–D12）；采集实测（Jina 15/15） | decision_registry；collection manual |
| 2026-09-02 | 采集能力手册 v1.1（三级降级链+站点路由） | pr-agent kb |
| 2026-09-07/11 | ADR-0023 两仓两库拆分 → ADR-0041 深度解耦（越界写归零，102 行 vicky_ 前缀实测） | pr-agent kb/pr/adr |
| 2026-09-18 | **DSH Desktop 2.0.5 启动崩溃事故**：5 条重复 loader entry，User Patch 历史遗留；方案 A 修复+备份 | Desktop 事故复盘 |
| 2026-09-21/22 | SI 爆品洞察日报方案→定版（ADR-0075；07:00/08:30/12:00 调度；24vs25 快照时刻口径发现） | SI docs |
| 2026-09-23 | **裸模型 vs 知识库评测**（9 案单变量对照，560 条留痕核实模型身份；暴露 KB 缺陷 11 项）；kb/enhance_ai 方法原子研究包创建 | Desktop html；kb/enhance_ai |

## Q4：治理与收口期

| 日期 | 事件 | 源 |
|---|---|---|
| 2026-10-08 | ADR-0084 记忆三层所有权+五层存储+四态回执（Agent #1/#8/#11/#14/#15 根因收口） | pr-agent kb/pr/adr |
| 2026-10-15/16 | any2skills ADR-030 低效用治理；评测收口（17 发布/6 passed/9 low-utility/2 曾拒；1089 知识对象/584 测试） | any2skills |
| 2026-10-19 | pr-agent 救援补丁与跟踪 patch（pr-agent-rescue tgz/patch，过程件 C 级） | /Users/lute 根目录 |
| 2026-10-20 | SI 三次「趋势还是空」+三次错误部署教训固化为 deploy-preflight 机器门禁 | SI skills |
| 2026-10-27 | Echo ADR-002 新鲜度 parity：指针诚实化回拨（8/9 数据集冻结 07-23 实测）+每日重算引擎 | Echo docs/adr |
| 2026-10-28 | pr-agent D17 LiteLLM 网关接入（保留逻辑 provider id 可回滚） | decision_registry |
| 2026-11-06 | ABI 协作 SOP（14 Agent 矩阵/六层模型/OGSM R1–R4/三棒接力） | Desktop/对齐 |
| 2026-11-07 | **SI 评论码表实验日**：三轮稳定性（v1 TVD 0.230→候选 0.092，2 支退步）；留出集复测 STABILITY_SCREEN_FAIL（0.204>0.10），未放行 | SI docs 实验报告×4 |
| 2026-11-10/12 | GEO Agent 能力矩阵 v0.1+T001–T011 六节点切片验收设计 | GEO-Agent/docs |
| 2026-11-13 | Vicky 多群推送 spec v1.0 Phase 0/1 接线（双闸门/三 builder/P0 自动进群） | pr-agent docs/pr/push |
| 2026-11-18 | UX 审计（audit/20261118、reports/ux-audit-20261109，B 级择要） | audit/reports |
| 2026-11-23 | 产品层规划 v5（Sage+3 单点工具/四档/10 类 37 细分 91 工作） | Desktop/对齐 |
| 2026-11-24 | 早报改版：仅媒体信息卡，行动卡停发（业务确认） | push spec |
| 2026-11-30 | SI PMO 业务沟通事项总盘点；多维表格同步持续运行 | SI PMO |
| 2026-12-05 | kb 损坏备份事件（kb-corrupted-backup-20261205，C 级登记）；多仓集中整理 | /Users/lute 根目录 |
| 2026-12-15 | **Sage-Native-soul 灵魂仓创建**（本萃取框架的权威来源；88 决策/106 术语/108 原子能力） | github.com/zjgulai/Sage-Native-soul |
| 2026-12-25 | 灵魂仓创始人供给准入与定价签认；Audit-R2 136/136 封账（框架侧事件，登记备查） | 灵魂仓 README |
| 2026-12-27/28 | pr-agent-prod 与 SI 多维表格同步年末更新（生产持续运行证据） | 目录 mtime |

## 2027-01-01：本萃取任务

W0 基座→W1 盘点（17,610 候选/209 技能）→W2 四批 42 能力卡+11 供给卡→W3 Wiki→W4 治理收口与 push。台账见 ledger/。