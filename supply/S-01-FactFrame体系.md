---
id: S-01
title: FactFrame 产品真态与可靠执行体系（9 技能簇）
layer: P（候选供给）
domain_ref: D08-06 幂等 Outbox / D09-01 真态核验 / D01-04 主数据
evidence: IMPL-PART
date: 2026（SI houxuan-skills 候选区）
source:
  - /Users/lute/Project/SI-Agent/houxuan-skills/skill03/.agents/skills/factframe-*/SKILL.md
---

# FactFrame 体系卡

## 簇构成（9 技能，合并登记不逐一成卡）

workflows（路由）/ product-truth（产品真态）/ safe-product-import（Schema.org 安全导入）/ reliable-execution（异步可靠执行）/ experiment-evidence（实验证据）/ creative-comparison（只读创意对比）/ script-storyboard（冻结脚本分镜）/ momcozy-assets（资产聚合私有核验）/ readiness（变更就绪验收）。

## 核心不变量（product-truth）

- PostgreSQL 是唯一业务事实源；每次新观察创建新 Product Snapshot，内容摘要不替代 Snapshot 身份；
- 只有 `confirmed/locked` Product Fact 可支撑合格 claim——**置信度不是批准**；
- locked Fact 不原位编辑，新建 Fact 带显式 provenance；证据字段创建后不可变；
- 手工事实永远 `user_assertion/manual-form`，只有受信连接器产生 `source_field` 证据；
- selected/excluded fact ids 有序、唯一、不相交、绑定冻结 Snapshot；Promotion Facts 独立字段与数据库时间有效性，不混入；
- 应用服务拥有显式事务，repository 无 commit，ports 不 import adapters。

## 可靠执行不变量（reliable-execution）

- Job 状态以 PostgreSQL 为业务真态；Outbox+Celery 只管投递，Redis 结果可丢弃；
- `(job_type, idempotency_key)`+同 digest 返回原 Job，异 digest 即 `IDEMPOTENCY_CONFLICT`；
- Job+初始 JobEvent+唯一 Outbox intent 单事务创建；broker 失败 Outbox 回 pending、Job 保持 queued；
- 对账用 PostgreSQL 时间 + `FOR UPDATE SKIP LOCKED` + 随机 lease token + 过期；只有当前 lease 持有者可确认发布；
- 消息只含不透明 Job UUID，worker 从 PostgreSQL 重载输入并按 attempt count 围栏执行；普通重复不重复业务动作，终态重放不调 provider/connector、不追加结果。

## 证据与边界

- IMPL-PART：技能契约与不变量成文，位于候选区（houxuan），未在本卡独立复跑全链。
- 与灵魂仓 D08-06（Execution Broker 幂等 Outbox）、D09-01（回执≠现态）高度同构，是本机最完整的工程化实现候选。

## 复用条件

任何「产品事实→创意→实验→发布」的内容工厂系统；接入前按 L-012 门禁验证，按 L-001 标证据等级。