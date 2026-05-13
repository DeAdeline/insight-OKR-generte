
---
name: pine-drama-okr-dashboard
description: 生成 Pine Drama（短剧/Drama 独立端）业务的 OKR 仪表盘/看板。**用**：用户 query 同时满足 (a) 包含「Pine Drama / 短剧 / Drama 独立端 之一，且 (b) 意图是「创建/生成/搭建」一个标准化 OKR 看板（含季度/年度 OKR 完成率、Growth Rate、Weekly Trend 等结构化列）时启用。**不用**：仅查询单个 Pine Drama 指标数值；非短剧业务的 OKR；通用 dashboard；基于已有看板做修改的需求；只读不建。**硬约束**：必须新建看板与图表，禁止复用或修改 app_id=1233 内的已有看板/图表。
version: 1.1
last_updated: 2026-05-13
---

# Pine Drama OKR Dashboard

## 0. 元信息

- **适用业务**：Pine Drama / 短剧 / Drama 独立端
- **目标空间**：`app_id=1233`
- **官方模板空间**：`appId=1003316`（仅作模板源，不属于业务空间）

## 1. 核心原则（最高优先级）

### 1.1 新建强约束
- **新建要求**：看板和图表组件必须全新创建
- **允许操作**：fork `appId=1003316` 的官方模板页面作为初始骨架
- **禁止操作**：复制、复用、修改 `app_id=1233` 内任何已存在的看板/图表元素
- **交付要求**：提供可访问链接，并说明模板部分和新增的动态能力

### 1.2 UI 与数据约束
- **UI 复用**：严格保持模板结构、样式、交互位置、文案风格，禁止自行修改
- **数据动态化**：静态演示数据必须替换为 Aeolus 数据集动态驱动
- **允许增强**：可在底层增加数据查询、计算逻辑、事件通信、状态管理
- **冲突处理**：优先保证模板 UI 不变，数据动态化
- **效果目标**："看起来还是原模板，但数据是实时/动态的"

### 1.3 动态加载规则
- 页面禁止出现硬编码数值，所有数据列必须绑定数据集动态加载
- 筛选器变更必须触发对应数据列重新查询
- 页面与数据集保持实时联动，刷新即可获取最新值

### 1.4 默认执行原则
- 除 §8 列出的确认节点外，其余环节按默认流程直接执行，不额外询问
- 用户显式说明「全自动」「跳过确认」时，仅在最终交付前确认一次（§8.2）

## 2. 配置

### 2.1 模板

| 项 | 值 |
|---|---|
| 模板页面链接 | https://aeolus-va.tiktok-row.net/aeolus/pages/dashboard/712206?appId=1003316&sheetId=977427 |
| 主模板（React） | `template/App.tsx` + `template/main.tsx` + `template/components/` + `template/styles/` |
| 静态预览参考 | `template/original.html`（仅供查看 UI 结构，不作为构建产物） |
| 创建方式 | 直接 fork 模板页面 → 在 `app_id=1233` 下另存为新看板 |

> 严格按模板生成；仅配置数据绑定与必要文案，不得增删功能或修改结构。

### 2.2 数据来源

