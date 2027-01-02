# 技能供给层（P 层）总览

> 定位对齐灵魂仓第六仓 paper_to_skills：**候选供给层，不是企业已验证 SOP**。本层收编 `/Users/lute/` 2026 年自研/深度整理的可复用技能，按 CHARTER 准入四条精选；第三方安装技能一律不收正文。

## 盘点基线（ledger/skills-inventory.csv，209 项）

| 库 | 数量 | 处置 |
|---|---|---|
| ai-now/skills | 138 | 自研中文技能精选入卡；lark-*/qiaomu-*/营销设计类等第三方 ~120 项 C 级仅台账 |
| ai-now/skills-active | 8 | 6 项自研在役（evidence-grading/verify-no-false-green/close-p0/atomic-artifact/code-product-experience/internet-me-osint）；kami、web-design-guidelines 第三方 C |
| any2skills/skills | 17 | Agent 工程 6 项入 D 域能力卡（L-031..035/038）；Rust 11 项 B 级引用流水线（L-012） |
| SI-Agent/skills | 10 | 视频分析簇入 D 域卡（L-006/015/016/017/018/019/037）+ 本层 S-12 目录登记 |
| SI-Agent/houxuan-skills | 30 | factframe 簇 9 项合并 S-01；其余候选仅台账 |
| starlink/core_skills_library | 6 | S-02..S-06（自研/深度整理，作者归属未逐项核验者已注明） |

## 重分类与去重记录

- **S-09 撤销**：`tech-doc-style-chinese` 正文署名作者 Fenng（GitHub @Fenng），属第三方技能，重分类 C，仅台账登记（原排产见 wave2-backlog）。
- 重名 10 组按「一条事实一个家」去重：权威取 skills-active 或 SI 正式版（如 code-product-experience-json 权威=skills-active；video-comment-insight-analysis 权威=SI skills）。
- `internet-me-osint` 在 skills 与 skills-active 各一份，内容同源，权威=skills-active。
- starlink/AGENTS.md 损坏（二进制乱码）不影响 SKILL.md 可读性，已记 grading.md。

## 卡片目录

| 卡 | 主题 | 权威源 |
|---|---|---|
| S-01 | FactFrame 产品真态与可靠执行体系（9 技能） | SI houxuan skill03 |
| S-02 | 公司深度调研 v2 | starlink company-research |
| S-03 | 竞争格局分析 v2 | starlink competitive-landscape-analysis |
| S-04 | 跨境选品数据提取 | starlink cross-border-product-selection |
| S-05 | 评论分析双技能 | starlink review-analyst / review-summarizer |
| S-06 | Agent 技能设计标准化 | starlink agent-skill-designer |
| S-07 | 体验标注 JSON 编码合同 | ai-now skills-active |
| S-08 | smyw 单文件变更预览 | ai-now skills |
| S-10 | 个人公开信息 OSINT 审计 | ai-now skills-active |
| S-11 | any2skills Agent 工程六技能（引用卡） | → L-031..035/038 |
| S-12 | SI 视频分析十技能（引用卡） | → L-006/015..019/037 |
| S-13 | 轻量级本体规则账本与三态门禁（飞书业务侧） | 飞书本体方案 rev33（2026-12-20） |
| S-14 | 知识库 L1–L4 分层与 GraphRAG 运营 SOP（飞书业务侧） | 飞书 KB 建设 SOP v1.0（2026-09-12） |
| S-15 | 三平台数据接入签认闭环与八态台账（飞书业务侧） | 飞书 AD-Growth v6.1.0（2026-12-24） |
| S-16 | ANB 九表项目生命周期方法（飞书业务侧） | 飞书 ANB 方法文档（2026-10-28） |
| S-17 | DSH 插件获取闭环（P0–P7＋六决策点） | ~/.claude/skills/dsh-plugin-acquire（W7） |
| S-18 | AI组织变革八 Playbook（PB-001..008） | ~/.claude/skills/pb-001..008（W7） |
| S-19 | Echo双轨PRD与六层规格验收契约（K1–K10/数据合同/门禁） | 飞书PRD＋分层规格（2026-11-27）＋Echo代码锚点（W8） |
| S-20 | Vicky四级成熟度与人工责任契约（v1.5） | 飞书图谱四节＋eval_history数据复验（W8） |
| S-21 | Nowledge Mem记忆底座4D治理与六步落地 | SOP v2.0＋ADR-0118＋运行实例回读＋双Agent代码门禁（W9） |
| S-22 | 思维模型工具箱：2288 模型＋五态路由熔断＋三透镜对抗 | 本机 ~/.claude/skills ch/mind-router/arena/chain（W12） |
| S-23 | Sage×DSH 接入决策：单一所有权/版本准入/只读基线冻结 | 本机 Nowledge 记忆＋Desktop/文档三份架构 HTML（W12） |
| S-24 | 经验蒸馏双门＋手册六道验证门禁（实跑 PASS） | 本机 Project/experience-handbook（W12） |
| S-25 | DTC 大营销体系：19 仓萃取×五模块 MECE×共用底座 | 本机 Project/DTC-Agent（W12） |
| S-26 | 需求补全八段式＋验收反作弊口径（每条需求自带「不做」） | 飞书 Echo PRD 附录 B（W21） |

