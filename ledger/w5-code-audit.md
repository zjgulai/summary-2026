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

## W5b — SI 洞察流水线 + pr-agent 采集/口径（7 卡，2027-01-01 完成）

| 卡 | 原态 | 校准态 | 实现代码锚点 | 门禁测试实物 |
|---|---|---|---|---|
| L-013 采集降级链 | IMPL-GATE | **IMPL-GATE 确认** | pr-agent `tools/pr_intel/core_media/fetchlib.py`：docstring L4-5（site_routing 预路由 + curl→jina→playwright 系统 Chrome 自动降级 + 拦截页判定 + trafilatura；2026-08-17 实测 Parents 402→jina 49007 字/Forbes SSRF→local/The Bump 403→jina）；BLOCK_MARKERS L25（access denied/captcha/cf-challenge）；classify_fetch L49-53「分类与计数必须能被测试钉住」；_fetch_status L64-88（**2026-09-12 审计 A2 修复：旧 curl -sL 不查 returncode**）；_throttle_jina L115-120 限流。`article_fetcher.py` L224-250 jina 成功判据 200+>500 字、L305 2026-12-02 RST 连接层兜底。playwright 层在 weekly_media_pipeline/weekly_verify/media_social_matrix | test_pr_intel_pure：test_routed_falls_back_to_jina / test_fetch_retries_then_succeeds / test_fetch_gives_up_after_retries / test_fetch_detail_preserves_http_failure / test_fetch_fail_and_stale |
| L-014 爆品日报框架 | IMPL-GATE | **IMPL-GATE 确认** | SI `tools/social/viral_insight_daily.py`：freshness L194-201（快照日期口径，避免「永远落后」噪声）、readiness L223-244（blocking/degraded 分离，P0-C 修订留痕）、process_lock L262、mark_sent/was_sent L247-255（幂等发布）。`viral_insight_report.py`：L14/L69 深读 0-3 支只来自注入 analyses「绝不拿前日样本回填」、L83-85 深读补发/晚到未补发卡型（PRS-8c 08:30/12:00）、L129-134 未就绪原因空则如实「未声明具体原因」 | test_daily_report.py / test_daily_report_loop.py / test_daily_deep_enqueue.py / test_daily_ops_covers/watchlist/wide.py |
| L-015 视频深解析 claim 卡 | IMPL-GATE | **IMPL-GATE 确认** | SI `tools/social/analysis_v2/contract.py`：EVIDENCE_RE L32（`^(frame\|asr\|ocr\|audio):id(-id)?$` 证据引用文法）、FORBIDDEN_KEYS L36-40（caption/metrics/views/likes/related_videos/trend_id 等平台侧材料 frozenset）、L231 命中即硬失败、L331 is_evidence_ref。`analysis_v3/claim_basis.py` L10 导入同一强制集、forbidden L58-67 递归执法 | test_forbidden_data_is_rejected / test_forbidden_child_never_counts_as_parent_support / test_reads_platform_metadata_without_deep_fields；test_claim_basis.py 12+ 用例 |
| L-016 评论采样覆盖 | IMPL-GATE | **IMPL-GATE 确认** | SI `tools/social/comment_coverage.py`：双口径 coverage_snapshot（旧）/scope_coverage（ADR-0130 D4 工作台可见集）L6-7；L69 任一必需来源不可用→available=false 并抛错（fail-closed）；L88 eligible/parsed/pending/coverage_pct 分桶三计数。`comment_reader.py` _stratify 分层 + normalize coverage 审计（稳定性实验同源） | test_comment_coverage.py / test_comment_coverage_scope.py / test_comment_coverage_capacity.py / test_comment_reader.py |
| L-017 趋势联动判定 | IMPL-GATE | **IMPL-GATE 确认** | SI `tools/social/analysis/linkage.py`（S8，ADR-0051，226 行）：两类证据表 L6-14（实测平台集同 BGM=0）；PLATFORM_BASIS 逐字常量 L36；OWN_RULES L39-44（same_bgm 用 music_id 不用 music_name「重名与翻录太多」）；matches L86-89 **缺字段→not_applicable「未检查，不是无匹配」**；dedupe_independent L110-125 同作者去重 dropped 带原因不静默；evaluate L159-164+L184 状态上限 candidate 不判 confirmed；from_artifact L194-197 产物缺失 obtained=False「不得退化成 0 条」；L46-49 导入期对齐契约词表防漂移 | test_linkage：test_missing_field_is_not_applicable_not_no_match / test_unknown_rule_is_rejected_loudly / test_platform_basis_and_limit / test_platform_source_does_not_filter_by_rule / test_same_author_counted_once / test_own_rule_dedupes_and_reports 等 10 用例 |
| L-024 舆情边界隔离 | IMPL-GATE | **IMPL-PART 降级** | sentinel 独立子包实物 `pr-agent/tools/sentinel/`（__init__ L4-5 声明「禁止 import tools.pr_intel 周报链；共享底座仅 tools/shared/llm/config」）+ 受控桥 `tools/collect/bridge_to_sentinel.py`；独立测试基线 test_sentinel 144 用例。**但 import 纪律有 3 处越界例外**：clean_bitable_noise.py:17（pr_intel.feishu_card.token）、digest_daily.py:322（pr_intel.operation_receipt）、test_sentinel.py:45（pr_intel.daily_inspection）；未见白名单守卫测试。**测试基线漂移**：卡片 152/52/9 → 当前实测 1082/144/19 | test_sentinel.py 144 用例（selfhost 来源占比/基线标注等）；数据/口径隔离成立，绝对 import 禁令断言超出实际 |
| L-040 口径唯一真源 | IMPL-GATE | **IMPL-GATE 确认** | pr-agent `tools/pr_intel/bot_kb.py`：L4 设计「不建向量库，decision_registry 口径动态提取（不硬编码）」；caliber_summary L700-705（**ADR-0042 修复史：旧正则只取 2.3–2.20 且截断 8000 字符，2.1/2.2/2.21–2.24 全缺失**→现取全部 2.x L658）；group_daily_summary.py L294-299 口径段注入 prompt；ui/health.py L168-169/L442 注入路径健康检查 | test_pr_intel_pure：test_caliber_summary_from_registry / test_caliber_intent_injects_press_release_exclusion / test_caliber_intent_injects_competitor_range / test_prd_does_not_restate_caliber_numbers / test_prd_declares_caliber_priority |

