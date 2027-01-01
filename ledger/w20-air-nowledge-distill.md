# W20 台账：Nowledge Mem 本机实例内容级蒸馏

执行机 MacBook Air (7)，2027-01-01。本机即将停用，故对 `nmem` 本机实例做内容级蒸馏：记忆 282 条逐条读取并按主题聚类，线程 397 条按来源、项目与标题归类；只读，不写入任何记忆。正文、标识符与敏感条目不入仓。

## 1. 记忆主题聚类（282 条，可多归属）

| 主题 | 命中条数 |
|---|---:|
| Guard 审核链路与卡片交付 | 158 |
| 知识与规则库 | 53 |
| Harness 与 Agent 架构 | 121 |
| 飞书长连接通道 | 97 |
| OCR/ASR/图片与视频 | 86 |
| 验收与门禁 | 107 |
| Recipe/TikTok 配方 | 12 |
| 日报与复盘 | 32 |

按严格规则（口令/密钥模式/手机号/个人证件与人事事项）判定的敏感记忆：10 条，未细读、未入仓；其余条目按主题聚类。

## 2. 线程归类（397 条）

- 来源：claude-code 303、opencode 82、kimi-work 8、AI Now 2、codex 2。
- 项目：evals 110、audit_multi_content 88、mas_router_method 86、未标注 56、/Users/lute/Project/audit_multi_content 17、PMO 14、/Users/lute/Project/mas_router_method 7、lute 2。
- 按标题归类：其它（含代码/部署/调试） 221、Guard 审核会话 61、Recipe 配方会话 111、敏感略 4。

线程是工作会话，其结论已被 Nowledge 提炼为上述记忆；未发现记忆与仓库文档之外的新机制，故线程只做归类，不逐条精读。

## 3. 记忆中可锚定代码的机制 → 建卡

| 记忆要点 | 代码实物 | 结果 |
|---|---|---|
| 「品牌资产对账器 100% 确定性拦截机身错印」 | `base/brand_assets.py` + `tools/agent/multi_lens_ensemble.test.mjs` 3/3 通过 | L-058（D06，IMPL-GATE） |
| 「重复【已接单】卡片：幂等闸门 + 环境变量对齐」 | `api/feishu_ws_daemon.py` IdempotencyPool；`tests/test_feishu_ws_daemon.py` 幂等断言通过，但同文件 ACK 时延断言在本机 68 ms 超过 50 ms 阈值 | L-059（D08，IMPL-PART，诚实降级） |
| 「单次全量 Prompt 注意力稀释 → 多透镜模式」 | `tools/agent/multi_lens_ensemble.test.mjs` 为测试，未见独立透镜编排实现文件 | 不建卡，登记 |
| 「SubAgent 受限委派三原则」「垂域 Agent 三层反馈分层」「Agent = Model + Harness 选型」 | 仅记忆与 Playbook 文档，无代码判据 | 不建卡，登记为设计口径 |

## 4. 纪律说明

- 记忆正文、记忆 ID、线程消息内容不入仓；本台账只含计数与已建卡的机制名称。
- 本机实例与 Mac mini 实例（W9）无内容哈希可去重，按独立设备实例登记。

