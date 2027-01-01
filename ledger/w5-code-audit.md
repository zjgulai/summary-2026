# W5 代码级深潜审计台账

> 起因：用户指出 W2 萃取深度未到核心代码层级。W5 对每张 IMPL-GATE 卡逐一核对**实现代码 + 门禁测试实物**，校准证据态。
> 口径（从严）：IMPL-GATE = 卡片核心机制可锚定到代码（file:line）且有测试/门禁实物；仅 SOP 文本在役、或卡片断言超出代码覆盖者 → IMPL-PART。
> 源目录只读；所有锚点可复核。备份任务（Google Drive）与本波次并行。

## W5a — SI 证据链集群（7 卡，2027-01-01 完成）

| 卡 | 原态 | 校准态 | 实现代码锚点 | 门禁测试实物 |
|---|---|---|---|---|
| L-006 受控词表归纳与稳定性 | IMPL-GATE | **IMPL-GATE 确认** | `analysis/comment_stability_experiment.py`：_snapshot 33-61（prompt SHA-256 冻结、哈希不匹配 raise、≥80 评论门槛）；_arm 64-73（基线码表版本锁）；_call 76-101（failover=False、截断预算 6000→18000、4 次重试）；run_arm 117-123（配置漂移拒绝混算）、149-152（码表外 INVALID_CODE）；comparison 207-210（三组×8支×3轮完整性断言）、248（组合干预不可单因素归因注记）。`analysis_v3/sample_vocab.py`：assert_blind 89-137（白名单+禁项+泄漏形态三层断言）、99（断言能力边界诚实注记）。`analysis_v3/stamp_audio_vocab_verification.py` 3-80（引文逐份「可核验/未核验」脚注，冻结前回原文核对） | `tests/test_comment_stability_gate.py`（3 用例：单支退步即阻断/缺支阻断/均值与每支双过）；`test_comment_stability_metrics.py`（5 用例：固定分母/码名置换不敏感/缺失归属可见/外源 ID 不计/基线拒绝码表修订） |
| L-007 预注册留出集 | IMPL-GATE | **IMPL-GATE 确认** | `analysis/comment_holdout.py`：_save_new 31-35（open("x") 写一次冻结）；select_holdout_ids 38-51（sha256(seed\|vid) 确定性排序、80-200 评论、≥8 文字匹配、每语言层 2 支、拒绝跨层补样）；freeze 54-126（半写保护 57-60、码表版本钉死 64-65、模型路由钉死 66-68、predeclared_gate 96-98：宏平均 TVD≤0.10/单支≤0.15/优于 v1/≥5 支改善）；_load_frozen 129-143（每次运行重验样本/提示词哈希/模型路由）；main 214-218（final-comparison.json 拒绝覆盖）+211-213（预注册与样本 sha256 嵌入回执）。`comment_holdout_blind.py` 15-59（12 uniform+4 reaction+4 neighbor 哈希选样、双标注员空白答卷、labels never used） | `tests/test_comment_holdout.py`（5 用例：不偷看评论的固定配额/缺层拒绝补样/失败轮不得均算/按视频配对比较缺组即败/双空白独立答卷） |
| L-009 对抗性审计 | IMPL-GATE | **IMPL-GATE 确认 + 漂移修正** | `analysis/audit.py`（S9 闸门，ADR-0050）：RULE_COUNT=8（37，测试锁定）；FORBIDDEN_KEYS 44-45（禁 winner/总分/因果）；rule_refs_resolvable 82-84（无材料目录=「未核验≠通过」）；rule_grade_c_not_fact 120-133；rule_limitations_honest 136-143；rule_missing_semantics 209-225（缺失字段写 0 即 blocking）；rule_claim_labels_present 261-288（第⑧条，二轮独立审计后新增）；audit 316-322（**规则自身崩溃 fail-closed 为 blocking**，注释明记首版 advisory 吞崩溃事故）；334/348-351（independence_verified 与「不得声称已完成独立审计」注记）。缺失语义词表代码强制集在 `tools/social/workbench_api/contract.py`（observed_zero/not_reported/not_collected 等） | `tests/test_audit.py`（24 用例，含 test_a_crashing_rule_blocks_instead_of_passing、test_no_bundle_dir_is_advisory_not_a_pass、test_script_only_report_says_independence_unverified、test_rule_list_is_the_documented_set）；`test_audit_gate_loop.py`（20 用例：被阻契约不入库但审计留痕/畸形 auditor JSON fail-closed 不提交/缺材料目录记未核验） |
| L-010 假绿拦截 | IMPL-GATE | **IMPL-PART 降级** | 部分代码体现：audit.py 316-322 fail-closed + test_a_crashing_rule_blocks_instead_of_passing；comment_stability_experiment.py 117-123 配置漂移拒绝。**但卡片点名的 `no_empty_group_stats`/`strata_require_min_n` 校验器仅存在于 SKILL.md 文本**（skills-active/verify-no-false-green-3bac40f8），SI tools 与 pr-agent tools 均未找到代码实现 | 无专属测试；doctrine 由 audit/stability 闸门部分承载 |
| L-018 匹配对照归因 | IMPL-GATE | **IMPL-PART 降级** | `analysis_v3/build_pool.py`：44-58（爆款≥30万/对照带[1万,30万) D8/素材>10KB/固定种子 20260920/复用上限 3）；174（排序保证抽样与集合迭代序无关）；188-203（上限回退显式 relaxed 标记）；259-289（三 JSONL 逐文件 sha256+字节数）；333（同种子同参数逐字节可复算）；119（生产库只读）；103-112（语言口径 platform+ASR 回收逐条 language_basis）。`sample_vocab.py` assert_blind（§4 盲法三层断言的代码所有）。**但「固定 15% 样本留出封存」无代码强制**（全目录 0.15 命中均为无关常量）；代码实现的留出是语言分层 6 支（comment_holdout.py），与 15% 口径不同 | build_pool 无专属测试文件（tests 中 pool 类测试属其他模块）；盲法/稳定性链有测试（见 L-006/007） |
| L-001 证据分级与来源八字段 | IMPL-GATE | **IMPL-PART 降级** | `analysis_v3/claim_basis.py`：validate_claim_basis 30-129（basis 必须恰为 {channel,promptInduced,fallback} R2；子引用同渠道 R6；**模型自报标志忽略、从可信上下文重算** 120-121；fallback 不计跨模态支持/独立 fallback 不能立论）。audit.py rule_grade_c_not_fact（C 级禁载 Fact）+ rule_claim_labels_present（无标签即 blocking）。**八字段登记/seed 三态/发布阶梯为 SOP 文本，未见统一代码校验器** | `tests/test_claim_basis.py`（12+ 用例：unknown 也须 basis/混合渠道拒绝/父不得绕过子/fallback 不立论/双音频前缀不满足 R7）；test_audit.py 相关用例 |
| L-011 数据新鲜度 parity | IMPL-GATE | **IMPL-GATE 确认** | Echo `src/reddit_voc/wave1_evidence_pack.py`：317（指针不可达显式降级「规模信息暂不可用」绝不伪造数字）、320（黄金集+品类回执 SHA-256 钉死代际）、690-695（data_as_of_utc parity 失配检测）；`query_service.py` 365/742（data_as_of 从 meta 读取）；重算引擎实现在 rates.py/site_aggregates.py/v3_base_public.py/v3_brand_health_public.py/v3_quarter_insights_public.py/brands.py/golden_answers.py/v3_reporting_periods.py（8 模块，ADR 所称 Step 3.5 的代码实体） | `Echo/tests/test_recompute_parity.py`（12 用例：JS 舍入 parity/冻结 schema 一致/假指标死引擎已移除/宽窗超集/独立重算拒绝代际管理活树）；`test_check_site_freshness.py`、`test_wave1_evidence_pack.py` |

