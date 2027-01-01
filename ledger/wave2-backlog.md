# W2 排产清单（萃取单元定稿）

> 每张卡按 CHARTER 准入四条产出；编号 L-xxx；域归位对标灵魂仓 D01–D10；证据态五态口径。
> 源路径均相对 `/Users/lute/`。成卡前必读源文件，结论不得超出原文证据。

## 批 2a｜知识工程与评测（D06/D07/D09）

| ID | 能力卡 | 域 | 主要源 |
|---|---|---|---|
| L-001 | 证据分级与来源八字段标注 | D07 | ai-now/skills-active/evidence-grading-and-provenance；Project/kb/AGENTS.md |
| L-002 | 知识库三层架构（L1静态KB→L2采集索引→L3实时查询） | D06 | Project/pr-agent/CONTEXT.md |
| L-003 | 九层知识对象模型（治理→来源→平台→规则→指标→场景→工作流→类目→案例→监测） | D06 | Project/platform-operations -wiki/docs/knowledge/platform-ops-kb/ |
| L-004 | knowledge-v2 知识治理（本体/基线/候选/评测/夹具） | D06 | Project/platform-operations -wiki/knowledge-v2/ |
| L-005 | 方法原子萃取法（仓库→ dossier→原子→Skill组合→迁移边界） | D06 | Project/kb/enhance_ai/00–04 |
| L-006 | 受控词表归纳与三轮稳定性实验 | D06 | Project/SI-Agent/skills/controlled-vocab-induction；docs/【实验报告】*20261107* |
| L-007 | 留出集验证与未放行处置 | D07 | Project/SI-Agent/docs/【实验方案/报告】评论码表未触达留出集*20261107 |
| L-008 | 裸模型 vs 知识库评测对照范式 | D09 | Desktop/裸模型vs知识库_评测对照报告_20260923.html |
| L-009 | 对抗性审计（数据结论 adversarial audit） | D07 | Project/Echo-Agent/docs/reddit-voc-adversarial-audit-20260707.md；SI skills/video-evidence-audit |
| L-010 | 假绿拦截（verify-no-false-green） | D07 | ai-now/skills-active/verify-no-false-green |
| L-011 | 数据新鲜度 parity 审计 | D09 | Project/Echo-Agent/docs/adr/ADR-002；reddit-voc-date-freshness-and-page-audit-20260809.md |
| L-012 | 技能三道质量门禁（契约/触发盲测/效用A-B，含拒绝记录） | D08 | Project/any2skills/README.md；docs/adr/ADR-030；pipeline/registry/task-suite-assessment.v1.json |

## 批 2b｜内容洞察与 VOC 价值流（D02/D04）

| ID | 能力卡 | 域 | 主要源 |
|---|---|---|---|
| L-013 | 多平台采集三层降级链与站点路由 | D02 | Project/pr-agent/kb/pr/knowledge-system/collection_capability_manual.md |
| L-014 | 爆品洞察日报框架 | D04 | Project/SI-Agent/docs/方案_爆品洞察日报框架_20260921.md |
| L-015 | 视频深解析：证据可指认结构卡 | D04 | Project/SI-Agent/skills/video-deep-parse |
| L-016 | 视频评论洞察：采样覆盖与主题情绪 | D04 | Project/SI-Agent/skills/video-comment-insight-analysis |
| L-017 | 趋势联动判定（内容玩法/音乐/标签是否真起量） | D04 | Project/SI-Agent/skills/video-trend-linkage |
| L-018 | 同标签匹配对照归因 | D09 | Project/SI-Agent/skills/matched-control-attribution |
| L-019 | 爆款视频跨证据深度洞察 | D04 | Project/SI-Agent/skills/viral-video-deep-insight |
| L-020 | Reddit VOC 全链路监测与可信分发门禁 | D02 | Project/Echo-Agent/README.md；docs/reddit-voc-data-contract-20260707.md |
| L-021 | Meltwater 双通道无损数据产品与验收证据链 | D02 | Project/meltwater/README.md；docs/production/2026-08-09/10 验收 |
| L-022 | VOC 维度体系与业务价值澄清 | D06 | Project/VOC-Agent/docs/平台维度表.md、业务价值澄清文档.md |
| L-023 | GEO 六节点纵向切片与真实验收核验 | D04 | Project/GEO-Agent/docs/GEO-Agent-能力矩阵/T010/T001 |
| L-024 | 舆情边界与口径隔离（sentinel 独立子包） | D06 | Project/pr-agent/CONTEXT.md（口径3.1–3.4） |

