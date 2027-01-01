---
id: L-021
title: Meltwater 双通道无损数据产品与数量守恒验收
domain: D02
soul_ref: D02 信号感知域 + D09 结果核验（域级对标）
evidence: IMPL-GATE
date: 2026-08-09（数据验收）/ 2026-08-10（生产发布）
source:
  - /Users/lute/Project/meltwater/README.md
  - /Users/lute/Project/meltwater/docs/production/2026-08-09-meltwater-data-integration-acceptance.md
---

# Meltwater 双通道无损数据产品

## 解决什么问题

VOC 数据既来自 API 也来自已登录后台下载的标准 49 列 Excel，两通道整合若不去重、不守恒、不隔离噪声，业务 Mart 与决策网站就建立在错数上。

## 方法正文

**数量守恒验收**（逐行可复算）：
- 既有 17 来源 567,791 occurrences / 511,980 唯一文档 + API 120 文件 49,335 / 46,161；
- 按 `document_key` 复算重叠 2 → API 真正新增 46,159；
- 整合后 137 来源 **617,126 = 511,980 + 46,161 − 2**，唯一文档 558,139；
- 120 文件 Registry 验证：12 search、214 export-search 关系、187 覆盖单元、批次 fingerprint SHA-256。

**主键与版本规则**：原始文件只读、按 SHA-256 识别；`source_artifact_id = sha256:<file>`；`document_key = meltwater:<percent-encoded id>`；stable_occurrence_id 优先 export 维度，无 export 才回退 artifact+row；version_id 用 payload hash；当前版本按 indexed_date/request_end 降序+稳定 ID 破平局。

**噪声隔离不删除**：浏览器 201 条高噪声样本只留 Raw 归档不入配置；Canonical 内已知高噪声 search 用 `quality_status` 隔离而非删除。

**双门禁独立**：数据资产验收（08-09）与生产发布验收（08-10）是**两个独立门禁**，分别完成；生产 REVISION、API release ref、公网资产一致；桌面/移动 E2E 各 14/14，控制台 0 日志。

## 证据与边界

- IMPL-GATE：验收文档数字守恒可复算，生产发布与 E2E 证据在案。
- 边界：数字为 2026-08 时点快照；Mart 洞察（793 条）/行动（508 条）为当时产物，非当前状态。

## 复用条件

任何多通道数据整合：守恒等式+哈希主键+噪声隔离+数据/生产双门禁四件套可直接移植；「重叠按业务主键复算」是防重复计数的关键。

## 代码级证据（W5d 深潜，2027-01-01）

- **主键规则实体**：`meltwater/src/meltwater_excel/identity.py`——`document_key` L21（meltwater:percent-encoded id）；`source_artifact_id` L25-28（**SHA256_HEX fullmatch 强制校验，非法即拒**——主键规则不是约定而是异常）；`version_id` L31-34（payload hash）；`stable_occurrence_id` L37（export 维度优先，无 export 回退 artifact+row）。
- **实现链**：`src/meltwater_excel/build_core.py` / `staging.py` / `marts.py`（Raw→Canonical→Mart 分层）；守恒等式（617,126 = 511,980 + 46,161 − 2）载 `docs/production/2026-08-09-…acceptance.md` 可逐行复算。
- **门禁测试**：`tests/test_identity.py`：test_document_and_version_keys_are_provider_namespaced / test_source_artifact_id_requires_a_sha256_digest / test_stable_occurrence_prefers_export_and_never_depends_on_source_alias / test_stable_occurrence_falls_back_to_artifact_identity / test_identity_rejects_empty_document_and_negative_row；另有 test_build_core.py / test_canonical.py / test_staging.py。
- **校准**：IMPL-GATE 确认。详见 `ledger/w5-code-audit.md`。