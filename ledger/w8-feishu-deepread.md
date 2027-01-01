# Wave 8 台账｜飞书重点文档续读（2027-01-01）

> 用户批准三线之 ②：续读 Echo PRD/分层规格、Vicky 能力图谱 v1.5、AD-KB 裁决台 BITABLE。继承十域框架、宁缺毋滥、证据态从严、代码级下钻（用户深度要求）、敏感零入库。

## 一、精读登记

| 目标 | 覆盖 | 产出 |
|---|---|---|
| Echo-Agent PRD（11-27 修订） | 全目录＋§1.2 双轨形态＋§6 验收标准（K1–K10＋场景八条）＋§7 边界不做八条 | S-19 |
| Echo-Agent 分层规格（11-27 修订） | 全目录＋§0 六层与四级证据口径＋§7 数据合同四件＋§8 门禁六道＋§9 未闭合项 | S-19（与 PRD 同卡，一条事实一个家） |
| Vicky PR Agent 能力图谱 v1.5 | 全目录＋四级成熟度＋五类人工确认＋不稳定能力清单＋A4 评测口径 | S-20 |
| AD-KB 冲突口径裁决台（BITABLE） | 单表「冲突清单」5 条全读（C19–C23，九字段） | S-13 增补「业务侧载体」节 |

## 二、代码级下钻（W8 深潜，回应深度要求）

- **门禁脚本实物 3/4**：Echo-Agent/scripts/run_backend_test_lane.py ✓、verify_workbench_lock.py ✓、tests/agents/test_agent_evals.py ✓；**verify_daily_run.py 在 scripts/ 未找到——漂移登记**（规格 §8 引用该命令）。
- **数据合同代码锚点**：release pointer schema `reddit_voc_current_release_v2` → audit_insights_dist.py:1671；entity_resolution → validate_reddit_site_snapshot.py:1555/1568/1596/2514 ＋ run_daily_t1_pipeline.py:595（ProductEntityResolver import）；reason_code → 4 文件实物。
- **评测数据复验 PASS**：pr-agent/data/processed/pr_intel/eval_history.json（533KB、20 轮）；09-28 轮 at/n=75/total=0.66/12 类别得分与 Vicky 手册 A4 **逐项精确一致**。
- **W5 漂移解决**：W5 登记「Echo Run 契约 run_type/collection_methods 无同名命中」——现行规格数据合同为 release pointer/build.json/结论对象/问数回答四件，不含该两字段；漂移维持（早期草案字段名与现行合同不一致），S-19 已注记。
- **ANB 交叉验证**：Echo PRD §4/附录 B 用 dem-01..08 编号（数说/洞察分析/舆情监控/内容生成/达人匹配/Echo VOC/IP名人/品牌声量）——S-16 ANB 方法论实际应用于 Echo 产品线的证据。

## 三、建卡与证据态

| 卡 | 域 | 证据态 | 依据 |
|---|---|---|---|
| S-19 Echo 双轨 PRD 与六层规格验收契约 | D01/D07/D09 | **IMPL-PART** | 合同部分代码锚定＋门禁实物 3/4；K1 未闭合（data_as_of 停 11-10）、K6 未全绿、verify_daily_run.py 缺失——规格断言超出生产现态，不标 GATE |
| S-20 Vicky 四级成熟度与人工责任契约 | D05/D09 | **SPEC-ONLY** | 治理契约为手册文档级；评测数据复验 PASS 是数据锚点非实现门禁，不升 IMPL |

- S-13 增补 AD-KB 裁决台节（九字段结构＋5 案「维持双口径并列＋限定词」机制；绝对阈值/金额不入公开仓）。
- **W6 不建卡判定修正**：能力图谱类原「目录文档仅登记」；v1.5 精读发现独有治理契约（四级量化门槛＋五类人工确认＋基线漂移诚实标注）→ 升级建卡 S-20。其余图谱（Vicky 数据能力地图×4、SI 图谱×2 等）仍仅登记。
- 不建卡：Echo PRD 附录 B dem-01..08 需求补全细节未逐字精读（结构级登记）；PRD §1–5/8 其余节仅目录级。

## 四、治理更新与验收

- supply/README ＋S-19/S-20 行；根 README 供给卡 17→19；EXECUTION-PLAN 追加「八、Wave 8」；时间线末段补 W8。
- build_index 重建＋validate 终扫＋白名单 commit＋push（完成记录见 EXECUTION-PLAN）。

## 五、并行备份线快照（登记时点 16:31）

- P1 字节 98%（1.791/1.836 GiB），xfr#9297/15896，速率恢复 44KiB/s，ETA ~17 分钟；进程链 69968→69976 健康。
- 脚本尾标记 `===== ALL JOBS DONE =====`（P7 media 56G 最后）；P2–P7 待自动串行。
- ③ 对账收口需待全量完成：完成后 `rclone size gdrive:lute-backup-2026` 对账本地清单并汇报；本波结束时若未完成，设自动检查任务或留断点。

## 六、复算命令

```bash
lark-cli docs +fetch --doc "https://momcozy-in.feishu.cn/wiki/LNadwEubminuPRkaaN8c2WObnCc" --scope section --start-block-id doxcnV3Nop7Y8VaEuQFjCvDHlnG --doc-format markdown --as user
lark-cli base +record-list --base-token XYgvbAo8na9zDBsSmH6ca5dZnPe --table-id tblhj3vvqvdg7V6z --as user --format json --limit 5
python3 -c "import json;d=json.load(open('/Users/lute/Project/pr-agent/data/processed/pr_intel/eval_history.json'));r=[x for x in d if x['at'].startswith('2026-09-28')][0];print(r['n'],r['total'])"
```