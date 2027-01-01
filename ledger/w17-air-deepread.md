# W17 台账：MacBook Air (7) 净新增精读与代码级核验

执行机 MacBook Air (7)，2027-01-01。范围：W16 净新增 7,884 份文档类候选中按「本机独有项目优先、有代码与测试实物优先」筛出的精读对象。纪律：核心机制必须在本机锚定 file:line 且有可运行实物，否则降级；裸 SOP/汇报件/业务件只登记不建卡。

## 1. 建卡（4 张，均 IMPL-GATE）

| 卡 | 域 | 来源项目 | 核心机制锚点 | 本机实跑 |
|---|---|---|---|---|
| L-051 验收棘轮地板 | D07 | audit_multi_content | `tools/verify_acceptance_ratchet.py` :69/:94/:110/:115/:167；`tools/acceptance-ratchet.json` :5/:23/:24/:25 | `run_controls()` 9/9 反向对照全过，rc=0；真实读数未取（未执行验收执行器） |
| L-052 唯一判定表 | D07 | audit_multi_content | `base/decision_table.py` :43/:66/:69/:222/:232/:334；`tools/verify_decision_table.py` | 唯一性守卫「123 项检查 · 0 项红」rc=0 |
| L-053 结论卡可证伪门禁 | D09 | mas_router_method | `scripts/conclusion-card.mjs` :14/:17/:144；测试 :40..:93 | `node --test` 42/42 通过 |
| L-054 双视图体积对账 | D10 | mas_router_method | `scripts/check-padded.mjs` :29/:52/:102；测试 :17/:21/:25/:30 | 同批 42/42 通过 |

仓库证据态终态：54 域卡＝IMPL-GATE 32／IMPL-PART 16／SPEC-ONLY 3／DESIGN 3；供给卡 24 张不变。

## 2. 精读后不建卡（登记原因）

| 对象 | 观察到的事实 | 处置 |
|---|---|---|
| `~/.claude/skills/prove-empty-conclusions`（2026-12-16，仅 SKILL.md） | 「空结论先自证接口读对了：容器元信息 + 已知非空样本回读 + 恒等式断言；区分真空与读不到/读错；空抓取不许落 ok」 | 方法论与 L-010/L-052 同律，但无代码无测试 → 不建卡，登记为口径候选 |
| `~/.claude/skills/design-md-report-ppt-pipeline`（2026-12-16，仅 SKILL.md） | Design.md 规范驱动、样稿先行、具体化反馈迭代的人机分工流水线 | 裸 SOP → 不建卡 |
| `~/.claude/skills/grill-me`、`magpie-skills` | 第三方英文访谈技能 / 用户技能路由索引 | 不建卡 |
| audit_multi_content 每日复盘（ADR-0024/25，`tests/test_daily_feedback_review.py` 414 行） | 统计窗口与同源对照、脚本稳健性策略 | 未及精读到代码级，登记 W18 候选 |
| audit_multi_content 图片标注 VLM 链（`tests/test_guard_image_annotation.py`）、飞书卡片帧、多租户 FastGPT 隔离证据、Desktop/workflows 三条工作流 | 有测试/有文档 | 未精读，登记 W18 候选 |
| mas_router_method 抽象距离（`packages/core/src/recipe-draft.ts` 仅透传字段）、Main 顾问四段回答契约 | 实现层未见独立判据函数 | 不建卡 |
| Brand_agent、PMO 报告与品牌规范 PDF、两份品牌 Agent 汇报 PPT | 业务交付件/版权材料 | 不入仓 |

## 3. 技能漂移（6 项，只登记差异）

ad-creative（5.1 KB vs 台账 20.4 KB）、content-strategy（12.4 vs 12.0 KB）、copywriting（6.4 vs 7.4 KB）、grill-with-docs（0.25 vs 1.2 KB）、improve-codebase-architecture（6.0 vs 5.9 KB）、marketing-psychology（4.7 vs 21.4 KB）。本机版本均较台账更新或更短，按同名版本漂移登记，不重复建卡。

## 4. 运行环境备注

- audit_multi_content 的测试为 pytest 风格，本机 `.venv` 与系统 Python 均无 pytest，相关回归测试仅登记为实物、未执行；验证器类脚本（`verify_*.py`）以项目 `.venv` 直接运行成功。
- mas_router_method 的 `.test.mjs` 以 node v22 原生测试运行器执行，无需安装依赖。
- 项目源目录只读，未写入任何文件（pytest 缓存目录未生成）。

## 5. W18 结果（2027-01-01 收口）

每日复盘已精读建卡为 L-055（D09，IMPL-GATE，20 个用例本机实跑通过）；其余「未精读」项继续挂起。

原待办：

收口：域综述「对标与缺口」段补新卡口径、wiki/timeline 追加第三机里程碑、EXECUTION-PLAN W17/W18 完成记录、build_index + validate + 提交推送；可选精读上表「未及精读」项。
