# 仓库路由

本仓库是一个同时面向 Codex 与 Claude Code 的 skill-only plugin，包含一个手动路由器和多个可组合专项 skill。

## Agent 入口

- 量化策略设计、实现或验证任务先读取 [`skills/quant-strategy-builder/SKILL.md`](skills/quant-strategy-builder/SKILL.md)。
- 中文公开定位、安装和使用说明读取 [`README.md`](README.md)。
- 只有明确需要英文文案时才读取 [`README_EN.md`](README_EN.md)。
- 可复制提示词读取 [`examples/prompt-gallery.md`](examples/prompt-gallery.md)。
- 组合 taxonomy 与来源读取 [`docs/research/skill-composition-taxonomy.md`](docs/research/skill-composition-taxonomy.md)。

## 编辑规则

- canonical 行为只放在 `skills/*/SKILL.md`；`claude-skills/` 只保留手动调用元数据和 canonical 路径。
- 策略风格、标的实现和验证规则分别归对应 skill，避免重复。
- 跨 skill 共享合同放在 `references/`；框架特有规则放在 `references/adapters/`，不放根 README。
- 新增一级 skill 前，必须证明它有独立调用价值或独立阶段完成条件。
- 公开定位或组合变化时，同步更新 `README.md`、`README_EN.md`、插件 manifest 和入口 `agents/openai.yaml`。
- 所有中文文件使用 UTF-8。