### W5b 漂移与发现登记
1. **L-024 测试基线数字漂移**：152/52/9（卡片成文时）→ 1082/144/19（当前）；隔离声明与 3 处 cross-import 例外如实登记，降 IMPL-PART。
2. **fetchlib 审计修复史**（L67-77）：curl 不查 returncode 的旧缺陷被审计 A2 抓出并修复——「假绿拦截」doctrine 在采集链的实证，交叉引用 L-010。
3. **bot_kb ADR-0042 修复史**：口径注入正则截断导致 6 个小节静默缺失——「口径唯一真源」的反面事故与修复，卡片已登记。
4. **linkage.py 缺失语义三态**（match/no_match/not_applicable）与 audit.py 缺失语义规则同源——本机「缺失≠零」纪律跨模块一致。
5. SI 日报「绝不拿前日样本回填」+ comment_coverage fail-closed 与 L-014 卡片「部分失败不报无新增」完全对应。

## W5c — pr-agent 治理集群（8 卡，2027-01-01 完成）

| 卡 | 原态 | 校准态 | 实现代码锚点 | 门禁测试实物 |
|---|---|---|---|---|
| L-025 四态回执 | IMPL-GATE | **IMPL-GATE 确认** | pr-agent `tools/pr_intel/operation_receipt.py`：L5-8 四态定义（produced/delivered/failed/blocked）；STATUSES L31；new_operation_id L39；record_produced L57；**record_delivered L77：无 message_id/url 回读证据即 ValueError**；record_failed L89 / record_blocked L103 | test_operation_receipt.py：test_produced_is_not_delivered / test_success_without_readback_is_failed / test_blocked_is_visible_and_sender_not_called / test_blocked_return_shape_is_blocked_not_failed / test_failed_is_visible / test_delivered_keeps_operation_id_and_message_id / test_audit_records_one_line_per_state / test_delegated_guard_writes_no_extra_push_audit——与卡片硬律逐条对应 |
| L-028 业务拍板闭环 | IMPL-GATE | **IMPL-GATE 确认** | pr-agent `tools/pr_intel/weekly_sync_monday.py` L2-4（P0-2 修复 2026-08-29；launchd com.momcozy.pr-weekly-sync 周一 09:30）；L26-33 四步链：PMO/多维表格同步/sync_pull.py → apply_business_confirms.py --apply → w1_pitch_pull.py（P2-2）→ sync_core_messages.py（Ticket 08，**自带拒写闸门：拉空/表被删/翻页未完成一律不写**，失败不影响前步产物）；L50-59 legacy 直发 env 开关关闭、dispatcher 09:30 统一发送 | test_business_confirm_archive.py / test_sync_core_messages.py / test_confirmed_push_routing.py |
| L-029 P0 四段门 | IMPL-GATE | **IMPL-PART 降级** | `skills-active/close-p0-fixes-with-gated-waves-c5605bd2/` 实测**仅含 SKILL.md**（无门禁脚本/负例测试/回执实物）；pr-agent tools 搜 model_receipt/reviewer_registry 无命中。四段门进入/退出条件在本机无专属强制代码；负例 fail-closed 同源纪律的代码实体在 SI audit.py（属 L-010 证据链） | 无专属测试；SOP 在役 |
| L-031 多 Agent 完成判定 | IMPL-GATE | **IMPL-GATE 确认** | 技能实体 `any2skills/skills/coordinate-agent-work-and-verification/` + 发布门禁工作流 `pipeline/curation/workflows/coordinate-agent-work-and-verification.json` + registry/task-skill-suite.v1.json。消费侧代码：operation_receipt delivered 须回读证据（独立证据通道，test_produced_is_not_delivered）；SI audit.py 独立审计 fail-closed（L-009/W5a 锚点） | 发布工作流 JSON + 消费侧 test_operation_receipt / SI 审计测试族。注：八步设计清单为 SOP，「验证器批准完成」子机制有消费侧代码+测试 |
| L-032 边界安全防线 | IMPL-GATE | **IMPL-GATE 确认** | pr-agent `tools/pr_intel/audit_guardrails.py`：Pi 风格反射预检（L2-12：纯正则 <10ms 零 LLM 开销，实测过滤 70%+）；**三路分流 DIRECT_HIT/PASS/NEED_LLM**（L44 fast_audit_pass）；CRITICAL_REDLINE_PATTERNS L20-26（CPSC/FDA 召回/起火/窒息/集体诉讼→直锁一级舆情不等 LLM）；BENIGN_PASS L29-34 与 SUSPICIOUS_NEGATIVE L37-41——**「应拒绝/应放行」双向评估的代码实体**。发布工作流 define-agent-boundaries-and-safeguards.json | test_audit_harness_suite.py 引用 fast_audit_pass。注：八步全套为 SOP，执行层护栏+双向分流有代码实体 |
| L-033 工具接口设计 | IMPL-GATE | **IMPL-GATE 确认** | 发布工作流 design-agent-tools.json + 技能实体。消费侧：bot_kb.py L4 意图路由切片注入（不建向量库）+ caliber 动态提取（L-040 锚点）；capability_playbook.yml 登记已知局限（changelog 不进上下文）=「显式边界/禁止静默截断」纪律的登记实体 | test_caliber_intent_injects_*（L-040 同源）+ 发布工作流 JSON |
| L-035 指令补丁自进化 | IMPL-GATE | **IMPL-GATE 确认** | 发布工作流 update-agent-instructions.json + 技能实体；`pipeline/freeze-outputs.mjs`（输出冻结=版本回滚点）+ curation/book-*.book-receipt.json（来源回执）+ registry 登记。运行时修订纪律载 kb/AGENTS.md（SOP）：候选教训只在失败/纠正/测试失败后写入、未批准不得提升长期记忆 | 发布管线实物（freeze/receipt/registry）。范围注记：来源/冻结/审查在发布管线层有代码实物；运行时最小 diff 修订为 SOP 纪律，无运行时强制代码 |
| L-039 多群推送双闸门 | IMPL-GATE | **IMPL-GATE 确认** | 双闸门实物 `config/push_policy.json` + `config/group_profiles.yml`；`tools/pr_intel/push_dispatcher.py` 统一派发 | test_group_push_phase0.py / test_dispatcher_health.py / test_confirmed_push_routing.py：test_kill_switch_still_blocks_all_routed_messages / test_explicit_dry_run_digest_never_sends / test_enable_gates_and_p0_destinations_are_unchanged / test_weekly_runner_generates_html_but_does_not_push |

