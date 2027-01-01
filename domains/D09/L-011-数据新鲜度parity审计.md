---
id: L-011
title: 数据新鲜度 parity 审计与指针诚实化
domain: D09
soul_ref: D09-01 回执与真态双轨核验（同源思想：指针≠内容真态）
evidence: IMPL-GATE
date: 2026-10-27（ADR-002 决策锚点）
source:
  - /Users/lute/Project/Echo-Agent/docs/adr/ADR-002-data-freshness-parity.md
  - /Users/lute/Project/Echo-Agent/docs/reddit-voc-date-freshness-and-page-audit-20260809.md
---

# 数据新鲜度 parity 审计

## 解决什么问题

流水线只前移 freshness 指针、不重算派生数据集，造成「封面新刊、内页旧文」：指针声称 T-1，全站 8/9 个数据集实际冻结于三个月前——时效性自相矛盾且业务无感知。

## 方法正文

**审计法**：逐数据集对账「页面消费方 × 实际时间边界 × 指针声称」三列（quarter-insights/reports/brand_health/personas/aggregates/posts…），找出指针与内容脱节的全部消费面。

**根因三层**：①流水线只覆盖 base 增量合并与指针前移，未重算派生集（设计疏漏）；②派生集是离线批处理产物，无法增量追加必须全量重算；③治理准则禁止用不完整语料重算派生指标，断供后投影冻结，而指针仍前移。

**双方案裁决**：
- **方案 A 指针诚实化回拨（立即）**：`data_as_of_utc / window_* / collector_run_id` 回拨至派生集真实边界，status 保持 partial 如实标注；前端状态条恢复真实「数据截止」；搜索页仍可展示 base 快照内新帖（合法）。
- **方案 B 每日重算引擎（主交付）**：流水线插入 Step 3.5 recompute_derivatives，纯 Python 从 SQLite 全量重算，schema 与旧版逐字段兼容（前端零改动），按依赖顺序重算 aggregates→指标→投影。

## 证据与边界

- IMPL-GATE：ADR Accepted，方案 A 已执行、方案 B 交付中（按 ADR 自述）；审计表逐数据集列明冻结日期。
- 边界：重算须满足语料完整性治理准则，断供期间宁可回拨指针也不造新数字。

## 复用条件

任何「快照+派生投影+新鲜度指针」的数据产品：指针只能声称派生集真实边界；新增消费面前先做三列对账；派生集重算必须进流水线而非手工批处理。

## 代码级证据（W5a 深潜，2027-01-01）

- **指针诚实化（方案 A）代码实体**：Echo `src/reddit_voc/wave1_evidence_pack.py`
  - L317：语料规模与截止时间统一从 release pointer 读取，「不可达时显式降级为『规模信息暂不可用』，绝不伪造数字」。
  - L320：黄金集快照与品类报告回执均经 SHA-256 钉死各自动作时点的代际（data_as_of_utc 绑定）。
  - L690-695：provenance 块与黄金集/品类回执的 `data_as_of_utc` parity 失配检测。
  - `query_service.py` L365/L742：data_as_of 从 meta 表读取并随每个答案对象下发；`reply_engine.py` L249 前端「数据截至」如实展示（空则「未知」）。
- **每日重算引擎（方案 B）已实装**：重算逻辑分布于 `rates.py / site_aggregates.py / v3_base_public.py / v3_brand_health_public.py / v3_quarter_insights_public.py / brands.py / golden_answers.py / v3_reporting_periods.py` 8 模块（ADR 所称 Step 3.5 recompute_derivatives 的代码实体；卡片原「交付中」措辞按代码现状更新为已实装）。
- **门禁测试**：`Echo/tests/test_recompute_parity.py` 12 用例——JS 舍入 parity（half boundary）/ 窗口桶符合七月契约 / 窗口总和=桶和 / **假指标死引擎已移除**（test_dead_report_engine_with_fake_metrics_is_gone）/ quarter-insights 匹配冻结 schema / brand-health 投影自洽 / 宽窗超集 / 独立重算拒绝代际管理的活树；另有 `test_check_site_freshness.py`、`test_wave1_evidence_pack.py`。
- **校准**：IMPL-GATE 确认。详见 `ledger/w5-code-audit.md`。