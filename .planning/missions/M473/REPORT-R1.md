FINISHED

# M473 round 1: union rule for the two logs

Git now keeps the added lines of both sides in the research thread and the physics gate ledger. M429 and M430, unchanged, merge onto this branch without a clash in either order. No line of the two logs and nothing under `darksiren_emri/` changed.

## Done criterion

| # | result | evidence |
|---|---|---|
| D1 | holds | `.gitattributes:4` and `:5` are the only two rules; test `test_gitattributes_holds_exactly_the_two_union_rules`. `git check-attr merge`: `union` for both logs, `unspecified` for `CONVENTIONS.md`, `CHANGELOG.md` and the pin file |
| D2 | holds | `test_two_adding_branches_merge_clean_with_the_rule`, both orders |
| D3 | holds | `test_two_adding_branches_clash_without_the_rule`, both orders: both files clash |
| D4 | holds | `test_union_hides_two_edits_of_one_line_and_the_pin_reports_them`; `test_two_renewed_pins_clash_in_the_pin_file` |
| D5 | holds | table below: every `merge-tree` and every merge exits 0, no clash marks |
| D6 | holds | table below: the expected line counts |
| D7 | holds | each branch's added non-blank lines stand once and in one piece in both logs; the merged logs are exactly start + first + second (blank lines aside); the 11 new tests pass on both merged trees |
| D8 | holds | `git diff --name-status main...HEAD` shows only `A` lines: `.gitattributes`, three files in `darksiren_emri_test/repo_hygiene/`, files under `.planning/missions/M473/` |
| D9 | holds | `repo_hygiene` and `rank1_note` with `--no-cov`: 36 passed, exit 0, plain and with `INVOCATION_ID=x JOURNAL_STREAM=x`. ruff check, ruff format and mypy on the new folder: clean |
| D10 | holds | `git rev-parse HEAD:darksiren_emri` is `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d` before and after |

## Trial merges

Tip `6fd5355b`, git 2.43.0, a new throwaway clone for each order. Full output: `trial-merges.txt`. Later commits of this branch add only files of this folder.

| order | after | merge-tree | merge | thread | ledger |
|---|---|---|---|---|---|
| both | start | | | 424 | 140 |
| M429 first | M429 (`229ea9df`) | 0 | 0 | 434 | 141 |
| | then M430 (`b9cd9a0c`) | 0 | 0 | 441 | 142 |
| M430 first | M430 | 0 | 0 | 431 | 141 |
| | then M429 | 0 | 0 | 441 | 142 |

Without the rule, `git merge-tree` on the same commits still clashes: each branch with main in the thread, and the two with each other in both logs.

## Red first, and planted faults

Before `.gitattributes` existed, 5 tests failed (those of D1, D2 and D4) and 6 passed, D3 among them: `red-first.txt`.

Faults planted in a temp copy of the finished files:

| fault | tests that turn red |
|---|---|
| one rule line deleted | D1's test and D2's test in both orders |
| thread line 56 changed | `test_old_lines_of_the_logs_are_the_pinned_ones`; it prints the file, the new sha256 and when to renew |
| last ledger row copied | `test_no_heading_and_no_row_stands_twice` |

## Start checks

The page's facts F1 and F3 to F7 hold. In F5, "26" and "59" count commits without merge commits; with them it is 28 and 61. Both pins, computed from `c8d70d9f`, are the same on main, M429 and M430.

## The blank line

Each side starts its section with a blank line, and git keeps one of the two. So the second section's heading follows the last bullet of the first directly. Markdown still shows a heading. Nothing was restored.

## What the guard does not see

- Two rounds that both edit the same line after the pinned part (thread from line 417, ledger from line 141). This shows only if a heading or a row then stands twice. The page accepts this.
- A round that changes an old line on purpose must renew the pin in the same commit, or the fast suite fails.

## Doubts

- The fast suite was not run: main did not move and no production file changed. The Land tap runs it.
- Not known: whether the fast suite is green on main with M429 or M430 merged in. The trial clones held only the two logs' folders and the new tests.
- Not tried: the page's doubt that union may split two added sections that share more than three identical lines in a row. M429 and M430 were not split.
- The card's picture is simpler than the case: today each of the two also clashes with a section that is already on main.
- `red-first.txt` and `trial-merges.txt` are extra files in this folder; the page's file list does not name them.
- `CLOCK.txt` has no meter line for the start, because the meter had none yet. The line below it came later.

## Budget

Sun Dec 27 01:04:00 PM CET 2026: asked 0.5 M, cap 0.8 M. Last meter line, which lags behind the work: M473-union-rule-for-research-logs cc tokens 184k cap 0.8M wall 0h14m/4.0h cost: known warned - capped - at 2026-12-27T13:02:56+01:00
