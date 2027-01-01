# W10 本机全量盘点台账（MacBook Pro 626）

> 波次：W10 | 日期：2027-01-01 | 执行机：lute的MacBook Pro (626)，`$HOME=/Users/lute`（与源主机 Mac mini 同用户名，路径可直接映射）
> 上游：HANDOFF-PROMPT.md §3 环境适配完成；基线 main=`f8edd26` validate PASS（92 md / 65 卡）
> 产物：`ledger/w10-macbook-inventory.csv`（2028 行，含 grade/reason）、`ledger/w10-agents-skills-inventory.csv`（2583 行，含 grade/reason）、`scripts/build_w10_inventory.py`、`scripts/build_w10_skills_inventory.py`
> 纪律：只读源目录；敏感目录（述职/报销/证件/个人图）未登记；p2s 技能正文与第三方技能正文零入库。

## 1. 盘点口径

- **文件盘点**：mtime 落在 2026 年或文件名含 `2026` 锚点；扫描 `Project/Desktop/Documents/Downloads`；排除依赖/构建/数据目录；扩展名 md/html/pptx/xlsx/csv/pdf/docx/txt/py/sh/json/svg。
- **技能盘点**：`~/.agents/skills`（2536）与 `~/.claude/skills`（47）逐目录登记；hash 口径与 Mac mini 541 台账一致（SKILL.md 文本 sha256 前 8 位）。
- **跨机去重**：文件按（文件名+size_kb）与 Mac mini `inventory.csv/skills-inventory.csv` 比对；技能按 SKILL.md hash 比对。同名同 hash＝部署镜像（C 级）；同名异 hash＝版本漂移（B 级）。
- **分级**：A＝直接萃取（Project/Desktop 成果正文、多文件技能包）；B＝提炼后萃取（p2s 语料、配置件、Documents 非会话件）；C＝不萃取并记原因（会话痕迹、镜像件）。

## 2. 文件盘点结果（2028 件）

| 项目 | 件数 | 构成 |
|---|---|---|
| Documents | 1750 | 主要为 `Codex/` 与日期会话目录（工作痕迹，C 级 1748） |
| Project | 225 | 7 个项目：DTC-Agent、experience-handbook、Light_Ontology、ST-Workbench、agent-tips-wallpaper、Dream、Icon |
| Desktop | 29 | `坑/`（ADR 账本、宕机复盘）、`文档/`、`docs/`、ST-Trend-Workbench-Phase2-Pack、AD-Growth-1221 交付包 |
| Downloads | 24 | 文档/表格/安装包（安装包未登记） |

- 与 Mac mini 同件镜像：105 件（inventory.csv 69 / skills-inventory.csv 36）。
- 分级：**A 195 / B 85 / C 1748**。

## 3. 技能盘点结果（2583 项）

| 口径 | 数量 | 处置 |
|---|---|---|
| Mac mini 541 字节级镜像（同名同 SKILL.md hash） | 333 | C 级，仅登记 |
| 同名版本漂移（同名异 hash） | 59 | B 级，W11 抽验 |
| p2s 生成式技能语料净新增 | 1226 | B 级整簇登记；1317 卡带 `implementation.py` 标本（中位 1.1KB），文件头注明「恢复自 paper2skills 语料 vault、未经交叉核对」→ **不逐卡建卡** |
| 非 p2s 净新增 | 965 | A 级 399（多文件/≥50KB）/B 级 566 |
| `~/.claude/skills` 净新增 | 44 | arena-01~12、ch-00~12、chain-/loopx- 五件套、mind-agent/router、codebase-memory、typesafe-ai |

**A 级技能包 Top（体积）**：patent-disclosure-skill（269MB/15539 文件）、birdview（120MB/8281）、huashu-nuwa（35MB）、chart-gen（35MB）、huashu-design（32MB）、lieflat-charts（20MB）、huashu-slides（14MB）、software-copyright-materials（12MB）、spreadjs-dev-skill（10MB）、frontend-dev（5.5MB）。

**A 级本机项目**：DTC-Agent（git，2026-09，19 开源仓萃取的大营销 AI 数字化体系，含 Archify 交互索引）、experience-handbook（git→Session_Agent 仓，2794 会话蒸馏经验手册）、ST-Workbench Phase2-Pack（PRD+验收+SHA256 清单）、Desktop/坑（agent-readable ADR 账本、boot-blackout 复盘）。

## 4. Nowledge Mem 本机实例（W11 处理）

nmem v0.10.129：81 记忆 / 109 会话 / 729 实体 / 307 标签 / 7 社区 / 1 空间（default, strict）；library 无 artifacts。与 Mac mini 实例（9553 记忆）量级差异大，W11 按主题去重只取净新增。

## 5. 验收

- 两份 CSV 可由 `scripts/build_w10_*.py` 独立复算；sha8 与 SKILL.md hash 列齐备。
- 敏感零入库：述职/报销/证件/个人图目录未登记；技能正文零入库。
- 断点：W10 完成 → W11 技能/记忆/飞书缺口（等用户确认）。
