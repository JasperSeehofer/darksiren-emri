FINISHED

# M469 round 1: one sentence of the public note

| | sentence |
|---|---|
| old | The factor is the ratio of |
| new | The factor is “free” over “fixed”: |

It stands above two formula lines, "population fixed", then "population free". Those lines did not change.
The numbers did not change: 0.0389 fixed, 0.1239 free, factor 3.18.

## Checks

| check | result |
|---|---|
| start: clean tree, `build.py --check` | exit 0 |
| `build.py --check` after the template change, before the build | exit 1: NOTE.md and NOTE.html differ |
| `build.py`, then `build.py --check` | exit 0, exit 0 |
| note tests, plain | 25 passed |
| note tests with `INVOCATION_ID=x JOURNAL_STREAM=x` | 25 passed |
| `git rev-parse HEAD:darksiren_emri`, before and after | `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d` |
| `main` | still `38840d00`; nothing to merge |
| card pre-flight | exit 0 three times (`preflight-r1.txt`) |

`git diff --numstat main...HEAD -- paper/`:

```
2	2	paper/rank1_note/NOTE.html
1	1	paper/rank1_note/NOTE.md
1	1	paper/rank1_note/NOTE.template.md
```

The second line in `NOTE.html` is the sha256 of `NOTE.md` near the end of the page.

| file | `git rev-parse HEAD:paper/rank1_note/<file>` | as expected |
|---|---|---|
| NOTE.template.md | `c943430e8fbc26988e07e6da7e88f5d8bc8b2035` | yes |
| NOTE.md | `9991d81c1e4d9a4e16e012711b2a3bec4d15500c` | yes |
| NOTE.html | `05e50494db4eab4f3dee565d1cdcdc2ccdbe40f0` | yes |

Besides these, the branch only adds files under `.planning/missions/M469/`.

## The sentence against its sources

- `analysis/rank1/budget.py:580`: R is `marg / cond`, so free over fixed.
- `docs/RANK1_NOTE_R2.md:15` and the registration, line 30: the same.
- `results/rank1_r2_20261210/expected_fisher.json`, seed61000, GLADE+ today, FULL: 0.03895 fixed, 0.12395 free, ratio 3.182.
- `paper/rank1_note/NOTE.md:21` prints 0.0389, 0.1239, 3.18.

## What to know

- The fast suite was not run: no Python file changed and `main` did not move. The landing runs it.
- `test_venue_transfer.py` hangs now and then and can stop the landing. Then nothing changes.
- The old sentence stays in the archived copy `.planning/missions/M409/publish-round-r1/NOTE.html:79`. That file is a record.
- No second doubt about the note came up.

## Budget

Sat Dec 26 05:44:30 PM CET 2026: ask 0.7 M, cap 1.0 M. Last meter line, which lags behind the work: M469-ratio-sentence-on-web-page · cc · tokens 65k · cap 1.0M · wall 0h00m/4.0h · cost: known · warned - · capped - · at 2026-12-26T17:43:47+01:00.
At the start the meter had no line yet (`CLOCK.txt`, 17:43).
