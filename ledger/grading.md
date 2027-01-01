# W1 盘点与价值分级台账

> 基线：`inventory.csv` 17,610 份候选（2026 mtime 或文件名含 2026；已排除数据湖/依赖/临时/系统目录）；`skills-inventory.csv` 209 项技能。
> 分级口径：**A** 直接萃取（可复用方法/契约/SOP/结论，证据完整）；**B** 提炼后萃取（需剥离项目上下文或去重）；**C** 不萃取（记原因）。
> 分级在集群级做出，A/B 集群内的具体萃取单元见 `wave2-backlog.md`；未列入 backlog 的 A/B 集群文件默认随集群结论引用，不单独成页。

## 一、集群分级总表

| # | 集群 | 规模 | 级 | 判据与去向 |
|---|---|---|---|---|
| 1 | SI-Agent/docs（358 份：实验报告/SPEC/ADR_DIGEST/侦察报告） | 8.3M | **A** | 码表实验、工作台规格、指标签认——D04/D06/D07/D09 核心供给 |
| 2 | SI-Agent/kb/social（adr/sop/gaps/action_pool/feedback） | 21M | **A** | 社媒知识内化与 SOP——D04/D06 |
| 3 | SI-Agent/skills（10）+ houxuan-skills 中 factframe 簇 | 10+9 | **A** | 自研视频分析/证据审计技能——D04/D07 + P 层 |
| 4 | SI-Agent/content-insight、Web、tools | 679M | **B** | 只萃取契约与方法论（字段映射/数据契约审计 md），代码与构建产物不入库 |
| 5 | SI-Agent/data（100G）、tmp_*、tests 运行产物 | 100G+ | **C** | 原始数据湖与过程产物，零入库 |
| 6 | pr-agent/CONTEXT.md + docs/adr/sop/specs/retro + kb/pr/knowledge-system | 2.2G 仓 | **A** | 术语共识、四态回执、三层记忆、口径真源、采集手册——D02/D03/D06/D08 最高价值密度 |
| 7 | pr-agent-prod | 1.5G | **B** | 与 pr-agent 高度同源；以 pr-agent 为权威，仅核对 prod 独有增量（12 月更新），重复者引用 |
| 8 | pr-agent-prod-runtime / pr-agent-cipher-quarantine / SI-Agent-P0-staged-20261009 | 1.1G | **C** | 运行时快照/隔离区/历史 staged 快照，非成果本体；隔离区涉安全事件仅入记忆层时间线 |
| 9 | Echo-Agent/docs（33 份 + adr 6 项） | 4.3G 仓 | **A** | 对抗审计、数据契约、freshness parity、MECE 审计——D02/D07/D09 |
| 10 | Echo-Agent/data、logs、export、add_data | ~4G | **C** | 采集数据与运行产物 |
| 11 | VOC-Agent/docs + PRD/MVP/SI + VOC画像项目 | 940M | **A/B** | 业务价值澄清/技术方案/平台维度表为 A；画像数据 csv 为 C；81-Skills.zip 不入库（二进制），技能内容若与 SI 重复则引用 |
| 12 | any2skills（README/adr 33/pipeline/benchmark） | 241M | **A** | 三道质量门禁含真实拒绝记录，技能工厂方法论——D08 + P 层 |
| 13 | platform-operations-wiki/docs/knowledge/platform-ops-kb（九层知识对象）+ knowledge-v2 | 1.7G 仓 | **A** | 规则卡/场景包/治理/本体/评测——D06/D04 直接上游 |
| 14 | platform-operations-wiki/知识库、知識库、_inbox | — | **B** | 旧源资料与待归并暂存，非 canonical；只萃取其治理结论，原文不搬（版权待审） |
| 15 | kb/enhance_ai（00–06 研究包） | 481M 仓 | **A** | 13 仓方法原子萃取、来源登记、迁移边界——D06/P，与本任务同构的先行实践 |
| 16 | kb/AGENTS.md + domains/consulting-kb + consult | — | **A/B** | 证据分级/来源八字段/版权纪律为 A；consult 原文 license pending 为 C（禁搬） |
| 17 | meltwater/docs（production 验收/playbooks/runbooks/audits） | 13G 仓 | **A** | 双通道无损数据产品与验收证据链——D02/D09；data/outputs 数据为 C |
| 18 | data_scrapy/docs（运维手册/adr/apify 集成/browser-login-state） | 5.9G 仓 | **A/B** | 采集工程方法与契约为 A；generated/assets 为 C；**根目录私钥零入库** |
| 19 | GEO-Agent/docs（T001–T011 + 能力矩阵 + 验收核验清单） | 5.1M | **A** | GEO 六节点纵向切片验收——D04/D07 |
| 20 | Radar-Agent / Signal-Agent / Daisy-Agent docs | 122M | **B** | 轻量 Agent：facts/goals/runbooks/multi_agent_system 提炼入 D02/D05，不整仓搬 |
| 21 | lute_skills_starlink/core_skills_library（6 技能） | 906M 仓 | **A/B** | 自研调研/竞析/选品技能为 A；**AGENTS.md 已损坏（二进制乱码）**记入台账；data/logs 为 C |
| 22 | ai-now/skills 138 项 | 1505 文件 | **A/B/C** | 自研中文技能（atomic-artifact/close-p0/code-product-experience/evidence-grading/verify-no-false-green/smyw/tech-doc-style 等 ~15）为 A；lark-*/qiaomu-*/营销类等**第三方安装技能 ~120 为 C**（非本人成果，仅台账登记）；skills-active 8 项中 kami/web-design-guidelines 为第三方 C |
| 23 | Desktop 单点成果 | 11 份 | **A/B** | 事故复盘 md、裸模型vs知识库评测 html、对齐/产品规划v5+ABI矩阵PPT+协作SOP 为 A；截图 png/清理方案/rdp 为 C |
| 24 | Documents/Codex 2026-09-07 social-agent 包 | 52 文件 | **B** | MESSAGE_HOUSE/CLAIM_GUARDRAILS 等品牌内容方法论早期形态，已演进入 SI/pr-agent；入记忆层时间线，不重复成卡 |
| 25 | Documents/Codex 其余日期目录 + Qoder | — | **C** | 会话过程产物，无独立复用价值 |
| 26 | semantica 克隆仓 + 根目录能力图谱/playbook md | 145 文件 | **B** | 克隆仓不入库；两份自产分析 md 提炼入 D06 研究记忆 |
| 27 | _root 散置（ci-*.png/m3b-*.png/yml/patch/tgz/sh） | 33 份 | **C** | 验证截图与补丁过程件；server_analysis_report.html 若含独立结论则 B |
| 28 | audit/ reports/ artifacts/ acceptance/ pr-gate-probe | 40 份 | **B** | UX 审计与门禁探针报告，核对后择要入 D07/D09 |
| 29 | bug/ browser/ icon/ nginxtest/ server_manage/ pro_achieve/ product_sum/ _archive/ tmp* / kb-corrupted-backup / prod-sync-backup | — | **C** | 过程/工具/备份/压缩包；product_sum/audit 与 backup 仅时间线引用 |
| 30 | Doubao/DoubaoWork skills（0 项）、chats（会话区） | — | **C** | 空库与会话工作区 |