## 飞书业务侧供给（W6 追加）

S-13..S-16 萃取自飞书租户（momcozy-in.feishu.cn）本人 owner 文档精读，**全部 SPEC-ONLY**（文档级证据，本机无代码门禁，不按 IMPL 口径标定）。发现盘点：owner 维度 7 页 123 对象闭合，12 项敏感（凭据/个人数据/组织架构/未命名占位）排除，111 项入 `ledger/feishu-inventory.csv`；波次台账与不建卡判定见 `ledger/w6-feishu-supplement.md`。业务绝对值、客户数据、凭据一律不入公开仓，只萃取方法论与状态机契约。

## 本机技能库缺口供给（W7 追加）

S-17/S-18 萃取自 `~/.claude/skills/` 541 项缺口盘点（`ledger/claude-skills-inventory.csv`）：123 项与 209 项盘点字节级相同（部署镜像）、18 对版本漂移已登记（company-research 漂移→S-02 注记）；其余 532 项第三方/未证实 C 级仅台账，正文不搬。S-17/S-18 均 IMPL-PART（技能实物在役，无自动化门禁测试）。波次台账见 `ledger/w7-claude-skills-inventory.md`。

## 飞书重点文档续读供给（W8 追加）

S-19/S-20 萃取自飞书重点文档续读（Echo PRD＋分层规格 11-27 修订对、Vicky 能力图谱 v1.5 四节、AD-KB 冲突口径裁决台 BITABLE 5 条全读）。**S-19 IMPL-PART**：数据合同代码锚点（audit_insights_dist.py:1671 等）＋门禁脚本实物 3/4（verify_daily_run.py 缺失漂移登记）；K1 无人值守未闭合（data_as_of 停 11-10）诚实标注，规格断言超出生产现态不标 GATE。**S-20 SPEC-ONLY**：治理契约为手册文档级；eval_history.json 09-28 轮 75 题 0.66 十二类逐项复验 PASS 是数据锚点非实现门禁。S-13 增补 AD-KB 裁决台节（九字段＋C19–C23「维持双口径并列＋限定词」机制，绝对值不入仓）。W6 图谱类「仅登记」判定修正：v1.5 含独有治理契约升级建卡，其余图谱仍仅登记。W5「Echo Run 契约 run_type/collection_methods 无命中」漂移解决：现行数据合同四件不含该两字段。波次台账见 `ledger/w8-feishu-deepread.md`。

## Nowledge Mem 记忆底座供给（W9 追加）

S-21 萃取自 Nowledge Mem.app 系统侧（nmem CLI v0.10.118 只读回读）：SOP v2.0 全文（4D 治理/认知金字塔/六步落地/8 条验收）＋ADR-0118 SI 四阶段摄入＋代码级下钻（vicky_context.py:450/394 recall 生命线＋**零调用点事故**「单测全绿≠运行时已接线」＋双 Agent 门禁测试＋蒸馏脚本家族 9 件）。运行实例：6 空间全 strict（9553 记忆/523 会话守恒）/规则 203＝12 active＋191 draft/本体 rev66 10739 实体 open world 漂移检测/检索 Top1 0.868 实测。**IMPL-GATE**（核心机制代码锚定＋门禁实物＋生产回读；金字塔分布未全量审计等边界诚实标注）。内容侧（记忆/成果/会话）盘点与净新增判定（L-044/L-045）见 `ledger/w9-nowledge-inventory.md`＋`ledger/nowledge-inventory.csv`（82 行公开安全）。

## 第四机自撰技能供给（W24 追加，2027-01-03）

S-27 萃取自 `KB-For-Agent/50-Skills-Factory/contracts/`（6 份运行时契约：权限／副作用／审批／证据最低等级／来源哈希／评测位，全部 draft、评测未跑）；S-28 与 S-29 萃取自本机两组裸 SKILL.md 自撰技能（Sage DMG 发布十步与登录排障取证优先级；仓库增量巡检确定性二分与项目日报退出码三态），实现指针分别在本机 Sage 仓与三个项目的 `tools/` 下。三卡均 SPEC-ONLY。

## 第四机自研脚本供给（W25 追加，2027-01-03）

S-30 萃取自 `~/project/xpert/tmp/qa_package.py`（451 行）及其门禁文档 `answers/_shared/TASK_QUALITY_GATE.md`（G0–G8）：顶层白名单、输入泄漏关键词扫描、模拟标记双向拦截、证据链闭合、平台提交态分档、xlsx 可读性与退出码。IMPL-GATE——门禁对真实答案包实跑，首个包 27 FAIL/3 WARN（正确拦截模拟作答），前 40 包 0 直通；无独立测试套件。

## 使用边界

本层技能是**候选供给**：接入生产前须按 L-012 三道门禁（契约/触发盲测/效用 A/B）验证，并按 L-001 标注证据等级；未经门禁不得声称「已验证 SOP」。