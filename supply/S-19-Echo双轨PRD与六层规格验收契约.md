---
id: S-19
title: Echo-Agent 双轨 PRD 与六层规格验收契约（K1–K10／数据合同／门禁）
layer: P（候选供给·飞书业务侧＋代码锚定）
domain_ref: D01/D07/D09
evidence: IMPL-PART
date: 2026-11-27（PRD 与分层规格同日修订）
source:
  - https://momcozy-in.feishu.cn/wiki/LVlewJ8eni7Rs8kaLSXchDhPnVg（PRD §1.2/§6/§7 精读＋全目录）
  - https://momcozy-in.feishu.cn/wiki/LNadwEubminuPRkaaN8c2WObnCc（分层规格 §0/§7/§8/§9 精读＋全目录）
  - /Users/lute/Project/Echo-Agent/scripts/audit_insights_dist.py:1671 等（W8 代码锚点）
---

# Echo-Agent 海外社媒智能体平台 PRD＋分层规格（2026-11 修订版）

> 双文档一对精读萃取。PRD 用 **dem-01..08 ANB 需求编号**（数说/洞察分析/舆情监控/内容生成/达人匹配/Echo VOC/IP名人/品牌声量）——S-16 ANB 方法论在 Echo 产品线的实际应用证据。

## 双轨交付形态（PRD §1.2）

| 形态 | 载体 | 核心能力 | 状态（原文诚实标注） |
|---|---|---|---|
| 飞书智能体 | 群/单聊，官方 WebSocket 长连接 | 08:00 日报卡片；**仅被 @ 时回复**；问数带 data_as_of/覆盖分母/置信度；卡片按钮回调与动作账本 | 已上线；Stage 2 动作账本端到端验收进行中 |
| 决策工作台 | radar.luteos.com | 真实数据大盘/报告中心/原帖检索/深度分析/商业洞察/Agent Studio/案例广场/设置与口径 | 已上线；日更连续性待闭合 |

## 六层规格（分层规格 §0，每层核心问题＋产物）

L1 数据生产（数据从哪来/何时构建/能否自证→七类数据集）→ L2 计算正确性（数字按什么定义算/分母是什么→指标/排名/周期/样本/reason_code）→ L3 结论生成（每句判断由哪个模板/输入生成→conclusions[]/证据引用/不可用状态）→ L4 交付消费（页面/飞书如何加载缓存下钻→路由/加载器/缓存/证据抽屉）→ L5 可观测治理（数据与状态是否诚实可监控→build.json/freshness/告警/血缘）→ L6 运行可靠性（定时失败如何不污染线上→预检/事务发布/锁/回执/回滚）。

**四级证据口径（规格侧，与本仓五态纪律同构）**：L4 生产事实＝生产只读回读或动作终态回执；L3 生产回读＝路径/SHA/日志只读证据，**不代表业务已验收**；L2 本地候选＝代码/fixture/测试通过未生产生效；L1 设计＝只有文档或计划。

## K1–K10 产品级 KPI（PRD §6.1，目标＋当前口径诚实列）

| # | KPI | 目标 | 当前口径 |
|---|---|---|---|
| K1 | 无人值守连续成功 | ≥14 自然日 07:05 scheduled success、人工干预 0 | **未闭合**；公网 data_as_of 停在 2026-11-10 |
| K2 | 混合代际暴露时长 | 0 分钟；失败对 live 树零改动 | 需故障注入复验 |
| K3 | 硬编码判断句 | 0 处 | V2 目标进行中 |
| K4 | 结论句数据化覆盖率 | 100%，orphan=0 | 进行中 |
| K5 | 数据集自证新鲜度 | 7/7 build.json 且 manifest SHA 一致 | 进行中 |
| K6 | 跨页数值一致 | 8/8 通过或显式 unavailable | 进行中 |
| K7 | 画像真实覆盖率 | 8 组合计守恒，非零组不显示 0.00% | 进行中 |
| K8 | 缺失构建发现时延 | ≤30 分钟 | 进行中 |
| K9 | 页面发布收敛 | ≤10 分钟或聚焦收敛 | 进行中 |
| K10 | 单帖评论证据传输 | ≤3 Range、≤1MB | 进行中 |

## 场景验收八条（PRD §6.2）

