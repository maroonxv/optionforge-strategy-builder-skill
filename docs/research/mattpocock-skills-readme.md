# `mattpocock/skills` README 参考调研

来源：[`mattpocock/skills` README](https://github.com/mattpocock/skills/blob/main/README.md)

调研日期：2026-08-08

## 可迁移的信息架构

上游 README 使用以下顺序组织公共文案：

1. 一句鲜明定位和一句价值主张。
2. “30 秒安装”作为最短成功路径，并把不同安装方式的哲学差异说清楚。
3. 一次性 setup 步骤，告诉用户安装后第一次要做什么。
4. 按常见失败模式解释为什么这些 skills 存在，每个问题对应一个明确 skill。
5. 用一个小节集中展示组合目录，并区分 user-invoked 与 model-invoked。
6. 最后给出完整参考清单，方便用户从入口扩展到专项能力。

## 对本仓库的适配

- 保留“30 秒安装”叙事，但同时给出 Codex 和 Claude Code 的 marketplace 命令，因为本项目是插件组合而不是可复制的单文件 skill。
- 把“为什么存在”改写为量化策略的四类失败：收益假设没有落成规格、市场制度被默认值吞掉、框架边界找错、回测证据不足。
- 用“路由器 + 五个策略风格 + 三个标的实现 + 验证”作为主视图，再把八个框架 adapter 放入按需 references，避免 README 变成框架百科。
- 明确 Codex 的 `$quant-strategy-builder` 和 Claude Code 的 scoped slash 命令；高级用户可以直接调用专项 skill，但默认只需要记住一个入口。
- 保留“所有权与更新”提醒：插件安装适合受控更新；canonical skill 文件适合仓库开发和贡献者审查。

## 不直接照搬的部分

- 不使用上游 newsletter、第三方品牌或个人经历文案。
- 不声称本项目覆盖所有量化风格；事件驱动、做市和机器学习保持扩展路径。
- 不提供会误导用户进行真实资金操作的收益承诺或经纪商动作。
