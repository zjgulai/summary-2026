# summary_2026 深度萃取执行方案（分波次）

> 目标：对 `/Users/lute/` 全目录 2026 年成果做深度总结，以 Sage-Native-soul 六仓生态（10 大域 / 36 子模块 / 108 项原子能力）为唯一分类框架，按「宁缺毋滥、面向实际价值、可复用原子能力」原则萃取，沉淀为 LLM Wiki 知识库，落盘 `/Users/lute/summary_2026/`，本地 git 管理并 push 至 `github.com/zjgulai/summary-2026`。

---

## 一、侦察结论（2027-01-01 实测）

### 1.1 资产全景

| 区域 | 实测规模 | 价值判断 |
|---|---|---|
| `Project/`（28 个项目） | 约 128G，其中 SI-Agent 102G（**100G 为数据湖，不入库**） | 核心成果区 |
| `Project/SI-Agent` | docs 8.3M（实验报告/ADR/侦察报告/PMO）、kb 21M、skills 11+3、content-insight 264M、Web 395M | 内容洞察/趋势分析主战场，2026-09~12 持续产出 |
| `Project/pr-agent` + `pr-agent-prod` | 2.2G + 1.5G；docs 含 adr/sop/specs/retro/templates/tickets | PR 媒体关系 Agent，工程治理文档最完整 |
| `Project/Echo-Agent` | 4.3G；Reddit VOC 对抗审计、数据契约、MECE 审计、 freshness 审计 | VOC 采集与对抗性验收方法论 |
| `Project/VOC-Agent` | 940M；PRD 六段式（采集目标→方法→交付→技能→产品→收口验收）、81-Skills.zip | VOC 画像与技能资产 |
| `Project/kb` + `platform-operations -wiki` | 481M + 1.7G；knowledge-v2（ontology/baselines/candidates/evaluations/fixtures/governance/schemas）+ 知识库五大 SOP 分类 | 知识工程与平台运营 SOP，LLM Wiki 的直接上游 |
| `Project/any2skills` / `lute_skills_starlink` / `ai-now` | 17 / 8 / **138+8** 项技能；any2skills 含 pipeline/benchmark/prompts | 技能工厂与技能供给层（对应第六仓 paper_to_skills 角色） |
| `Project/data_scrapy` / `meltwater` | 5.9G / 13G；insight_pipeline、采集工程 | 数据采集工程能力（只萃取方法与契约，不搬数据） |
| `Project/GEO/Radar/Signal/Daisy-Agent` | 5.1M/43M/3.1M/76M | 轻量 Agent 矩阵，docs/reports 可萃取 |
| `Desktop/` + `Desktop/对齐/` | 事故复盘、裸模型vs知识库评测对照报告、VOA全景图、产品层规划v5、ABI品牌Agent矩阵汇报PPT、协作SOP | 高价值单点成果（评测/复盘/规划） |
| `Documents/Codex`（7 个日期目录）+ `Qoder` | 2026-08~10 会话产出 | 按价值筛选，不整体搬运 |
| `semantica/` + 能力图谱/playbook md | 开源仓克隆 + 自产分析 | 只萃取自产分析，克隆仓不入库 |
| 全量 Markdown 语料 | **约 19,647 份**（已排除 data/node_modules/venv） | 需分级过滤，预计最终萃取 <5% |

### 1.2 关键约束与风险

1. **敏感文件散布**：多个项目根目录存在 `DDDD.pem`、`luteos.com.key/.pem`、`zhoujian_pachong.pem`、`ai_video.pem` 等私钥，且目标仓库为**公开仓**——必须白名单式入库 + 提交前密钥扫描，双保险。
2. **远端仓库非空**：`zjgulai/summary-2026` 已有 README（main 分支），先 fetch 合并，不覆盖。
3. **六仓不在本机**：Career/VOA/Sage 等仓仅作为分类框架引用（以灵魂仓在线权威文档为准），不做本地克隆搬运。
4. **数据与成果分离**：100G 数据湖、爬取原始数据、媒体文件、venv、node_modules、tmp_* 一律不入库；只萃取「方法、契约、SOP、结论、可复用技能」。
5. **一条事实只有一个家**：与灵魂仓维护原则一致——同一能力/结论只落一个权威页面，其余用引用；与灵魂仓 106 术语表对齐，不另造同义词。

---

## 二、萃取框架（与灵魂仓 MECE 对齐）

以 D01–D10 十大能力域为一级目录骨架，本机成果按「实际承载的能力」归位（预判映射，Wave 1 盘点后定稿）：

| 域 | 灵魂仓定义 | 本机主要供给源（预判） |
|---|---|---|
| D01 租户/主体/配置/目标 | 企业是谁、经营什么 | Desktop/对齐 产品规划、ABI 矩阵、VOC 画像维度 |
| D02 信号感知与立项 | 变化如何被发现 | Signal-Agent、Radar-Agent、SI-Agent 巡检、meltwater 监测 |
| D03 事项内核与状态机 | 生命周期与门禁 | pr-agent tickets/retro、SI-Agent PMO、事故复盘 |
| D04 价值流与场景专业引擎 | 跨境怎么经营 | SI-Agent 爆品洞察/趋势/视频分析、VOC/Echo、GEO-Agent、平台运营五大 SOP |
| D05 专家目录与组队 | 谁担责、怎么组队 | Daisy-Agent multi_agent_system、ABI 协作 SOP、Echo 多 Agent 审计 |
| D06 语义/口径/四层知识 | 知识怎么入库检索 | kb、platform-ops-wiki knowledge-v2、裸模型vs知识库评测、本体/码表实验 |
| D07 独立复核与风险承接 | 怎么查真伪、拦停 | Echo 对抗审计、SI 实验报告三轮稳定性/留出集、audit/acceptance |
| D08 执行网关与能力准入 | 写动作控权、工具准入 | pr-agent gate/superpowers、any2skills pipeline、技能准入 benchmark |
| D09 结果复核与归因审计 | 核真态、算增量 | SI 实验报告、CI 周报、retro、评测对照 |
| D10 端云控制面与运行时 | 壳层/DSH/部署 | DSH 事故复盘、deploy/docker 治理、server_manage、dsh-client-connection |
| 供给层 P（第六仓角色） | 候选技能供给 | ai-now 138 技能、any2skills、starlink、VOC 81-Skills |

