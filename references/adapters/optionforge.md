# OptionForge Adapter

仅在仓库明确包含 OptionForge 标记或用户点名时读取。

## 事实来源

依次读取 `strategy_spec.toml`、`.focus/context.json`、`.focus/*.md`、`tests/TEST.md`、`artifacts/*/latest.json`；冲突时优先生成器支持的来源。

## 命令循环

1. 意图或导航需要刷新时运行 `python -m src.cli.app forge --json`。
2. 可编辑范围不清时运行 `python -m src.cli.app focus show --json`。
3. 改动后运行 `validate --config config/strategy_config.toml --json` 和 `focus test --json`。
4. 行为变化需要证据时运行带显式区间、配置和 `--json` 的 `backtest`。

## 边界

默认留在 `.focus/context.json -> surfaces.editable`；扩展范围必须说明。修改生成器来源而不是生成的 `.focus` 文档；交易规则放在领域服务，不放编排胶水。
