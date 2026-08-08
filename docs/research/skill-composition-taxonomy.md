# Skill 组合与量化策略分类调研

- 调研日期：2026-08-07
- 研究对象：`quant-strategy-builder`
- 研究问题：如何把当前单一 skill 改造为用户手动调用的 skill 组合，并按策略风格与标的类别拆分而不产生笛卡尔积。

## 摘要

1. OpenAI 与 Anthropic 的官方仓库都采用“一个可安装包包含多个 skill”的结构。OpenAI 当前的分发边界是 plugin，而旧 `openai/skills` 仓库已弃用并指向 `openai/plugins`。
2. OpenAI 官方 `build-web-data-visualization` 是与本项目最接近的可复用模式：一个 router 先分类任务，再选择最小的 specialist skill 集；specialist 默认不隐式触发。本项目可在此基础上把 router 也改为手动调用。
3. 量化策略不宜只按标的拆分。“趋势/动量、均值回归、横截面因子/轮动、相对价值/套利”改变研究假设、信号状态和反证方式，应作为策略风格 skill。
4. A 股/ETF、期货、场内期权会改变数据形态、合约生命周期、交易制度和验证项，应作为标的约束 skill；它们不应重复定义策略收益来源。
5. 最终采用“1 个路由入口 + 5 个风格 skill + 3 个标的实现 skill + 1 个验证 skill”。每次任务组合加载，不生成 `trend-futures`、`trend-options` 这类交叉 skill。

## 研究边界

- 优先使用官方仓库、官方文档、交易所页面和框架源码/文档。
- 不使用 GitHub star 数推导架构正确性，也不宣称某种模式是社区唯一或普遍最佳实践。
- 本文提出的量化 taxonomy 是面向 agent 工作流的工程分类，不是监管机构或学界发布的唯一标准分类。

## 1. 组合安装与编排模式

### 1.1 OpenAI：plugin 是当前组合分发边界

OpenAI 官方 `plugins` 仓库规定，每个插件位于 `plugins/<name>/`，必须包含 `.codex-plugin/plugin.json`，并可包含 `skills/`、commands、hooks、MCP、agents 和 assets。旧 `openai/skills` 仓库首页已明确标记弃用，并将当前示例和 skill-only plugin 指南指向 `openai/plugins`。

OpenAI 官方 `build-web-data-visualization` 插件把整个 `skills/` 目录暴露为组合，其 `data-visualization` skill 明确自称插件的编排器：先分类分析任务和数据形态，再路由到最窄的 specialist skill。该入口的 `allow_implicit_invocation` 为 `true`，D3 等 specialist 为 `false`。因此，“router + explicit-only specialist”是已有官方实例；把 router 也设为 `false` 是本项目根据用户决策做的有意适配，不是 OpenAI 示例的默认值。

### 1.2 Anthropic：一个 plugin 可安装多个并列 skill

Anthropic 官方 `skills` 仓库可作为 Claude Code plugin marketplace 注册。其 `document-skills` 一次打包 XLSX、DOCX、PPTX 和 PDF 四个 skill，`example-skills` 则打包多个独立 skill。这证明“组合安装、独立职责”是官方支持的结构；它不证明所有组合都必须用 skill-router。

Anthropic 的 skill creator 将上下文加载分为三层：始终可见的元数据、触发后加载的 `SKILL.md`、按需加载的 references/scripts/assets；并建议多领域或多框架 skill 在主文件保留选择指南，将变体细节移入 references。

### 1.3 对本项目的组合模式

```text
用户手动调用 $quant-strategy-builder
                 |
                 v
          入口 router skill
                 |
       +---------+----------+
       |                    |
  选 1 个主风格       选 1..n 个标的约束
       |                    |
       +---------+----------+
                 |
          统一策略规格
                 |
       所选标的实现 skill
                 |
        验证与回测评估 skill
```

建议将入口与全部 specialist 都设为：

```yaml
policy:
  allow_implicit_invocation: false
```

用户只需记住 `$quant-strategy-builder`；router 根据任务读取所需 specialist。高级用户仍可直接手动调用 specialist。这个设计满足“手动入口”，又不把组合复杂度转嫁给用户。

## 2. 按策略风格拆分的候选

拆分标准不是“名称听起来不同”，而是下列任一项是否显著不同：研究假设、信号单元、状态转移、数据需求、反证测试、交易执行拓扑。