①/dashboard 的 data_as_of、release_id 与 current-release.json 一致；②@Echo 问数必须带 data_as_of/覆盖分母/置信度＋说明 exact→family 降级；③08:00 日报 primary/secondary 双目标各有 terminal `sent` 回执、DB 投影一致、**重复发送被幂等拦截**；④结论可下钻证据帖，公开页不出现作者身份与原文全文；⑤Agent 输出 Schema 准确率 100%，**关键字段缺失拒绝出卡**；⑥删除一个 build.json 后 07:35 检查 30 分钟内红卡告警；⑦故障注入后 live 树字节不变、pointer SHA 不变、回执 status=failed；⑧跨页 8 项对账全过或显式 unavailable。

## 边界与不做八条（PRD §7）

不做市场份额/SOV/销量/NPS 推断（竞品语境占比只是样本观察）；不把画像占比解读为用户人数；不暴露作者身份/原始正文/私有路径；不提供 Reddit 自动发帖/评论/登录/养号；不从样本推导医疗/心理/法律/保险/安全结论；**不生成虚构负责人/处理状态/截止时间**；不把观察值包装成全量趋势；**不用模型改写统计数字**。

## 数据合同四件（规格 §7）

- **release pointer**：schema_version=`reddit_voc_current_release_v2`、release_id、datasets（public/lineage 双 manifest SHA256）、freshness（status/data_as_of/window）。
- **build.json**：dataset_version/run_id/generated_at_utc/manifest_sha256/source_manifest_sha256/generator。
- **结论对象**：conclusion_id/template_id/dataset_version/derived_from_run_id/inputs/evidence/**status=available|unavailable**/reason_code。
- **问数回答**：answer/data_as_of/release_id/coverage（denominator/value）/confidence=high|medium|low/**entity_resolution=exact|family|category|unavailable**/evidence。

## 测试与发布门禁六道（规格 §8）

后端 repository lane（`run_backend_test_lane.py repository --enforce-known-failures`，exit 0 且 unknown_failures=[]）／前端 npm test+lint+build 全绿／Agent 评测（`test_agent_evals.py`，Schema 100%）／Playwright E2E／发布验收（`verify_daily_run.py`，PASS/FAIL 分明 WARN 有解释）／锁漂移（`verify_workbench_lock.py --public-url`，锁与现网一致）。

## 代码级证据（W8 深潜，2027-01-01 实测）

- release pointer schema 锚点：`scripts/audit_insights_dist.py:1671`（`current_v2 = current_schema == "reddit_voc_current_release_v2"`）。
- entity_resolution 锚点：`scripts/validate_reddit_site_snapshot.py:1555/1568/1596/2514`（tagging.product_entity_resolution 校验）＋`scripts/run_daily_t1_pipeline.py:595`（import ProductEntityResolver from reddit_voc.product_entity_resolution）。
- reason_code 实物：validate_reddit_site_snapshot / build_reddit_candidate / run_reddit_candidate_registry_automation / validate_reddit_tag_repair_snapshot 四文件。
- 门禁脚本实物 **3/4**：run_backend_test_lane.py ✓、verify_workbench_lock.py ✓、tests/agents/test_agent_evals.py ✓；**verify_daily_run.py 在 scripts/ 未找到（漂移登记）**。

## 证据态与未闭合项（诚实标注）

**IMPL-PART**：数据合同部分代码锚定＋门禁脚本 3/4 实物；但规格 §9 自报未闭合——K1 无人值守未达 14 天（data_as_of 停 11-10）、K6 跨页未全绿、日报双目标自然周期未闭合、结论服务端化 TSX 硬编码清理未完成、画像 ID 空间 8 组部分为 0、Stage 2 动作账本端到端未跑。**规格断言超出生产现态，不按 GATE 标定**；verify_daily_run.py 缺失为门禁漂移。

## 本机镜像

- **L-020**（Echo 反造假测试族）↔ 边界不做⑥⑧＋场景验收⑤；**L-025**（四态回执）↔ 场景验收③ terminal sent＋幂等拦截；freshness parity ADR-002 ↔ K5 自证新鲜度；**L-001**（证据分级）↔ 四级证据口径；**S-16**（ANB 九表）↔ dem 编号实际应用；**S-13**（三态门禁）↔ AD-KB C22 裁决即本 PRD 口径冲突的业务侧处置。
- W5 漂移解决：W5 登记「Echo Run 契约 run_type/collection_methods 字段当前代码无同名命中」——本次规格精读确认现行数据合同为 release pointer/build.json/结论对象/问数回答四件，**不含 run_type/collection_methods 同名字段**；漂移登记维持（早期草案字段名与现行合同不一致）。
## W12 补读增补（2027-01-01，MacBook Pro 626，飞书跨机续读）

W8 未读节本轮全部补齐（lark-cli --as user）：