### W5c 发现登记
1. **operation_receipt 四态测试与卡片硬律逐条对应**——本机「produced≠delivered」doctrine 的最完整代码+测试闭环，可作新增代码级卡的范式源。
2. **audit_guardrails 三路分流**是「双向评估+执行层护栏」的独立范式（毫秒级反射预检，70%+ 过滤实测），候选新增代码级卡。
3. **weekly_sync 拒写闸门**（拉空/表被删/翻页未完成一律不写）是 fail-closed 在同步链的又一实体，与 SI comment_coverage 同源。
4. **技能型能力证据态口径统一**：经 any2skills 发布管线（工作流 JSON+receipt+registry 实物）者维持 IMPL-GATE 并注记代码覆盖范围；裸 SOP（仅 SKILL.md，无门禁实物）降 IMPL-PART——L-029 适用后者。

## W5d — Echo/meltwater/评测（3 卡，2027-01-01 完成）

| 卡 | 原态 | 校准态 | 实现代码锚点 | 门禁测试实物 |
|---|---|---|---|---|
| L-008 裸模型vs知识库评测 | IMPL-GATE | **IMPL-PART 降级** | 报告实物在案：`/Users/lute/Desktop/裸模型vs知识库_评测对照报告_20260923.html`（自包含、模型身份经留痕核实）。**但审查链 kb-content-review（P0→规则→L6→L0、引用契约丢弃/拒答）在本机无常驻实体**：不在 skills-inventory.csv（209 项）、不在 ~/.agents/skills、kb 项目内无 rules.jsonl/content_review 代码——该技能属 DSH 平台侧，超出本机证据边界。单变量对照范式为一次性实验方法论+报告，无门禁代码/测试 | 无本机测试；报告可逐条复核但非强制门禁 |
| L-020 RedditVOC 契约 | IMPL-GATE | **IMPL-GATE 确认** | Echo `src/reddit_voc/models.py`：DailyCollectionSummary L10-12（run_id/status）、RawCapture L52-62（raw_capture_id/run_id/source_url/browser_status/http_status）、RedditThread L74-80、RedditComment L101-105——证据先行五原则落为类型化数据模型。**漂移注记**：Run 契约的 run_type/collection_methods 字段在当前 src/webapp/scripts 无同名命中（契约初版 draft 经 ADR-001/002/004 演进，字段级实现以 DailyCollectionSummary 承载） | **反造假测试族**：test_competitor_fallback_never_invents_a_quote / test_rnd_fallback_never_invents_a_quote / test_missing_timestamps_are_not_fabricated / test_missing_comment_ids_are_not_ingested_or_counted / test_missing_post_ids_are_not_ingested / test_comment_coverage_does_not_mark_missing_replies_as_full / test_best_evidence_sentence_returns_source_text_or_none / test_browser_json_thread_parser_preserves_evidence_and_coverage |
| L-021 Meltwater 守恒验收 | IMPL-GATE | **IMPL-GATE 确认** | meltwater `src/meltwater_excel/identity.py`：document_key L21（meltwater:percent-encoded）；source_artifact_id L25-28（**SHA256_HEX fullmatch 强制，非法即拒**）；version_id L31-34（payload hash）；stable_occurrence_id L37（export 优先回退 artifact+row）。守恒等式（617,126=511,980+46,161−2）载验收文档可复算；build_core/staging/marts 为实现链 | test_identity.py：test_document_and_version_keys_are_provider_namespaced / test_source_artifact_id_requires_a_sha256_digest / test_stable_occurrence_prefers_export_and_never_depends_on_source_alias / test_stable_occurrence_falls_back_to_artifact_identity / test_identity_rejects_empty_document_and_negative_row；另有 test_build_core / test_canonical / test_staging |

