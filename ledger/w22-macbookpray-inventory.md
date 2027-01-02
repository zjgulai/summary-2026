# W22 台账：Pray.Chow 的 MacBook Pro 全量盘点

执行机：Pray.Chow 的 MacBook Pro（主机名 `PrayChowdeMacBook-Pro.local`，`$HOME=/Users/pray`，macOS 26.5.2）；扫描日期 2027-01-03。第四台机器（前三台：Mac mini W0–W9/W14–W15、MacBook Pro 626 W10–W13、MacBook Air 7 W16–W21）。只读源目录；仓库基线 `ea4c6fb`（W21），克隆至 `~/summary-2026`，validate PASS（121 md / 84 卡）后动工。

脚本：`scripts/build_w22_inventory.py`（文档类）→ `scripts/grade_w22_inventory.py`（A/B/C/M 分级）；`scripts/build_w22_skills_inventory.py`（技能库）；`scripts/build_w22_nowledge_inventory.py`（Nowledge 元数据）。产出：`w22-macbookpray-inventory.csv`（65,783 行，含 grade/reason）、`w22-macbookpray-bulk.csv`、`w22-macbookpray-skills-inventory.csv`（731 行）、`w22-macbookpray-nowledge.csv`。

## 0. 本机资产「有/无」清单

| 资产 | 状态 | 说明 |
|---|---|---|
| 项目目录 | 有 | `~/project/`（小写，55 个子项目）与 `~/Project/`（大写，63 项，多为数据/备份）并存；核心为 `project/Sage_hub`（Sage 产品仓群） |
| Desktop / Documents / Downloads | Desktop 空；Documents 12 项；Downloads 282 项 | Documents 含 Codex 801、Qoder 296 会话产出与 iCloud「文稿」同步目录（后者按 W16 口径敏感排除） |
| 三个自建库 | 有 | `技能库`（skills-genspark 217 项 + skills-Qoder 20,333 份 md 导出）、`产品库`（Sanbao 文档/物料 + profile 个人材料，后者排除）、`方法库`（VOC 洞察自动化工作流 13 份） |
| 笔记导出 | 有 | `Notes-Export` 59、`Notes-PARA-Organized` 31、`备忘录聚合_2026-06-22.md`；入仓前须隐私筛查（`privacy_flag=1`，共 90 行） |
| 技能目录 | 有 | `~/.claude/skills` 355 项、`~/.agents/skills` 159 项、`技能库/skills-genspark` 217 项（均含 SKILL.md） |
| Nowledge Mem | 有 | CLI/Server v0.10.146 local 模式，status ok |
| lark-cli | 有 | v1.10.122+cebed11（W23 复查飞书净新增） |
| rclone / 数据湖备份 | 无 | 备份线绑定 Mac mini，本机不重启、不建监控 |
| gh / git | 有 | gh 已登录 zjgulai；HTTPS 可达远端 |
| 生成式技能（p2s） | 无 | 731 项中 `is_p2s=0`、无 implementation.py 标本 |
| 工具会话目录 | 有 | `.codex` 5,896 份 2026 文档、`.gemini` 13,873、`.hermes` 4,386、`.qoder` 5,326 等：只计数（dot 桶），不逐行登记 |

## 1. 文档类成果（`w22-macbookpray-inventory.csv`）

- 候选总数 **74,274**（mtime 在 2026 年或文件名含 2026 锚点；文档/代码/表格/矢量扩展名白名单，W23 补入 .ts/.tsx/.js/.mjs），约 14.6 GB。
- 镜像 **10,697**（Mac mini 台账同名同体积 8,667；Pro 626 字节级 343；Air 字节级 1,985）；**净新增 63,577**：**A 39,765 / B 23,412 / C 400**。
- 扩展名：.md 27,157、.json 17,115、.py 12,375、.ts 3,466、.tsx 3,022、.txt 2,310、.mjs 1,824、.csv 1,573、.html 1,182、.pdf 961。

| 子项目（净新增 ≥ 900） | 净新增 | 分级 | 说明 |
|---|---:|---|---|
| project/Sage_hub | 26,146 | A | Sage/Sage-2.0/Sanbao/ST-Workbench/Guard_Workbench/VOA/VOC_Workbench/sage_data_asset（D02–D10 目录）/sage_workflow/skill 管理/AI组织变革；docs 8.6k、py 5.5k |
| ai-now | 4,108 | B | 记忆归档与配置（技能语料 5.4k 已入桶） |
| project/Reddit_VOC | 4,204 | A | docs/analysis 3.2k：VOC 分析方法与结论 |
| KB-For-Agent | 3,392 | A | PARA 知识库 md 3.6k（工具与技能/AI方法论/读书笔记/跨境电商/投资理财/Skills-Factory） |
| project/ai_nlp_voc | 2,999 | A | 标签字典 244、tests 244、research 数据资产 |
| project/hermes_evo | 3,024 | A | AI 视频流水线与 dsh-storyboard MVP（src/tests/docs） |
| project/xpert | 1,385 | B | docs/tasks 1.2k |
| project/ecom_ana_overview | 1,171 | B | 知识库 data_ability |
| project/lute_skills_starlink | 1,148 | B | 镜像 53%，净新增技能 |
| project/stock_markting_ana | 1,146 | B | 库存/营销分析 |
| Documents | 1,037 | B | Codex/Qoder 产出、多模态知识蒸馏研究 |
| project/medical_audit | 925 | B | 草稿/分析 |
| project/ai_software | 902 | B | doccanvas 等 |

其余 50 余个子项目（adk、business_insight、hot_article、data_ana、platform-operations -wiki、VOA、cdp、AD、AD-Growth、dsh playbook 等）净新增 < 900，分级与理由见 CSV `reason` 列；分级规则见 `grade_w22_inventory.py`。