- **§0 修订说明**：V3.0（2026-10-26）确立双轨形态/多 Agent 矩阵/T-1 时序；V3.1（2026-11-27）补齐采集/打标/指标/结论/交付/运营/迭代/治理八层需求。修订动因：原 PRD 缺分层需求、Base 中多需求无 PRD、产品已从静态洞察站演进为日更数据+飞书智能体+决策工作台+多 Agent。
- **§4.4 结论与证据（CON-01..09）**：九类结论各规定输出＋必须携带字段——CON-01 品牌健康总判（样本口径/dataset_version/证伪条件）、CON-03 优先行动（不得虚构负责人/截止时间）、CON-05 画像洞察（不得推断人口）、CON-07 观察值与正式结论边界（覆盖状态/reason_code）、CON-08 飞书问数（release token/无绑定降级说明）、CON-09 多 Agent 结论（Schema/离线 fallback 标记）等。**证据链＝结论→指标(带版本)→标签(带 taxonomy_version)→记录→原始载荷**；公开页面不得暴露作者身份与原文全文。
- **§5 需求清单状态**：dem-01/02/03/06 开发中（dem-06 Reddit 主链已上线），dem-04/05/07/08 待启动；里程碑 9 月底采集→10 月双轨→11-12 月可靠性闭环。
- **§8 需求追溯**：dem-06→能力 C12-C22/设计 des-42~59/开发 dev-12~20/验收 acc-12~21/交付 ship-04~07/运营 ops-09~14；逐条状态以「Echo-项目管理」Base 为准，PRD 只定义需求与验收口径。
- **L1–L6 层内关键合同（31 条）已按「一条事实一个家」拆出**：见 [L-046](../domains/D07/L-046-Echo六层规格合同.md)（D07）。本卡保留框架/KPI/门禁/代码锚点，层内合同归 L-046。


## W21 补读增补（2027-01-01，MacBook Air，飞书续读：附录 B ＋ 分层规格 L1–L6 正文）

来源：PRD https://momcozy-in.feishu.cn/wiki/LVlewJ8eni7Rs8kaLSXchDhPnVg（附录 B）；分层规格 https://momcozy-in.feishu.cn/wiki/LNadwEubminuPRkaaN8c2WObnCc（§1–§6）。

### 分层规格 L1–L6 关键合同（原文条目化转述，非逐字）

- **L1 数据生产层**：发布指针必须含 release_id／generated_at_utc／datasets／freshness；每个数据集有 build.json 与双 manifest 哈希；版本字符串不得按日随意递增（面板绑定版本）；发布用 generation 目录＋原子切换，禁止原地改写；公开投影无作者字段、无原文全文。
- **L2 计算正确性层**：百分比统一 half-up；环比必须取紧邻上一个完整月；完整度四档守恒；topic 不得当 SPU，零绑定输出 unavailable；品牌健康总分与四维同一样本、不得由四维均值倒推；不同样本/窗口/粒度不得直接比较。
- **L3 结论生成层**：同一数据集版本下同一结论句逐字相同；句子＝render(template_id, inputs)，页面文本必须与渲染结果逐字相等；每条结论带 conclusion_id／template_id／inputs／evidence；前端只渲染不写业务判断句；极小样本必须显式标注。
- **L4 交付与消费层**：首屏只请求一次指针；指针过期或标签页聚焦时重新校验；单帖评论证据 ≤3 次 Range、≤1MB，无索引时允许全量回退但内容哈希必须一致；版本错配与缺帖必须可见解释；公开页面不得回退到旧 fixture 冒充真实数据。
- **L5 可观测与治理层**：新鲜度只能是 fresh／partial／stalled／unknown，不得常量「已验证」；data_as_of 必须来自本次窗口；失败卡点名失败步骤与 run_id；告警按状态转移去重、每日一次心跳；不得硬编码「每日 07:05」。
- **L6 运行可靠性层**：预检必须枚举文件本体而非只查父目录；失败时 live 树零字节改动、指针哈希不变、回执 status=failed；成功时指针恰好替换一次；同日两次运行 run_id 与回执不同且 release 前进，并发第二次 exit=3；锁在异常后释放；systemd 单元入库。

### 附录 B 需求补全（dem-01..08）

每条需求统一八段：背景／用户／目标／范围／形态／验收／不做／依赖；业务方确认前不作为最终承诺。验收条款中的反作弊口径单独抽出成 S-26。

证据态维持 **IMPL-PART**：本增补为规格文档级精读，无新增代码门禁。