### 2.1 首版采用的五类

| 候选 skill | 范围 | 为什么需要独立 | 典型证据/验证 |
| --- | --- | --- | --- |
| 趋势与动量 | 突破、时间序列动量、中长周期趋势跟随 | 信号假设是延续，需定义趋势形成、跟随和失效；与反转的反证方向相反 | 多周期稳定性、趋势/震荡分层、换手与滑点敏感性 |
| 均值回归 | 单标的反转、区间回归、超买超卖、网格 | 信号假设是偏离后回归，必须分辨暂时偏离与体制变化 | 半衰期、阈值敏感性、单边市场压力、成交成本 |
| 因子与轮动 | 横截面因子、排序选股、行业/风格/ETF 轮动 | 信号单元是“同期横截面排名”，需要 universe、调仓频率、中性化、成分股时点与生存者偏差约束 | IC/分层收益、换手、暴露、行业/风格稳定性 |
| 相对价值与套利 | 配对、跨期/跨品种价差、期现基差、统计套利、carry | 信号是关系或价差而非单标的价格，并引入多腿比率、对冲、腿风险和同步执行 | 关系稳定性、断裂检验、腿风险、同步成交、融资/交割成本 |
| 波动率与期权结构 | 隐含波动率、波动率风险溢价、曲面相对价值、Greeks 与动态对冲 | 收益假设和状态转换独立于具体期权市场实现，需要理论估值、风险暴露和尾部路径 | 曲面/期限稳定性、Greeks 路径、情景损益、成本与尾部压力 |

QuantConnect 官方文档分别给出 momentum、mean reversion、value factor 和 pairs trading 的不同算法路径；其 Algorithm Framework 还明确指出，排名/多因子类与技术进出信号对组合框架的适配方式不同。VeighNa 将多合约价差套利做成独立模块，并在 OptionMaster 中围绕期权链、Greeks、波动率曲线、Delta 对冲和情景分析建模。这些差异支持五类风格具有独立行为和验证契约。

### 2.2 延后独立的候选

| 候选 | 首版处理 | 延后原因 |
| --- | --- | --- |
| 事件驱动 | router 识别为扩展场景，暂用通用策略规格 | 高度依赖公告、财务、公司行动或新闻数据管线；当前仓库没有成熟 adapter 或重复任务证据 |
| 做市/高频 | 不在首版范围 | 需要订单簿、队列、延迟、撤单和交易所频率限制；当前策略和验证基础不足 |
| 机器学习预测 | 作为信号实现方法，不作为收益来源一级风格 | ML 可同时用于趋势、反转、因子和相对价值；以模型类型分类会与策略假设重叠 |

## 3. 按资产/标的类别拆分的候选

### 3.1 首版应独立的三类

| 候选 skill | 需要拥有的约束 | 不应拥有的内容 |
| --- | --- | --- |
| A 股与 ETF | 交易日历、集合/连续竞价、整手、涨跌停、停牌/ST、成分股及复权时点；必要时再区分股票与 ETF 的交易/申赎回规则 | 趋势、因子、均值回归的通用信号定义 |
| 国内期货 | 合约乘数、保证金、开平/平今、日夜盘、交割月、主力/连续数据、换月、手续费与涨跌停 | 价差回归或趋势延续的策略假设 |
| 场内期权 | 标的映射、期权链、到期月/行权价筛选、合约乘数、定价模型、Greeks/隐波、保证金、行权/指派、多腿与对冲 | 通用的相对价值检验或资产排序逻辑 |

拆分依据是这些资产的不变量已显著改变实现与验证。例如，上交所股票交易机制页面规定了竞价下单、买入数量与价格限制等机制；其 ETF 期权合约规格单独定义标的、合约单位、到期月、行权方式、交割与保证金。VeighNa OptionMaster 还区分 ETF 期权、股指期权和商品期权的定价模型，并围绕期权链、Greeks、波动率曲线、Delta 对冲和情景分析建模。

### 3.2 延后或作为兼容分支

