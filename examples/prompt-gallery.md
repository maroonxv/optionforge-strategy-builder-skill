# 提示词图库

默认先显式调用主路由器。Codex 使用 `$quant-strategy-builder`；Claude Code 将同一任务交给 `/quant-strategy-builder:quant-strategy-builder`。

## 趋势与动量

- `使用 $quant-strategy-builder，在 vn.py 中实现螺纹钢趋势跟随策略，明确突破信号、日夜盘、主力换月、保证金、手续费和趋势失效测试。`
- `使用 $quant-strategy-builder，把这个 ETF 突破研究脚本迁移到 RQAlpha，保留无前视信号并补充 T+1、整手和成本后回测。`

## 均值回归

- `使用 $quant-strategy-builder，把沪深300成分股均值回归想法收敛成可测试规格，定义 z-score、半衰期、退出、单边失效和历史成分。`
- `使用 $quant-strategy-builder，为这个 qteasy ETF 网格策略补齐区间失效、T+1、交易批量、费用和样本外验证。`

## 因子与轮动

- `使用 $quant-strategy-builder，在 RQAlpha 中实现 A 股质量加动量双因子策略，处理披露时点、历史 universe、中性化、换手和 analyser 证据。`
- `使用 $quant-strategy-builder，设计行业 ETF 轮动策略，明确排序、缓冲区、调仓频率、并列值和市场状态分层。`

## 相对价值与套利

- `使用 $quant-strategy-builder，设计 ETF 与股指期货基差策略，定义对冲比、换月、保证金、腿风险、同步成交和净成本后反证。`
- `使用 $quant-strategy-builder，在 TqSdk 中实现商品跨期价差策略，处理日夜盘、平今、交割月、部分成交和关系断裂。`

## 波动率与期权结构

- `使用 $quant-strategy-builder，为 50ETF 期权设计备兑策略，明确到期和行权价筛选、Greeks、移仓、指派、保证金和尾部情景。`
- `使用 $quant-strategy-builder，在 OptionForge 中实现 ETF 期权波动率结构，保持可编辑边界并报告 validate、focus test 和 backtest 证据。`

## 框架迁移与验证

- `使用 $quant-strategy-builder，把这个 Backtrader A 股择时策略迁移到 LEAN，对齐信号、费用、T+1、自定义交易日历和基准产物。`
- `使用 $quant-strategy-builder，只验证这个策略，不改逻辑；检查前视、幸存者偏差、费用滑点、市场约束和未证实结论。`

## 直接调用专项 skill

高级用户可绕过路由器调用单一专项 skill，例如：

- `使用 $design-factor-rotation-strategy 审查这份因子规格的历史成分与反证。`
- `使用 $implement-cn-futures-strategy 把既有策略规格映射到当前 TqSdk 仓库。`
- `使用 $verify-quant-strategy 为这次阈值改动选择最低成本的可信证据。`
