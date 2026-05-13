# Pine Drama OKR 页面规范

## 核心原则（必须遵守）

**本SKILL的关键点：生成看板时必须动态加载数据集的数据，而不是静态读取！**

- 所有数据必须通过 Aeolus 数据集动态查询和加载
- 不能将查询结果硬编码或静态填充到页面中
- 筛选器变更时必须触发动态数据重新查询
- 页面必须与数据集保持实时联动

## 页面结构

从上到下包含：
1. 看板说明区域（可选）
2. 筛选器区域（可选）
3. 时间进度条（Quarter to Date%、Year to Date%）
4. tab 区域
5. tab 内表格主体
6. 页尾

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

## 计算规则

### Quarter OKR Completion Rate
```
(Current Period - End of Last Quarter) / (Quarter OKR - End of Last Quarter)
```
- < Quarter to Date%：红色方案，文案 `Below Expectation`
- ≥ Quarter to Date%：绿色方案，文案 `Meet Expectation`

### Annual OKR Completion Rate
```
(Current Period - End of Last Quarter) / (Annual OKR - End of Last Quarter)
```
- < Quarter to Date%：红色方案，文案 `Below Expectation`
- ≥ Quarter to Date%：绿色方案，文案 `Meet Expectation`

### Growth Rate
```
Current Period / Observe Period
```
- 正向（增长）：绿色
- 负向（下降）：红色

## 数据查询规则

### End of Last Quarter
- 查询分区：上季度最后 7 天
- 计算日均值

### Current Period
- 查询分区：最近有数 7 天
- 计算日均值
- hover 时展示数据日期

### Observe Period
- 查询分区：最近有数 14 天至最近有数 7 天
- 计算日均值
- hover 时展示数据日期

### Weekly Trend
- 查询分区：最近有数 3 个月至最近有数 1 天
- 计算日均值
- 展示为 mini 趋势图

## 配置说明

### 模板文件
- 使用主模板：template/dashboard.html（主看板页面）
- 使用辅助模板：template/edit-targets.html（目标编辑页面）
- 严格按照模板生成，复用模板代码
- **重要提醒**：禁止读取当前app_id=1233项目空间中的类似看板，严格按照skill流程执行

### 数据集
- OKR 数据集：短剧独立端核心消费指标
- 链接：https://aeolus-va.tiktok-row.net/pages/dataManage/detail/3012762?appId=1233&inline=false

### 源文件
- 地址：https://bytedance.larkoffice.com/wiki/CNLMwAXZUieoJckZohxcTadTnXf?sheet=EYXOV4
- Sheet：pine-drama-test-v1
- 读取范围：A-N列
- 第 10-12 行置空处理

### 空值处理
- 空值或 `-` 按实际获取情况展示
- 未获取内容统一展示为 `-`

### 数据处理脚本

为解决飞书表格读取问题，新增数据处理脚本：

- **脚本文件**：`scripts/process_feishu_table.py`
- **功能**：将飞书表格数据转换为结构化JSON格式
- **处理规则**：自动跳过第10-12行（置空处理）

## 用户确认机制

### 必须完成的自检步骤
1. **自检步骤1**：读取提供的飞书表格（必须完成）
2. **自检步骤1.5**：使用脚本处理数据，转换为JSON格式（必须完成）
3. **自检步骤2**：读取和复用页面模版（必须完成）

### 其他确认项
1. 数据查询结果确认：查询后输出逻辑和结果，等待用户逐条确认
2. 看板说明确认：默认填充后要求确认是否更新并提供文案
3. 页尾信息确认：添加后要求确认是否更新
4. 看板空间确认：创建前确认 app_id=1233 目录是否正确
5. 看板名称确认：创建后要求确认是否更新名称
6. 看板样式确认：确认样式是否符合要求

**执行原则**：除以上确认点外，其余操作均按默认执行。

## 筛选器配置

1. Current Period 筛选：对应 `p_date` 字段，更新时重新计算完成率
2. Observe Period 筛选：对应 `p_date` 字段，更新时重新计算增长率

## 页面交互与样式

- Key Metrics 列固定左侧，高对比底色展示
- 第三子列悬停展示 description，点击跳转查询链接
- End of Last Quarter / Current Period / Observe Period 的日期写在表头处
- Weekly Trend 使用统一的小趋势图容器
- 查询过程为基于数据集的动态加载查询

## 交互功能检查（必须完成）

创建页面后必须检查以下交互功能是否正常工作，具体参考模板文件：

1. **语言切换功能**：中英文切换按钮正常工作，页面内容正确更新
2. **Current Period 筛选器**：点击可以打开日期选择器，可以选择日期范围，点击"应用"后筛选生效
3. **Observe Period 筛选器**：点击可以打开日期选择器，可以选择日期范围，点击"应用"后筛选生效
4. **通知卡片展开/收起**：点击通知卡片的展开/收起按钮正常工作
5. **趋势详情展开**：点击趋势详情展开按钮正常触发
6. **下载导出功能**：点击下载按钮可以正常导出XLSX文件
7. **日期选择器交互**：
   - 日期预设按钮（如"最近7天"、"最近30天"等）正常工作
   - 日历导航按钮（上一个/下一个月）正常工作
   - 日期选择和范围选择正常工作
   - "应用"和"取消"按钮正常工作
   - 点击页面其他区域可以关闭日期选择器
