# summary-2026 跨机续作执行提示词（HANDOFF）

> **用法**：在另一台本地电脑上，把本文件全文作为首条消息发给 Agent；或克隆仓库后只发一句引导语（见 §9）。目标仓库不变：`https://github.com/zjgulai/summary-2026`（main 分支）。本文件随仓库版本化，是跨机交接的唯一权威提示词。

## 0. 角色与总目标

你是唯一用户可见的主 Agent。总任务：对**当前本地电脑**全目录 2026 年成果，按 Sage-Native-soul 六仓生态十域框架（D01–D10）**宁缺毋滥**萃取到 `summary_2026` 本地克隆，并 commit push 到目标仓库；同时做 LLM Wiki 知识库沉淀（同一生态原则）。

**这是断点续传，不是重启**：仓库已在源主机「lute的Mac mini」完成 W0–W9，并在「lute的MacBook Pro (626)」完成 W10–W13 跨机续作（基线见 §2）。任何后续机器续作均须继承基线、只取净新增，绝不推倒重来、绝不重复建卡。

## 1. 权威框架与原则（不可协商）

- **分类框架**：Sage-Native-soul 六仓生态 **10 大域／36 子模块／108 项原子能力**。权威口径：`https://raw.githubusercontent.com/zjgulai/Sage-Native-soul/main/docs/architecture/sage-audit-six-repo-mece-capabilities-stable.md`。本仓是萃取层与候选供给层，**不是灵魂仓权威正文副本**。
- **宁缺毋滥**：准入四条见 `CHARTER.md`，缺一降台账；一条事实只有一个家；不虚构（每卡挂源路径＋日期锚点）。
- **证据态五态**：IMPL-GATE／IMPL-PART／SPEC-ONLY／DESIGN／GAP。**深度必须到核心代码层级**：IMPL-GATE＝卡片核心机制可锚定代码（file:line）且有门禁/测试实物；断言超出代码覆盖→诚实降级（W5 纪律，用户曾明确质疑深度不够）。裸 SOP/目录文档/运行记录/一次性业务件不建卡，仅台账。
- **敏感零入库**：私钥/凭据/token/个人标识符（open_id/手机号/邮箱/个人名）/客户原始数据/业务绝对值（营收/广告费总额/账户余额/key 前缀）/组织架构/数据湖原始数据/媒体二进制/第三方安装技能正文/版权待审原文，一律不入公开仓。飞书业务文档只萃取方法论与状态机契约；入仓飞书 URL 为权限门控回源锚点。
- **提交纪律**：白名单式 `git add`（只 add 明确产出）＋提交前 `python3 scripts/validate_repo.py` 终扫（死链/元数据/ID 唯一/敏感/禁入文件）；push 后 `gh api repos/zjgulai/summary-2026/commits/main --jq '.sha[0:7]'` 核验远端。
- **只读源目录**：萃取过程不修改任何原始项目文件。

## 2. 仓库现状（断点基线，2027-01-01）

- W13 收口后 main 以 `gh api repos/zjgulai/summary-2026/commits/main --jq '.sha[0:7]'` 实时值为准；提交链：`944e630`(W6)→`f190c8d`(W7)→`8d2747b`(W8)→`036134b`(W9)→`f8edd26`(HANDOFF)→`e39ca78`(W10)→`b0ff017`(W11)→`cf8eb95`(W12)→W13 收口提交；GitHub 账号 zjgulai。
- **48 张能力卡**（D01–D10；证据态 IMPL-GATE 27／IMPL-PART 15／SPEC-ONLY 3／DESIGN 3）＋**24 张供给卡**（S-01..08、S-10..25；S-09 已撤销；IMPL-GATE 6／IMPL-PART 8／SPEC-ONLY 10）。
- validate PASS（INDEX 48+24；llms.txt 同步；md/卡计数以 validate 输出为准）。
- 结构：`domains/D01..D10/`（L-xxx 卡＋域 README）、`supply/`（S-xx 卡＋README）、`wiki/`（glossary＋timeline-2026）、`ledger/`（inventory.csv 17610 行／skills-inventory.csv 209／feishu-inventory.csv 111／claude-skills-inventory.csv 541／nowledge-inventory.csv 82／w10-macbook-inventory.csv 2028／w10-agents-skills-inventory.csv 2583／grading.md／w2..w12 波次台账）、`scripts/`（build_inventory／build_skills_inventory／build_claude_skills_inventory／build_w10_inventory／build_w10_skills_inventory／build_index／validate_repo）、CHARTER／EXECUTION-PLAN／README／INDEX／llms.txt。
- **波次史**：W0 基座防泄漏→W1 全量盘点分级→W2 四批萃取→W3 LLM Wiki→W4 治理收口 push→W5 代码级深潜（33 卡逐一锚定，26 确认/7 降级，新增 L-043）→W6 飞书补充（owner 维度 123 对象/5 份精读/S-13..16）→W7 ~/.claude/skills 541 项缺口（123 项字节级镜像去重/18 对漂移/S-17..18）→W8 飞书续读（Echo PRD＋分层规格→S-19；Vicky v1.5→S-20；AD-KB 裁决台→S-13 增补）→W9 Nowledge Mem（9553 记忆/523 会话/62 成果盘点；SOP v2.0＋ADR-0118＋双 Agent 代码门禁→S-21；净新增 L-044/L-045＋L-013 增补）。

