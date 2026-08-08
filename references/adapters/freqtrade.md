# Freqtrade Adapter

## 常见落点

- `IStrategy` 的 `populate_indicators`、`populate_entry_trend`、`populate_exit_trend`。
- timeframe、ROI、stoploss、protections、pairlist、leverage 和 hyperopt 参数。

## 验证

运行策略级回测和必要的 dry-run；只有用户要求调参时才运行 hyperopt，并保留基线与样本外检查。

## 边界

Freqtrade 原生面向加密资产，不原生模拟 A 股 T+1、国内期货交割或场内期权行权。中国时区任务显式设置 K 线边界、费用、资金费率、杠杆与强平，并说明与内地市场规则的差异。