**原子能力卡标准格式**（每项一页，宁缺毋滥的准入门槛）：
- 能力 ID（本机编号 `L-xxx`）+ 归位域/子模块 + 对标灵魂仓能力 ID（如 `D04-xx`，无对标则标注「本机增量候选」）
- 解决什么问题 / 输入→输出 / 可复用 SOP 或契约正文 / 证据态（沿用灵魂仓五态：IMPL-GATE / IMPL-PART / SPEC-ONLY / DESIGN / GAP）
- 来源路径 + 2026 时间锚点 + 复用条件与边界
- **准入四条**：①可脱离原项目复用；②有原文证据可回溯；③与已萃取项不重复；④对实际经营/研发有价值。四条缺一即降为台账记录，不产出正文页。

---

## 三、分波次执行方案

### Wave 0｜基座与防泄漏（先行，约 0.5 天当量）
1. `git init` + fetch 远端 main 合并 README；配置 `.gitignore`（`*.pem` `*.key` `*.p12` `data/` `tmp*/` `node_modules/` `.venv/` 等）+ **白名单式 add**（只 add 明确产出的目录）。
2. 建立目录骨架：`domains/D01..D10/`、`wiki/`（LLM Wiki）、`supply/`（技能供给层）、`ledger/`（盘点与萃取台账）、`scripts/`（校验工具）。
3. 写入 `CHARTER.md`（萃取宪章：准入四条、证据态口径、一条事实一个家）与 `llms.txt` 骨架。
4. **验收门**：`git status` 无任何敏感/数据文件；远端 README 保留。

### Wave 1｜全量盘点与价值分级（层层下钻，约 1 天当量）
1. 脚本扫描全目录 2026 年 md/html/pptx/xlsx 成果（mtime/ctime + 文件名日期锚点双口径），排除数据/依赖/临时目录，生成 `ledger/inventory.csv`（路径、日期、体积、所属项目、初判域）。
2. 对 28 个项目 + Desktop + Documents + ai-now 逐仓下钻：读 README/AGENTS/CONTEXT/docs 索引，识别每仓「2026 年真正沉淀了什么」。
3. 三级分级：**A 直接萃取**（可复用方法/契约/SOP/结论）、**B 提炼后萃取**（需从项目上下文剥离）、**C 不萃取**（一次性/过程性/数据/重复），C 类记原因入台账，保证「完全穷尽、可审计」。
4. 技能资产专项：138+17+8+11 项技能逐一定名、去重、判活性，产出 `supply/skills-inventory.md`。
5. **验收门**：inventory 覆盖全部候选；A/B 清单（预计 150–300 项）经 MECE 归域无重叠；输出 Wave 2 排产清单。

### Wave 2｜核心原子能力萃取（分 4 批，约 2–3 天当量）
按价值密度排序分批，每批完成即 commit：
- **批 2a 知识工程与评测**（D06/D07/D09）：knowledge-v2 本体/基线/评测治理、裸模型vs知识库评测结论、SI 码表三轮稳定性+留出集实验方法论、Echo 对抗审计范式。
- **批 2b 内容洞察与 VOC 价值流**（D02/D04）：SI 爆品洞察日报框架、趋势/视频分析工作流与数据契约、VOC PRD 六段式、Reddit VOC 数据契约与 freshness 审计、meltwater 监测方法。
- **批 2c Agent 工程与治理**（D03/D05/D08/D10）：pr-agent ADR/SOP/gate/retro 体系、多 Agent 协作 SOP、DSH 事故复盘、能力准入与 any2skills 流水线、部署与密钥治理教训。
- **批 2d 技能供给层**（P 层）：从技能盘点中精选真正可复用者（宁缺毋滥，预计 ≤30 项），按原子能力卡收编入 `supply/`，其余仅留台账。
- **验收门**：每张能力卡四准入齐备、证据可回溯到源路径；域内无重复正文；批间交叉引用就位。

### Wave 3｜LLM Wiki 知识库沉淀（约 1 天当量）
1. `wiki/` 按四层知识组织（对齐 D06）：**语义层**（术语表，对齐灵魂仓 106 术语，只补本机增量）、**口径层**（指标/码表/维度定义）、**知识层**（每域综述页 + 方法页，双链互引）、**记忆层**（2026 时间线：关键决策/事故/评测/里程碑，含 Desktop 汇报与规划结论）。
2. 每域一页 `domains/Dxx/README.md` 综述：本机在此域沉淀了什么、能力卡目录、与灵魂仓能力的对标/缺口（GAP 诚实标注）。
3. 生成 `llms.txt` + 全站索引 `INDEX.md`：面向 LLM 检索的扁平入口（每页一行：标题｜域｜一句话摘要｜路径），页面头部带结构化元数据（domain/capability_id/evidence/date/source）。
4. **验收门**：任意能力可从 INDEX→域页→能力卡三跳到达；术语与灵魂仓零冲突；无孤儿页。

### Wave 4｜治理收口与交付（约 0.5 天当量）
1. 自动校验脚本：死链检查、元数据完整性、MECE 归域唯一性、**敏感信息终扫**（正则扫 pem/key/token/密码模式 + 人工抽查）。
2. 根 README：全景总结（2026 成果地图、十域覆盖热力、萃取统计 A/B/C 数、与灵魂仓生态的关系声明——本仓为本机成果萃取层，非灵魂仓权威正文）。
3. 分波次 commit（每 Wave 至少 1 个语义化 commit），最终 `git push origin main`。
4. **验收门**：push 成功、远端可见；台账可复算（每条萃取结论能由源文件独立复核）；交付摘要含统计与缺口清单。

---

## 四、执行纪律

