# codebase-roast-line

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/ffyhere-dot/codebase-roast-line/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/ffyhere-dot/codebase-roast-line/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Entry for the make.fun competition **One Line, No Mercy: Roast Your Codebase**:
one line, at most 180 characters, roasting a messy codebase with a specific
flaw a developer recognizes.

> That 94% test coverage comes from mocking the database, the API, and the function under test, then asserting the mock returned what you told it to.

147 characters, one sentence.

## Why this line

The roast names an exact, recognizable mess: a test suite whose coverage
number is manufactured by mocking away everything it was meant to verify.
The escalation — database, API, then the function under test itself — is the
sharp turn, and the closing clause lands the honesty: the suite only asserts
that its own mock returned what it was told to return. Five candidates were
drafted and compared against the judge criteria in
[candidates.md](candidates.md); this was the strongest.

## Run

```sh
python3 main.py
```

Writes the line plus a newline to `/output/entry.txt` (falling back to
`./entry.txt` when `/output` is not writable), with mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