### W5d 发现登记
1. **L-008 证据边界漂移**：卡片机制载体（kb-content-review）属 DSH 平台侧技能，本机无实体——报告实物成立但强制机制不在本机证据边界内，降 IMPL-PART。
2. **Echo 反造假测试族**是「缺失保持 null、不得发明」doctrine 的最直接测试实体（never_invents/not_fabricated/not_ingested 命名即契约），与 SI linkage not_applicable、comment_coverage fail-closed 跨项目同源。
3. **meltwater identity 硬门**：sha256 格式非法即拒（fullmatch），主键规则不是约定而是异常——与 operation_receipt delivered 硬门同范式。
4. Echo Run 契约字段漂移如实注记，不外推。

## W5e — any2skills/D10/跨项目集群（8 卡，2027-01-01 完成，含原未分配 L-026/027/038）

| 卡 | 原态 | 校准态 | 实现代码锚点 | 门禁测试实物 |
|---|---|---|---|---|
| L-012 三道质量门禁 | IMPL-GATE | **IMPL-GATE 确认** | any2skills `pipeline/build-skill.mjs` L19 gate-receipt 契约/L600 gateReceipt/L632-633 runId 绑定/L651 receiptOut/L667 gate；build-task-suite/publish-task-suite/freeze-outputs 同含 gate 逻辑 | registry 实物：gate2-answers/report/stable（strict+普通）JSON、gate3-report.json/gate3-runs.partial.json（含 rust-book-cn 变体）、task-suite-assessment.v1.json、tiers.json；experiments/probe-task-headroom.mjs |
| L-026 记忆所有权分层 | IMPL-GATE | **IMPL-PART 降级** | pr-agent `vicky_memory.py` save/save_with_id L101-127（chat_id+open_id 作用域）、save_todo/close_todo L166-209、bitable_add_todo L229；vicky_context.py _is_scoped L304。**未落码**：M0–M4 五层/提升四门/请求级 ledger（ledger_id/TTL/promote grep 无命中）——ADR 已决迁移 D3 成文但未完全落地 | test_vicky_memory_write（成功/写失败 false）/ test_vicky_nmem_recall / test_vicky_query / test_vicky_context 19 用例 |
| L-027 跨项目解耦 | IMPL-GATE | **IMPL-GATE 确认（清零复验 PASS）** | pr-agent tools grep `INSERT INTO si.`/`si.social_posts` 零命中；SI tools grep `from tools.pr_intel`/`import pr_intel`/`pr.duckdb` 零命中（2027-01-01 双向全量实测）；risk_scorer.py L36 ADR-0041 注释/L169 SELECT/L206 UPDATE 均落自有表 vicky_social_posts | 双向 grep 清零即复验证据；L-024 的 sentinel 越界属仓内子包边界，不构成本卡反例 |
| L-030 原子发布对账 | IMPL-GATE | **IMPL-GATE 确认（消费侧实证）** | SI `tools/social/sync/publish_transaction.py` L9 状态机每步落 receipt 失败即止损/L15 commit 前失败 current 不动+清场+告警/L17 rolled_back 回执/L18 双端落盘/RECEIPT_DIR L70/StageError L80/LockBusy L87/_sha256_file L101；`release_ops.py` L178 临时名+os.replace/L299-316 原子换 current 符号链接 | test_publish_transaction.py（delta missing/size mismatch、shard 覆盖均衡、materialize links、as_of 单调）/ test_card_publish.py。注：dirfd/O_NOFOLLOW 负例清单为 SOP 加固项（技能目录仅 SKILL.md） |
| L-034 上下文治理 | IMPL-GATE | **IMPL-GATE 确认** | 技能实体 manage-agent-context + 工作流 manage-agent-context.json；消费侧回显案例与 L-032 同源（audit_guardrails metadata reason/latency_ms 回显）。注：压缩管线/前缀保全运行态强制在 DSH 平台层，超出本机证据边界 | 发布工作流 JSON + registry |
| L-036 DSH 崩溃复盘 | IMPL-GATE | **IMPL-GATE 确认（修复持久化复验 PASS）** | 复盘 MD 在案（Desktop）；备份 cordis.patch.yml.bak.20260918-220320 时间戳与卡逐字一致；当前 cordis.patch.yml 中 product-factory-workbench 仅 2 处命中且均为注释（L51/L53），无重复 insert entry——修复未回潮 | 配置态复验即证据；assertUniqueEntryIds 属 DSH 平台代码（边界注记） |
| L-037 部署预检 | IMPL-GATE | **IMPL-GATE 确认** | SI `skills/deploy-preflight/` 完整实物：manifest.yaml+references+scripts/check_prod.py+tests/fixtures | test_check_prod.py / test_preflight_acceptance.py——带验收测试的技能，非裸 SOP |
| L-038 渲染验证 | IMPL-GATE | **IMPL-GATE 确认** | 技能实体 validate-generated-artifacts + 工作流 validate-generated-artifacts.json；消费侧 SI a2_preview_send.py 预览链、pr-agent test_weekly_runner_generates_html_but_does_not_push（生成与交付分离验收） | 发布工作流 JSON + 消费侧测试。注：隔离渲染运行态在 harness 层 |