- **断点续传**：每 Wave 结束输出编号断点（W0/W1/W2a…），台账落盘，可随时从断点继续。
- **宁缺毋滥量化承诺**：19,647 份语料 → 预计正文页 ≤200；宁可台账记 C，不产低价值正文。
- **不虚构**：所有结论标注源路径与日期；证据不足标 GAP/DESIGN，不冒充已验证。
- **安全底线**：私钥/凭据/客户原始数据零入库；公开仓提交前双重扫描。
- **只读源目录**：萃取过程不修改 `/Users/lute/` 下任何原始项目文件。

---

## 五、Wave 5｜代码级深潜（2027-01-01 追加）

> 起因：用户指出 W2 深度未到核心代码层级。复核承认：33 张 IMPL-GATE 卡的证据多锚定文档/技能文本，未逐一对到实现代码与测试实物，口径偏宽。

**从严口径**：IMPL-GATE = 卡片核心机制可锚定代码（file:line）且有门禁/测试实物；仅 SOP 在役或断言超出代码覆盖 → 诚实降为 IMPL-PART。

**子波次**（每批独立 commit，台账 `ledger/w5-code-audit.md`）：
- W5a SI 证据链集群（L-001/006/007/009/010/011/018）✅ 已完成：4 确认 / 3 降级；漂移修正 2 处（审计规则 7→8、词表归属 SI 非 Echo）。
- W5b SI 洞察流水线（L-013/014/015/016/017/024/040）。
- W5c pr-agent 治理集群（L-025/028/029/031/032/033/035/039）。
- W5d Echo/meltwater（L-008/020/021）。
- W5e any2skills/D10（L-012/030/034/036/037）。
- W5f 校准汇总：证据态终分布、新增代码级能力卡（如 fail-closed 闸门范式、写一次冻结范式）、十域 README 与 INDEX/llms.txt 重建、validate 终扫、push。

### Wave 5 完成记录（2027-01-01）

- **W5a–W5e 全部完成**：33 张原 IMPL-GATE 卡逐一代码级深潜，**26 确认 / 7 降级**（L-001/008/010/018/024/026/029）；两项 live 复验 PASS（L-027 跨项目读写双向清零、L-036 配置修复持久化）。
- **W5f 收口**：新增 L-043 反射预检三路分流（D08，IMPL-GATE，audit_guardrails.py + 6 测试）。宁缺毋滥：fail-closed 闸门、not_applicable≠no_match、写一次冻结、四态回执等范式已嵌入既有卡「代码级证据」节，不重复建卡。
- **证据态终分布（43 卡）**：IMPL-GATE 27 / IMPL-PART 10 / SPEC-ONLY 3 / DESIGN 3。
- **提交链**：b3c5173（W5a）→ db65e93（W5b）→ 2be498e（W5c）→ f3aa459（W5d）→ 12a8e67（W5e）→ W5f 收口提交。
- 逐卡锚点、测试实物与漂移登记详见 `ledger/w5-code-audit.md`。