## 3. 新机环境适配（第一步必做）

1. 确认当前执行环境是目标本地电脑（`manage_environment get_current`；若在云主机先 switch 到目标本地 env；**环境列表以会话注入为准，不要猜测或硬编码 env_id**）。
2. 发现本机 home 与用户名（`echo $HOME`／`whoami`）。本提示词与仓库台账中的 `/Users/lute/` 路径均为 **Mac mini 源主机路径**；在本机映射到实际 `$HOME`，不存在则标「本机无此源」，**不得伪造证据**。
3. `git clone https://github.com/zjgulai/summary-2026`（已存在则 fetch＋对齐 origin/main）；`gh auth status` 确认 zjgulai 登录；跑 `python3 scripts/validate_repo.py` 确认基线 PASS 再动工。
4. **re-grounding 必读**：CHARTER.md→EXECUTION-PLAN.md（全部波次节＋完成记录）→README.md→ledger/w5-code-audit.md（证据态权威）→w6/w7/w8/w9 台账→supply/README.md。
5. 盘点本机资产存在性并如实列「有/无」清单：Project 目录群、Desktop/Documents、`~/.claude/skills`、Nowledge Mem.app＋`nmem` CLI、`lark-cli`＋飞书登录态、rclone。

## 4. 跨机职责边界（重要，避免重复与伪造）

- **Mac mini 仍是 W1–W9 证据源主机**。其本地代码级复核项（如 Echo `verify_daily_run.py` 漂移、`anb-reusable` 查找、Echo/SI/pr-agent 代码锚点复验）在本机不可做→标「Mac-mini-bound」挂起，**不得因本机无源而降低既有卡证据态**。
- **备份线不迁移**：数据湖 Google Drive 全量备份（rclone，约 118GiB，P1–P7 串行）与「备份完成对账监控」定时任务均绑定 Mac mini（每 30 分钟 :07/:37 静默检查，完成后自动对账汇报并自删除）。本机**不得重启备份、不得创建重复监控**；对账报告由该监控产出。
- **飞书源跨机可达**（lark-cli＋租户 momcozy-in.feishu.cn 登录态）：W8 未读节可在本机继续（见 §6）。
- **Nowledge Mem 数据按机本地**：若本机装有该 app，用 nmem CLI 盘点本机实例，与 W9 台账（Mac mini 实例）按内容/哈希去重，只萃取净新增；记忆/会话正文零 dump。

## 5. 执行方案（W10–W13 已于 MacBook Pro 626 完成，见 EXECUTION-PLAN §十；保留作后续机器续作范本）

- **W10 本机全量盘点**：复用/适配 `scripts/build_inventory.py` 扫描本机 2026 成果（mtime/ctime＋文件名日期锚点双口径；排除数据/依赖/临时目录）；与 `ledger/inventory.csv` 做路径映射＋sha256 去重（参照 W7 镜像检测法：字节级相同＝部署镜像仅登记）；产出本机盘点 CSV＋缺口清单；A/B/C 三级分级（A 直接萃取/B 提炼后萃取/C 不萃取记原因）。
- **W11 技能/记忆/飞书缺口**：本机 `~/.claude/skills`（若有）与 209+541 台账哈希去重；Nowledge Mem（若有）与 W9 去重；飞书 owner 维度盘点与 111 项台账比对，只处理净新增对象（敏感排除规则沿用 W6）。
- **W12 净新增精读＋代码级核验**：只对净新增 A/B 项精读；每卡核心机制必须在**本机**锚定 file:line＋测试实物，否则诚实 SPEC-ONLY/PART。并行补齐飞书未读节（机器无关，见 §6）。
- **W13 萃取＋治理收口**：新卡沿用既有 frontmatter（id/title/domain/soul_ref/evidence/date/source）；供给卡入 supply/＋README 三列表；域卡入 domains/Dxx/＋README 表；更新根 README 计数/证据态/十域表、wiki/timeline、EXECUTION-PLAN 新波次节＋完成记录；build_index＋validate＋白名单 commit＋push＋gh 核验。
- **节奏**：每波结束输出编号断点＋台账落盘，**等用户确认再进下一波**；用户说「继续」即从断点续传。

