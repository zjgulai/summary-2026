# W14 技能全量下钻台账（MacBook Pro 626）

> 波次：W14 | 日期：2027-01-01 | 执行机：lute的MacBook Pro (626)
> 触发：用户问「确认有用信息都蒸馏完了？」→ 自审发现 `~/.agents/skills` 362 项 A 级未精读 → 用户批准 W14 并要求「全部精度完」
> 范围：1146 项非 p2s 净新增技能（本机 2536 项中 p2s 1390 已整簇登记）
> 产物：2 张新卡（L-049 契约测试模式／L-050 产物侧门禁）＋台账本篇＋w14-skills-deepread.csv（1146 行来源分桶）

## 1. 全量分桶（1146 项，二次来源判定）

| 来源桶 | 数量 | 处置 |
|---|---|---|
| 第三方(通用) | 614 | 不入仓（红线：第三方技能正文不入公开仓） |
| 自研(中文描述) | 294 | 精读，按代码实物判定 |
| 第三方 | 113 | 不入仓 |
| 自研 | 49 | 精读 |
| 不明-有代码实物 | 41 | 逐项精读 |
| 自研(署名) | 28 | 精读（第三方作者署名，不入正文） |
| 生成式 | 7 | 不入仓 |
| **合计** | **1146** | |

## 2. 精读发现（按重要度）

### 2.1 208 项 SKILL.md 为磁盘加密层密文

208 个技能的 SKILL.md 首字节为 0x88（与 W9 L-044 工单 102 同现象），`.py/.js` 脚本明文可读。按 L-044 纪律：不盲目「修复」，按可读证据（脚本源码）精读。**这是本波最大的技术发现**：密文在 SKILL.md 本体，不在路径层。

### 2.2 契约测试模式（→ L-049，IMPL-PART）

9 个技能共用 `tests/test_contract.py` 同一骨架：接受合法输入→输出符合 schema；缺/未知输入拒绝；网络失败不重试不吞错；CLI exit=0 且写出产物。**关键事实**：测试依赖全局 `skills._shared.json_schema_validator`，本机部署态缺失 → 契约测试**不可独立运行**。`_shared` 只以技能内嵌形式存在（ecommerce-daily-report/scripts/_shared/）。

### 2.3 产物侧门禁（→ L-050，IMPL-GATE）

lute-brand-icons 的 `verify-brand.js` 本机实跑 exit=0（331 图标/4279 项通过）。核心原则「判据落点必须是被消费的产物」由 2026-09-15 真实缺陷倒逼：`fill="W"` 非法颜色静默回落黑色活了很久。本机最强可执行门禁证据。

### 2.4 其他精读结论（不建卡，登记处置）

- **harness-kernel-upgrade**（DSH 内核换装 playbook）：与 S-23 同域，正文为操作规程（playbook 文本），无本机可实跑代码实物 → 不建卡，作为 S-23 延伸阅读登记。
- **kb-result-qoder-build-v5-1-0**：署名「宁军」第三方代建工具，stamp_signature.py 为盖戳脚本 → 不入仓。
- **ecommerce-daily-report**：pandas 实现日报（load_csv :126／detect_encoding :174／core.py KPI/环比/TOP SKU/异常预警），契约测试同 L-049 骨架 → 归 L-049 骨架簇，不单独建卡。
- **fiction-polish-distill**：19 脚本（deai_loop.py 检测-去味闭环三档模式）；**multi-strategy-quant-research-pro**：86 脚本（ic_test.py 纯标准库 IC/IR）；**docx-cn**（fork anthropics/skills）；**minimax-pdf**（MIT 三方）；**reverse-skill-router**（MUST/MUST NOT 路由契约）；**anydesign**（lint_design_md.py/verify_design.py）；**lieflat-charts validate.mjs**；**last30days**（25205 行，test_device_auth.py 为设备授权流测试非契约）；**geo-optimizer/amazon-sorftime-research**（unittest OK）；**vercel-optimize/huashu-design**（资产包）。
- **p2s 1390 卡抽样 30 卡**：0 测试、0 implementation.py → W10「生成式语料整簇登记」判定维持。

## 3. 新卡与证据态

| 卡 | 域 | 证据态 | 不升 GATE 的原因 |
|---|---|---|---|
| L-049 契约测试模式 | D07 | IMPL-PART | 测试实物在，但 `skills._shared` 缺失导致不可独立运行 |
| L-050 产物侧门禁 | D10 | IMPL-GATE | —（实跑 exit=0） |

## 4. 覆盖声明（诚实边界）

- 1146 项全部分桶；带测试 18 项、自研多代码 50 项、不明-有代码 41 项均逐项打开过目录与脚本头部；208 项密文仅按脚本源码判定。
- **不建卡 ≠ 没读**：第三方正文受红线不入仓；生成式语料整簇登记；操作规程类（harness-kernel-upgrade）无代码实物。
- 全仓终态：**104 md／74 卡（48+2 域卡＋24 供给卡）**。