- **加密现货/永续合约**：当前有 Freqtrade adapter，但用户已确认中国市场优先。首版保留兼容路由；待任务量足够时再独立，并覆盖 24/7 交易、交易所差异、资金费率、强平和数据缺口。Freqtrade 官方自定位为 crypto trading bot，且将现货与期货交易所分开列示。
- **债券/固收、外汇、海外股票**：当前缺少稳定 adapter 和实际任务证据，暂走未知/自定义栈分支，不预先增加 skill。
- **A 股与 ETF 是否继续拆开**：首版合并。只有当 ETF 申赎回、一级/二级市场套利、特定 ETF 交易制度开始反复出现时，再拆为独立 skill。

TqSdk 官方 README 明确同时支持期货、期权、股票，且官方提供的 Agent skill 本身也要求区分股票与期货对象、账户和下单语义。这是“同一框架 adapter 内仍需标的分层”的直接证据，也说明框架与标的不是同一分类轴。

## 4. 两层交叉时如何避免组合爆炸

### 4.1 不建立交叉 skill

不创建：

```text
trend-equity
trend-futures
trend-options
mean-reversion-equity
mean-reversion-futures
...
```

5 个风格 × 3 个标的已是 15 个交叉，加上 8 个框架将潜在扩张到 120 个组合。这些数字是对建议结构的算术推演，不是仓库现状统计。

### 4.2 使用统一中间产物

风格 skill 输出统一的“策略规格”，标的实现 skill 增加市场约束并把规格映射到框架。建议规格最少包含：

- 市场、交易所、标的与 universe；
- 数据字段、时间粒度、复权/连续合约和可得时点；
- 研究假设、信号、进入、退出、持有状态和失效条件；
- 标的约束：整手/乘数、时段、涨跌停、换月、行权、多腿等；
- 成本、滑点、交易可行性与观测字段；
- 必须验证的反证、指标和未执行证据。

用户已明确不希望独立“仓位与风险设计” skill。因此，仓位/风险不作为可调用分支，但仍是策略规格和验证合同的必要字段，否则不能完整描述可执行策略。

### 4.3 每次任务只选最小路由

- 单一收益假设：选 1 个主风格 skill。
- 复合策略：只在策略确有两个独立信号机制时选第 2 个风格，并指定主次。
- 单资产：选 1 个标的 skill；期现、ETF+期权等多资产任务可选多个。
- 框架：只加载一个匹配 adapter reference，不把 8 个框架同时注入上下文。
- 验证：调用统一验证 skill，再按风格与标的规格选检查项。

QuantConnect 官方 Algorithm Framework 的数据流也支持这种职责分离：Universe Selection 输出标的集，Alpha 输出信号，Portfolio Construction 输出目标持仓，Risk Management 修正目标，Execution 下单。这不要求本项目照搬所有模块，但它证明将信号假设与标的/执行约束分开是成熟框架的明确设计。

## 5. 针对本仓库的明确建议

### 建议

1. **改成 skill-only plugin**，以 `.codex-plugin/plugin.json` 作为组合安装入口，保留中文 README 作为 GitHub 公开说明。
2. **保留 `$quant-strategy-builder` 作为用户手动入口**，其 `allow_implicit_invocation: false`。它只负责高影响缺口确认、风格/标的/框架分类、路由和最终交付汇总。
3. **首版创建五个风格 skill**：`design-trend-momentum-strategy`、`design-mean-reversion-strategy`、`design-factor-rotation-strategy`、`design-relative-value-strategy`、`design-volatility-options-strategy`。
4. **首版创建三个标的实现 skill**：`implement-cn-equity-etf-strategy`、`implement-cn-futures-strategy`、`implement-listed-options-strategy`。它们同时负责仓库探测、框架映射和最小代码改动。
5. **创建一个验证 skill** `verify-quant-strategy`，根据变更类型选择单测、回测、框架启动、市场结构和偏差检查。验证失败或无法运行时按用户决策不阻塞交付，但必须报告缺失证据、失败信息和残余风险。
6. **让所有 specialist 也保持手动调用**，避免与其他 coding/finance skill 产生无关触发；router 在已被用户调用后可按路径显式读取专项 skill。
7. **定义一个共享策略规格合同**，并在每个 specialist 的输出条件中要求更新该合同；用此取代专项 skill 之间的隐式口头交接。
8. **同步更新公开定位**：这次从单 skill 变为 plugin 组合，属于安装与产品定位变化，应同步更新 `README.md`、`README_EN.md`、示例 prompt 以及入口 `agents/openai.yaml`。

### 不建议

