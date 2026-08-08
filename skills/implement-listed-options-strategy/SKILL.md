---
name: implement-listed-options-strategy
description: 将策略规格映射到场内期权链、合约筛选、保证金、行权和多腿执行。
---

# 实现场内期权策略

读取 [`../../references/strategy-spec.md`](../../references/strategy-spec.md) 和 [`../../references/framework-routing.md`](../../references/framework-routing.md)。检测框架后只读取一个匹配 adapter。

1. 确认交易所、标的、期权品种、合约单位、到期梯度、行权方式、交割方式和数据快照语义。
2. 把行权价与到期筛选、报价可得性、保证金、涨跌停、行权/指派和标的对冲写入策略规格。
3. 多腿策略定义下单顺序、组合或逐腿成交、部分成交、撤单、腿风险和到期迁移。
4. 读取策略、配置、测试和任务文档，优先现有期权链、定价、Greeks 和订单抽象完成最小改动。
5. 补充合约筛选、收益结构、Greeks、到期或指派路径的最小测试，并记录可运行命令。

完成条件：每条期权腿均有可重建的合约选择、订单生命周期、到期处理和对冲关系，代码落点与验证入口已记录。
