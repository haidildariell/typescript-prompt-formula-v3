# One-Shot TypeScript Prompt Formula v3

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/haidildariell/typescript-prompt-formula-v3/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/haidildariell/typescript-prompt-formula-v3/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

A reusable prompt formula to hand an AI coding agent to ship a clean,
zero-bug TypeScript app in one shot. `main.py` writes the formula to
`/output/entry.txt` (994 characters, deterministic, standard library
only, no network).

v3 evolves v2: same five-section structure, role line, placeholders
`[APP]` / `[FEATURES]` and variants kept. Two named improvements over
v2: a concrete worked example (expense tracker — add/edit/delete
expense, monthly total, every feature runnable) and a measurable
coverage constraint (≥90% branch coverage, every catch branch tested).

Run it:

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
