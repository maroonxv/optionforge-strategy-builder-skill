# Backtrader Adapter

## 常见落点

- `bt.Strategy` 的 `__init__`、`next`、`notify_order` 与指标辅助函数。
- sizer、analyzer、commission scheme、broker 与参数配置。

## 验证

运行带明确 analyzer 输出的小回测；测试自定义指标和订单数量；检查现金、成交和分析器摘要。

## 中国市场边界

显式说明复权、停牌、ST、整手、T+1、涨跌停、竞价、保证金、日夜盘、连续合约与换月。信号逻辑不要埋在 `next`，报告逻辑不要混入交易规则。