### W5e 发现登记
1. **L-026 设计-实现落差**：ADR-0084 五层模型/提升四门/请求级台账未落码，当前为 chat 级作用域存储+待办台账——与卡片「已知缺陷登记」段一致，降 IMPL-PART。
2. **两项 live 复验 PASS**：L-027 跨项目读写双向清零、L-036 配置修复持久化（仅注释引用）——解耦与修复声明经 2027-01-01 实测仍成立。
3. **L-037 是带脚本+验收测试的完整技能**（check_prod.py + test_preflight_acceptance.py），与裸 SOP（L-029/L-030 技能目录）形成对照——技能型证据态须逐个查目录实物，不可一概而论。
4. **publish_transaction 双端回执**（本机+服务器）是「回执≠现态」doctrine 的跨端实体，与 L-025 四态回执互补。

### 进度（W5 深潜完成 33/33）
- W5a：7 卡（4 确认 / 3 降级）✅ b3c5173；W5b：7 卡（6 确认 / 1 降级）✅ db65e93；W5c：8 卡（7 确认 / 1 降级）✅ 2be498e；W5d：3 卡（2 确认 / 1 降级）✅ f3aa459；W5e：8 卡（7 确认 / 1 降级）✅ 12a8e67。
- **累计：33 卡全部深潜完毕，26 确认 / 7 降级**（降级：L-001/008/010/018/024/026/029）。

