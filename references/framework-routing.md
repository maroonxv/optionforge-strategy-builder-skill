# 框架路由

在标的实现 skill 开始编辑前检测仓库，只读取一个匹配 adapter。混合仓库只有在一次改动确实跨越两个运行时边界时才读取第二个。

| 框架 | 识别标记 | Adapter |
| --- | --- | --- |
| VeighNa / vn.py | `from vnpy`、`CtaTemplate`、`MainEngine` | [`adapters/vnpy.md`](adapters/vnpy.md) |
| RQAlpha | `rqalpha`、`init`、`handle_bar`、`rqalpha run` | [`adapters/rqalpha.md`](adapters/rqalpha.md) |
| TqSdk | `TqApi`、`TargetPosTask`、`TqBacktest` | [`adapters/tqsdk.md`](adapters/tqsdk.md) |
| qteasy | `import qteasy`、`qt.configure`、`realize()` | [`adapters/qteasy.md`](adapters/qteasy.md) |
| OptionForge | `strategy_spec.toml`、`.focus/context.json` | [`adapters/optionforge.md`](adapters/optionforge.md) |
| LEAN | `AlgorithmImports.py`、`QCAlgorithm`、`*.csproj` | [`adapters/lean.md`](adapters/lean.md) |
| Freqtrade | `IStrategy`、`user_data/strategies`、`config.json` | [`adapters/freqtrade.md`](adapters/freqtrade.md) |
| Backtrader | `backtrader`、`bt.Strategy`、`Cerebro` | [`adapters/backtrader.md`](adapters/backtrader.md) |

AKShare、Tushare、RQData notebook 或自定义研究脚本没有执行引擎时，先确定策略逻辑最终应驻留的位置，再按自定义仓库处理。未知框架从策略类、配置入口、测试和运行命令推断边界，不套用最相似框架的 API。

事实来源读取顺序：任务文档与仓库级指令、策略与配置、测试、运行脚本、历史产物。冲突时记录冲突，不用猜测消除。
