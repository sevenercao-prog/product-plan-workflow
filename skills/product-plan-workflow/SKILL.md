---
name: product-plan-workflow
description: 产品方案工作流总入口。用户带来任何产品需求任务时先用：确认简单/复杂、0-1/存量优化，按阶段路由到 research / define-scope / design-system-framework / design-initial-plan / build-prototype / write-prd，或独立的 write-training-manual。
---

# 产品方案工作流总入口

规则正文在 [执行入口](references/entry.md)、[公共规则](../define-scope/references/workflow-routing.md)（唯一定义处）以及各阶段技能里。本文件只做路由和工具说明。

## 每次开始

1. 读 [执行入口](references/entry.md) 和公共规则。之后只加载当前阶段的 SKILL.md 和实际需要的引用文件。
2. 规则优先级：用户在当前项目中的明确决定 ＞ 公共规则 ＞ 各阶段 SKILL ＞ references ＞ 方法论。
3. 按公共规则第二节恢复或建立项目状态；问两问时，先问简单还是复杂，再问 0-1 还是存量优化。

## 工具说明

- **项目目录**：`projects/<系统名-需求简称>/`，项目状态写在 `00-项目记录.md`，各步骤产出按公共规则第六节命名；新建项目时可从 [`templates/`](../../templates/) 复制模板。
- **图表**：Mermaid 写在 md 文件里；交付前运行 `node scripts/validate_mermaid.mjs <文档.md>`（首次先 `npm install`），方法见 [图表校验](../design-system-framework/references/diagram-validation.md)。
- **HTML 原型**：从 [`templates/05-原型/index.html`](../../templates/05-原型/index.html) 起步，生成单文件，用浏览器实际打开、触发事件并截图核对。
- **边界**：不读取、不显示秘密；未经授权不删除、覆盖、发送或发布；不安装定时任务。
