---
id: S-08
title: smyw 单文件变更预览（spec→可交互 HTML→结构化反馈）
layer: P（候选供给）
domain_ref: D10 壳层交互 / D03 交接契约
evidence: IMPL-GATE
date: 2026（ai-now skills 在役）
source:
  - /Users/lute/ai-now/skills/skill_e43759456a2d/SKILL.md
---

# smyw（show me you want）

## 解决什么问题

功能改动（页面/交互/前后端接口）在写代码前让用户「看懂改哪里、加什么、怎么触发」，并直接动手改方案、写批注，把结构化反馈交回对话——原型阶段的对齐工具。

## 工作流

一次功能变化 → 一份 JSON spec → 一个可交互单文件 HTML：
- 按真实界面画每一整屏线框（模块名与代码组件对得上），可拖动缩放画布；
- 最外层改动模块按编号画框：**黄=修改、绿=新增、红=删除**；点编号看改动前后、交互步骤、函数/接口；
- 另有流程泳道与后端模块前后对比；
- 用户可在 HTML 里拖动组件、把内联卡片改成弹窗/下拉、改文字与组件类型、写批注与风格意见，复制结构化反馈粘贴回对话。

## 工程纪律

- `scripts/build.mjs` 校验 spec 生成 preview.html（纯前端、无外部依赖、离线可开，Node≥18）；`apply-feedback.mjs` 从反馈生成下一版 spec；
- **不要手写 HTML，永远写 spec 再 build**；不需要也不要启动任何服务；
- 默认用于写代码前原型阶段，也可用于实现后回顾。

## 证据与边界

- IMPL-GATE：脚本与 spec 格式文档、完整示例在技能目录实物在案。
- 与灵魂仓离线蓝图「单文件自包含 HTML」理念同源。

## 复用条件

任何前后端功能变更的用户对齐；spec→build→feedback 闭环可直接移植。