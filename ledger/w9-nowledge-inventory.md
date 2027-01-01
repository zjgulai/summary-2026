# Wave 9 台账｜Nowledge Mem 记忆/成果/会话补充萃取（2027-01-01）

> 起源：用户要求「将本地电脑的 Nowledge Mem.app 的记忆、成果和会话进行补充萃取」。继承十域框架、宁缺毋滥、证据态从严、代码级下钻、敏感零入库。

## 一、发现与方法

- 应用：/Applications/Nowledge Mem.app；CLI `/usr/local/bin/nmem`（Rust，v0.10.118，local mode，REST http://127.0.0.1:14242）。
- 数据：~/Library/Application Support/NowledgeGraph/（nowledge_graph_v2.db **669MB**＋content.db＋usage_evidence.db＋search_index）；直读 SQLite 被锁（app 运行中）→ **全程走 nmem CLI 官方只读通道**。
- 数据类映射：记忆＝memories、成果＝library（sources）、会话＝threads；另有 wiki/graph/ontology/rules/communities 知识面。

## 二、盘点聚合（CLI 回读，2027-01-01）

| 维度 | 数值 | 备注 |
|---|---|---|
| memories | 9553 | 六空间分布守恒（2367+815+5764+100+386+121） |
| threads | 523 | 空间分布守恒（255+24+214+3+23+4）；projects 视图覆盖 227（unknown 154/Users/lute 39/Echo-Agent 25/prompt_info 3 等） |
| entities | 10739 | ontology rev66，open world |
| labels | 6664 | — |
| communities | 117 | list 返回 top20（member_count 见 CSV） |
| rules | 203 | **12 active＋191 draft**（5 人格 100/5 边界 90/1 口径 80/1 冒烟；draft＝待晋升候选池） |
| spaces | 6 | 全部 strict；均配 Working Memory |
| agents | 7 | 角色注册（个人名标签不入公开仓） |
| library | 62 sources | default 8/pr-agent 8/si-agent 20/kb-consultant 10/source 11/any2skills 5 |
| ontology 类型 | 12 active＋5 词表外 | CONCEPT 2985/PROCESS 1412/METHOD 1090/SYSTEM 932/DOCUMENT 917/DATASET 690/TOOL 668/TERM 637/PRODUCT 343/PROJECT 218/PLATFORM 171/COMPETITOR 26；词表外 EVENT 249/ORGANIZATION 91/PERSON 91/TEAM 46/MEDIA 38（漂移检测如实显示） |
| graph 状态 | degraded | attention pending reviews（诚实登记） |

公开安全盘点 CSV：`ledger/nowledge-inventory.csv`（82 行＝20 社区＋62 成果；仅名称/计数/类型/状态字段）。**memories/threads 不做全量 dump**（隐私＋宁缺毋滥：运行记录多为已建卡工作的镜像）。

## 三、系统侧精读与代码级下钻

- **SOP v2.0 全文**（pr-agent/docs/sop，301 行，2026-10-26）：4D 治理／认知金字塔四层赋权（1.0/0.9/0.85/0.7）／unit_type 8 枚举／六步落地／MIME 陷阱（.md→.markdown）／recall 生命线（limit 2/min_score 0.5/timeout 3s/全捕获）／蒸馏教训（523 行→207 聚合画像置信度 0.99）／验收 8 条／附录蒸馏模板。
- **ADR-0118 全文**（SI-Agent/docs，2026-10-27 ACCEPTED）：四阶段摄入 P0 品牌信息屋→P1 需求包型号→P2 专家纠错口径→P3 SOP；本体 v3＋5 关系类型；防御四铁律。
- 两份 2026-10-26 落地方案 v1.0（PMO/任务计划）：设计谱系登记，被 SOP v2.0 同日取代，未逐字精读（诚实标注）。
- **代码锚点**：vicky_context.py:450（recall 函数）/:394（运行时调用点）/:31/:419（**零调用点事故注释：单测全绿≠运行时已接线**）/:467（NMEM_SPACE）；test_vicky_nmem_recall.py＋test_si_agent_nmem_recall.py 实物；蒸馏家族 pr-agent 7 件＋SI 2 件（含 export_nmem_space_backup.py）；si_agent_ontology_patch.json。
- **live 抽验**：memories search「口径 冻结 词表」--space si-agent Top1 score **0.868**≥0.70 验收线。
- 验收 8 条核验：①②⑥⑧✓、④部分、⑦实物存在未重跑、③⑤未验证（诚实表见 S-21）。

## 四、内容侧判定（社区 top20 主题映射）

> 映射为主题对应（非逐字核对）；member_count 见 CSV。绝大多数簇为已建卡项目工作的运行记录→仅登记。

