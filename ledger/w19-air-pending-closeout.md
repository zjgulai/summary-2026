# W19 台账：MacBook Air (7) 挂起候选收口

执行机 MacBook Air (7)，2027-01-01。范围：W17/W18 登记的 4 类「未及精读」候选，逐一精读到代码级并给出建卡/不建卡结论。

## 1. 建卡（2 张，均 IMPL-GATE）

| 卡 | 域 | 来源 | 核心机制锚点 | 本机实跑 |
|---|---|---|---|---|
| L-056 装饰性动作失败显式且不阻断 | D09 | audit_multi_content `base/guard_image_annotation.py` | :32 可绘制过滤、:101/:105 永不抛出契约、:124/:155 异常转状态、:161 reply_only | `tests/test_guard_image_annotation.py` 3 个用例以项目 .venv 直接调用全部 OK |
| L-057 未知事件正常确认与遥测不改应答 | D08 | audit_multi_content `api/feishu_ws_daemon.py` | :535/:544/:545/:550/:554..:558/:562 | `tests/test_lark_ws_card_frame.py` 以项目 .venv 运行 rc=0 |

仓库证据态终态：57 域卡＝IMPL-GATE 35／IMPL-PART 16／SPEC-ONLY 3／DESIGN 3；供给卡 24 张不变。

## 2. 增补既有卡（不新建）

| 既有卡 | 增补内容 |
|---|---|
| L-037 部署一致性预检（D10） | `~/Project/Knowledge/fastgpt-deploy/deploy/` 的 `preflight.sh`／`check-parity.sh`／`verify-prod.sh`（只读、七组判据、exit 1 即闸门）登记为跨机同构实物；本机无服务器，未执行 |

## 3. 不建卡（登记原因）

| 对象 | 观察到的事实 | 处置 |
|---|---|---|
| `~/Project/Knowledge/fastgpt-isolation-cve-evidence.md`（566 行）、`fastgpt-4.17-multitenant-research.md`（573 行） | 供应商已承认的多起跨租户/越权公告汇编（2025-03→2026-08），结论：API key 为团队级而非资源级、多租户与细粒度权限为商业版功能，社区版不适用于多租户生产 | 研究结论、无自有代码判据；属第三方产品的安全评估，不建域卡；CVE 编号与供应商文档不入仓 |
| `~/Project/Knowledge/FASTGPT-DEPLOY.md`（660 行） | 部署实录：四个真实障碍与解法、端到端验证、侧边栏内嵌三层白屏根因 | 运行记录，仅作为 L-037 增补的背景，不单独建卡 |
| `~/Desktop/workflows/`（145 份 Markdown）与 `AUTHORING.md` | 分层编写规范：workflow／reference／_shared／knowledge 各守一层；「同一条规则只保留在最窄且唯一的层级」；当前 Stage 未完成时不创建后续 Stage 的任何产物 | 纯规范、无可执行判据 → 不建卡；与 L-027 跨项目解耦纪律同律，登记为口径候选 |

## 4. 残余挂起

- 飞书未读节（Echo PRD 剩余节、分层规格 L1–L6 正文、Vicky 图谱剩余节）：机器无关，建议单独一轮（W20）。
- Nowledge 本机实例 397 线程／99,901 消息：仅元数据盘点；按主题检索式蒸馏，不做全量。
- W15 挂起项（MacBook Pro 隐藏备份目录 13 个案例视频）与 Mac-mini-bound 项不变。
