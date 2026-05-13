# Pine Drama OKR Generator

专用于 Pine Drama 短剧业务的 OKR 仪表盘生成工具。

## 项目说明

本 skill 用于生成 Pine Drama 短剧业务 OKR 仪表盘，基于模板和**动态加载数据集**创建标准化 OKR 页面，包含完整的数据查询、用户确认、页面构建和交付流程。

## 核心原则（必须遵守）

**本SKILL的关键点：生成看板时必须动态加载数据集的数据，而不是静态读取！**

- 所有数据必须通过 Aeolus 数据集动态查询和加载
- 不能将查询结果硬编码或静态填充到页面中
- 筛选器变更时必须触发动态数据重新查询
- 页面必须与数据集保持实时联动

## 文件结构

```
pine-drama-okr-generate-v2.2/
├── SKILL.md              # Skill 主文件，包含完整的使用说明和流程
├── README.md             # 项目说明文档
├── template/
│   ├── dashboard.html    # 主看板页面（核心模板）
│   └── edit-targets.html # 目标编辑页面（辅助模板）
├── references/
│   ├── checklist.md      # 执行检查清单
│   └── okr-page-spec.md  # 页面规范文档
└── scripts/
    └── process_feishu_table.py  # 数据处理脚本
```

## 核心配置

### 模板文件
- **模板文件**：module.html（位于模板压缩包内）
- **作用**：定义看板的核心 HTML 结构和组件布局
- **重要提醒**：禁止读取当前app_id=1233项目空间中的类似看板，严格按照skill流程执行

### 数据来源
- **源文件**：https://bytedance.larkoffice.com/wiki/CNLMwAXZUieoJckZohxcTadTnXf?sheet=EYXOV4
- **Sheet名称**：pine-drama-test-v1
- **数据集**：短剧独立端核心消费指标（链接：https://aeolus-va.tiktok-row.net/pages/dataManage/detail/3012762?appId=1233&inline=false）

### 查询规则
- 先读取表格数据结构，直接查询给定数据集，无需检索其他知识或指标口径
- 第 10-12 行置空，无需查询处理

### 空值处理
- 空值或 `-` 按实际获取情况展示
- 未获取内容统一展示为 `-`

### 数据处理脚本

为解决飞书表格读取问题，新增数据处理脚本：

- **脚本文件**：`scripts/process_feishu_table.py`
- **功能**：将飞书表格数据转换为结构化JSON格式
- **使用方式**：`python scripts/process_feishu_table.py --input input.json --output output.json`
- **处理规则**：自动跳过第10-12行（置空处理）

## 实施流程

1. **数据准备与查询**：
   - **自检步骤1**：读取提供的飞书表格（必须完成）
   - 使用脚本处理数据，转换为JSON格式
   - 执行数据集查询，要求用户逐条确认
2. **数据确认与计算**：获取确认后执行计算公式，应用颜色规则
3. **页面构建**：
   - **自检步骤2**：读取和复用页面模版（必须完成）
   - **关键步骤**：配置各列与数据集的动态绑定关系（不直接填充静态数据）
   - 配置筛选器交互，确保筛选器变更时触发数据集动态查询
   - 添加页尾
4. **看板交付与确认**：调用风神/Aeolus创建看板，确认空间/名称/样式，交付链接
5. **交互功能检查（必须完成）**：创建后检查所有交互功能是否正常工作，具体参考模板文件

## 用户确认节点

**执行原则**：除以下确认点外，其余操作均按默认执行。

1. **数据查询结果**：查询后输出逻辑和结果，等待确认
2. **看板说明**：默认填充后要求确认是否更新
3. **页尾信息**：添加后要求确认是否更新
4. **看板空间**：创建前确认 app_id=1233 目录是否正确
5. **看板名称**：展示默认名称，询问是否更新
6. **看板样式**：确认样式是否符合要求

## 固定表头顺序

1. Key Metrics
2. End of Last Quarter
3. Quarter OKR
4. Current Period
5. Quarter OKR Completion Rate
6. Observe Period
7. Growth Rate
8. Annual OKR
9. Annual OKR Completion Rate
10. Annual OKR 2027
11. Annual OKR 2028
12. Weekly Trend

## 交付要求

- 风神看板链接