## W5f — 收口（2027-01-01）

### 证据态终分布（43 卡 = 42 原有 + 1 新增）
| 证据态 | 数量 | 说明 |
|---|---|---|
| IMPL-GATE | 27 | 26 张经代码级深潜确认 + 新增 L-043 |
| IMPL-PART | 10 | 原有 3（L-002/003/019）+ W5 降级 7（L-001/008/010/018/024/026/029） |
| SPEC-ONLY | 3 | L-004/022/042 |
| DESIGN | 3 | L-005/023/041 |

### 新增卡（宁缺毋滥：仅 1 张）
- **L-043 反射预检三路分流**（D08，IMPL-GATE）：audit_guardrails.py 毫秒级确定性预检 DIRECT_HIT/PASS/NEED_LLM + 双向特征表 + critic 降级，test_audit_harness_suite 6 用例钉住。独立可复用原子能力，既有卡未覆盖。
- fail-closed 闸门、not_applicable≠no_match、写一次冻结、四态回执、反造假测试族等范式**不另建卡**——已作为代码级证据节嵌入 L-010/017/025/020/030 等既有卡，避免重复计数。

### W5 漂移登记汇总（7 降级 + 关键差异）
1. L-001：发布阶梯部分无代码强制（W5a）。
2. L-010：点名校验器仅 SOP 在役，无代码（W5a）。
3. L-018：15% 留出无代码强制，实装为语言分层 6 支（W5a）。
4. L-024：sentinel import 纪律 3 处越界（clean_bitable_noise:17 / digest_daily:322 / test_sentinel:45）；测试基线 152/52/9 → 1082/144/19（W5b）。
5. L-029：裸 SOP（仅 SKILL.md），四段门无门禁实物（W5c）。
6. L-008：kb-content-review 属 DSH 平台侧，本机无实体；报告实物在案（W5d）。
7. L-026：M0–M4/提升四门/请求级 ledger 未落码，当前为 chat 级存储+待办台账（W5e）。
8. 非降级差异：审计规则实为 8 条非 7 条（RULE_COUNT=8 测试锁定）；缺失语义词表强制集在 SI workbench_api/contract.py；L-011 方案 B 重算引擎实已实装（8 模块+12 parity 测试）；Echo Run 契约 run_type/collection_methods 字段无同名命中；L-013 jina 成功判据 >500 字（卡写 >200 字）。

### live 复验 PASS（2027-01-01 实测）
- L-027：PR↔SI 跨项目读写双向 grep 清零；risk_scorer 落自有表 vicky_social_posts。
- L-036：cordis.patch.yml 修复持久化（product-factory-workbench 仅注释引用，无重复 entry）；备份文件时间戳逐字一致。

### 提交链
b3c5173（W5a）→ db65e93（W5b）→ 2be498e（W5c）→ f3aa459（W5d）→ 12a8e67（W5e）→ W5f 收口提交（INDEX/llms.txt 重建 + README 校准 + L-043）。