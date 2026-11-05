# 产品方案工作流（product-plan-workflow）

> 面向 B 端产品经理的 AI 协作工作流：从业务调研到 HTML 原型与 PRD，每步一份 Markdown。

作者：毛友友


一套面向 B 端产品经理的 AI 协作工作流：把一个业务需求，从业务调研一路推进到需求范围、系统框架／变化核对、初版方案、HTML 原型和 PRD，并可独立产出培训／操作手册。

仓库主要由 Markdown 技能文件、模板和示例，以及一份给 Codex 用的规则文件 `AGENTS.md` 组成，另附一个可选的 Mermaid 校验脚本。不是插件，也不是 MCP server，不依赖任何在线文档或绘图服务。

## 适用场景

- 中后台、管理系统类需求（列表、表单、弹窗、状态流转）。
- 新建系统（0-1）和存量系统优化。
- 希望 AI 按固定步骤推进、每步留下可审阅的 Markdown 文件，而不是一次性生成整份文档。

## 核心规则一览

- **入口两问**：先问“简单项目还是复杂项目”，再问“0-1 新系统还是存量优化”，写进项目记录，跨会话沿用。
- **简单**：需求范围 →（只问一次：跳过还是核对）变化核对 → 初版方案 → 原型 → PRD。
- **复杂**：业务调研（九维）→ 需求范围（As-Is／To-Be／Gap）→ 系统框架（六部分）→ 初版方案 → 原型 → PRD。
- **确认与推进**：单独确认不推进；“进入下一步”表示确认当前交付并推进；PRD 要用户说“确认通过”才算最终通过；保存文件不等于确认。
- **不编造**：缺口统一标 `待确认-事实`、`待确认-决策`、`建议，待确认`。
- **图**：一律用 Mermaid 写在 md 里；变化用 `classDef` 标红（新增／改动）、标灰虚线（删除），并配变化清单表。
- **原型**：一律 HTML，单文件、自包含。

## 快速开始

1. 把本仓库克隆或复制到你的工作目录（或把 `AGENTS.md` 和 `skills/` 放进你的项目仓库）。
2. 用 Codex 打开该目录，Codex 会自动读取根目录的 `AGENTS.md`。
3. 对 Codex 说：“我有一个产品需求：……”。它会先问你两个问题（简单／复杂，0-1／存量优化），然后在 `projects/<系统名-需求简称>/` 下按步骤产出文件。
4. 每一步看完文件后，回复“确认”（只记录）或“进入下一步”（确认并推进），或直接提出修改。
5. 其他支持 Agent Skills 的工具也可以直接读取 `skills/*/SKILL.md`；入口是 `skills/product-plan-workflow/SKILL.md`。

## 在 Codex 中的用法

- 规则入口：`AGENTS.md` → `skills/product-plan-workflow/SKILL.md` → `skills/product-plan-workflow/references/entry.md` → 公共规则 `skills/define-scope/references/workflow-routing.md`。
- 单独做某一步：直接说“帮我写 PRD”“只做变化核对”，Codex 会先补齐两问，再只做这一步。
- 续接项目：说出项目目录名，Codex 从 `00-项目记录.md` 恢复状态。

## 目录说明

```text
.
├── README.md                 本说明
├── AGENTS.md                 Codex 规则：入口、路由、产出约定、绝不做
├── workflow.md               流程速览（给人看）
├── KNOWN-LIMITATIONS.md      已知限制
├── LICENSE                   MIT 许可证
├── package.json              校验脚本的依赖声明（mermaid、jsdom）
├── scripts/
│   └── validate_mermaid.mjs  Mermaid 语法校验脚本
├── skills/                   各技能（SKILL.md + references/）
│   ├── product-plan-workflow/      总入口与执行入口
│   ├── research/                   业务调研（复杂）
│   ├── define-scope/               需求范围；公共规则与回归检查在其 references/
│   ├── design-system-framework/    系统框架／变化核对；Mermaid 变化标记约定
│   ├── design-initial-plan/        初版方案
│   ├── build-prototype/            HTML 原型
│   ├── write-prd/                  PRD
│   ├── b2b-methodologies/          B 端方法论参考（非阶段）
│   └── write-training-manual/      培训／操作手册（独立扩展）
├── templates/                各步骤 md 模板和 HTML 原型模板
└── examples/                 虚构示例项目
```

## 项目产出约定

每个项目一个目录 `projects/<系统名-需求简称>/`：

| 文件 | 步骤 | 适用 |
| --- | --- | --- |
| `00-项目记录.md` | 项目状态、确认记录、证据 | 全部 |
| `01-业务调研.md` | 业务调研 | 复杂 |
| `02-需求范围.md` | 需求范围 | 全部 |
| `03-变化核对.md` | 变化核对 | 简单（需要时） |
| `03-系统框架.md` | 系统框架 | 复杂 |
| `04-初版方案.md` | 初版方案 | 全部 |
| `05-原型/index.html` | HTML 原型 | 全部 |
| `06-PRD.md` | PRD | 全部 |
| `培训手册.md` | 培训／操作手册 | 按需 |

同一步骤再次输出时替换整个文件内容，不追加。正式文档不标版本、状态、日期和来源，这些只记在 `00-项目记录.md`。

## Mermaid 校验

需要 Node.js 18 及以上。

```bash
npm install                      # 安装公开 npm 包 mermaid 和 jsdom
node scripts/validate_mermaid.mjs templates/03-系统框架.md
node scripts/validate_mermaid.mjs --require erDiagram,stateDiagram-v2 projects/<项目>/03-系统框架.md
```

- 退出码 0：至少一张图且全部解析成功；1：有图语法失败；2：无图、空图、缺少 `--require` 指定的类型、缺依赖或未闭合的代码围栏。
- 依赖装在别处时，用 `--deps <目录>` 指定包含 `node_modules` 的目录。

## 许可证

MIT，作者毛友友，见 [LICENSE](LICENSE)。
