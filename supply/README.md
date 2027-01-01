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

## 使用边界

本层技能是**候选供给**：接入生产前须按 L-012 三道门禁（契约/触发盲测/效用 A/B）验证，并按 L-001 标注证据等级；未经门禁不得声称「已验证 SOP」。