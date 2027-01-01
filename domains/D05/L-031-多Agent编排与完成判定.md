---
id: L-031
title: 多 Agent 编排与完成判定（验证器批准完成）
domain: D05
soul_ref: D05 受控组队域 + D03-05 协同协议（域级对标）
evidence: IMPL-GATE
date: 2026（any2skills 发布技能，门禁三 passed）
source:
  - /Users/lute/Project/any2skills/skills/coordinate-agent-work-and-verification/SKILL.md
---

# 多 Agent 编排与完成验证

## 解决什么问题

Agent 增多后点对点通信失控、并发写冲突、同质趋同、级联放大、循环失控，以及「产出方自己宣布完成」的假完成。

## 方法正文

1. **拓扑与通信选型**：对等/管理者/去中心化；异步并行增多用消息总线；跨信任边界才用标准化协议层；
2. **任务协议**：去中心化用最小移交字段；信息传递以**进度文件**为主，不用倾倒轨迹代替；
3. **资源分配**：最强模型与最精心提示词给规划者；资源所有权、目标优先级、结算幂等（锁或事务）；
4. **冲突防护**：乐观锁只覆盖单文件写入，跨文件语义冲突用更高层语义校验；无法按可验证规则解决→暂停交人工裁决；
5. **多样性保障**：主动区分模型/上下文/工具/证据/职责，先独立判断再汇总；巡检失败模式清单，限制子 Agent 生成深度；
6. **完成判据可检验**：建立独立于产出方的证据通道；**审核者不得修改测试、证据采集器或发布门槛**；
7. **独立性抽检**：同源意见不视为多份证据；验证嵌入循环（发现→执行→验证→记录），**批准完成的是验证器**；
8. **留痕**：判据/证据/结论/未决项/人工裁决点；回滚按进度文件恢复到最近已确认检查点。

**停止条件**：冲突不可规则化→人工；循环/级联触发限制仍不收敛→终止回收；判据不可检验或证据不可得→不得宣布完成。

## 证据与边界

- IMPL-GATE：经 any2skills 三道门禁发布（L-012），效用 A/B 通过。
- 与 L-009 独立性律同源：审计/验证必须独立于产出方。

## 复用条件

任何多 Agent 系统设计评审与任务循环设计；八步+三停止条件可直接作为设计检查清单。

## 代码级证据（W5c 深潜，2027-01-01）

- **发布门禁实物**：技能实体 `any2skills/skills/coordinate-agent-work-and-verification/` + 工作流 `pipeline/curation/workflows/coordinate-agent-work-and-verification.json` + `pipeline/registry/task-skill-suite.v1.json` 登记。
- **消费侧代码（完成判定子机制）**：pr-agent `operation_receipt.py` delivered 须回读证据（L77 ValueError）=「独立于产出方的证据通道」；test_produced_is_not_delivered / test_success_without_readback_is_failed 钉住「产出方不得自宣完成」。
- **消费侧代码（独立审核）**：SI `audit.py` 独立审计 fail-closed（L-009/W5a 锚点）——审核者独立于产出方、缺失语义不放行。
- **范围注记**：八步设计清单整体为 SOP；「验证器批准完成」「独立证据通道」两个子机制有消费侧代码+测试。
- **校准**：IMPL-GATE 确认。详见 `ledger/w5-code-audit.md`。