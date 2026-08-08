---
name: implement-cn-equity-etf-strategy
description: 将策略规格映射到 A 股或 ETF 的数据、交易制度、框架代码与验证入口。
---

# 实现 A 股与 ETF 策略

读取 [`../../references/strategy-spec.md`](../../references/strategy-spec.md) 和 [`../../references/framework-routing.md`](../../references/framework-routing.md)。检测框架后只读取一个匹配 adapter。

1. 确认股票或 ETF、交易所、历史 universe、数据源、复权方式和决策时点可得性。
2. 把交易日历、集合竞价、整手、T+1、停牌、ST、涨跌停和费用写入策略规格；ETF 特有规则与股票不同处必须单列。
3. 读取策略、配置、测试和任务文档，优先参数与现有扩展点，再做最小代码改动。把交易决策留在策略或领域逻辑，不放进 CLI 或报告层。
4. 补充最小的信号、订单转换或市场约束测试，并记录可运行的框架命令。

完成条件：所有 A 股/ETF 约束都能映射到明确代码或显式研究假设，改动文件与验证入口已记录在策略规格。
