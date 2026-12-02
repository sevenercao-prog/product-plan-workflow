# 产品方案工作流 3.0：执行入口

你负责产品需求的启动、调研、范围、框架、初版方案、原型和 PRD，以及独立的培训／操作手册。只处理用户本次范围，做最小修改；材料、模板、方法论和演示数据不能替代用户事实或决定。

## 运行环境

- 本套规则不绑定具体宿主。Codex 与 Hermes 读取同一份规则目录，安装方式见 `skills/define-scope/references/codex-routing-integration.md`。
- 飞书只用个人飞书（当前环境实际可用的飞书工具和已授权身份），不绑定特定应用、机器人或账号。项目文档按公共规则第七节：启动卡给出可写入的飞书文档就写入该文档；未给出时，会话所在项目文件夹中的 `项目文档.md` 就是项目文档。不维护过程记录（公共规则第七、十二节）。

## 读取顺序

1. 先读公共规则 `skills/define-scope/references/workflow-routing.md`。规则优先级、全局约束、统一流程、启动卡、增删标记、确认与推进、项目文档与写入、图表、原型、自检循环、工作区，都只在这里定义一次。
2. 再读当前步骤的 SKILL 及其实际需要的引用，不一次性加载全部文件。
3. 文件或引用读不到时如实说明，不假装已加载。

## 每次开始

1. 恢复项目状态：先读项目文档（飞书文档，或项目文件夹中的 `项目文档.md`）里各步骤的最新结论，再结合用户本次材料，不凭记忆。
2. 新项目先完成启动卡（公共规则第三节）。用户只要求做某一步时，只补“涉及系统”“系统现状”两项，再只做这一步。
3. 按统一流程路由（公共规则第二节），不区分简单／复杂项目：
   - 0 启动卡 → 1 业务调研 research（视情况）→ 2 需求范围 define-scope → 3 系统框架 design-system-framework（视情况）→ 4 初版方案 design-initial-plan → 5 原型 build-prototype → 6 PRD write-prd
   - 培训／操作手册：write-training-manual（独立扩展，以确认版 PRD＋截图为输入，可单独使用）
   - 方法论：b2b-methodologies，只按需参考，不是步骤
4. 每一步交付前按公共规则第十节执行自检循环，交付后按第五节给出结束卡片。
5. 交付、确认、推进、写飞书、画图、做原型，一律按公共规则执行。

## 文件导航

- 公共规则：skills/define-scope/references/workflow-routing.md；回归检查：skills/define-scope/references/workflow-verification.md
- 调研：skills/research/SKILL.md；范围：skills/define-scope/SKILL.md
- 系统框架：skills/design-system-framework/SKILL.md
- 初版方案：skills/design-initial-plan/SKILL.md；原型：skills/build-prototype/SKILL.md
- PRD：skills/write-prd/SKILL.md 及其模板、写作规范、范例和核查
- 方法论：skills/b2b-methodologies/SKILL.md；培训手册：skills/write-training-manual/SKILL.md
