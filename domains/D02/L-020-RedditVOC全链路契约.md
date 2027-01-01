---
id: L-020
title: Reddit VOC 全链路监测与证据先行数据契约
domain: D02
soul_ref: D02 信号感知域（域级对标）
evidence: IMPL-GATE
date: 2026-07-07（契约）/ 2026-10-27（ADR-002）
source:
  - /Users/lute/Project/Echo-Agent/README.md
  - /Users/lute/Project/Echo-Agent/docs/reddit-voc-data-contract-20260707.md
  - /Users/lute/Project/Echo-Agent/docs/adr/ADR-001-multi-agent-architecture.md
---

# Reddit VOC 全链路监测

## 解决什么问题

品牌在海外社区的用户讨论分散在上万帖子中，人工跟踪成本高且漏信号；自动化后若数据不可追溯，业务报告又不可信。本系统把采集→翻译分析→多周期报告→分发做成**可追溯、可复算**的闭环。

## 方法正文

**数据契约五原则**（evidence first, analysis second）：
1. 先存证据再做分析；
2. 每条分析项必须回溯 `run_id / raw_capture_id / source_url`；
3. 浏览器数据、RSS 数据、手动导入、TikHub 增强**必须可区分**；
4. 缺失字段保持 null，不得发明 score/评论数/作者/时间戳；
5. 作者身份不是产品实体，默认省略或哈希化。

**Run 对象契约**：run_id/run_type(manual|scheduled|smoke)/status(running|success|partial|failed|empty)/window UTC+时区/collection_methods/provider_call/live_send/error_summary——运行边界显式入契约。

**流水线**：每日 07:00（北京时间）定时抓取指定子版块；品牌+竞品复合关键词召回；历史回填与增量更新；DeepSeek 中文翻译+语义分析；日/周/月报覆盖品牌健康/竞品/画像/产品反馈；**多门禁校验链**（翻译质量、跨页一致性、数字口径）后才分发。

**架构演进**：ADR-001 多 Agent 架构 + 每日 T-1 流水线（base 快照增量合并）；ADR-002 派生集每日重算与指针诚实化（见 L-011）；ADR-004 统一事实库与画像/洞察重建。

## 证据与边界

- IMPL-GATE：生产在役（README 与 ADR 链），对抗审计 A1–A10 修复闭环（L-009）。
- 边界：契约初版 status=draft 经 ADR 链演进；TikHub provider 曾 blocked 待 key——外部依赖状态如实挂牌。

## 复用条件

任何社区舆情/VOC 监测：五原则+Run 契约可直接移植；「来源通道可区分」与「缺失保持 null」是防数据造假的底线。

## 代码级证据（W5d 深潜，2027-01-01）

- **证据先行数据模型**：`Echo-Agent/src/reddit_voc/models.py`——DailyCollectionSummary L10-12（run_id/status）、RawCapture L52-62（raw_capture_id/run_id/source_url/browser_status/http_status）、RedditThread L74-80、RedditComment L101-105：每条分析项回溯 run_id/raw_capture_id/source_url 落为类型化字段，不是文档约定。
- **反造假测试族**（契约原则 4「缺失保持 null、不得发明」的直接门禁）：test_competitor_fallback_never_invents_a_quote / test_rnd_fallback_never_invents_a_quote / test_missing_timestamps_are_not_fabricated / test_missing_comment_ids_are_not_ingested_or_counted / test_missing_post_ids_are_not_ingested / test_comment_coverage_does_not_mark_missing_replies_as_full / test_best_evidence_sentence_returns_source_text_or_none / test_browser_json_thread_parser_preserves_evidence_and_coverage。
- **漂移注记**：Run 对象契约的 run_type/collection_methods 字段在当前 src/webapp/scripts 无同名命中——契约初版（2026-07-07，draft）经 ADR-001/002/004 演进，运行摘要由 DailyCollectionSummary 承载；字段级实现如实注记，不外推。
- **校准**：IMPL-GATE 确认（五原则核心有数据模型+测试族）。详见 `ledger/w5-code-audit.md`。