---
id: L-046
title: Echo 六层规格合同：数据生产→计算→结论→交付→治理→可靠性（31 条关键合同）
domain: D07
soul_ref: D07 独立复核域（分层验收契约为本机增量细化）
evidence: IMPL-PART
date: 2026-11-27（分层规格 V3.1 同日修订；W12 于 2027-01-01 补读 L1–L6 正文）
source:
  - https://momcozy-in.feishu.cn/wiki/LNadwEubminuPRkaaN8c2WObnCc（L1–L6 六节正文精读，block-id 见 ledger/w11-gap-analysis.md）
  - https://momcozy-in.feishu.cn/wiki/LVlewJ8eni7Rs8kaLSXchDhPnVg（PRD §4.4 CON-01..09／§5 dem 状态／§8 追溯）
  - ../../supply/S-19-Echo双轨PRD与六层规格验收契约.md（W8 代码锚点 audit_insights_dist.py:1671 等，Mac-mini-bound）
---

# Echo 六层规格合同（W12 补读萃取）

> S-19 已萃取六层框架与 K1–K10；本卡补齐 **L1–L6 每层关键合同与验收口径**（W8 只读了 §0/7/8/9，L1–L6 正文为本轮净新增）。业务数值样例（品牌健康分/VOC 量等）按敏感纪律不入仓。

## L1 数据生产层（5 条合同）

1. `current-release.json` 必含 release_id/generated_at_utc/datasets/freshness；每数据集必含 dataset_version/manifest_path/public_manifest_sha256/lineage_manifest_sha256。
2. 每数据集目录必有 `build.json`（run_id/generated_at_utc/manifest_sha256/source_manifest_sha256/生成器版本）。
3. **数据集版本不得按日随意 bump**：personas/insights 面板绑定 base 版本字符串，按日 bump 会打断面板。
4. 发布用 generation 目录＋**原子 symlink 切换**；禁止原地改写 live 树。
5. 公开投影必须脱敏：无作者字段、无原文全文、无私有路径。

验收：7/7 build.json 且 SHA 与字节一致；**同一输入两次构建字节一致（确定性构建）**；删 build.json 后 freshness 能告警；公开 pointer 与生产 pointer 字节一致。

## L2 计算正确性层（6 条规则）

1. 百分比统一 **half-up**：`floor(x*100+0.5)/100`（3.125→3.13）。
2. 月报环比必须取**紧邻上一个完整月**，不得跳月。
3. **完整度四档守恒**：full+partial+post_only+source_observed＝总数。
4. `topic` 不得当 SPU；产品排名只允许 product_binding ids；零绑定→unavailable。
5. 品牌健康总分与四维必须来自**同一样本**；总分不得由四维均值倒推（除非显式声明）。
6. 不同样本/窗口/粒度不得直接比较；不可用时输出 `unavailable + reason_code`。

## L3 结论生成层（5 条合同）

1. 同一 dataset_version 下同一 conclusion_id 的句子**逐字相同**。
2. 句子＝`render(template_id, inputs)`；DOM 文本必须与渲染结果逐字相等。
3. 每条结论必携 conclusion_id/template_id/inputs/evidence。
4. **TSX 只允许渲染结论，不允许写业务判断句**。
5. 极小样本必须显式标注，不得与全量同权比较。

验收：conclusion-scan.json pages=3/orphans=0；`noHardcodedJudgements` 测试通过；同数据集跨页句子字节一致。

## L4 交付与消费层（6 条合同）

1. 页面首次加载只请求 **1 次 pointer**；同代际复用缓存。
2. pointer TTL 到期或标签页重新聚焦时重校验；同 release 对象引用稳定。
3. 打开页面 ≤10 分钟或聚焦时自动收敛，不要求 F5。
4. 单帖评论证据 **≤3 个 Range、≤1MB**；无索引允许全量回退但内容 SHA 必须一致。
5. releaseMismatch/missing-post 必须有可见解释，不得静默空白。
6. **公开页面不得因数据缺失回退到旧 fixture 冒充真实数据**。

