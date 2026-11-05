# AGENTS.md — 产品方案工作流规则（Codex）

本仓库是一套 B 端产品需求工作流。用户带来产品需求（调研、范围、框架、方案、原型、PRD、培训手册）时，按本文件执行；普通问答不套用本流程。

## 入口

1. 先读 `skills/product-plan-workflow/SKILL.md` 和 `skills/product-plan-workflow/references/entry.md`，再读公共规则 `skills/define-scope/references/workflow-routing.md`（唯一定义处）。之后只加载当前阶段的 SKILL.md 和实际需要的 references。
2. 规则优先级：用户在当前项目中的明确决定 ＞ 公共规则 ＞ 各阶段 SKILL ＞ references ＞ 方法论。
3. 新项目先问：“这是一个简单项目还是复杂项目？” 得到答复后再问：“这是 0-1 新系统，还是存量系统优化？” 未答不默认，不提前产出；已答不重问。答案写进 `00-项目记录.md`。
4. 续接项目时，只从 `projects/<项目>/00-项目记录.md` 和用户材料恢复，不凭记忆。

## 路由

- 简单：`define-scope` →（范围确认后只问一次：跳过还是核对；需要时 `design-system-framework` 做变化核对）→ `design-initial-plan` → `build-prototype` → `write-prd`
- 复杂：`research` → `define-scope` → `design-system-framework` → `design-initial-plan` → `build-prototype` → `write-prd`
- 培训／操作手册：`write-training-manual`（独立扩展）
- 方法论：`b2b-methodologies`（按需参考，不是阶段）
- 用户单独指定某一步时，先补齐两问，只做这一步，不补跑整条链。

## 产出约定

- 每个项目一个目录 `projects/<系统名-需求简称>/`，文件：`00-项目记录.md`、`01-业务调研.md`（复杂）、`02-需求范围.md`、`03-变化核对.md`（简单，需要时）或 `03-系统框架.md`（复杂）、`04-初版方案.md`、`05-原型/index.html`、`06-PRD.md`，培训手册为 `培训手册.md`。
- 同一步骤再次输出时替换整个文件，不追加；写后回读确认。对话中同时给出结论要点和文件路径。
- 简单项目的 `04-初版方案.md` 写入并回读成功，才能进入原型。
- 正式文档不标版本、状态、日期、来源；这些和确认记录、校验证据只记在 `00-项目记录.md`。
- 图一律用 Mermaid 写在 md 中，交付前用 `node scripts/validate_mermaid.mjs` 校验；变化按 `skills/design-system-framework/references/change-check-mermaid.md` 标记并配变化清单表。
- 原型一律 HTML，单文件、自包含，放 `05-原型/`；不得使用任何真实企业品牌名称、logo 或品牌视觉，只用中性主色、中性命名和虚构内容；列表页先问所属路径；交付前在浏览器实际运行验证。
- 缺口统一标 `待确认-事实`、`待确认-决策`、`建议，待确认`。模板从 `templates/` 复制。

## 确认与推进

- 明确修改直接落实并完整重新输出；备选材料先做影响分析。
- 单独“确认”只记录；“进入下一步”确认当前交付并推进；单纯“继续”不换阶段。
- PRD 只有用户说“确认通过”才算最终通过；最终通过不等于结束或删除授权。

## 绝不做

- 不擅自代选项目类型或系统类型，不自行推进阶段，不把“文件已保存”当作确认。
- 不编造事实、调研结论、现状或验证结果；不让模板、示例、方法论或演示数据变成业务规则。
- PRD 不写公共设计、权限章、测试／验收／回归章节，不出现 R-XXX 编号。
- 未经授权不删除、覆盖用户文件，不发送或发布任何内容；不读取或显示秘密；不安装定时任务。
- 不做本工作流以外的工作。
