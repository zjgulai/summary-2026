# W11 技能/记忆/飞书缺口台账（MacBook Pro 626）

> 波次：W11 | 日期：2027-01-01 | 执行机：lute的MacBook Pro (626)
> 上游：W10 盘点（`ledger/w10-macbook-inventory.md`）；HANDOFF §5 W11 范围
> 本波纪律：技能正文/记忆正文/飞书业务数据零入库；记忆只读标题与决策要点，不 dump 正文。

## 1. 技能缺口（`~/.claude/skills` 44 项净新增精读）

| 簇 | 构成 | 判定 | 去向 |
|---|---|---|---|
| **ch-00~12 思维模型库** | 13 章 / **2288 个模型 md**（W12 精确复核修正，原 2196 为口算误）（ch-00 工具箱 596、ch-02 逻辑 247、ch-05 系统 258、ch-07 执行 231、ch-09 注意 192、ch-08 学习 189…合计 2288），每模型含「什么时候用/用前用后/推理步骤/检查点」四段式，13 章各绑一位女性历史导师 | 有结构、有装配门（description 注「通过装配门」）、**无代码** | **S-22 供给卡**（IMPL-PART：装配门与模型 schema 有实物，无运行代码） |
| **mind-router 2.0** | 五态互斥状态机 `idle→clarify→matched→safety_stop→needs_input`；23 条策展路由；4 类安全熔断（高风险金融/人身危险/期限法律/医疗诊断）带命中词与固定话术 | 规范级状态机＋熔断词表 | 并入 S-22 作为路由层 |
| **arena-01~12 认知竞技场** | 12 场景 × 3 对立透镜并行质询（逆向工程师等） | 纯 prompt 结构，无代码 | 并入 S-22 作为对抗层，不单独建卡 |
| **chain-* 5 条 Agent 流** | CoT-Critic / Deep-Research / Plan-Execute-Reflect（回环≤3）/ ReAct / ToT，各 56–65 行 | 通用模式，与 Sage-Native-soul 既有 D 域重叠 | 仅登记 |
| loopx-/loop-global-* 五件套 | LoopX CLI 门禁/风险/总结/待办 | 第三方工具集成 | 仅登记 |
| mind-agent / codebase-memory / typesafe-ai / aily-cli-runtime / learned | 单文件 | 第三方或薄封装 | 仅登记 |

**`~/.agents/skills` 非 p2s 净新增 965 项**：A 级 399（多文件/≥50KB），簇头 huashu 25 / xmind 19 / code 12 / douyin 11 / rust 10 / alibabacloud 7 / dtc 6。W12 按「与 D01–D10 框架有映射且本机有代码实物」抽验 Top 候选，其余台账登记。

## 2. Nowledge Mem 本机实例

- 规模：81 记忆 / 109 会话 / 729 实体 / 7 社区 / 1 空间（default, strict）；library 无 artifacts；全部 `source=agent`、importance 0.7、created 2026-11-03。
- 类型：fact 23 / decision 20 / event 8 / preference 8 / procedure 7 / learning 7 / plan 5 / context 3。
- 主题簇（标题级）：**Sage×DSH 接入架构决策**（#25–47，约 20 条）、DR-T7 Worker 边界＋七道门禁 G1–G7＋Staleness 级联（#5–17）、思维模型站（#18–19）、写真 Agent P0/P1（#59–77）、三宝/Sanbao 品牌决策（#50–65）、Codex 插件审计（#54–58）。
- **与 Mac mini W9 去重**：W9 萃取的是 Nowledge 系统侧（SOP/ADR/代码门禁），本机记忆簇 **Sage×DSH 接入决策** 为净新增且与仓库现有 45+20 卡零重叠（grep `Capability Adapter|compaction owner|dsh-dcp|0.2.0-rc` 零命中）。
- **代码源核验**：记忆中锚点的 `app/evaluation`、`followups.py`、`staleness.py` 在本机不存在（mdfind 零命中）→ DR-T7/RP-T5 相关决策标 **Mac-mini-bound / 第三方源**，本机不可代码级核验。
- 萃取决定：Sage×DSH 接入决策簇 → **S-23 供给卡**（SPEC-ONLY：决策记录有实物，代码未在本机）；DR-T7 七道门禁/Worker 边界 → 登记为 D07 候选，不建卡（源不在本机）。

## 3. 飞书未读节续读（W8 遗留，本机可达）

lark-cli v1.0.127，`--as user` 登录态有效。已读：

