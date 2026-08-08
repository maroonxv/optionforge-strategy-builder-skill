---
name: quant-strategy-builder
description: 手动编排中国市场量化策略设计、标的实现与验证的组合入口。
---

# 量化策略组合路由器

把一次任务收敛为一份共享策略规格，并只加载完成该任务所需的专项 skill。默认采用中国市场约束；任务明确指向其他市场时，记录差异后使用兼容分支。

## 入口门

仅在用户显式调用 `$quant-strategy-builder` 时执行。处理策略设计、代码实现、框架迁移或验证；不执行券商账户操作、真实资金分配、收益承诺或合规判断。

先读取 [`../../references/strategy-spec.md`](../../references/strategy-spec.md)，创建并持续更新一份策略规格。规格可以保留在当前上下文；仅在用户要求或仓库已有约定时写入文件。

## 阶段一：消除高影响缺口

从仓库和任务中查明市场、交易所、标的、数据、时间粒度、允许的验证方式、风险边界和验收证据。只对会改变设计或实现路径的缺口提问，并逐项确认。低影响缺口采用保守默认值，在规格中标为“假设”。

完成条件：策略规格的“任务边界”和“高影响决策”无未处理项。

## 阶段二：选择最小风格组合

按主要收益假设读取一个主风格；只有复合策略确有第二套独立信号机制时，才读取第二个并标明主次：

| 风格 | 专项 skill |
| --- | --- |
| 趋势、突破、时间序列动量 | [`../design-trend-momentum-strategy/SKILL.md`](../design-trend-momentum-strategy/SKILL.md) |
| 反转、区间回归、网格 | [`../design-mean-reversion-strategy/SKILL.md`](../design-mean-reversion-strategy/SKILL.md) |
| 横截面因子、排序、行业或 ETF 轮动 | [`../design-factor-rotation-strategy/SKILL.md`](../design-factor-rotation-strategy/SKILL.md) |
| 配对、价差、基差、统计套利 | [`../design-relative-value-strategy/SKILL.md`](../design-relative-value-strategy/SKILL.md) |
| 波动率、Greeks、期权收益结构 | [`../design-volatility-options-strategy/SKILL.md`](../design-volatility-options-strategy/SKILL.md) |

完成条件：每个选中风格都已写明假设、信号、状态转换、失效条件和反证测试。

## 阶段三：选择标的实现

按实际交易腿读取一个或多个实现 skill：

| 标的 | 专项 skill |
| --- | --- |
| A 股或 ETF | [`../implement-cn-equity-etf-strategy/SKILL.md`](../implement-cn-equity-etf-strategy/SKILL.md) |
| 国内期货 | [`../implement-cn-futures-strategy/SKILL.md`](../implement-cn-futures-strategy/SKILL.md) |
| 场内期权 | [`../implement-listed-options-strategy/SKILL.md`](../implement-listed-options-strategy/SKILL.md) |

多资产策略组合多个实现 skill，不创建“风格 × 标的 × 框架”的交叉 skill。框架检测和最小代码改动由选中的标的实现 skill 完成。

完成条件：所有交易腿的市场制度、数据语义、订单生命周期和代码落点均已进入策略规格。

## 阶段四：验证与交付

始终读取并执行 [`../verify-quant-strategy/SKILL.md`](../verify-quant-strategy/SKILL.md)。设计类任务验证规格完整性；实现类任务再验证测试、回测、框架启动和市场约束。

验证失败、无法运行或证据不足时继续交付，但必须把结果标为“未证实”或“验证失败”，列出失败证据、影响和下一步；不得把它表述为通过。

完成条件：交付明确列出所选 skills、框架、数据与市场假设、改动文件、已运行证据、未运行检查和残余风险。