| 项 | 值 |
|---|---|
| 源表格 | [insight-OKR-data](https://bytedance.larkoffice.com/wiki/CNLMwAXZUieoJckZohxcTadTnXf?sheet=EYXOV4) |
| Sheet | `pine-drama-test-v1`（A–P 列；A–N 主字段，O=description，P=query_link） |
| 处理后数据 | `data/insight-OKR-processed.json`（已跳过第 10–12 行，共 12 个指标） |
| 数据集 | 短剧独立端核心消费指标 — https://aeolus-va.tiktok-row.net/pages/dataManage/detail/3012762?appId=1233&inline=false |
| 跳过行 | 第 10–12 行（置空，无需查询） |

### 2.3 数据处理脚本

- 脚本：`scripts/process_feishu_table.py`
- 支持格式：JSON / CSV / Excel
- 调用：`python3 scripts/process_feishu_table.py --input data.xlsx --output processed.json --sheet pine-drama-test-v1 --verbose`

输出 schema：

```json
{
  "metadata": {"source": "...", "sheet_name": "pine-drama-test-v1", "total_rows": 0},
  "metrics": [
    {
      "row_number": 0,
      "key_metrics": {"col_a": "", "col_b": "", "col_c": ""},
      "quarter_okr": "", "annual_okr": "",
      "description": "", "query_link": ""
    }
  ]
}
```

### 2.4 读取失败处理

- 飞书表格无法直接读取时，**禁止编造数据**；要求用户提供 Excel / CSV / JSON 导出文件后继续。

## 3. 通用规则

### 3.1 空值

- 空值或 `–` 按实际展示；任何未获取到的内容统一展示为 `–`。

### 3.2 颜色规则（统一表）

| 场景 | 条件 | 颜色 |
|---|---|---|
| Quarter / Annual OKR Completion Rate | < Quarter to Date% | 红 |
| Quarter / Annual OKR Completion Rate | ≥ Quarter to Date% | 绿 |
| Growth Rate | 正向 | 绿 |
| Growth Rate | 负向 | 红 |

### 3.3 公式边界

- **分母为 0**：完成率展示为 `–`，不展示为 `∞` 或 `0%`。
- **负向指标**（数值越低越好）：完成率公式同向取反，由 query_link 中口径标注决定；未标注时按正向处理并在 §8 提示用户确认。
- **单位口径**：以数据集字段为准；脚本与页面不做单位换算。

### 3.4 指标口径

- 直接查询给定数据集，无需检索其它知识库或指标口径文档。
- 若同一字段在数据集中存在多种聚合方式，按 query_link 给出的口径执行；仍无法判定时**向用户确认**，禁止自行推断。

## 4. 数据列规则

### 4.1 Key Metrics（A–C 列）
读取 A、B、C 三列，分别填充三个子列；第三子列：悬停展示 O 列 description，点击跳转 P 列 query_link。

### 4.2 End of Last Quarter
查询上季度最后 7 天数据 → 计算日均值。**输出查询逻辑 + 结果，逐条要求用户确认**。

### 4.3 Quarter OKR
直接读取表格数据，按格式自适应展示。

### 4.4 Current Period
查询最近有数 7 天数据 → 计算日均值；hover 展示数据日期。**逐条要求用户确认**。

### 4.5 Quarter OKR Completion Rate
公式：`(Current Period − End of Last Quarter) / (Quarter OKR − End of Last Quarter)`
颜色：见 §3.2；边界：见 §3.3。

### 4.6 Observe Period
查询最近有数 14 天至最近有数 7 天数据 → 计算日均值；hover 展示数据日期。**逐条要求用户确认**。

### 4.7 Growth Rate
公式：`Current Period / Observe Period`
颜色：见 §3.2；边界：见 §3.3。

### 4.8 Annual OKR（含 2026/2027/2028 三列）

| 子列 | 来源 |
|---|---|
| Annual OKR（当年） | 表格当年列 |
| Annual OKR 2027 | 表格 2027 列 |
| Annual OKR 2028 | 表格 2028 列 |

直接读取表格数据，按格式自适应展示。

### 4.9 Annual OKR Completion Rate
公式：`(Current Period − End of Last Quarter) / (Annual OKR − End of Last Quarter)`
颜色与边界同 §4.5。

### 4.10 Weekly Trend
查询最近有数 3 个月至最近有数 1 天数据 → 日均值；展示为 mini 趋势图。

## 5. 看板配置

| 配置项 | 默认值 | 用户确认 |
|---|---|---|
| 看板名称 | `Pine Drama OKR Dashboard` | 需确认（§8） |
| 目标空间 | `app_id=1233` | 需确认（§8） |
| 创建方式 | fork §2.1 模板 → 新建看板 | 无需（按 §1.1） |
| 图表组件 | 全部全新创建 | 无需（按 §1.1） |

## 6. 筛选器

| 筛选器 | 字段 | 触发更新 |
|---|---|---|
| Current Period | `p_date` | 重查 → 刷新 Current Period / Quarter OKR Completion Rate / Annual OKR Completion Rate |
| Observe Period | `p_date` | 重查 → 刷新 Observe Period / Growth Rate |

## 7. 实施流程

1. **Fork 模板**：访问 §2.1 模板链接，fork 到 `app_id=1233` 新建看板。
2. **数据准备**：加载 `data/insight-OKR-processed.json`，识别需查询的指标行。
3. **数据查询**：按 §4.2 / §4.4 / §4.6 规则查询数据集。
4. **逐条确认**：每条查询输出"一句话查询逻辑 + 结果"→ 用户确认。
5. **计算与上色**：执行 §4.5 / §4.7 / §4.9 公式，应用 §3.2 颜色。
6. **绑定数据集**：所有列配置 Aeolus 动态数据源映射，禁止填静态值。
7. **筛选器接线**：按 §6 配置触发关系。
8. **文案与样式**：默认填充看板说明区与页尾信息 → §8 用户确认。
9. **质量检查**：执行 §10 清单。
10. **交付**：返回风神看板链接。

## 8. 用户确认节点

### 8.1 标准模式（默认）

| 节点 | 时机 |
|---|---|
| 数据查询结果 | End of Last Quarter / Current Period / Observe Period 后逐条 |
| 看板说明文案 | 文案默认生成后 |
| 页尾信息 | 文案默认生成后 |
| 看板空间（`app_id=1233`） | 创建前 |
| 看板名称 | 创建前 |
| 看板样式 | 交付前 |

### 8.2 全自动模式
- 触发：用户在 query 中显式说明「全自动」「跳过确认」「一键生成」等。
- 行为：跳过 §8.1 中所有节点，仅在最终交付前一次性确认（含数据、文案、空间、名称、样式）。

## 9. 异常处理

| 异常 | 处理 |
|---|---|
| 飞书表格读取失败 | 不编造；要求用户提供导出文件 |
| Aeolus API 查询失败 | 重试 ≤ 3 次；仍失败则在该列展示 `–` 并提示用户 |
| 数据集中某指标无数据 | 对应列展示 `–`，记录到交付报告 |
| 指标口径有歧义 | 向用户确认（§3.4） |
| 用户在确认节点否决 | 仅回滚该节点，不重做整流程；用户提供新输入后继续 |
| 模板 fork 失败 | 报错并停止；不尝试用其它已有看板替代 |

## 10. 质量检查清单

### 10.1 新建强约束（首要，必校验）

- [ ] 看板为全新创建（非 `app_id=1233` 既有看板修改） — **校验**：看板创建时间 ≥ 本次会话开始时间
- [ ] 所有图表组件为全新创建 — **校验**：每个 chartId 在 `app_id=1233` 内不存在历史记录
- [ ] 仅 fork 了 `appId=1003316` 模板，未引用 `app_id=1233` 已有元素

### 10.2 动态加载（核心，必校验）

- [ ] 页面源码无硬编码数值 — **校验**：扫描页面 JSON 配置，数据列字段无 number literal
- [ ] 12 列数据全部绑定 Aeolus 数据集 — **校验**：每列对应 `dataSourceId` 非空
- [ ] Current Period 筛选器变更触发 §4.5 / §4.9 重查
- [ ] Observe Period 筛选器变更触发 §4.7 重查
- [ ] 页面与数据集实时联动，刷新可见最新值

### 10.3 数据完整性

- [ ] 12 个指标全覆盖（已跳过第 10–12 行）
- [ ] 空值统一展示为 `–`
- [ ] 计算公式与 §4.5 / §4.7 / §4.9 一致
- [ ] 颜色规则与 §3.2 一致
- [ ] 公式边界（分母 0、负向指标）与 §3.3 一致

### 10.4 页面结构

- [ ] 严格按模板生成，未增删功能模块
- [ ] 表头顺序与 §4 一致
- [ ] Key Metrics 子列悬停 description / 点击跳转 query_link 正常
- [ ] 看板说明、页尾信息已确认

### 10.5 交互功能

- [ ] 中英文切换正常
- [ ] Current / Observe Period 日期选择器全功能正常（预设、月份导航、范围、应用/取消、点击外部关闭）
- [ ] 通知卡片展开/收起正常
- [ ] 趋势详情展开正常
- [ ] 下载导出正常
- [ ] 联动指标更新正常
- [ ] Weekly Trend 趋势图展示正常

## 11. 交付物

- **必交付**：风神看板链接（位于 `app_id=1233`）
- **附带**：本次查询日期范围、未取到数据的指标清单（如有）