| 文档 | 节 | 净新增信息 | 去向 |
|---|---|---|---|
| Echo PRD | §0 修订说明 | V3.0(10-26)→V3.1(11-27) 修订动因：补齐八层需求、对齐多 Agent 真实形态 | S-19 增补 |
| Echo PRD | §4.4 结论与证据 | CON-01..09 九类结论输出＋必须携带字段；证据链 结论→指标(版本)→标签(taxonomy_version)→记录→原始载荷 | S-19 增补 |
| Echo PRD | §5 需求清单 | dem-01..08 状态：dem-01/02/03/06 开发中，04/05/07/08 待启动 | S-19 增补 |
| Echo PRD | §8 需求追溯 | dem-06→C12-C22/des-42~59/dev-12~20/acc-12~21/ship-04~07/ops-09~14 | S-19 增补 |
| 分层规格 | L1 数据生产 | 5 条关键合同（current-release.json 字段/build.json/版本不按日 bump/原子 symlink/公开投影脱敏）＋4 验收 | **新建 D07 域卡 L-046**（IMPL-PART：合同有实物锚点 S-19，本机无代码） |
| 分层规格 | L2 计算正确性 | 6 条规则（half-up 取整/环比紧邻月/完整度四档守恒/topic≠SPU/总分同样本/不可比即 unavailable） | L-046 |
| 分层规格 | L3 结论生成 | 5 条合同（同版本同 conclusion_id 逐字相同/render(template,inputs)/四元携带/TSX 禁判断句/极小样本标注）＋`noHardcodedJudgements` 测试 | L-046 |
| 分层规格 | L4 交付消费 | 6 条合同（pointer 单请求/TTL 重校验/≤3 Range≤1MB/releaseMismatch 可见/禁 July fixture 冒充） | L-046 |
| 分层规格 | L5 可观测治理 | 5 条合同（freshness 四态/data_as_of 本次窗口/失败卡点名步骤/告警状态转移去重/禁硬编码 07:05） | L-046 |
| 分层规格 | L6 运行可靠性 | 6 条合同（预检枚举文件本体/失败零改动/pointer 恰替换一次/并发 exit=3/锁释放/systemd 入库） | L-046 |
| Vicky 图谱 | 一页看懂 | 工作台 10-09 上线状态改真；workbench=0.00 是问答得分非页面可用性；五类人工决定 | S-20 已有（验证一致） |
| Vicky 图谱 | A1 能力 ID 映射 | 7 个能力 ID × 成熟度 × Skill 映射 | **S-20 增补** |
| Vicky 图谱 | A2 页面写映射 | 15 页 TP1–TP15 状态/成熟度＋5 个 write_capability；report-editor degraded | **S-20 增补** |
| Vicky 图谱 | A5 发布记录 | v1.0→v1.5 演进；飞书同步两要领（bot 无权限须 user/覆盖重置标题） | S-20 增补（同步要领入 timeline） |

## 4. 本机 A 级项目精读判定（W12 入口）

| 项目 | 代码/脚本实物 | 判定 |
|---|---|---|
| **experience-handbook** | git 2026-11-06/07；`scripts/verify_handbook.py`(92行)+`prepublish_scan.py`(93行)；元层蒸馏方法（双模型复现门≥70%、配置回声排除、出现率统计） | **S-24 供给卡**（IMPL-PART：验证脚本有实物，蒸馏脚本不在仓） |
| **DTC-Agent** | 无 git；19 开源仓萃取的大营销 AI 数字化体系；Archify 交互索引；无代码 | **S-25 供给卡**（SPEC-ONLY，方法论级） |
| Desktop/坑 ADR-0122/0123 | 机器可读决策账本 `docs/adr/decisions.json`＋清场射程三分＋并发假红纪律；源仓 Magpie-Horch 不在本机 | **D10 域卡 L-047**（IMPL-PART：ADR 正文含决策块实物，代码源 Mac-mini-bound） |
| Desktop/坑 boot-blackout | 40h 事故复盘；根因 MutationObserver 微任务乒乓；锚点 `shared/client/sidebar-entry-core.ts`；三方会话数据库路径 | **D10 域卡 L-048**（IMPL-PART：复盘含根因锚点，源码 Mac-mini-bound） |
| Desktop/文档 3 份 Sage 架构 | 降熵治理计划（基线 79f839a7）/Native Agent 缺口矩阵/后续工作 | 并入 S-23（Sage×DSH 接入决策簇），不单独建卡 |
| ST-Workbench Phase2-Pack | PRD v1.1/验收/SHA256 清单/CONFIDENTIAL 密钥交接单 | 仅登记（含敏感交接单，不入仓） |
| agent-tips-wallpaper / Light_Ontology / Dream / Icon | 脚本/素材 | 仅登记 |

## 5. 断点

W11 完成 → W12 净新增精读＋代码级核验（S-22/S-23/S-24/S-25/L-046/L-047/L-048 七张候选，等用户确认后建卡）。