## 批 2c｜Agent 工程与治理（D03/D05/D08/D10）

| ID | 能力卡 | 域 | 主要源 |
|---|---|---|---|
| L-025 | 外部动作四态回执（produced≠delivered） | D09 | Project/pr-agent/CONTEXT.md（ADR-0084）；docs/adr 原文 |
| L-026 | 记忆三层所有权与提升四条 | D06 | Project/pr-agent/CONTEXT.md（ADR-0084） |
| L-027 | 跨项目解耦纪律（禁止跨项目 import/写） | D08 | Project/pr-agent/CONTEXT.md（ADR-0041） |
| L-028 | 业务拍板闭环（AI预填→业务确认→自动拉回→决策档案） | D03 | Project/pr-agent/CONTEXT.md |
| L-029 | P0 四段门修复阶梯（Contain→Reproduce→Refactor→Candidate） | D03 | ai-now/skills-active/close-p0-fixes-with-gated-waves |
| L-030 | 不可变产物原子发布与只读对账 | D08 | ai-now/skills-active/atomic-artifact-publish-and-reconcile |
| L-031 | 多 Agent 编排与完成判定设计 | D05 | Project/any2skills/skills/coordinate-agent-work-and-verification |
| L-032 | Agent 边界与可执行安全防线 | D08 | Project/any2skills/skills/define-agent-boundaries-and-safeguards |
| L-033 | Agent 工具接口设计（粒度/结构化返回/防注入） | D08 | Project/any2skills/skills/design-agent-tools |
| L-034 | 运行时上下文治理（压缩/缓存前缀/预算） | D10 | Project/any2skills/skills/manage-agent-context |
| L-035 | 指令补丁自进化（最小diff/可回滚/写入审查） | D05 | Project/any2skills/skills/update-agent-instructions |
| L-036 | DSH 桌面启动崩溃事故复盘 | D10 | Desktop/【事故复盘】2026-09-18-DSH-Desktop-启动崩溃*.md |
| L-037 | 部署前后只读一致性预检 | D10 | Project/SI-Agent/skills/deploy-preflight |
| L-038 | 生成产物渲染验证与安全交付 | D07 | Project/any2skills/skills/validate-generated-artifacts |
| L-039 | 多群推送双闸门与 P0 自动进群授权 | D08 | Project/pr-agent/docs/pr/push/multi-group-push-spec.md |
| L-040 | 口径唯一真源与动态注入（禁硬编码） | D06 | Project/pr-agent/kb/pr/knowledge-system/decision_registry.md |

## 批 2d｜技能供给层（P 层，supply/）

| ID | 供给卡 | 主要源 |
|---|---|---|
| S-01 | FactFrame 产品真态与可靠执行体系（9 技能合并体系卡） | SI-Agent/houxuan-skills/factframe-* |
| S-02 | 公司深度调研（多源交叉验证+置信度+引用） | starlink/core_skills_library/company-research |
| S-03 | 竞争格局系统化分析 | starlink/core_skills_library/competitive-landscape-analysis |
| S-04 | 跨境选品技能 | starlink/core_skills_library/Cross-Border Product Selection Skill |
| S-05 | 评论分析双技能（Analyst/Summarizer） | starlink/core_skills_library/Review* |
| S-06 | Agent 技能设计标准化 | starlink/core_skills_library/agent-skill-designer |
| S-07 | 体验标注 JSON 编码（code-product-experience-json） | ai-now/skills-active |
| S-08 | 单文件 HTML 变更预览（smyw） | ai-now/skills/smyw |
| S-09 | 中文技术文档风格规范 | ai-now/skills/tech-doc-style-chinese |
| S-10 | 个人公开信息 OSINT 审计工作流（隐私边界注明） | ai-now/skills-active/internet-me-osint |
| S-11 | any2skills Agent 工程六技能（引用 L-031..035/038，不重复正文） | any2skills/skills |
| S-12 | SI 视频分析十技能（引用 L-015..019，登记目录与活性） | SI-Agent/skills |

## W3 预埋（不在 W2 成卡）

- wiki/glossary.md：本机增量术语（口径/池内池外/四态回执/假绿/方法原子/双闸门…），对齐灵魂仓 106 术语
- wiki/timeline-2026.md：记忆层时间线（含 Codex 09-07 早期包、隔离区事件、各仓里程碑）
- wiki/evaluation-methods.md、wiki/knowledge-engineering.md 等域综述由 domains/Dxx/README.md 承载
- INDEX.md + llms.txt 定稿