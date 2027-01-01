# W15 媒体与数据资产盘点台账（两机）

> 波次：W15 | 日期：2027-01-01 | 执行机：MacBook Pro (626) ＋ Mac mini
> 触发：用户问「数据、图文、图片、视频这些数据资产有盘点分类吗？」→ 核查发现 W1/W10 扫描器白名单只含文档类与 .svg，图片/视频/设计源/数据集从未独立分类
> 范围（用户确认）：仅工作目录 Project/Desktop/Documents/Downloads，不碰 Photos/Movies/Library；两台机器
> 口径：敏感目录与敏感文件名沿用 W10 规则跳过；iCloud 个人目录名折叠；明细按**目录×类型×用途**折叠（小文件按项目聚合），数据 JSON 只进汇总
> 产物：`scripts/build_w15_media_inventory.py`、`w15-media-inventory-{macmini,macbook}.csv`（2026 明细）、`w15-media-summary-{macmini,macbook}.csv`（全年份汇总）

## 1. 总量（2026 年文件）

| 机器 | 文件数 | 体积 | 视频 | 位图 | 矢量 | 数据表 | 数据 JSON |
|---|---|---|---|---|---|---|---|
| Mac mini | 273,220 | 92.7 GB | 9,266（68.1 GB） | 151,126（15.8 GB） | 261 | 5,368（2.2 GB） | 107,199（6.7 GB） |
| MacBook | 1,125 | 0.6 GB | 2（27 MB） | 832 | 79 | 26 | 186 |

Mac mini 占 99.4%，主体是 `SI-Agent/data` 抓取数据集（TikTok 媒体 47,923 张 9.9 GB ＋ 缩略图 47,914 张 1.1 GB ＋ 分析视频）。

## 2. 分类维度

- **类型**：图片(位图)／图片(矢量)／视频／设计源／数据表／数据 JSON
- **用途**（路径规则判定）：数据集/样本／生成/渲染产物／截图/过程件／品牌/图标资产／文档配图／其他数据／其他
- **项目**：路径第二段；**年份**：文件名含 2026 或 mtime 在 2026

## 3. 按用途分布（2026）

| 用途 | Mac mini | MacBook |
|---|---|---|
| 数据集/样本 | 260,927（88.3 GB） | 16 |
| 生成/渲染产物 | 8,353（3.7 GB） | 416 |
| 截图/过程件 | 1,322 | 18 |
| 其他 | 1,180 | 88 |
| 其他数据 | 686 | 11 |
| 品牌/图标资产 | 536 | 329 |
| 文档配图 | 216 | 247 |

## 4. 项目 Top（2026）

| 机器 | 项目 | 文件数 | 体积 |
|---|---|---|---|
| Mac mini | SI-Agent（data 抓取数据集） | 249,601 | 86.9 GB |
| Mac mini | meltwater（VOC 导出数据） | 2,391 | 3.4 GB |
| Mac mini | Echo-Agent（reddit VOC 导出等） | 6,506 | 2.8 GB |
| Mac mini | pr-agent-prod / pr-agent（artifacts/reports） | 4,534 / 4,300 | 0.7 / 0.5 GB |
| MacBook | Documents（Codex 会话挖掘 session-index.jsonl 等） | — | 0.28 GB |
| MacBook | agent-tips-wallpaper（壁纸产物） | 34 | 138 MB |

## 5. 结论与处置

1. **此前口径是文档与代码成果，媒体与数据资产未独立盘点**——本波补齐，分类为 类型×用途×项目×年份 四维。
2. **数据资产主体是第三方抓取数据集**（SI-Agent/data 的 TikTok 媒体与视频、meltwater VOC、reddit VOC 导出）：含第三方内容与业务数据，**只登记统计与目录，本体与样本永不入公开仓**。
3. **可复用资产**：品牌/图标资产（两机 865 个，含 lute-brand-icons 331 枚 SVG，见 L-050）、文档配图 463 个（图文目录的配图，与正文同目录）、生成/渲染产物 8,769 个（评测截图与渲染输出，属过程件）。
4. **视频**：工作目录内 9,268 个，几乎全部是 SI-Agent 分析数据集内的抓取视频；MacBook 另有 `~/Project/.sv-agent-migration-backups/…/cases/*/media/*.mp4`（13 个案例视频）位于隐藏备份目录，按隐藏目录规则未扫，**登记为挂起项**。
5. 设计源文件（psd/ai/fig）两机均为 0；Photos（554 MB）与 Movies 按用户选择未扫。

## 6. 复算

```bash
python3 scripts/build_w15_media_inventory.py macmini   # 在 Mac mini 执行
python3 scripts/build_w15_media_inventory.py macbook   # 在 MacBook 执行
```