**并行任务**：数据湖 Google Drive 全量备份（约 118 GiB，rclone 自建 OAuth 客户端，nohup 后台，日志 `/Users/lute/rclone-backup/upload.log`，计划见该目录 BACKUP-PLAN.md）。备份与 W5 互不阻塞；密钥类文件（*.pem/*.key/.env）不上云。

---

## 六、Wave 6｜飞书侧资产补充（2027-01-01 追加）

> 起因：用户要求「将当前可访问和读取的飞书文档/知识/数据，跟以上完整工作流进行一次补充」。继承同一框架与纪律：十域归位、宁缺毋滥、证据态从严、诚实降级、可复算、敏感零入库。

**子波次**：
- W6a 发现：lark-drive owner 维度盘点（`drive +search --owned-by-me`，7 页 123 对象，has_more=False 闭合）；12 项敏感排除（凭据 1/个人数据 6/组织架构 3/未命名占位 2），111 项入公开台账 `ledger/feishu-inventory.csv`（含十域预归位）。
- W6b 精读：5 份重点文档——轻量级本体方案（全文 6,148 字符 rev33）、品牌市场中心 KB 建设 SOP（全文 9,003 字符 rev4）、AD-Growth v6.1.0（§5 能力边界＋§8 执行指引精读，rev155）、ANB 九表方法（45,013 字符：需求阶段全文＋设计共有字段＋全目录＋七处理念节）、DSH SOP（全文 546 字符）。
- W6c 萃取：新增供给卡 **S-13..S-16**（全部 SPEC-ONLY，P 层飞书业务侧）。**不建卡判定**（宁缺毋滥）：DSH SOP＝两条提示词模板（裸 SOP）；15 Agent 日报矩阵＝运行记录非原子能力；标签词表/TK 维度表＝数据资产（L-006 业务侧载体，只登记不搬数据）；采购 PO/直播风险/新品验收/危机沟通/跨境履约等审批包＝一次性业务交付件；Vicky/SI/Echo 能力图谱与 PRD＝目录文档（与本机能力卡不重复建正文）。
- W6d 校准：根 README 证据态分布行修正 W4 旧口径（33/3/3/3，合计 42≠43）→ W5 权威（27/10/3/3）；供给卡 11→15；时间线补飞书侧里程碑与 W5/W6 记录；INDEX/llms.txt 重建；validate 终扫；commit push。

**新线索（本波不展开）**：`~/.claude/skills/` 实测 **541 项**，不在 209 项技能盘点覆盖内（W1 隐藏目录缺口）。按 CHARTER 第三方安装技能默认 C 级仅台账；建议 W7 专项盘点（定名/去重/判活性/作者归属），与飞书补充线解耦。

### Wave 6 完成记录（2027-01-01）

- **W6a–W6d 全部完成**：owner 维度 7 页 123 对象闭合（has_more=False）；111 项入公开台账（CSV 与预期 token 集合 diff 复核零差异）；12 项敏感排除登记；5 份文档精读（覆盖范围逐份诚实标注）；新增供给卡 S-13..S-16（全部 SPEC-ONLY）；五类不建卡判定（裸 SOP/日报矩阵/数据资产/一次性业务件/目录文档）仅台账登记。
- **校准**：根 README 证据态分布行由 W4 旧口径（33/3/3/3）修正为 W5 权威（27/10/3/3）；供给卡 11→15；时间线增补飞书侧里程碑 13 行＋W5/W6 记录。
- **验收门通过**：build_index 重建（43 能力卡+15 供给卡）；validate PASS（81 md / 58 卡 ID 唯一 / 零死链零敏感零禁入文件）。
- **台账**：`ledger/w6-feishu-supplement.md`（发现方法/排除登记/精读覆盖/建卡判定/镜像互引/校准修复/W7 线索/复算命令）。
- 提交：W6 收口 commit，push origin main。

---

## 七、Wave 7｜~/.claude/skills 缺口盘点（2027-01-01 追加）

> 起因：W6 发现 `~/.claude/skills/` 541 项不在 W1 的 209 项技能盘点覆盖内（隐藏目录缺口）。用户批准三线并行（①W7 盘点 ②飞书续读 ③备份对账）。

- **W7a 盘点**：`scripts/build_claude_skills_inventory.py` 只读扫描 541 目录（全含 SKILL.md、mtime 全 2026）；来源聚类 biz-pack-CN 327/en-other 158/cn-other 49/tool-3rd 7；sha256 去重：内部零重复、**123 项与 209 项字节级相同（部署镜像）**、18 对同名不同哈希版本漂移。
- **W7b 来源查证**：插件市场仅装 nowledge-mem@nowledge-community v0.7.46；541 项为直接放置非市场安装；cbec- 前缀 README 13 份（MIT 无署名）；biz-pack 326 项为跨境电商全链路技能矩阵（技能间互相路由），作者归属未证实→默认 C 级。
- **W7c 萃取**：**S-17 dsh-plugin-acquire**（D10，IMPL-PART；DSH SOP 提示词 materialization 闭环＋崩溃级阻断/静默回滚复查/遥测预写三条实测教训）＋ **S-18 AI组织变革八 Playbook**（D05，IMPL-PART；pb-001..008 全文精读，PB-007 Emergency Guard 组织契约）。其余 532 项 C 级仅台账；company-research 漂移→S-02 注记；anb-reusable 仍未找到（维持未核验）。
- **W7d 收口**：README/supply 目录/时间线更新、INDEX 重建、validate、commit push。
- 台账：`ledger/w7-claude-skills-inventory.md`＋`ledger/claude-skills-inventory.csv`（541 行）。

### Wave 7 完成记录（2027-01-01）

- **W7a–W7d 全部完成**：541 项盘点闭合；123 镜像去重/18 漂移对登记；新增 S-17/S-18（IMPL-PART）；532 项 C 级仅台账；S-02 漂移注记；anb-reusable 维持未核验。
- **验收门通过**：INDEX 重建（43 能力卡+17 供给卡）；validate PASS（84 md / 60 卡 ID 唯一 / 零死链零敏感零禁入）。
- 提交：W7 收口 commit，push origin main。
- 并行线：W8 飞书续读（Echo PRD/分层规格、Vicky 能力图谱 v1.5、AD-KB 裁决台）进行中；备份 P1 97%（xfr#8101/15896，ETA ~3h）。

---

## 八、Wave 8｜飞书重点文档续读（2027-01-01 追加）

> 起因：用户批准三线之②。目标：Echo PRD＋分层规格（11-27 修订对）、Vicky 能力图谱 v1.5、AD-KB 冲突口径裁决台 BITABLE。继承十域框架、宁缺毋滥、证据态从严、代码级下钻（用户深度要求）。

- **W8a 精读**：Echo PRD 全目录＋§1.2 双轨形态／§6 K1–K10＋场景八条／§7 边界八条；分层规格全目录＋§0 六层与四级证据口径／§7 数据合同四件／§8 门禁六道／§9 未闭合项；Vicky 图谱四节（四级成熟度／五类人工确认／不稳定清单／A4 评测口径）；AD-KB 单表「冲突清单」5 条全读（C19–C23，九字段）。
- **W8b 代码级下钻**：门禁脚本实物 3/4（verify_daily_run.py 在 scripts/ 未找到→漂移登记）；合同锚点 reddit_voc_current_release_v2→audit_insights_dist.py:1671、entity_resolution→validate_reddit_site_snapshot.py:1555/1568/1596/2514＋run_daily_t1_pipeline.py:595（ProductEntityResolver）、reason_code→4 文件；eval_history.json（533KB、20 轮）09-28 轮 n=75/total=0.66/十二类逐项精确一致复验 PASS；W5「run_type/collection_methods 无同名命中」漂移解决（现行数据合同四件不含该两字段，漂移登记维持）。
- **W8c 萃取**：**S-19 Echo 双轨 PRD 与六层规格验收契约**（D01/D07/D09，IMPL-PART——合同部分代码锚定＋门禁实物 3/4；K1 未闭合/data_as_of 停 11-10 诚实标注，不标 GATE）；**S-20 Vicky 四级成熟度与人工责任契约**（D05/D09，SPEC-ONLY——治理契约文档级，评测数据复验 PASS 是数据锚点非实现门禁）；S-13 增补 AD-KB 裁决台节（九字段＋C19–C23「维持双口径并列＋限定词」机制，绝对阈值/金额不入公开仓）。W6 图谱类「仅登记」判定修正：v1.5 含独有治理契约升级建卡，其余图谱仍仅登记。ANB 交叉验证：Echo PRD dem-01..08 编号＝S-16 方法论实际应用证据。
- **W8d 收口**：supply 目录＋S-19/S-20 行与 W8 节；根 README 供给卡 17→19、证据态行供给层另计 SPEC-ONLY 5/IMPL-PART 14；时间线 Vicky v1.5 行＋Echo 行→S-19 注记＋W0→W8 总结段；INDEX/llms.txt 重建；validate 终扫；commit push。
- 台账：`ledger/w8-feishu-deepread.md`。
- **③ 备份对账（并行）**：P1 登记时点 98%（xfr#10280/15896，速率 10–44KiB/s 波动）；全量完成标记 `ALL JOBS DONE`；完成后 `rclone size gdrive:lute-backup-2026` 对账＋汇报；本波收口时未完成则设自动检查任务。

### Wave 8 完成记录（2027-01-01）

- **W8a–W8d 全部完成**：四目标精读闭合；代码级下钻（门禁 3/4＋合同锚点 3 组＋eval 复验 PASS）；新增 S-19/S-20 两卡＋S-13 裁决台增补；W5 Echo Run 契约漂移解决；W6 图谱类判定修正。
- **验收门通过**：INDEX 重建（43 能力卡+19 供给卡）；validate PASS（87 md / 62 卡 ID 唯一 / 零死链零敏感零禁入）。
- 提交：W8 收口 commit，push origin main。
- 并行线：备份 P1 98% 尾部在传（速率波动），P2–P7 待串行；③对账收口待全量完成（自动检查任务/断点）。

---

## 九、Wave 9｜Nowledge Mem 记忆/成果/会话补充萃取（2027-01-01 追加）

> 起因：用户要求「将本地电脑的 Nowledge Mem.app 的记忆、成果和会话进行补充萃取」。对象：nmem CLI v0.10.118（local REST）；直读 SQLite 被锁（app 运行中）→全程 CLI 官方只读通道。继承十域框架、宁缺毋滥、证据态从严、代码级下钻、敏感零入库。

- **W9a 盘点**：stats/spaces/rules/agents/ontology/communities/library 只读回读——9553 记忆/523 会话/10739 实体/6664 标签/117 社区（list 返回 top20）/203 规则（12 active＋191 draft）/6 空间全 strict（分布逐项守恒）/7 Agent/62 成果/本体 rev66 open world（12 类型＋5 词表外漂移显示）；公开安全 CSV 82 行（20 社区＋62 成果）；memories/threads 不全量 dump（隐私）。
- **W9b 系统侧精读＋代码下钻**：SOP v2.0 全文（4D/金字塔/8 枚举/六步/MIME 陷阱/recall 生命线/验收 8 条）＋ADR-0118 全文（SI 四阶段＋本体 v3）；代码锚点 vicky_context.py:450/394/31/419（**零调用点事故：单测全绿≠运行时已接线**）＋双 Agent 门禁测试实物＋蒸馏家族 9 件＋ontology patch；检索 Top1 0.868 live 抽验；验收 8 条＝6 核验/2 未验证诚实表。
- **W9c 内容侧判定**：社区 top20 主题映射（多为已建卡工作运行记录→仅登记）；净新增 2 簇深读（密文巡检盲区 88 实体/换 key 事故 69 实体）；library 62 处置（第三方 X 帖 C/真源文档 B 已覆盖）。
- **W9d 萃取**：**S-21**（D06，IMPL-GATE）＋**L-044**（D07，IMPL-PART——-z 修复代码＋e383fdb0 实物但无 cipher 专测）＋**L-045**（D10，IMPL-PART——事故生产终态无代码门禁）＋L-013 补跑战术增补（--limit 头部截断盲区/停闸门+known_clean+全池/在飞归零收工判据）＋L-026 镜像注记。
- **W9e 收口**：根 README（45 能力卡/20 供给卡/27-12-3-3/D07 6/D10 4）、supply/D07/D10 README、timeline Nowledge 里程碑 4 行、INDEX 重建、validate、commit push。
- 台账：`ledger/w9-nowledge-inventory.md`＋`ledger/nowledge-inventory.csv`。

### Wave 9 完成记录（2027-01-01）

- **W9a–W9e 全部完成**：CLI 只读盘点闭合（六空间记忆/会话分布逐项守恒）；SOP v2.0＋ADR-0118 全文精读；代码级下钻（recall:450/394＋零调用点事故注释＋双 Agent 门禁测试＋蒸馏家族 9 件＋e383fdb0 提交核验）；检索 Top1 0.868 live 抽验；净新增 2 簇深读萃取。
- **新增**：S-21（IMPL-GATE）＋L-044/L-045（IMPL-PART）＋L-013 补跑战术/L-026 镜像增补；终分布 **45 能力卡（27/12/3/3）＋20 供给卡**。
- **验收门通过**：INDEX 重建（45+20）；validate PASS（91 md / 65 卡 ID 唯一 / 零死链零敏感零禁入）。
- 提交：W9 收口 commit，push origin main。
- 并行线：备份 P1 字节 98%（源清单刷新至 23917 文件，小文件尾部速率波动 ETA~2h）；「备份完成对账监控」17:07 首触发。

### 跨机交接（2027-01-01）

- 应用户要求生成 `HANDOFF-PROMPT.md`：另一台本地电脑从 W10 断点续作的完整执行提示词（框架原则／仓库基线 036134b／新机环境适配／跨机职责边界／W10–W13 计划／未决漂移清单／验收门／用户偏好／最小引导语）。目标仓库不变。
- 边界：备份线与「备份完成对账监控」定时任务、Mac-mini-bound 代码级复核项（verify_daily_run.py 漂移/anb-reusable 查找）保持源主机绑定，不随交接迁移；飞书未读节机器无关可在新机续读。
## 十、Wave 10–13｜MacBook Pro 626 跨机续作（2027-01-01 追加）

执行机：lute的MacBook Pro (626)，`$HOME=/Users/lute`（与源主机同用户名，路径直接映射）。依据 HANDOFF-PROMPT.md 从 W10 断点续作；备份线与 Mac-mini-bound 代码复核项保持源主机绑定。

### Wave 10｜本机全量盘点

- 适配 `scripts/build_w10_inventory.py`（扫描 Project/Desktop/Documents/Downloads，mtime 2026 或文件名 2026 锚点；敏感目录与敏感文件名跳过；按文件名+size 与 Mac mini 台账比对）与 `build_w10_skills_inventory.py`（~/.agents/skills＋~/.claude/skills 逐目录，SKILL.md sha256 前 8 位与 541 台账同口径）。
- 产出 `ledger/w10-macbook-inventory.csv`（2028 行，A195/B85/C1748；与 Mac mini 同件 105）与 `ledger/w10-agents-skills-inventory.csv`（2583 行：字节级镜像 333／同名版本漂移 59／p2s 生成式技能语料净新增 1226（1317 卡带 implementation.py 标本，文件头自注「恢复自 paper2skills 语料 vault、未经交叉核对」→整簇登记不逐卡建卡）／非 p2s 净新增 965／~/.claude/skills 净新增 44）。
- Nowledge 本机实例只读盘点：81 记忆/109 会话/729 实体/7 社区，全部 2026-11-03。
- 台账 `ledger/w10-macbook-inventory.md`；commit e39ca78。

### Wave 11｜技能/记忆/飞书缺口分析

- `~/.claude/skills` 44 项净新增精读：ch-00..12 思维模型库（13 章，W12 精确计数 2288 模型，四段式 schema＋渐进式加载）＋mind-router 2.0（五态互斥状态机＋23 条策展路由＋4 类安全熔断）＋arena-01..12（12 场景×3 对立透镜并行 subagent 对抗）＋chain 5 条 Agent 流。
- Nowledge 81 记忆主题聚类：Sage×DSH 接入架构决策簇（约 20 条）为净新增，与既有 65 卡零重叠；DR-T7 七道门禁/Worker 边界/Staleness 级联所锚代码（app/evaluation、followups.py、staleness.py）本机不存在→Mac-mini-bound，不建卡。
- 飞书 W8 未读节跨机全读完（lark-cli --as user）：Echo PRD §0/§4.4/§5/§8、分层规格 L1–L6 正文、Vicky 一页看懂/A1/A2/A5。
- 本机 A 级项目判定：experience-handbook、DTC-Agent、Desktop/坑 两份复盘、Desktop/文档 三份 Sage 架构文档。
- 台账 `ledger/w11-gap-analysis.md`；commit b0ff017。

### Wave 12｜净新增精读＋代码级核验

- 新增 7 卡：S-22 思维模型工具箱（IMPL-PART，2288 模型精确计数＋mind-router 全文锚定）／S-23 Sage×DSH 接入决策（SPEC-ONLY，代码源 Mac-mini-bound）／S-24 经验蒸馏双门（IMPL-PART，verify_handbook.py 六道门禁 :14/:27/:43/:49/:61/:76 本机实跑 exit=0）／S-25 DTC 大营销体系（SPEC-ONLY，纯方案）／L-046 Echo 六层 31 条合同（D07，IMPL-PART，飞书正文实物＋实现锚点 Mac-mini-bound）／L-047 机器可读决策账本（D07，IMPL-PART，ADR 正文实物＋门禁代码 Mac-mini-bound）／L-048 侧边栏挂载竞态黑屏复盘（D10，IMPL-PART，复盘实物＋sidebar-entry-core.ts Mac-mini-bound）。
- 增补 S-19（§0/§4.4 CON-01..09/§5/§8）与 S-20（A1/A2/一页看懂/A5＋飞书同步两要领）。
- 诚实修正：W11 模型数 2196→2288（口算误）；L-047 归域 D10→D07（核心为读正文的独立复核门禁）；L-048 与 L-036 为同产品不同根因两起事故不合并。
- 台账 `ledger/w12-deepread-code-audit.md`；commit cf8eb95。

### Wave 13｜治理收口

- 根 README 计数/证据态分布/十域表更新；wiki/timeline 增补跨机续作段；本节与完成记录；HANDOFF-PROMPT.md 基线更新至本波提交；validate PASS；白名单 add→commit→push→gh 核验。

### Wave 10–13 完成记录（2027-01-01）

- 仓库终态：**48 域卡（IMPL-GATE 27／IMPL-PART 15／SPEC-ONLY 3／DESIGN 3）＋24 供给卡（IMPL-GATE 6／IMPL-PART 8／SPEC-ONLY 10）**，INDEX/llms.txt 同步。
- 跨机边界维持：数据湖 Google Drive 备份与「备份完成对账监控」定时任务绑定 Mac mini；本机未重启备份、未创建重复监控。
- Mac-mini-bound 挂起项（不降级既有卡）：Echo verify_daily_run.py 漂移、anb-reusable 查找、Run 契约字段漂移、DR-T7 门禁代码、Magpie-Horch decisions.json/adr-agent-records 门禁、sidebar-entry-core.ts、S-20 eval_history 复验。

## 十一、Wave 16–18｜MacBook Air (7) 第三机续作（2027-01-01 追加）

执行机 MacBook Air (7)，仓库克隆 `~/summary-2026`，基线 main=336c8b6，validate PASS（106 md／74 卡）。网络：HTTPS git 在本机被中断，fetch/push 走 SSH（已以仓库账号认证）；本机无 gh，远端核验改用 `git ls-remote origin main`。

### Wave 16｜本机全量盘点

- 文档类：`scripts/build_w16_inventory.py`（W10 口径＋体量桶），输出 `ledger/w16-air-inventory.csv` 与 `ledger/w16-air-bulk.csv`。
- 媒体与数据：`scripts/build_w15_media_inventory.py air`，输出 `ledger/w15-media-inventory-air.csv` 与 `w15-media-summary-air.csv`；修正数据湖被误判为品牌资产的用途规则。
- Nowledge Mem：`nmem` 元数据盘点，输出 `ledger/w16-air-nowledge.csv`（零正文）。
- 台账：`ledger/w16-air-inventory.md`。

### Wave 16 完成记录（2027-01-01）

- 文档类候选 8,443：与 MacBook Pro 626 字节级相同 201、与 Mac mini 同名同体积 358、净新增 7,884。主体为本机独有项目 `audit_multi_content`（6,490）、`Knowledge`（876）、`mas_router_method`（450）。
- 体量桶只记数量/体积不入明细：运行流水与数据湖输出 46,114 文件 2.35 GB；技能正文镜像 5,470 文件；Downloads 项目仓早期快照 582 文件；第三方仓源码 358 文件。
- 媒体与数据（2026）：19,134 个文件约 9.9 GB，主体为 `Brand_agent` 数据湖抓取素材（视频 386 个 6.8 GB）；设计源 0；Photos/Movies 未扫。
- 技能：`~/.claude/skills` 147 项中 137 项与 W7 字节级相同、6 项漂移、4 项净新增；`~/.agents/skills` 2 项净新增。
- Nowledge 本机实例：282 记忆／397 线程／99,901 消息（仅元数据）；与 W9 无内容哈希可去重，按独立设备实例登记。
- 排除：个人述职类目录整目录不登记；凭据文件按扩展名与关键字双重排除。
- 下一步 W17：对本机独有项目（内容治理 Guard、ANB 路由方法、品牌营销 MAS、工作流）做缺口分级与精读，核心机制须在本机锚定 file:line＋测试实物；W18 收口。

### Wave 17｜净新增精读＋代码级核验（MacBook Air）

- 精读对象：本机独有项目 `audit_multi_content`（守衡 · 内容合规判定台）与 `mas_router_method`，以及 `~/.claude/skills` 净新增 4 项与漂移 6 项。
- 建卡 4 张（IMPL-GATE）：L-051 验收棘轮地板（D07）、L-052 唯一判定表（D07）、L-053 结论卡可证伪门禁（D09）、L-054 双视图体积对账（D10）；均有本机实跑实物。
- 不建卡登记：2 项自研方法论技能（无代码）、第三方 2 项、每日复盘/VLM 标注链/工作流等未及精读项登记为 W18 候选。
- 台账：`ledger/w17-air-deepread.md`。

### Wave 18｜治理收口（MacBook Air）

- 补精读每日复盘模块：ADR-0024 三同对照 + `tools/daily_review` 实现 + 20 个 unittest 用例本机实跑通过 → L-055（D09，IMPL-GATE）。
- 域综述 D07/D09/D10 卡片表补齐（含 W14 漏登的 L-049/L-050），根 README 计数更新为 55 域卡（IMPL-GATE 33／IMPL-PART 16／SPEC-ONLY 3／DESIGN 3），时间线追加第三机里程碑。

### Wave 16–18 完成记录（2027-01-01）

- 提交链：d8c31d8（W16 盘点）→ e7f37f8（W17 四卡）→ W18 收口提交；远端以 `git ls-remote origin main` 核验。
- 新增 5 张域卡全部 IMPL-GATE，均有本机实跑实物；2 项自研方法论技能因无代码不建卡，只登记。
- 仍挂起：W17 台账「未及精读」项（图片标注 VLM 链、飞书卡片帧、FastGPT 多租户隔离证据、Desktop/workflows 三条工作流）；Mac-mini-bound 项不变；备份线仍绑定 Mac mini。
- 本机网络约束：HTTPS git 中断，fetch/push 走 SSH；无 gh。

### Wave 19｜挂起候选收口（MacBook Air）

- 4 类「未及精读」候选逐一精读到代码级：建卡 L-056 装饰性动作回执纪律（D09）、L-057 未知事件正常确认（D08），均 IMPL-GATE 且本机实跑通过；FastGPT 部署校验脚本增补到 L-037；FastGPT 隔离研究与视频工作流规范按纪律只登记。
- 仓库终态：57 域卡（IMPL-GATE 35／IMPL-PART 16／SPEC-ONLY 3／DESIGN 3）＋24 供给卡。台账：`ledger/w19-air-pending-closeout.md`。
- 剩余：飞书未读节（W20 候选）、Nowledge 线程主题式蒸馏。

### Wave 20｜Nowledge 本机实例内容级蒸馏（MacBook Air 停用前）

- 记忆 282 条逐条读取并按 8 个主题聚类；线程 397 条按来源/项目/标题归类（结论已被记忆提炼，不逐条精读）；敏感条目不细读不入仓。
- 建卡：L-058 品牌资产确定性对账器（D06，IMPL-GATE，3 用例通过）、L-059 接单幂等池（D08，IMPL-PART：幂等断言通过，同文件时延断言在本机失败）。
- 不建卡：多透镜编排（仅测试）、SubAgent 委派三原则、三层反馈分层、Agent=Model+Harness 选型（仅记忆/文档）。
- 台账：`ledger/w20-air-nowledge-distill.md`。

### Wave 21｜飞书未读节收口（MacBook Air）

- 以 `lark-cli` 用户身份读取 Echo PRD 附录 B、分层规格 §1–§6、Vicky 图谱剩余各篇；S-19/S-20 增补，新建 S-26 需求补全八段式与验收反作弊口径（SPEC-ONLY）。
- 仓库终态：59 域卡（IMPL-GATE 36／IMPL-PART 17／SPEC-ONLY 3／DESIGN 3）＋25 供给卡（SPEC-ONLY 11／IMPL-PART 8／IMPL-GATE 6）。台账：`ledger/w21-air-feishu-closeout.md`。
- HANDOFF §6 飞书未读节清零；Mac-mini-bound 项与备份线仍绑定 Mac mini。

### Wave 16–21 完成记录（2027-01-01，第三机停用前）

- 提交链：d8c31d8（W16）→ e7f37f8（W17）→ a578c25（W18）→ 88b4af8（W19）→ 01ddad8（W20）→ W21 收口提交。
- 新增 9 张域卡（L-051..L-059）与 1 张供给卡（S-26）；Nowledge 本机实例、媒体与数据资产、技能目录均已盘点并蒸馏；飞书未读节清零。
- 本机停用前无未推送产物；本机未重启备份、未创建重复监控。

---

## 十二、Wave 22–25｜Pray.Chow 的 MacBook Pro 第四机续作（2027-01-03 追加）

执行机：Pray.Chow 的 MacBook Pro（`$HOME=/Users/pray`），与 MacBook Pro 626（`$HOME=/Users/lute`）为不同机器。与 Mac mini 的数据湖备份并行：备份线与「备份完成对账监控」仍绑定 Mac mini，本机不重启备份、不建监控。基线 `ea4c6fb`（W21）。

### Wave 22｜本机全量盘点

- 环境适配：克隆至 `~/summary-2026`，validate PASS；资产「有/无」清单见台账 §0（rclone 无、Nowledge 有、lark-cli 有、gh 已登录）。
- 盘点：主目录为扁平结构（`project/` 小写 55 个子项目、三个自建库、笔记导出、工具会话目录），脚本改为「扫描全部非隐藏一级目录＋主目录散文件；隐藏/归档目录只计数」，并按子目录设体量桶（技能语料 185k、运行输出 43k、第三方克隆 28k、archive 3.6k、dot 171k）。
- 产出：`ledger/w22-macbookpray-inventory.csv` 74,274 行（镜像 10,697；净新增 63,577：A 39,765／B 23,412／C 400；W23 补入 .ts/.tsx/.js 后重扫）、`w22-macbookpray-bulk.csv`、技能 731 项（镜像 42／漂移 87／净新增 602）、Nowledge 元数据（记忆列表 815、线程 1,286、消息 236,214）。脚本 `build_w22_inventory.py`／`grade_w22_inventory.py`／`build_w22_skills_inventory.py`／`build_w22_nowledge_inventory.py`。
- 台账：`ledger/w22-macbookpray-inventory.md`。

### Wave 23｜缺口分析

- 主题簇：14 个净新增簇（C1 十域数据资产标准目录、C2 ontokit 轻量级本体微内核＋8 测试、C3 kb-nativo 知识资产平台、C4 AD-Agent 口径治理、C5 守衡判定台产品仓、C6 ST-Workbench 双台架构、C7 Sage 2.0 store 重构与 Sage ADR、C8 AI 视频流水线、C9 Reddit VOC 审计与脚本、C10 技能规格库、C11 Career_map、C12 PARA 知识库与技能工厂、C13 VOC NLP 工程、C14 灵魂仓本地克隆）；候选新卡 L-060..L-067、供给卡 S-27..S-29，既有卡增补 S-13/S-23/L-052 回填。
- Mac-mini-bound 可解性：L-046/L-020 脚本与测试在本机找到（W24 复核行号）；L-048 仅仓库快照；verify_daily_run.py／anb-reusable／DR-T7 仍未找到。
- 技能 602 项净新增：约 527 项第三方导出/市场包与 40 项中文第三方包 C 级；约 12 项本机自撰（Sage 发布/登录排障、仓库增量巡检、日报、VOC NLP）进 W24。
- Nowledge：列表 815 vs active 2,058 差额未解释（登记）；净新增簇为 Sage.app 发布/巡检/ADR-04xx、Sanbao 状态矩阵、ABI-Shopify。
- 飞书 owner 维度 123 对象、111 在台账、12 为 W6 敏感排除项，**净新增 0**。
- 台账：`ledger/w23-macbookpray-gap-analysis.md`。


### Wave 24｜净新增精读与代码级核验

- 建卡 10 张：原子卡 L-060（数据资产登记簿，IMPL-PART）、L-061（可执行轻量级本体，IMPL-GATE，34/34）、L-062（问答日志信号驱动草稿，IMPL-GATE，246/246）、L-063（口径冲突台账与 hold 卡隔离，IMPL-GATE，260/260）、L-064（外呼配额账本，IMPL-GATE，15/15）、L-065（短视频多智能体流水线，IMPL-PART，未实跑）、L-067（受控词表冻结发布与数据回执，IMPL-GATE，锚定 9/9；全量 2,610 通过／162 失败）；供给卡 S-27（技能运行时契约）、S-28（Sage 桌面发布与登录排障）、S-29（仓库增量巡检与项目日报），均 SPEC-ONLY。L-066 留空（Career_map 不建卡）。
- 回填：S-13 实现指针（→L-061/L-063）；S-23 增补（Sage ADR 736→744，Sage-2.0 ADR-001–006）；L-052 本机复验（六处锚点一致，守卫 123 项 · 0 红）。L-046/L-020 的 Reddit_VOC 锚点逐行一致。
- 不建卡：C5/C7/C9 为既有卡增补或复核；C10/C11/C14 与 B 级子项目只登记；技能漂移比对留 W25。
- 漂移：kb-nativo 回归集无执行记录；ai_nlp_voc 全量不绿；Skills-Factory 契约数以 6 为准且评测未跑；Nowledge 815 vs 2,058 差额仍未解释（fs 视图仅覆盖 2026-10/11 且截断于 201）。
- 台账：`ledger/w24-macbookpray-deepread.md`。

### Wave 25｜治理收口：soul_ref 校对、技能漂移比对、B 级升级与 Nowledge 复查

- soul_ref 校对：66 张域卡对照本机 Sage-Native-soul 克隆的 108 项能力目录，子模块编码 18/18 存在；误标 1（L-049 D07-02→D08-10）；6 卡由域级升级为子模块同构对标（L-060/061/062/063/064/067）。
- 同名技能漂移比对 5 项（skill-creator 同源不同版本、find-skills 小改、company-research 不同谱系同名、code-review 与 tdd 在 Mac mini 副本为二进制）；附带发现 Mac mini 上 10 个 SKILL.md 二进制化，原因未查明，未改动。
- B 级升级建卡 3 张：L-068 审计案件正式报告门禁（IMPL-GATE，3/3）、L-069 知识库索引版本激活与回滚（IMPL-GATE，2/2）、S-30 评测答案包质量门禁（IMPL-GATE，真实包实跑 27 FAIL）；medical_audit 可收集测试合计 86 通过 2 跳过。
- Nowledge 差额：列表接口仅覆盖 2026-10-28～11-17 共 815 条，fs by-date ≥1,406；≥652 条仍无法用只读接口枚举，登记为未解释。
- 仓库终态：68 域卡＋29 供给卡；validate PASS。台账：`ledger/w25-macbookpray-governance.md`。