1. **不按“风格 × 标的 × 框架”创建 skill**，否则规则重复、修改漂移和验证不一致会快速增长。
2. **不把每个框架 adapter 立即升级为 skill**。它们当前是实现变体，用 reference 的渐进加载成本更低。
3. **不创建独立仓位/风险 skill**。保留必要风险字段与验证，但尊重已确认的产品范围。
4. **不把波动率风格与期权市场制度写在同一处**。风格 skill 拥有假设、Greeks 暴露和反证；期权实现 skill 拥有合约、保证金、行权和订单生命周期。
5. **不用“开源热门”作为架构论据**。可引用官方仓库的现实结构，但不将热度与设计质量等同。
6. **不让验证失败静默通过**。用户选择的是“不阻塞”，不是“不报告”。

## 推荐目录

```text
quant-strategy-builder/
├── .codex-plugin/
│   └── plugin.json
├── skills/
│   ├── quant-strategy-builder/              # 手动入口 router
│   ├── design-trend-momentum-strategy/
│   ├── design-mean-reversion-strategy/
│   ├── design-factor-rotation-strategy/
│   ├── design-relative-value-strategy/
│   ├── design-volatility-options-strategy/
│   ├── implement-cn-equity-etf-strategy/
│   ├── implement-cn-futures-strategy/
│   ├── implement-listed-options-strategy/
│   └── verify-quant-strategy/
├── references/                              # 仅共享且无单一 owner 的材料
├── scripts/                                 # 组合结构与合同的确定性校验
├── README.md
└── README_EN.md
```

共享 reference 只存放确实被多个 skill 使用的合同、框架索引和 adapters。风格细节应就近放在风格 skill，标的规则放在标的实现 skill，验证矩阵放在验证 skill，避免双重真相源。

## 一手来源

以下来源均于 **2026-08-07** 访问。

### Agent skill 组合与编排

1. OpenAI, **OpenAI Plugins README**：插件目录、必需 manifest 与可选组件。（访问日期：2026-08-07）
   https://github.com/openai/plugins/blob/11c74d6ba24d3a6d48f54a194cd00ef3beea18f9/README.md
2. OpenAI, **Build Web Data Visualization manifest**：用 `"skills": "./skills/"` 打包多个 skill。（访问日期：2026-08-07）
   https://github.com/openai/plugins/blob/11c74d6ba24d3a6d48f54a194cd00ef3beea18f9/plugins/build-web-data-visualization/.codex-plugin/plugin.json
3. OpenAI, **Data Visualization router skill**：“implicit orchestrator”、最小 specialist 路由与 explicit-only specialist 规则。（访问日期：2026-08-07）
   https://github.com/openai/plugins/blob/11c74d6ba24d3a6d48f54a194cd00ef3beea18f9/plugins/build-web-data-visualization/skills/data-visualization/SKILL.md
4. OpenAI, **Router `openai.yaml`** 与 **D3 specialist `openai.yaml`**：分别展示 `allow_implicit_invocation: true` 与 `false`。（访问日期：2026-08-07）
   https://github.com/openai/plugins/blob/11c74d6ba24d3a6d48f54a194cd00ef3beea18f9/plugins/build-web-data-visualization/skills/data-visualization/agents/openai.yaml
   https://github.com/openai/plugins/blob/11c74d6ba24d3a6d48f54a194cd00ef3beea18f9/plugins/build-web-data-visualization/skills/d3-data-visualization/agents/openai.yaml
5. OpenAI, **旧 Skills 仓库弃用声明**：指向 OpenAI Plugins 与 skill-only plugin 指南。（访问日期：2026-08-07）
   https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md
6. Anthropic, **Skills README**：仓库定位、Claude Code marketplace 安装与 skill sets。（访问日期：2026-08-07）
   https://github.com/anthropics/skills/blob/b29e7cf65e5cb78a5ac33d582270551bc74a14eb/README.md
7. Anthropic, **Marketplace manifest**：`document-skills` 与 `example-skills` 的多 skill 打包定义。（访问日期：2026-08-07）
   https://github.com/anthropics/skills/blob/b29e7cf65e5cb78a5ac33d582270551bc74a14eb/.claude-plugin/marketplace.json
8. Anthropic, **Skill Creator / Progressive Disclosure**：三层加载、主文件长度与按 variant 组织 reference。（访问日期：2026-08-07）
   https://github.com/anthropics/skills/blob/b29e7cf65e5cb78a5ac33d582270551bc74a14eb/skills/skill-creator/SKILL.md