验收：cache-convergence.json 600s 内 data_as_of 更新/pointer 请求数=1；comment-range-proof.json full_gets=0/range≤3/transferred≤1MB；浏览器 E2E 26/26 页面。

## L5 可观测与治理层（5 条合同）

1. freshness 只能 `fresh/partial/stalled/unknown`，**不得常量「已验证」**。
2. data_as_of 必须来自本次运行窗口，不得用 manifest 旧日期冒充。
3. 失败卡必须点名失败步骤与 run_id。
4. 告警按**状态转移去重**，每日 1 次心跳；缺失发现 ≤30 分钟。
5. Agent Studio 必须显示真实 generated_at_utc 与 run_id，不得硬编码时刻。

验收：缺 build.json 后检查 exit=2/state=stalled/alert_sent=true/红卡；告警去重测试；状态条/抽屉/卡片三处日期一致。

## L6 运行可靠性层（6 条合同）

1. 预检必须**枚举文件本体**（manifest/lineage/SQLite/agent-studio/reports public），不能只 stat 父目录。
2. 失败时 live 树**零字节改动**，pointer SHA 不变，receipt status=failed。
3. 成功时 pointer **恰好替换一次**；7 个 binding SHA 与字节一致。
4. 同日两次运行 run_id/receipt 不同，release_id 前进；**并发第二次 exit=3**。
5. 锁必须在异常后释放；失败尝试不得覆盖成功回执。
6. systemd unit 必须入库（ws/bot/daily）。

验收：故障注入 live_tree_diff=[]/pointer_sha_unchanged=true；双跑 run_id 唯一；并发 exit=3 零写入锁释放；**无人值守 14 自然日 scheduled success、人工干预 0**。

## PRD 侧补齐（W12 补读）

- **§4.4 CON-01..09 九类结论**：每类规定输出＋必须携带字段（样本口径/dataset_version/证伪条件/reason_code/release token 等）；证据链＝结论→指标(带版本)→标签(带 taxonomy_version)→记录→原始载荷；公开页面不得暴露作者身份与原文全文。
- **§5 dem-01..08 状态**：01/02/03/06 开发中（06 Reddit 主链已上线），04/05/07/08 待启动。
- **§8 追溯**：dem-06→C12-C22/des-42~59/dev-12~20/acc-12~21/ship-04~07/ops-09~14；逐条状态以项目管理 Base 为准。
- **§0 修订**：V3.0(10-26) 确立双轨形态；V3.1(11-27) 补齐八层需求、对齐多 Agent 真实形态。

## 证据态与边界

**IMPL-PART**：六层 31 条合同＋验收口径为飞书正文实物（本轮逐节精读）；实现侧代码锚点（audit_insights_dist.py 等）在 Mac mini（S-19 W8 已核验，**Mac-mini-bound，本机不可复验**）；`noHardcodedJudgements`/告警去重等测试实物本机未见 → 不标 GATE。K1 无人值守 14 天在 S-19 登记为未闭合，本卡不冒充已闭合。

## 复用条件

任何「日更数据产品」可照搬六层合同：确定性构建＋版本绑定面板＋half-up/守恒/同样本三律＋结论模板化禁硬编码＋pointer 单请求＋freshness 四态禁常量＋失败零改动/并发 exit=3。与 L-001 证据分级、L-010 假绿拦截、L-038 渲染验证同族。

## 本机镜像

- **S-19**（双轨 PRD 与六层框架）＝本卡上游；本卡＝L1–L6 合同细化，一条事实一个家：框架/KPI 归 S-19，层内合同归本卡。
- **L-021**（数量守恒验收）↔完整度四档守恒；**L-025**（四态回执）↔receipt/failed 语义；**L-013**（采集降级链）↔L1 生产侧。
