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
| 2026-09-16 | 《AI组织变革》八 playbook 技能化（pb-001..008，手册逐字）；dsh-plugin-acquire materialization（DSH SOP 08-29 提示词→技能；W7 萃取→S-17/S-18） | ~/.claude/skills/pb-001..008, dsh-plugin-acquire |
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

## 飞书侧里程碑（W6 补充；租户 momcozy-in.feishu.cn，本人 owner 维度）

| 日期 | 事件 | 源 |
|---|---|---|
| 2026-05-25 | 数智星图_经营分析平台_产品汇报（pptx，两份 wiki 副本） | https://momcozy-in.feishu.cn/wiki/MlCSw35wyiWdl1kY5Ljcuo2PnAe |
| 2026-08-12 | PR&社媒Agent需求澄清V1.0 | https://momcozy-in.feishu.cn/wiki/J6idwnLJ1ifav7kuchZc3FmDn0e |
| 2026-08-29 | DSH SOP（元插件安装 deep-research＋skill 沉淀两条提示词；裸 SOP 不建卡） | https://momcozy-in.feishu.cn/wiki/Arc9wVzWTikWYBkOoZTcv4nZnhh |
| 2026-09-05 | ABI团队数据产品资产交接表创建（更新至 12-09）；📊Vicky项目进展与能力图谱创建（更新至 2027-01-01） | https://momcozy-in.feishu.cn/wiki/HPgGw0VqLinAURkEsnecQRfkndy |
| 2026-09-12 | 品牌市场中心知识库建设 SOP v1.0＋资料清单 BITABLE（→S-14） | https://momcozy-in.feishu.cn/docx/Nkr2dvLjdoqj4JxB4Osc7Amynyr |
| 2026-10-01 | 📊Vicky PR Agent 能力图谱与使用手册 v1.5（创建 10-01／更新 11-13；四级成熟度＋五类人工确认＋A4 评测口径；→S-20） | https://momcozy-in.feishu.cn/wiki/ZRWxwg6RfiCwswkW1KccNiAlnB1 |
| 2026-10-28/29 | ANB 项目管理九表方法（文档＋BITABLE）；品牌运营 PR/SI/守衡-Agent 项目管理 BITABLE 群（→S-16） | https://momcozy-in.feishu.cn/wiki/Ils1w4cIxi8hV9kJNymchtQbnvd |
| 2026-11-05 | 15 Agent 日报矩阵（Vicky/Know/Market/Diasy/Clone/Source/Echo/Main/Guard/Radar/Shopify/PMO/Emily/GEO/Signal）＋AI日报定时任务提示词 | 见 ledger/feishu-inventory.csv D09 组 |
| 2026-11-27 | Echo-Agent 海外社媒智能体平台 PRD＋分层规格（2026-11 修订版；K1–K10／六层四级证据口径／数据合同四件／门禁六道；→S-19） | https://momcozy-in.feishu.cn/wiki/LVlewJ8eni7Rs8kaLSXchDhPnVg |
| 2026-12-03 | AD-KB 冲突口径裁决台（BITABLE，S-13 业务侧裁决载体） | https://momcozy-in.feishu.cn/base/XYgvbAo8na9zDBsSmH6ca5dZnPe |
| 2026-12-17 | AD-Growth 项目文档群：PRD v2.1 业务评审确认稿／专项 v6.0／项目管理六件套（周会/会议/甘特图/进展/规划/复盘） | https://momcozy-in.feishu.cn/wiki/YqE4wY19UicEWhk4Qo4c55D3nRf |
| 2026-12-20 | 轻量级本体调研与建设方案：以广告投放为例（三态门禁；测试分支修复未合主线，诚实标注；→S-13） | https://momcozy-in.feishu.cn/wiki/J2v0wy8Sfiymhrktu3ScCvrjncd |
| 2026-12-24 | AD-Growth 三平台业务对齐与整合交付 v6.1.0＋数据洞察底表（八态台账/小样本签认闭环；→S-15） | https://momcozy-in.feishu.cn/wiki/OdHjwTGDciZbk1kO2AicGxymnYg |
| 2026-12-29 | 美国母婴TK核心标签维度表（3 副本）／法国INS标签词表 xlsx／关键词-场景数据抓取（L-006 受控词表业务侧载体） | https://momcozy-in.feishu.cn/base/TzHEbS6GSaxto9sK5D0c7fOXnjf |

## Nowledge Mem 侧里程碑（W9 补充；本机记忆底座）

