---
id: L-036
title: DSH 桌面启动崩溃事故复盘（重复 loader entry）
domain: D10
soul_ref: D10-04 DSH 运行时适配（同域事故教训）
evidence: IMPL-GATE
date: 2026-09-18（事故与修复）
source:
  - /Users/lute/Desktop/【事故复盘】2026-09-18-DSH-Desktop-启动崩溃-product-factory-workbench重复注册.md
---

# DSH Desktop 启动崩溃复盘

## 问题现象

DSH Desktop 2.0.5（Profile desktop，macOS）启动进入恢复模式：`duplicate loader entry id "product-factory-workbench" in the composed profile`；`assertUniqueEntryIds` 在 profile 组装阶段按遍历顺序报**第一个**冲突——实际共 5 条重复。

## 根因

Profile 三层组装：Base Bundle → **Bundle Patch（自动）**（dsh.profile.bundles 注册包的 cordis.patch.yml）→ **User Patch（手动）**（~/.dsh/profiles/desktop/cordis.patch.yml）。
`product-factory-workbench/research/sourcing/image/content` 5 个 entry 同时从两条路径注入：workbench-ui 包的 bundle patch（自动层）与用户手动 patch 的 insert 块；config 字段逐字段一致，证实为**纯重复而非有意覆盖**（手动 insert 是 Bundle 机制生效前的历史遗留工作区）。

## 修复与验证

- **方案 A**：从 User Patch 删 5 条重复，保留 Bundle Patch（单一事实来源）；不动 pnpm 管理的 package.json（风险更高）；mcp-exa/mcp-apify 保留；执行前备份 `cordis.patch.yml.bak.20260918-220320`；
- 验证清单五项全过（YAML 合法/Bundle 层仍供 5 entry/bundle 列表在/重复零命中/mcp 不受影响）；**重启 app 与功能验证如实标「未验证，建议用户操作」**——修复人 AI agent（Sisyphus），不冒充已验收。

## 可复用教训

1. 多层配置组装系统必须有唯一 entry id 断言，且报错只报第一个冲突——修复时须全量扫描重复，删一个会报下一个；
2. 自动层与手动层并存时，手动层历史遗留是重复注册高发区；单一事实来源归自动层；
3. 带 `-host` 后缀的同名近似 entry 不参与冲突——实测区分，不凭名字猜；
4. 修复验证清单与「未验证项」分离声明，是 L-010 假绿拦截的事故级实例。

## 证据与边界

- IMPL-GATE：日志路径、调用栈、行号、grep 命中数均实测记录。
- 边界：重启后行为当时未验证；本卡记录根因与修复方法，不声明生产已恢复。

## 代码级证据（W5e 深潜，2027-01-01，含修复持久化复验）

- **复盘实物在案**：`/Users/lute/Desktop/【事故复盘】2026-09-18-DSH-Desktop-启动崩溃-product-factory-workbench重复注册.md` 存在。
- **修复备份在案**：`~/.dsh/profiles/desktop/cordis.patch.yml.bak.20260918-220320` 存在——时间戳与卡片记录逐字一致。
- **修复持久化复验 PASS**：当前 `cordis.patch.yml` 中 product-factory-workbench 仅 2 处命中且**均为注释**（L51/L53，记录事故原因与日期），无重复 insert entry——方案 A（删手动层重复、保留 Bundle 单一真源）修复至今未回潮。
- **边界注记**：assertUniqueEntryIds 断言代码属 DSH 平台侧，不在本机证据边界；本机可验证的是配置修复态与复盘/备份实物。
- **校准**：IMPL-GATE 确认。详见 `ledger/w5-code-audit.md`。