### 策略风格、职责与标的差异

9. QuantConnect, **Algorithm Framework 策略风格**：排名/多因子与技术进出策略的不同适配方式。（访问日期：2026-08-07）
   https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/34%20Algorithm%20Framework/01%20Overview/02%20Strategy%20Styles.html
10. QuantConnect, **Algorithm Framework 系统架构** 与 **职责分离**：Universe、Alpha、Portfolio Construction、Risk、Execution 的数据流和边界。（访问日期：2026-08-07）
    https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/34%20Algorithm%20Framework/01%20Overview/05%20System%20Architecture.html
    https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/34%20Algorithm%20Framework/01%20Overview/06%20Separation%20of%20Concerns.html
11. QuantConnect, **Momentum**、**Mean Reversion** 与 **Value Factor**：不同假设、算法步骤与时间尺度。（访问日期：2026-08-07）
    https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/01%20Key%20Concepts/11%20Behavioral%20Finance/02%20Momentum.html
    https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/01%20Key%20Concepts/11%20Behavioral%20Finance/03%20Mean%20Reversion.html
    https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/01%20Key%20Concepts/11%20Behavioral%20Finance/04%20Value%20Factor.html
12. QuantConnect, **Base Pairs Trading Model** 与 **Arbitrage**：价格比率偏离的成对信号，以及多市场价差套利。（访问日期：2026-08-07）
    https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/34%20Algorithm%20Framework/03%20Alpha/02%20Supported%20Models/08%20Base%20Pairs%20Trading%20Model.html
    https://github.com/QuantConnect/Documentation/blob/7dc48457dc0d1b8631b966cd167e95b0e2a8945d/03%20Writing%20Algorithms/40%20Live%20Trading/42%20Arbitrage/01%20Introduction.html
13. VeighNa, **CTA Strategy**、**Spread Trading**、**Option Master** 与 **Algo Trading**：不同策略/标的/执行模块的官方边界。（访问日期：2026-08-07）
    https://github.com/vnpy/vnpy/blob/fa5206fe63836f3f8cd1ebd7168fbd19a5e2ff09/docs/community/app/cta_strategy.md
    https://github.com/vnpy/vnpy/blob/fa5206fe63836f3f8cd1ebd7168fbd19a5e2ff09/docs/community/app/spread_trading.md
    https://github.com/vnpy/vnpy/blob/fa5206fe63836f3f8cd1ebd7168fbd19a5e2ff09/docs/community/app/option_master.md
    https://github.com/vnpy/vnpy/blob/fa5206fe63836f3f8cd1ebd7168fbd19a5e2ff09/docs/community/app/algo_trading.md
14. 上海证券交易所，**Stock Trading Mechanism**：竞价、整手、价格限制与撮合原则。（访问日期：2026-08-07）
    https://english.sse.com.cn/start/trading/mechanism/
15. 上海证券交易所，**Derivatives / ETF Option Contract Specification**：标的、合约单位、到期月、行权、交割、保证金与交易时段。（访问日期：2026-08-07）
    https://english.sse.com.cn/markets/derivatives/overview/
16. TqSdk, **官方 README**：股票、期货、期权支持，以及数据、回测、模拟、实盘和风险管理范围；README 同时提供官方 Agent skill 下载入口。（访问日期：2026-08-07）
    https://github.com/shinnytech/tqsdk-python/blob/a2fe774b61ff2162eca1d38a13f24cb1fbb15318/README.md
    https://doc.shinnytech.com/tqsdk/latest/ai_editor/skills/tqsdk-trading-and-data.zip
17. Freqtrade, **官方 README**：加密货币策略定位、现货/期货交易所差异与回测/偏差分析能力。（访问日期：2026-08-07）
    https://github.com/freqtrade/freqtrade/blob/a4178d570bf2c6658ddf7c07a4807ac9212ebb0b/README.md

## 最终结论

本仓库应从“一个大而全的 skill + 框架 references”升级为“一个手动 router + 可组合的风格 skill + 可组合的标的实现 skill + 统一验证”。最终按用户确认建立 5 个风格和 3 个中国市场标的分支。新增一级 skill 的门槛应是：已出现重复任务，且它会改变稳定的工作流、产物或验证契约。
