# 产品方案工作流（product-plan-workflow）

> 面向 B 端产品经理的 AI 协作工作流：所有项目走同一条 0—6 步，一个项目一份项目文档。

作者：毛友友

把一个业务需求从启动卡做到需求范围、系统框架、初版方案、原型和 PRD，也可以单独写培训／操作手册。仓库由技能文件、模板、示例和给 Codex 用的 `AGENTS.md` 组成，并附一份 Mermaid 校验脚本和一份 PRD 结构校验脚本。

## 适用场景

- 中后台、管理系统类需求（列表、表单、弹窗、状态流转）。
- 系统现状为空的 0-1 新项目，以及已有系统的存量优化。0-1 还是存量，看启动卡里的系统现状有没有内容，不再单独提问。

## 流程

不问「简单还是复杂」。

| 步骤 | 名称 | 怎么走 |
| --- | --- | --- |
| 0 | 启动卡 | 新项目必做。背景、目标、涉及系统、系统现状、项目文档 |
| 1 | 业务调研 | 视情况。关键事实缺口多、需要访谈回填时才做 |
| 2 | 需求范围 | 必做。As-Is／To-Be／Gap，以及有依据的「本期不做」 |
| 3 | 系统框架 | 视情况。流程、对象、状态、关系有变化，或无法判断，或 0-1 时做 |
| 4 | 初版方案 | 必做。为画原型写清页面、字段、按钮去向和核心校验 |
| 5 | 原型 | 必做。HTML、飞书画板，或两者 |
| 6 | PRD | 必做。确认通过才算定稿 |

培训／操作手册可以不走主流程，单独根据确认版 PRD 和截图来写。

视情况的两步，由 AI 在上一步的「进入下一步」里写明「执行／跳过｜依据」。你可以直接改这个判定。

## 项目文档放哪里

这是公开模板，不强制使用某一个飞书账号或应用。

- 启动卡里给了可写入的飞书文档链接：各步写入该文档对应的一级标题。只用你当前环境里可用的飞书工具和已授权身份。
- 没有给飞书链接，或写入失败后你选择输出 Markdown：在当前会话的项目文件夹里维护一份 `项目文档.md`。各步仍是一级标题，再次修改时替换该标题下的全部内容。
- 不另写项目记录、确认记录或自检报告。项目状态就是项目文档里各步的最新结论。
- 飞书写入失败时，先只读核查失败原因，再给出三个选择：改写 `项目文档.md`、暂以对话中的结论为准、授权过期时续约后重写。不会自行反复重试，也不因此停住下一步。

原型仍然单独选择 HTML、飞书画板，或两者。图默认画在飞书画板里；画板不可用时用 Mermaid 或 PlantUML 源码兜底，并标明画板未交付。

## 快速开始

1. 克隆本仓库，用 Codex 打开。Codex 会读取根目录的 `AGENTS.md`。
2. 说：「我有一个产品需求：……」。它会先填启动卡，而不是先问项目复杂不复杂。
3. 若要把正式产出放进飞书，把可写入的文档链接写进启动卡。没有链接时，结论写在当前文件夹的 `项目文档.md`。空表见 `templates/项目文档.md`。
4. 每一步结束时，用卡片里的选项回答。选「进入下一步」才会确认当前版本并往下走；只说「确认」不会换步骤。
5. 其他支持 Agent Skills 的工具从 `skills/product-plan-workflow/SKILL.md` 进入。自定义 Agent 配置见 `agents/product-plan-agent.toml`。

单独做某一步时，直接说「只写 PRD」或「只做系统框架」。它只会补问涉及系统和系统现状，然后只做这一步。

续接时打开原来的项目文档即可，不需要项目记录文件。

## 目录

```text
.
├── README.md
├── AGENTS.md                 Codex 入口规则
├── workflow.md               给人看的流程速览
├── KNOWN-LIMITATIONS.md
├── LICENSE                   MIT
├── package.json
├── agents/
│   └── product-plan-agent.toml
├── scripts/
│   └── validate_mermaid.mjs
├── skills/
│   ├── product-plan-workflow/   总入口与执行入口
│   ├── research/                业务调研（视情况）
│   ├── define-scope/            需求范围；公共规则与回归检查
│   ├── design-system-framework/ 系统框架（视情况）
│   ├── design-initial-plan/     初版方案
│   ├── build-prototype/         HTML 与飞书画板原型
│   ├── write-prd/               PRD，含结构校验脚本
│   ├── b2b-methodologies/       方法论参考，不是步骤
│   └── write-training-manual/   培训／操作手册
├── templates/
│   ├── 项目文档.md
│   └── index.html               HTML 原型起步文件
└── examples/示例系统-报修优化/  虚构的单一项目文档示例
```

## 校验

需要 Node.js 18 及以上。

```bash
npm install
node scripts/validate_mermaid.mjs --require flowchart,stateDiagram-v2 examples/示例系统-报修优化/项目文档.md
python3 skills/write-prd/references/check_prd.py --help
```

- Mermaid 退出码 0：至少一张图且全部解析成功；1：有图语法失败；2：无图、空图、缺少 `--require` 指定的类型、缺依赖或未闭合的代码围栏。
- 依赖装在别处时，加 `--deps <含 package.json 的目录>`。
- PRD 结构脚本只检查需求标题，不检查业务对错。整份项目文档还含有其他一级标题，应先截出 PRD 再跑。

## 许可证

MIT，Copyright (c) 2026 毛友友。见 [LICENSE](LICENSE)。