| 簇 | 对应卡/处置 |
|---|---|
| Radar 与 GEO 日报定时执行及验证口径 | D09/L-025＋D10/L-037 运行记录 |
| 2026-12-05 定时任务全量取消与 AI 日报停更 | 运维决策事件 C（timeline 登记） |
| 媒体上线统计自动化取级与反爬兜底修复 | D02/L-013＋D04（不做 AI 自动定级＝人工责任边界） |
| PRS-210 补采与单写模型判据 | D02/L-013（claim() 守卫/url lane 自接力） |
| **工作树二进制密文与 octal 转义巡检盲区** | **净新增→L-044** |
| A 口径落盘与完整性核验 | D06/L-040（11-13 拍板） |
| s3sync 到 StarRocks 的 ODS 规则检查 | supply/S-15（ODS/DWS 统一方案） |
| GEO 仓 CLI 入库与进程检查 | D10 运行记录（cli.py 统一入口/按需短跑） |
| L1/L3监控与OpenMetadata服务连接 | D02/D10 监控（GAP 相关） |
| 约定数据规则、统计口径与可信度约束 | D06/L-040＋D07/L-009 |
| 二期迭代、SI-Agent-TODO 与工作台能力建设 | 项目管理 C |
| 初审无文字结论与动作反推 | D07 复核运行记录 |
| Vicky PR 智能体的真源判据与品类洞察 | D06/L-040＋D03/L-028 |
| PRS-101 收口与第一波门禁验收 | D08/L-012 运行记录 |
| Apify 账单冻结与 300 支重跑回执 | 成本治理运行记录 C |
| **换 key 粘贴事故与 h_discovery 补跑链路** | **净新增→L-045＋L-013 增补** |
| launchctl enable、ProfileError 与早报链验证 | D10/L-036＋L-037 |
| 海外群舆情日报补发与零发送修复 | D09/L-025（回执） |
| ADR-0145 入表守门人与核验入库收尾 | D08 门禁运行记录 |
| Tk早报链路未验证链接与拒绝落库 | D02/L-013＋证据先行 |

- **library 62 处置**：第三方 X 帖（@sandmrk/@369Serena 等）＝C 级不搬正文；真源文档（decision_registry/坑位库类）＝B 级已被 L-040/L-026 等卡覆盖；「我做出了软件工程最好的Skill.md」为保存的第三方文章 C。
- **净新增簇深读**：密文巡检盲区（88 实体，procedure/learning/fact/event 记忆＋代码＋commit 核验）；换 key 事故（69 实体，完整事故链＋恢复终态）。

## 五、建卡与证据态

| 产出 | 域 | 证据态 | 依据 |
|---|---|---|---|
| S-21 Nowledge Mem 记忆底座 4D 治理与六步落地 | D06 | **IMPL-GATE** | recall 代码锚定＋双 Agent 门禁测试实物＋生产实例 CLI 回读守恒；边界：金字塔分布未全量审计/验收③⑤未验证/测试未重跑 |
| L-044 巡检命中盲区与密文工作树处置 | D07 | **IMPL-PART** | -z 修复代码＋e383fdb0 实物；**无 cipher 专用门禁测试**（巡检测试家族 4 文件均不含）→不标 GATE |
| L-045 凭据更换事故范式与恢复纪律 | D10 | **IMPL-PART** | 事故处置生产终态＋procedure 记忆在役；无持久代码实体/门禁测试 |
| L-013 增补「采集补跑战术」 | D02 | 主体不变 | --limit 头部截断盲区/停闸门+known_clean+全池/在飞归零收工判据 |
| L-026 增补 W9 镜像注记 | D06 | 不变 | 所有权治理 vs 底座工程边界 |

## 六、敏感边界（零入库清单）

PERSON 91 实体/个人名标签（agents tags）/key 前缀与余额绝对值/账户数据/X 帖正文/记忆与会话正文/群沟通日志内容——一律不入公开仓；CSV 仅公开安全字段；萃取只取方法论、契约、事故范式。

## 七、治理更新与验收

- 根 README：45 能力卡＋20 供给卡；证据态 27/12/3/3；D07 6 卡/D10 4 卡；盘点行补 W9。
- supply/README＋S-21 行与 W9 节；D07/D10 README＋新卡行；EXECUTION-PLAN「九、Wave 9」；timeline Nowledge 里程碑 4 行＋W0→W9 总结段。
- build_index 重建＋validate 终扫＋白名单 commit＋push（数字见 EXECUTION-PLAN Wave 9 完成记录）。

## 八、复算命令

```bash
nmem status && nmem stats
nmem spaces list && nmem rules list --json && nmem agents list
nmem ontology show
nmem memories search "口径 冻结 词表" --space si-agent -n 2 --json
grep -n "ls-files" /Users/lute/Project/pr-agent/tools/pr_intel/daily_inspection.py
git -C /Users/lute/Project/pr-agent log --oneline -1 e383fdb0
```