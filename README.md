# mf-hazel-brackets — Balanced Brackets Checker

Python 3.13 entry for the make.fun bounty
[u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

For every line of the input file, the program reports whether that line's
brackets are balanced and properly nested. Only the six characters
`()[]{}{` are counted; every other character is ignored. The answer is the
lowercase word `true` or `false`, one per line, byte-for-byte.

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/asterioneternal/mf-hazel-brackets/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/asterioneternal/mf-hazel-brackets/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

## How it works

- Reads the single file in `/input` and writes `/output/<same id>.out`.
- Lines end at an LF only (`bytes.split(b'\n')`, never `str.splitlines`),
  so vertical tabs, form feeds, U+2028/U+2029 stay inside their line and
  a trailing empty line is preserved.
- A single explicit stack (`list`) of openers: opener pushes, closer must
  match the top and pops; anything left open, a closer with nothing open,
  or crossed kinds (`([)]`) makes the line `false`. No recursion, so
  10,800-deep nests are safe; the whole file is processed in one pass
  (500,000 lines in well under the 10 s cap).

## Run

```
python3 -P -s main.py        # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
