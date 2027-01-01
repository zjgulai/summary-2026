# Wave 7 台账｜~/.claude/skills 缺口盘点（2027-01-01）

> 起因：W6 发现 `~/.claude/skills/` 实测 541 项，不在 W1 的 209 项技能盘点覆盖内（隐藏目录缺口）。用户批准执行（"1,2,3 我都要"之 ①）。方法：只读扫描＋来源聚类＋哈希去重＋与 209 项交叉＋ provenance 查证；宁缺毋滥萃取，第三方正文不搬。

## 一、盘点方法与总量

- 脚本：`scripts/build_claude_skills_inventory.py`（只读源目录）；输出 `ledger/claude-skills-inventory.csv`（541 行：dir/name/title/cluster/lang/flags/size_kb/mtime/hash8/nfiles/extra/desc）。
- **541 个目录全部含 SKILL.md**；mtime 全部 2026 年；内部无哈希重复；189 个目录文件数 ≥5（富技能）。
- 来源聚类：biz-pack-CN 327／en-other 158／cn-other 49／tool-3rd 7；语言 CN 307／EN 234。

## 二、与 209 项交叉（镜像与漂移）

- **123 项与 209 项盘点字节级相同**（SKILL.md sha256 前 8 位一致）→ `~/.claude/skills` 部分是 ai-now 等技能库的**部署镜像**（含 skills-active 自研 6 项、SI deploy-preflight 等）。
- 名字重叠 142；**同名不同哈希 18 对（版本漂移）**：
  - **company-research**：claude 版 2026-09-16/6.9kb vs starlink 版 2026-05-31/1.6kb——重写扩展版（source tier/confidence/洞察链/路由矩阵），**S-02 已加漂移注记**。
  - **agent-reach**：claude 08-17/10.6kb vs ai-now 11-12/6.6kb——ai-now 更新但更小（疑重写收缩），复用取 ai-now 版。
  - feishu-lark-agent：08-12/5.3kb vs 11-12/5.2kb。
  - 其余 15 对为 08-12（claude）vs 11-12（ai-now）同尺寸微漂移：impeccable/lark-approval/lark-attendance/lark-okr/lennys-podcast-newsletter/migration-scripts/qiaomu-cover-designer/qiaomu-heavyskill/qiaomu-mac-cleaner/qiaomu-opencli/qiaomu-tldraw-skill/tailwind-design-system/turborepo/webapp-testing/yt-search-download——**ai-now 侧较新，复用取 ai-now 权威版**。

## 三、来源查证（provenance）

- `~/.claude/plugins/installed_plugins.json`：仅 **nowledge-mem@nowledge-community v0.7.46**（gitCommitSha 6094d314…，2026-10-24 安装、12-08 更新）。
- `known_marketplaces.json`：anthropics/claude-plugins-official ＋ nowledge-co/community 两个市场。**541 项技能非市场安装**（直接放置于 skills 目录）。
- **cbec- 前缀 README 13 份**（如 amazon-listing-expert → cbec-amazon-listing-expert），MIT License「Copyright (c) 2026」**无署名**；biz-pack 326 项为跨境电商全链路技能矩阵，技能间互相路由（company-research 路由到 product-research-matrix 等 5 专项）——一个有组织的技能生态，但**作者归属未证实**，按 CHARTER 第三方/未证实默认 C 级。
- qiaomu-*／lark-*／dashi-ppt／agent-browser／ai-sdk／vercel-*／supabase／postgres／expo 等为已知第三方工具技能（与 209 项盘点中 ~120 项第三方 C 级口径一致）。

## 四、萃取产出（宁缺毋滥，2 张卡覆盖 9 项技能）

| 卡 | 域 | 证据态 | 自研证据链 |
|---|---|---|---|
| **S-17 DSH 插件获取闭环** | D10 | IMPL-PART | 飞书 DSH SOP（08-29）第二条提示词「把插件安装全过程创建为 skill，输入只是插件仓库链接」→ dsh-plugin-acquire（09-16）materialization；含第一人称实测教训（dsh-browser 崩溃/dsh-im 静默回滚/dsh-univer-office 遥测/noema 冗余/modsearch 全局替换）；SKILL.md 144 行＋references 六件＋README＋.bak 编辑痕迹 |
| **S-18 AI组织变革八 Playbook** | D05 | IMPL-PART | pb-001..008（09-16）＝《AI组织变革》手册原文逐字技能化；与 ABI-OGSM/ANB/14-Agent 矩阵同组织线；8 件全文精读；PB-007 Emergency Guard（模型外 Charter/TTL/幂等/Outbox/Pre-Case Exception/NO_MATCH/STG-07 受控恢复）为代码侧门禁范式的组织孪生 |

- 证据态从严：两者均无自动化门禁测试实物——dsh-plugin-acquire 崩溃级阻断为 checklist 条款（G 节）非代码门禁；pb 族为裸 SOP（手册逐字）。按 W5 口径标 IMPL-PART，不标 GATE。
- **诚实缺口**：《AI组织变革》手册原件未在已查路径（Desktop/kb/ai-now 浅层）找到；AGT 角色全表（001–050）、D-026 规则集、STG 阶段定义未在本机——S-18 已注明复用前须对齐实际组织目录。
- **其余 532 项 C 级仅台账**：123 镜像重复＋409 第三方/未证实（biz-pack 325＋en-other 76＋tool-3rd 1＋cn-other 6：dashi-ppt/lark-approval/lark-attendance/lark-okr/qiaomu-anything-to-notebooklm/qiaomu-ppt）。company-research 漂移版登记于 S-02 注记，不另建卡（一条事实一个家）。

## 五、anb-reusable 查找结论

541 项中无 anb*；`find /Users/lute/Project /Users/lute/ai-now -maxdepth 4 -iname "*anb*"`（排除 data/node_modules）无结果。**维持「未核验」**（S-16 已如实标注）；ANB 文档所称「仓库里 .claude/skills/anb-reusable」可能指其他机器/仓库（如 Sage_hub 线），本机不可证实。

## 六、安全与边界

- 技能正文不搬（第三方版权＋宁缺毋滥）；CSV 仅含名称/描述摘要/路径/哈希前 8 位/尺寸/日期，无凭据。
- 公开仓不收录 cbec 包正文与 MIT 无署名技能全文；S-17/S-18 为自研证据链充分者。
- 提交前 validate_repo.py 敏感终扫＋白名单 add。

## 七、复算命令

```bash
python3 scripts/build_claude_skills_inventory.py   # 重建 541 行盘点＋交叉统计
python3 -c "import csv;r=list(csv.DictReader(open('ledger/claude-skills-inventory.csv')));print(len(r))"
```

## 八、并行备份线快照（登记时点 16:26）

P1 字节 97%（1.782/1.836 GiB），xfr#8101/15896，ETA ~3h14m（小文件尾部延迟受限）；进程链 69968→69976 健康；P2–P7 待自动串行。完成后 rclone size 对账并单独汇报（用户批准之 ③）。