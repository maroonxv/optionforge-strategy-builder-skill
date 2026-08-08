# LEAN Adapter

## 常见落点

- `QCAlgorithm.Initialize`、`OnData`、scheduler 与辅助模块。
- Universe、Alpha、Portfolio Construction、Risk 和 Execution 模型。
- 项目参数、fill、fee、slippage、warm-up 与 benchmark 配置。

## 验证

运行聚焦回测；对脱离 `QCAlgorithm` 的纯逻辑做确定性测试；检查 OrderEvent、Insight、PortfolioTarget 与基准差异。

## 中国市场边界

自定义数据必须显式设置 `Asia/Shanghai`、交易时段、整手、T+1、涨跌停、合约乘数、换月、保证金和行权。交付时区分 LEAN 原生行为与自定义模拟。
