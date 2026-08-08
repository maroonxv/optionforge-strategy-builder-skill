# Quant Strategy Builder



A composable skill set for real quantitative work in China markets: make the return hypothesis explicit, encode venue mechanics, and verify the result with evidence.

`quant-strategy-builder` is a Codex / Claude Code plugin, not a market-prediction prompt. The user explicitly invokes one router; the router selects the smallest combination of strategy-style, instrument-implementation, and verification skills.

## 30-second install

Choose one platform path. Installing both copies of the same skills creates duplicates.

<details>
<summary><strong>Codex</strong></summary>

```powershell
codex plugin marketplace add itsadrianxv/quant-strategy-builder-skill
codex plugin add quant-strategy-builder@quant-strategy-builder
```

Invoke explicitly with `$quant-strategy-builder`.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

```powershell
claude plugin marketplace add itsadrianxv/quant-strategy-builder-skill
claude plugin install quant-strategy-builder@quant-strategy-builder
```

Invoke explicitly with `/quant-strategy-builder:quant-strategy-builder`.

</details>

All skills are explicit-only. Remember the router; advanced users can invoke a specialist directly.

## Why this set exists

Quant strategy failures usually come from a broken decision chain:

- a vague idea never becomes a falsifiable strategy specification;
- venue mechanics such as T+1, round lots, night sessions, rolls, margin, exercise, or assignment disappear into defaults;
- the strategy is edited at the wrong framework seam;
- a completed backtest is mistaken for proof.

The five style skills own hypotheses, signals, state transitions, failure modes, and counter-tests. The three instrument skills own China-market constraints, framework mapping, and the smallest safe implementation. `verify-quant-strategy` owns evidence selection, bias checks, and explicit residual-risk reporting.

## Composition

```text
User invokes $quant-strategy-builder
                |
                v
       shared strategy specification
                |
      choose style + instrument skills
                |
            framework adapter
                |
         verification evidence
```

Styles: trend/momentum, mean reversion, factor/rotation, relative value/arbitrage, and volatility/options structures.

Instrument implementations: China equities/ETFs, domestic futures, and listed options.

Framework adapters remain on demand for vn.py, RQAlpha, TqSdk, qteasy, OptionForge, LEAN, Freqtrade, and Backtrader.

## Examples

- `Use $quant-strategy-builder to turn a CSI 300 mean-reversion idea into a testable strategy with historical universe, half-life, T+1, round lots, and out-of-sample evidence.`
- `Use $quant-strategy-builder to implement a China futures trend strategy in vn.py with night sessions, contract rolls, multiplier, margin, fees, and focused backtests.`
- `Use $quant-strategy-builder to design a 50ETF volatility-income strategy with contract selection, Greeks, roll rules, margin, assignment, and tail scenarios.`
- `Use $quant-strategy-builder to map an ETF/index-futures relative-value strategy to the smallest editable surface and verify multi-leg risk.`

More prompts live in [examples/prompt-gallery.md](examples/prompt-gallery.md).

## Repository layout

```text
.
|-- .codex-plugin/plugin.json
|-- .claude-plugin/                 # Claude manifest and marketplace
|-- .agents/plugins/marketplace.json
|-- skills/                         # canonical behavior
|   |-- quant-strategy-builder/     # manual router
|   |-- design-*/                   # five style skills
|   |-- implement-*/                # three instrument skills
|   `-- verify-quant-strategy/
|-- claude-skills/                  # Claude explicit-only wrappers
|-- references/                     # contract, routing, and adapters
|-- docs/research/                  # cited research notes
`-- scripts/validate_skill.py
```

## Validate

```powershell
python .\scripts\validate_skill.py
python C:\Users\hungyuk\.codex\skills\.system\plugin-creator\scripts\validate_plugin.py .
claude plugin validate .claude-plugin\plugin.json
claude plugin validate .claude-plugin\marketplace.json
```

See [docs/research/skill-composition-taxonomy.md](docs/research/skill-composition-taxonomy.md) for the composition research and [docs/research/mattpocock-skills-readme.md](docs/research/mattpocock-skills-readme.md) for the README design reference.