| 日期 | 事件 | 源 |
|---|---|---|
| 2026-10-26 | Nowledge Mem SOP v2.0（4D 治理＋六步落地＋8 条验收；pr-agent）；两份落地方案 v1.0 为设计谱系（→S-21） | pr-agent/docs/sop/SOP_Nowledge_Mem_智能体记忆系统与知识图谱构建规范.md |
| 2026-10-27 | ADR-0118 SI 四阶段认知记忆深化 ACCEPTED（本体 v3＋5 关系类型；→S-21） | SI-Agent/docs/ADR-0118-nowledge-mem-multi-phase-knowledge-graph-ingestion.md |
| 2026-11-21 | TikHub 换 key 占位符污染两处真源事故与进程 env 快照恢复；h_discovery 补跑（停闸门＋known_clean＋全池重采；→L-045/L-013 增补） | nmem 社区簇 6a8888f2 |
| 2026-12-05 | 工作树密文第三次复发＋巡检中文路径盲区根治（ls-files -z，e383fdb0；→L-044）；定时任务全量取消与 AI 日报停更（运维决策登记） | nmem 社区簇 292c7f04 |

## 2027-01-01：本萃取任务

W0 基座→W1 盘点（17,610 候选/209 技能）→W2 四批 42 能力卡+11 供给卡→W3 Wiki→W4 治理收口与 push→W5 代码级深潜（33 卡逐一锚定 file:line+测试实物，26 确认/7 降级，新增 L-043，终分布 27/10/3/3）→W6 飞书侧补充（123 对象盘点/5 份精读/新增 S-13..S-16 四张 SPEC-ONLY 供给卡）→W7 技能库缺口盘点（541 项/123 镜像去重/18 漂移对/新增 S-17..S-18 两张 IMPL-PART 供给卡）→W8 飞书重点文档续读（Echo PRD＋六层规格→S-19 IMPL-PART 代码锚定；Vicky v1.5→S-20 SPEC-ONLY＋eval_history 09-28 轮逐项复验 PASS；AD-KB 裁决台双口径并列机制补入 S-13；W5 Echo Run 契约漂移解决）→W9 Nowledge Mem 记忆/成果/会话补充萃取（9553 记忆/523 会话/62 成果盘点；SOP v2.0＋ADR-0118＋双 Agent 代码门禁→S-21 IMPL-GATE；净新增事故原子→L-044 巡检盲区/L-045 凭据恢复＋L-013 补跑战术增补）。台账见 ledger/。

## 2027-01-01（续）：MacBook Pro 626 跨机续作

W10 本机全量盘点（2028 文件 A195/B85/C1748；技能 2583 项＝541 台账字节级镜像 333／同名版本漂移 59／p2s 生成式技能语料净新增 1226／非 p2s 净新增 965／~/.claude/skills 净新增 44；Nowledge 本机实例 81 记忆/109 会话）→W11 缺口分析（思维模型库 13 章 2288 模型＋mind-router 五态熔断；Sage×DSH 接入决策簇净新增；飞书 W8 未读节跨机全读完；DR-T7 门禁代码 Mac-mini-bound）→W12 净新增精读与代码级核验（新增 S-22..S-25 四张供给卡＋L-046 Echo 六层 31 条合同／L-047 机器可读决策账本／L-048 侧边栏挂载竞态复盘三张域卡；S-19/S-20 飞书增补；verify_handbook.py 本机实跑 PASS）→W13 治理收口。跨机职责边界与 Mac-mini-bound 挂起项见 HANDOFF-PROMPT.md 与 ledger/w10..w12 台账。

## 2027-01-01（续）：MacBook Air (7) 第三机续作

W16 本机全量盘点（文档类候选 8,443：与 MacBook Pro 字节级相同 201、与 Mac mini 同名同体积 358、净新增 7,884，主体为本机独有项目 守衡·内容合规判定台 与 ANB 路由方法；体量桶只记数量：运行流水与数据湖输出 46,114 文件、技能正文镜像 5,470；媒体 2026 年 19,134 文件约 9.9 GB；Nowledge 本机实例 282 记忆/397 线程）→W17 精读建卡 4 张 IMPL-GATE（L-051 验收棘轮地板、L-052 唯一判定表、L-053 结论卡可证伪门禁、L-054 双视图体积对账）→W18 收口补 L-055 每日复盘三同对照与未测纪律（IMPL-GATE），W19 挂起候选收口再建 L-056 装饰性动作回执纪律、L-057 未知事件正常确认（均 IMPL-GATE），W20 蒸馏 Nowledge 本机实例（282 记忆/397 线程）再建 L-058 品牌资产对账器、L-059 接单幂等池；W21 飞书未读节清零并建 S-26 需求补全八段式；第三机停用前终态 59 域卡（GATE 36／PART 17／SPEC-ONLY 3／DESIGN 3）＋25 供给卡。
