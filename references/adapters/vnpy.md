# VeighNa / vn.py Adapter

## 常见落点

- `CtaTemplate` 的 `on_init`、`on_start`、`on_bar`、`on_tick`、`on_trade`。
- `parameters`、`variables`、`BarGenerator`、`ArrayManager` 和合约元数据。
- CTA 回测器、symbol 路由、时段过滤、手续费与滑点设置。

## 验证

运行带明确合约、时段、乘数和费用的聚焦 CTA 回测；检查委托、成交、持仓事件；把纯信号、换月和风险规则放到可脱离 GUI 的测试中。

## 边界

保留框架可序列化的状态变量；把交易逻辑与 GUI、gateway 启动分离；显式处理夜盘、最小变动价位、合约乘数和主力换月。