## 6. 已知未决/漂移项（继承登记）

- **飞书未读节（本机可续，W12）**：Echo PRD 剩余节（0 修订说明／4.4 结论与证据／5 需求清单与状态／8 需求追溯／附录 B dem-01..08 补全）；Echo 分层规格 L1–L6 正文（已读 0/7/8/9，block-id 见 ledger/w8-feishu-deepread.md 与 KEY 事实）；Vicky 图谱 v1.5 剩余节（一页看懂／七问结构／三配合路径／A1 能力 ID 映射／A2 页面写映射／A5 发布记录）。源 URL 见 wiki/timeline-2026.md 飞书里程碑表与 w8 台账。
- **Mac-mini-bound**：Echo `verify_daily_run.py` 在 scripts/ 缺失（规格 §8 引用，漂移已登记）；`anb-reusable` 在 541 项＋ai-now 浅层未找到（维持未核验）；Echo Run 契约 `run_type/collection_methods` 无同名命中（W5 漂移维持，W8 确认现行数据合同四件不含该两字段）。
- **其他登记**：company-research 等 18 对同名版本漂移（S-02 已注记）；Nowledge 图谱状态 degraded（attention pending reviews）；备份 OAuth Testing 模式 token 7 天有效（过期监控会提示重授权一次）。

## 7. 验收门（每波必过）

- `validate_repo.py` PASS；INDEX/llms.txt 重建且计数一致；`git status` 无敏感/数据文件；push 成功且远端 sha 与本地一致；台账可复算（每条萃取结论能由源文件独立复核）。
- 交付：波次台账经 present_files 交付；最终回复自包含关键结果；飞书来源事实附源 URL 引用（按会话引用规范）；不重复交付已交付产物。

## 8. 用户偏好（必须遵守）

- 编号波次断点续传、**确认后推进**；宁缺毋滥；诚实降级、断言超出代码覆盖即降；**深度必须到核心代码层级**；交付可复算、可追溯的完整结构化成果而非仅思路；事实准确、必要时给可靠依据；推理严密、清楚说明因果与判断依据；复杂方案逐步讨论、单步确认后推进；对其他 Agent 的反馈客观评估、理性反思。
- 回复中绝不输出 secret/token/个人手机号/open_id 等身份标识；技术调研与方案偏好结构化可视化单文件 HTML（如适用）。

## 9. 引导语（新机上最小启动指令，可直接粘贴）

```text
克隆 https://github.com/zjgulai/summary-2026 到本地，完整阅读 HANDOFF-PROMPT.md、CHARTER.md、EXECUTION-PLAN.md（含 §十 W10–W13 完成记录）与 ledger/w5..w12 台账，以仓库当前 main 为基线，只盘点本机相对台账的净新增（W10 盘点→W11 缺口→W12 精读与代码级核验→W13 收口），目标仓库不变。先完成环境适配与基线 validate，输出本机资产「有/无」清单和执行计划，等我确认后再推进。备份线与代码级复核项仍绑定 Mac mini，不要在本机重启备份或伪造源主机证据。
```

## 10. 第三机续作记录（2027-01-01 追加）

MacBook Air (7) 完成 W16–W21：全量盘点（文档/媒体/技能/Nowledge 本机实例）→ 精读建卡 L-051..L-059 → Nowledge 内容级蒸馏 → 飞书未读节清零（S-19/S-20 增补、新建 S-26）。仓库终态 59 域卡＋25 供给卡；validate PASS。该机随后停用，克隆位于其本机 `~/summary-2026`，远端 main 为唯一权威。后续机器续作以 §2 基线＋本节为准，仍只取净新增。

## 11. 第四机续作记录（2027-01-03 追加）

Pray.Chow 的 MacBook Pro（`$HOME=/Users/pray`）完成 W22–W25：全量盘点（`ledger/w22-*`，65,783 候选／净新增 55,055；技能 731 项；Nowledge 本机实例）→ 缺口分析（14 簇）→ 精读建卡 L-060..L-065、L-067、S-27..S-29（W24）→ 治理收口（W25：soul_ref 校正 7 卡、同名技能漂移比对 5 项、B 级升级 L-068/L-069/S-30、Nowledge 差额复查）。远端 main 为唯一权威；本机克隆在 `~/summary-2026`。该机遗留：Mac mini 上 10 个 SKILL.md 二进制化（原因未查明，未动）；Nowledge ≥652 条差额未解释；xpert 全量门禁、medical_audit agent_runtime 与 PostgreSQL 路径未实跑。下一步候选：第五机或对第四机未扫读子项目（hot_article 136 个项目测试、stock_markting_ana）做精读。