### 体量桶（不入明细，只记数量/体积，`w22-macbookpray-bulk.csv`）

| 桶 | 文件数 | 体积 MB | 说明 |
|---|---:|---:|---|
| bulk:skill-corpus | 186,455 | 5,644 | 生成式/第三方技能正文：skill-lifecycle 74k、Career 技能库 27k、xpert answers 10.6k、xpert-skills 两个副本、p2s vault/archive、Qoder 技能导出 20.3k、ai-now skill_*、KB 资源/归档、思维模型 docs/models 2.7k（W12 已计 2288 模型） |
| bulk:run-dump | 55,339 | 713 | 评测运行输出（crowdtest_eval 四组）、Reddit_VOC 导出、AI_vedio 输出、meltwater 输出、worktree/部署副本、仓库快照 |
| bulk:third-party | 47,523 | 493 | Github/repos 克隆、Sage/vendor、Flowise 四个克隆 |
| bulk:archive | 3,776 | 1,952 | 各项目 `archive/` 段（旧版本） |
| dot（隐藏目录） | 192,588 | 3,466 | 工具状态与会话：.rustup 45.7k、.slock 33.8k、.gemini 13.9k、.aas-core 9.7k、.workbuddy 8.4k、.config 7.5k、.codex 5.9k 等 |
| bulk（archive/Backups/BOS-backups） | 284 | 80 | 归档与备份目录 |

源目录在扫描期间有变动：`~/Downloads` 条目由 282（W22 首扫）变为 59（W23 重扫，01:07 有整理动作），明细以末次扫描为准。排除说明：`产品库/profile`（个人材料）、`Documents/文稿 - *`（iCloud 同步）、`letter-to-pray-2026`、述职类目录整目录不登记；密钥/凭据文件按扩展名与关键字双重排除。本机主目录存在凭据类文件（如 AI 视频密钥目录），均未读取、未登记。

## 2. 技能目录去重（`w22-macbookpray-skills-inventory.csv`，731 行）

| 库 | 项数 | 镜像（字节级） | 同名漂移 | 净新增 |
|---|---:|---:|---:|---:|
| ~/.claude/skills | 355 | 33 | 47 | 275 |
| ~/.agents/skills | 159 | 3 | 15 | 141 |
| 技能库/skills-genspark | 217 | 6 | 25 | 186 |
| **合计** | **731** | **42** | **87** | **602** |

- 去重口径：SKILL.md sha8 对 W7 541 台账与 W10 2583 台账的 `skill_md_hash8`，目录哈希对 W10 `hash8`；同名不同哈希记「漂移」，名称不在任何台账记「净新增」。
- 全部 731 项 mtime 为 2026；无 p2s 生成式技能、无 implementation.py 标本。
- 按 CHARTER，第三方安装技能默认 C 级仅台账；602 项净新增中自撰/改编者待 W23 判定（看作者、是否引用本机项目路径）。

## 3. Nowledge Mem 本机实例（`w22-macbookpray-nowledge.csv`，仅元数据，零正文）

- CLI/Server v0.10.146，local，status ok。数据库统计：记忆 active 2,058 / archived 463，线程 1,286，实体 3,716，标签 2,125，社区 59。
- 列表接口返回记忆 815 条（2026-10：385，2026-11：430；来源 agent 681 / cli 128 / library 6）；unit_type：fact 177、context 171、event 140、procedure 137、learning 75、decision 56、plan 36、preference 23。列表口径 815 与统计口径 2,058 的差额（1,243）未解释，W20 时须核实（可能为空间过滤或列表上限）。
- 线程 1,286 条全部取回（分页闭合）：codex 423、claude-code 413、Antigravity 284、opencode 59、kimi-code 50、devin 37、hermes 13、workbuddy 7；项目分布 Sage 532、未标注 343、pray 38、repo 30、shopify 27、Career 25、codex_review 25、mkt53 21、ai_pm_library 21、paper_to_skills 15、ai_nlp_voc 15。
- 消息总数 236,214（中位 18，最大 14,386）。
- 与 W9（Mac mini 9,553）、W16/W20（Air 282）实例无内容哈希，按独立设备实例登记；净新增判定在 W23 按标题/主题聚类比对。

## 4. 观察（供 W23 缺口分析）

1. **本机是 Sage 产品仓群的主机**：`project/Sage_hub` 含 `sage_data_asset/D02–D10` 十域目录、Sage/Sage-2.0/Sanbao/ST-Workbench/Guard_Workbench/VOA/VOC_Workbench，与本仓十域框架同源；既有卡中标注 Mac-mini-bound 的代码锚点（Echo/pr-agent/SI）本机是否有源需 W23 核实，若有可回填复核。
2. 候选量级为四台机器之最（净新增 55k，Mac mini 17.6k、626 2.0k、Air 8.4k），其中 A 级 33.7k；W23 须按簇收敛，不逐文件精读。
3. `.codex`/`.gemini`/`.hermes` 等会话目录只计数；若需从中萃取决策，走会话索引级（元数据）而非正文 dump。
4. 笔记导出（90 行 privacy_flag）与个人材料目录已隔离；笔记正文入仓前须逐篇隐私筛查。

## 5. 复算命令

```bash
cd ~/summary-2026
python3 scripts/build_w22_inventory.py        # 重扫并重写 inventory/bulk CSV（会覆盖 grade 列）
python3 scripts/grade_w22_inventory.py         # 重写 A/B/C/M
python3 scripts/build_w22_skills_inventory.py  # 技能库 731 行
python3 scripts/build_w22_nowledge_inventory.py
python3 scripts/validate_repo.py
```
