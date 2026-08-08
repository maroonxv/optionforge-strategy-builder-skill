# RQAlpha Adapter

## 常见落点

- `init`、`before_trading`、`handle_bar`、`after_trading` 和 scheduler 回调。
- `__config__` 及 `sys_accounts`、`sys_risk`、`sys_scheduler`、`sys_analyser` 配置。
- 股票或期货账户逻辑、费用滑点、分析器与产物导出。

## 验证

用最短可证明区间运行 `rqalpha run`；检查 analyser、成交、持仓和风险输出；纯信号函数使用确定性测试。

## 边界

策略行为与 mod/account 配置同步修改；明确股票和期货账户模型；验证 scheduler 时点、调仓节奏和下单风险检查。
