# W21 台账：飞书未读节收口（MacBook Air）

执行机 MacBook Air (7)，2027-01-01。本机 `lark-cli` 以用户身份读取三份业务文档，补齐 HANDOFF §6 登记的全部未读节。只读，未修改任何飞书文档；业务绝对值、人名、客户原文不入仓。

## 1. 读取范围

| 文档 | 本次新读 | 落点 |
|---|---|---|
| Echo PRD（https://momcozy-in.feishu.cn/wiki/LVlewJ8eni7Rs8kaLSXchDhPnVg） | 附录 B 需求补全 dem-01..08 | S-19 增补；S-26 新卡 |
| Echo 分层规格（https://momcozy-in.feishu.cn/wiki/LNadwEubminuPRkaaN8c2WObnCc） | §1–§6 正文（L1 数据生产／L2 计算正确性／L3 结论生成／L4 交付消费／L5 可观测治理／L6 运行可靠性） | S-19 增补 |
| Vicky 图谱（https://momcozy-in.feishu.cn/wiki/ZRWxwg6RfiCwswkW1KccNiAlnB1） | 一页看懂、第一至四篇、附录 A1–A5 | S-20 增补 |

## 2. 产物

- **S-19（IMPL-PART，维持）**：新增「W21 补读增补」，把 L1–L6 的关键合同逐层条目化（发布指针字段、half-up 与守恒、结论逐字可复算、指针单次请求与 Range 上限、新鲜度四态、失败零改动与并发退出码）。
- **S-20（SPEC-ONLY，维持）**：新增「W21 补读增补」（三条接力路径的步骤/执行者/工具/落点、5 个写能力落点均为本地台账、成熟度适用条件、人工五类决定）。
- **S-26（新，SPEC-ONLY）**：需求补全八段式（背景/用户/目标/范围/形态/验收/不做/依赖）与验收反作弊口径（同一问题三次一致、未知不编数、缺失为 null、区间跨 0 显示无结论、已发送≠已阅读、不虚构负责人与状态、AI 草稿标注）。

## 3. 核验与诚实标注

- Echo PRD 修订记录：v3.1（2026-11-27）补齐八层需求；本次读取为当前版本。
- Vicky 工作台状态：文档声明 15 个业务页＋首页共 16 条路由 live（2026-11-13 实测记录），本机未复验生产路由（Mac-mini-bound）。
- 分层规格中的当前口径数值属业务绝对值，不入仓。
- 证据态：三张卡均为文档级，无新增代码门禁；S-19 维持 IMPL-PART 不升级。

## 4. HANDOFF §6 未决项状态

飞书未读节全部清零；Mac-mini-bound 代码复核项与备份线不变，仍绑定 Mac mini。
