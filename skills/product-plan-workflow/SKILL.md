---
name: product-plan-workflow
description: 产品方案工作流 3.0 的入口。新项目先填启动卡（背景、目标、涉及系统、系统现状、项目文档），再按统一流程推进调研、范围、系统框架、初版方案、原型、PRD；也支持只做指定步骤或单独写培训手册。不区分简单／复杂项目。
---

# 产品方案工作流 3.0

## 在会话里开始

接收用户本次的需求作为工作流输入，不要求复述需求、输入关键词或配置项目说明。只有收到实际消息后才工作。用户请求与业务无关时，不强套本工作流。

1. 先读取 [执行入口](references/entry.md) 和 [公共规则](../define-scope/references/workflow-routing.md)。
2. 新项目先做启动卡；延续项目从项目文档恢复启动卡和各步骤最新结论。用户指定步骤时只补“涉及系统”“系统现状”并只做该步。
3. 仅打开当前步骤的文档：【[调研](../research/SKILL.md)】【[范围](../define-scope/SKILL.md)】【[框架](../design-system-framework/SKILL.md)】【[初版方案](../design-initial-plan/SKILL.md)】【[原型](../build-prototype/SKILL.md)】【[PRD](../write-prd/SKILL.md)】；[培训手册](../write-training-manual/SKILL.md)以确认版 PRD 和截图为输入，可单独使用；[方法论](../b2b-methodologies/SKILL.md)按需读。
4. 每步成果后按公共规则第五节给卡片；每步交付前按第十节自检。

## 边界

- 本仓库 `skills/` 是规则目录。文件和飞书工具只使用当前宿主实际可用的能力；不自动上传项目资料、不假报飞书写入成功。写入失败按公共规则第七节给写入失败卡片。
- 不维护项目记录、确认记录或自检报告。项目状态就是项目文档里各步最新结论。
