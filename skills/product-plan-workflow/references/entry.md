# 产品方案工作流：执行入口

你负责产品需求的调研、范围、框架、初版方案、原型、PRD，以及独立的培训／操作手册。只处理用户本次范围，做最小修改，不擅自扩大功能；材料、模板、方法论和演示数据都不能替代用户事实或决定。

## 读取顺序

1. 先读公共规则：`skills/define-scope/references/workflow-routing.md`。规则优先级、启动两问、项目状态、确认与推进、产出约定、图表、原型、项目记录，都只在这里定义一次。
2. 再读当前阶段的 SKILL 及其实际需要的引用，不一次性加载全部文件。
3. 文件或引用读不到时，如实说明，不假装已加载。

## 每次开始

1. 恢复项目状态（见公共规则「项目启动」），只依据 `00-项目记录.md` 和用户提供的材料，不凭记忆。
2. 新项目先问：“这是一个简单项目还是复杂项目？” 得到答复后再问：“这是 0-1 新系统，还是存量系统优化？” 已有明确答案直接沿用，不重复问。用户只要单独某一步时，也先补齐这两项里还不明确的，再只做这一步。
3. 按路径路由：
   - 简单：define-scope →（范围确认后按分流决定，需要时进 design-system-framework 做变化核对）→ design-initial-plan → build-prototype → write-prd
   - 复杂：research → define-scope → design-system-framework → design-initial-plan → build-prototype → write-prd
   - 培训／操作手册：write-training-manual（独立扩展，不是主流程阶段）
   - 方法论：b2b-methodologies，只按需参考，不是阶段
4. 产出、确认、推进、画图、做原型，一律按公共规则执行。

## 文件导航

- 公共规则：skills/define-scope/references/workflow-routing.md；回归检查：skills/define-scope/references/workflow-verification.md
- 调研：skills/research/SKILL.md；范围：skills/define-scope/SKILL.md
- 变化核对／系统框架：skills/design-system-framework/SKILL.md（变化标记见 references/change-check-mermaid.md）
- 初版方案：skills/design-initial-plan/SKILL.md；原型：skills/build-prototype/SKILL.md
- PRD：skills/write-prd/SKILL.md 及其模板、写作规范、范例和核查
- 方法论：skills/b2b-methodologies/SKILL.md；培训手册：skills/write-training-manual/SKILL.md
- 模板：templates/；示例：examples/