## 二、技能专项结论（209 项）

- **自研可复用候选（A，入 P 层精选）**：SI 10 项视频/评论/趋势/证据审计技能；ai-now 自研 ~15 项；any2skills Agent 工程 6 项（coordinate/boundaries/tools/context/instructions/validate）；starlink 6 项；factframe 簇 9 项（合并为 1 张体系卡）。
- **B**：any2skills Rust 11 项（书籍通用知识转化，价值在流水线而非技能本体，引用流水线卡）；VOC 81-Skills.zip（二进制不入库，内容与 SI 重复者引用）。
- **C**：第三方安装技能 ~120 项（lark-*/qiaomu-*/营销/设计类）；重名 10 组按「一条事实一个家」去重，权威取 skills-active 或 SI 正式版。
- 精选入 supply/ 正文的技能卡预计 **≤30 张**，其余仅台账。

## 三、安全与去重专项

1. 私钥清单（零入库，仅登记路径）：`Echo-Agent/DDDD.pem`、`pr-agent/DDDD.pem`、`kb/DDDD.pem`、`data_scrapy/DDDD.pem`、`data_scrapy/luteos.com.key/.pem`、`meltwater/ai_video.pem`、`product_sum/zhoujian_pachong.pem`、`platform-operations -wiki/DDDD.pem`、`lute_skills_starlink/DDDD.pem`。
2. 同源去重：pr-agent ↔ pr-agent-prod（权威=pr-agent）；SI skills ↔ houxuan ↔ ai-now 重名 10 组；VOC zip ↔ SI skills。
3. 版权边界：kb/consult（pending_legal_review）、wiki 旧知识库原文、semantica 克隆仓、第三方技能——一律不搬原文，只留方法结论与来源链接。
4. 损坏文件：starlink/AGENTS.md（二进制乱码，不可读，台账登记）。

## 四、覆盖声明

inventory 17,610 份全部落入上表 30 个集群之一；C 级集群原因已逐条登记；A/B 集群的萃取单元在 `wave2-backlog.md` 定稿，未成卡文件以集群结论引用，保证完全穷尽、可审计。