### W5a 漂移与发现登记
1. **L-009 规则数 7→8**：卡片沿 ADR-0045「七条硬规则」，代码 RULE_COUNT=8（第⑧条 claim_labels_present 系二轮独立审计指出「②③只在标签存在时才触发」后新增，audit.py 264-269 注释明记）。卡片已补漂移注记。
2. **L-009 词表归属修正**：缺失语义代码强制集在 **SI** `workbench_api/contract.py`（非 Echo）；Echo agents/contracts.py 不含该词表。
3. **L-010/L-001 校验器缺口**：no_empty_group_stats、strata_require_min_n、八字段统一校验器均为 SOP-only——技能在役≠代码门禁，诚实降级。
4. **L-018 留出口径差异**：SOP 写 15% 比例封存，代码实装为语言分层 6 支预注册留出；两者思想同源但口径不同，卡片已登记差异。
5. **fail-closed 设计范式**（audit.py 316-322 + 测试）是「假绿拦截」doctrine 的最强代码实证，已交叉引用至 L-010。
6. 工程诚实注记在代码中大量存在（sample_vocab.py:99 断言能力边界、build_pool.py:76-77 whisper 冲突 160/699、audit.py 假阳性修复史 27 条/4 空块）——本机代码文化的可复用特征，W5f 综述提炼。

### 进度
- W5a：7/33 IMPL-GATE 卡完成（4 确认 / 3 降级）。
- 待办：W5b SI 洞察流水线（L-013/014/015/016/017/024/040）、W5c pr-agent（L-025/028/029/031/032/033/035/039）、W5d Echo/meltwater（L-020/021/008）、W5e any2skills/D10（L-012/030/034/036/037）、W5f 校准汇总+新增代码卡+INDEX 重建+终扫。