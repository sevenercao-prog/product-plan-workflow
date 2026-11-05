# Mermaid 变化标记约定（变化核对与存量优化）

用于简单项目的变化核对，以及存量优化中所有需要表达“现状 → 变化”的图。目标：不依赖任何在线绘图工具，只用 Markdown 里的 Mermaid 代码块，就能让人一眼看出新增、改动和删除，并能逐项核对。

## 一、每张变化图的组成

1. **现状图**（可选）：已核实的原图；用户已提供可定位的现状图时，可只写引用位置，不重复粘贴。
2. **变化后图**（必有）：在现状图基础上调整，未变的节点、关系、状态和语义保持原样；新增、改动、删除按下文标记。
3. **图例**：在图下方用一行文字说明“红色＝新增，橙红虚边＝改动，灰色虚线＝删除”。
4. **变化清单表**（必有）：

| 编号 | 变化点 | 类型 | 影响 | 待确认 |
| --- | --- | --- | --- | --- |
| C01 | {节点／关系／状态名} | 新增／改动／删除 | {受影响的流程、对象、页面} | {无，或 `待确认-事实`／`待确认-决策`／`建议，待确认`} |

图和表必须一一对应：图上每个标记都在表里有一行，表里每一行都能在图上找到。

## 二、标记规则

| 类型 | 节点写法 | 连线写法 |
| --- | --- | --- |
| 新增 | `class 节点 added`（红色描边、浅红底） | 用 `linkStyle 序号 stroke:#F56C6C,stroke-width:2px` 标红 |
| 改动 | `class 节点 changed`（红色描边、虚线边框） | 同新增，必要时在连线文字后加“（改）” |
| 删除 | 保留原节点，`class 节点 removed`（灰色、虚线、删除线文字） | 改为虚线 `-.->`，并用 `linkStyle` 标灰 |
| 未变 | 不加 class | 不加样式 |

推荐统一的 `classDef`（复制到每张图末尾）：

```text
classDef added fill:#FEF0F0,stroke:#F56C6C,stroke-width:2px,color:#303133
classDef changed fill:#FFFFFF,stroke:#F56C6C,stroke-width:2px,stroke-dasharray:4 2,color:#303133
classDef removed fill:#F5F7FA,stroke:#C0C4CC,stroke-dasharray:5 5,color:#909399,text-decoration:line-through
```

补充约定：

- 替换＝删除旧节点（removed）＋新增新节点（added），两者都留在图上。
- 节点 ID 保持现状图中的编号（B01、S01 等），新增节点续编，不重排旧编号。
- `linkStyle` 的序号按连线在代码中出现的顺序从 0 开始计数；改图后要复核序号。
- 某些渲染环境不支持 `text-decoration`，删除节点在文字后再加“（删）”，保证纯文本也能读出。

## 三、按图类型

- **流程图／泳道图**（`flowchart`，泳道用 `subgraph`）：完整支持上述 class 和 linkStyle。
- **状态机**（`stateDiagram-v2`）：支持 `classDef` 和 `class 状态ID added`（状态用 `state "中文名" as 英文ID` 声明，`classDef` 写在 `class` 之前）；转换连线不支持单独着色时，在转换文字后加“（新增）／（改）／（删）”。
- **实体关系图**（`erDiagram`）：多数渲染器不支持对实体着色。新增实体在名称后加后缀（如 `维修工单_新增`）、删除实体加 `_删除`，关系标签后加“（新增）”等，并在代码中用 `%%` 注释说明；变化清单表为准。
- 其他图类型同理：能用 class 就用 class，不能时用文字后缀加注释，并在交付说明中写明限制。

## 四、示例（流程图）

```mermaid
flowchart LR
  subgraph 申请人
    B01[提交报修]
  end
  subgraph 管理员
    B02[人工派单]
    B05[自动派单]
    B03[确认完成]
  end
  subgraph 维修人员
    B04[处理维修]
  end
  B01 -.-> B02
  B01 --> B05
  B05 --> B04
  B02 -.-> B04
  B04 --> B03
  class B05 added
  class B02 removed
  class B03 changed
  linkStyle 0 stroke:#C0C4CC,stroke-dasharray:5 5
  linkStyle 1 stroke:#F56C6C,stroke-width:2px
  linkStyle 2 stroke:#F56C6C,stroke-width:2px
  linkStyle 3 stroke:#C0C4CC,stroke-dasharray:5 5
  classDef added fill:#FEF0F0,stroke:#F56C6C,stroke-width:2px,color:#303133
  classDef changed fill:#FFFFFF,stroke:#F56C6C,stroke-width:2px,stroke-dasharray:4 2,color:#303133
  classDef removed fill:#F5F7FA,stroke:#C0C4CC,stroke-dasharray:5 5,color:#909399
```

图例：红色＝新增，红色虚边＝改动，灰色虚线＝删除。

| 编号 | 变化点 | 类型 | 影响 | 待确认 |
| --- | --- | --- | --- | --- |
| C01 | B05 自动派单 | 新增 | 报修单状态“待派单”的流转；派单规则 | `待确认-决策`：自动派单规则 |
| C02 | B02 人工派单 | 删除 | 管理员派单入口 | 无 |
| C03 | B03 确认完成 | 改动 | 增加超时自动确认 | `待确认-事实`：超时时长 |

示例为虚构内容，只说明写法。

## 五、交付检查

- 变化后图通过语法校验（见 [图表校验](diagram-validation.md)）。
- 每个标记都在变化清单表中有对应行，反之亦然。
- 未变部分与现状图一致，没有被顺手重画或改名。
- 删除内容仍可辨识，没有直接从图上抹去。
