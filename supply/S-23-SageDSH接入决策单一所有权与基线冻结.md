---
id: S-23
title: Sage×DSH 接入架构决策簇：单一所有权、版本准入与只读基线冻结
layer: P（候选供给·本机记忆＋架构文档）
domain_ref: D10/D08
evidence: SPEC-ONLY
date: 2026-10-02（DSH 0.2 兼容性复核）／2026-11-03（记忆蒸馏）／2026-11-29（降熵治理计划）
source:
  - Nowledge Mem 本机实例 decision/plan/learning 记忆 #30/#40/#45/#46/#47（nmem CLI 只读，2027-01-01）
  - /Users/lute/Desktop/文档/2026-11-29-architecture-entropy-governance-plan.html（基线 79f839a7，任务池与每批闭环）
  - /Users/lute/Desktop/文档/Sage-Native-Agent-Gap-Analysis.html（P0–P8 阶段×缺口矩阵）
  - /Users/lute/Desktop/文档/Sage后续工作20261006.md
---

# Sage×DSH 接入架构决策簇（W12 萃取，MacBook Pro 626 净新增）

> 与 Mac mini 65 张卡零重叠（grep Capability Adapter/compaction owner/dsh-dcp/0.2.0-rc 零命中）。决策记录有实物（记忆＋架构文档），**代码源不在本机**→ SPEC-ONLY，不冒充已验证。

## 单一所有权与 Capability Adapter 边界（记忆 #45）

- Sage Renderer **只通过 Capability Adapter 消费固定合同**；第三方插件不得直接写 BusinessMatter，不得成为第二套 Sage UI。
- **一个上下文只能有一个 compaction owner；一个业务域只能有一个长期记忆 owner**。
- BusinessMatter/Event Store/Execution Receipt 始终是业务事实权威源。
- 目的：避免重复注入、相互压缩、旧事实复活和不可审计的 token 税。

## 版本准入与只读基线冻结（记忆 #46/#47）

- `DSH >=0.2.0-rc.2` 只能作**战略准入下限**；执行必须锁定精确版本、源码 tag/commit、包完整性、Node/Electron/OS 与 profile。
- pre-release（developer preview，可能破坏性变更）升级前先执行**只读 CTX-MEM-00**：冻结当前 0.1.5 依赖图、runtime source、profile、receipt、rollback 和记忆数据；**未完成基线前不安装、不启用插件、不修改 profile/package/lockfile**。
- **兼容性反转实测**（2026-10-02 联网复核）：dsh-dcp 主线要求 peer >=0.2.0-rc.2，从版本阻断转为第一批可测 compaction challenger（仍只是静态候选，未完成 E3 运行时验证）；Memento 0.5.18 peers <0.2.0、Noema peers ^0.1.5-rc.1、dsh-library peers <0.2.0 → 升级后不能直接沿用。
- 长期记忆隔离 A/B 候选 dsh-mnemon/dsh-memoir **不得同时 active**；关闭 auto-capture/documents source/remote backend/dream/reflection/旧数据自动导入；写入策略固定 review/ask。

## 产品形态裁决（记忆 #30/#40）

- **不新造代理 GUI、不重复研究/编排机制**：DSH 已有 tools/pre-execute、单调 ctx.tools.guard()、ctx.subagents、customSkillDirs；agent-team-gui 已有版本化 definitions/recipe 导入与 quality gate；deepresearch 已有计划→确认→Scout/Evaluator/Writer 证据链。
- 首批纵切片＝**不接 profile、不接 gate、不写用户数据的「仓库内 Agent Surface 静态审计」**，TDD 先写反例测试再实现只读扫描。
- **Sanbao 定位为只读交互证据，不是 Sage 产品壳**：不整仓复制、不以 file:/iframe/WebView 接入；Qoder 的价值在于其状态与行为被翻译成 US/FW 条款进入工单。

## 架构降熵治理（2026-11-29 HTML 实物）

- 隔离 worktree，分支 devin/arch-entropy-governance-20261129，**基线提交 79f839a7**；范围 apps/sage-shell/src（480 源文件/136,607 行）与 scripts/gates/；不改 vendor pin、不改产品行为、不改对外合同。
- **每批闭环**：读数→迁移全部调用方→删除旧实现→门禁防回归→ADR 与 Note→独立提交。
- Gap Analysis 按 **P0 任务定义/P1 最小循环/P2 上下文/P3 工具/P4 记忆/P5 运行时 Harness/P6 安全治理/P7 观测评估/P8 扩展生态**九阶段×缺口矩阵组织。

## 证据态与边界

**SPEC-ONLY**：决策记忆（nmem 只读）＋三份架构文档本机实物；Sage/DSH 代码源不在本机（Mac-mini-bound），Capability Adapter/CTX-MEM-00/静态审计纵切片均未在本机代码级核验。记忆 #46 自注「这是计划，不是已完成的兼容验证」——本卡沿用该诚实口径。

## 复用边界

任何宿主×插件生态接入可照搬：单一所有权三律（compaction/记忆/事实源）＋版本准入锁精确＋升级前只读基线冻结＋A/B 候选互斥＋先静态审计纵切片。与用户长期项目 Sage 扩展层架构（双入口/Connector/知识库边界）同谱系。

## 本机镜像

- **L-026**（记忆所有权三层）↔单一记忆 owner；**L-034**（上下文治理）↔compaction owner 唯一；**L-037**（部署一致性预检）↔只读基线冻结；**S-21**（Nowledge 底座）↔记忆侧工程。
- DR-T7 七道门禁 G1–G7/Worker 边界/Staleness 级联（记忆 #5–17）源不在本机，仅台账登记不建卡。
- **W24 增补（2027-01-03，Pray.Chow 的 MacBook Pro）**：Sage 主仓源码在本机 `~/project/Sage_hub/Sage`（最近提交 2027-01-03），`docs/adr/` 现有 744 份 ADR（W23 时点 736，净增 8），另有 `decisions.json` 索引；后继工作台仓 `Sage-2.0/docs/store-refactor/` 含 ADR-001–006（静态导出同源、公开/内部路由隔离、旧工作流共存、设计系统与 D04-05 隔离、净室边界、访问计划）与 12 张票据。本卡证据态不变：以上为决策文本实物，未在本机做代码级核验；抽样 ADR-0409／0412／0416（2026-10-29，状态 accepted）与 store 系列 ADR-0491–0499 仅登记标题，不逐份精读。
