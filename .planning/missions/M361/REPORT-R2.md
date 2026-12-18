# M361 R2 report: the tolerance, and the second failing test

## Budget

| reading | meter |
|---|---|
| start, Fri Dec 18 05:45:58 PM CET 2026 | 696k of 1.5M, wall 7h32m |
| before this report, Fri Dec 18 07:27:20 PM CET 2026 | M361-darksiren-failing-test cc tokens 1.15M cap 1.5M wall 9h13m/5.0h cost: known warned 2026-12-18T17:47:03+01:00 capped - at 2026-12-18T19:26:33+01:00 |

The meter's wall clock also counts the hours between the rounds. Round 2 itself started at 17:45.

**The tolerance is in. The second test is not wrong about any number: it got stuck, and the land check's time limit was reported as a failure. It is not repaired, and it can refuse this landing again.**

## Item 1: the tolerance

`test_default_path_pins_prechange_values` in `test_theta_hook.py`, commit `d9072966`.

| | assertion |
|---|---|
| before | `got == _PRECHANGE_PINS[case_id]` |
| after | `np.testing.assert_allclose(got, _PRECHANGE_PINS[case_id], rtol=1e-9, atol=0.0)` |

This is the form the sister tests in the file use. `atol=0.0` means a stored zero must still be exactly zero. No stored number changed; the docstring now says why it is not `==`. This loosens the test, as the owner ruled ("Allow a tiny difference").

The failing run before the change is in REPORT-R1 § The cause (1 failed, 19 passed, numpy narrowed). After it, each run in its own fresh home:

| run | numpy as it is | `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL"` |
|---|---|---|
| 1 | 20 passed | 20 passed |
| 2 | 20 passed | 20 passed |
| 3 | 20 passed | 20 passed |

**Exit codes.** Every run of only part of the suite in this report ended with exit 1, also when all its tests passed: the settings demand a minimum coverage that part of the suite cannot reach ("Coverage failure: total of 8 is less than fail-under=25"). I judged by the test results.

## Item 2: the second test

`test_hgrain_record_byte_identical_to_seed_grain[poisson4-flat035-3]`, run alone.

| run | numpy as it is | host load | numpy narrowed | host load |
|---|---|---|---|---|
| 1 | passed | 6.32 | passed | 6.32 |
| 2 | passed | 6.53 | passed | 6.57 |
| 3 | passed | 7.02 | passed | 6.94 |
| 4 | passed | 7.33 | passed | 7.50 |
| 5 | passed | 7.38 | passed | 7.19 |

Load is the one-minute figure just before the run. A landing unit was active after every run. The overseer dropped the "load below 2" condition during the round; each run waited for `may-build` instead.

**Answer: run alone it never fails, on a busy host too. In the whole suite, this group of tests sometimes gets stuck.** It is not the last-digit effect, so there is no choice about byte identity to put to the owner, and no card `m361-r2-venue` is staged.

### Why the land check said FAILED

1. The refused land check ran from 16:55:47 to 17:15:56. Its own limit is 1200 s.
2. An earlier test file, `test_injection_mixture.py`, calls `injection_campaign`, which installs a handler for the stop signal (SIGTERM). Nothing takes it out again, so it stays for all later tests.
3. At the limit the stop signal reaches that handler, which raises `SystemExit` inside the test that is stuck. pytest then prints `FAILED` with that test's name.

Checked by letting this test sleep in place of the hang, with a 180 s limit:

| run | result |
|---|---|
| after the injection tests | exit 124, `FAILED …[poisson4-flat035-3]`, 24 passed: the same line as the refusal |
| alone | exit 124, no FAILED line |

The land check's full output was not kept, so for that run itself this is inferred from the times and the identical line.

### Why it gets stuck

The stack of the stuck whole run below: the parent is in `Pool.terminate`, waiting for a worker to end, and the worker still waits for a lock. `Pool.terminate` ends workers with the stop signal. Normally that always kills them. With the leftover handler, which forked workers inherit, the signal can be lost.

A small script outside the repository opened and closed the same kind of pool (3 workers, 41 tasks) for 45 s at a time:

| try | no handler | a handler that raises `SystemExit` |
|---|---|---|
| 1 | 5148 pools, not stuck | stuck after 115 |
| 2 | 4445 pools, not stuck | stuck after 9 |
| 3 | 4461 pools, not stuck | stuck after 21 |

So load is not needed for the hang. Five runs of the injection tests followed by this test passed (25 passed each), which fits a fault that comes only now and then.

**A repair looks possible in the test folder alone:** put the old signal handler back after each test that calls `injection_campaign`. That loosens no test and needs no frozen code. It should also cover the known hanging test, but I have not tried either. It is not made here: this round was told not to repair it, and that file is outside the round's allowed files.

## The whole selection

One run, numpy narrowed, fresh home, 1200 s limit.

| run | result |
|---|---|
| whole selection | 2057 passed, 31 skipped, no test failed on a result; **then stuck** at 97 % in `…[real_k-zero-3]` until the limit (exit 124) |
| `test_venue_transfer.py` without the known hanging test, which covers what was not reached | 58 passed, 1 skipped |

The changed test passed in it, all three cases. **The criterion "whole selection green once" is therefore not met in one run.** Only the known hanging test, `test_run_cell_venue_grain_dispatch_and_equality`, was not run to an end in this round.

## Fingerprint and trial merge

```
start  71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d
end    71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d
```
`git diff main --stat -- darksiren_emri` is empty. The trial merge with the waiting format round has the same two conflicts as in round 1: `CHANGELOG.md` and `docs/gates/PHYSICS-GATE-LEDGER.md`. This round touches neither.

## Card pre-flight

`m361-r2` in `publish-round-r2/`, not published. Temp copy of the live index, since removed.
```
publish-preview.sh … --no-check    SKIPPED (--no-check): reachability not verified    exit 0
previews-lint.mjs                  26 lines, none names m361-r2                       exit 0
71-card-size.sh check              m361-r2  228                                       exit 0
```
The summary has 53 words (limit 60). It says that the hang is not repaired and can refuse this landing too.

## Least certain

1. That GitHub's red step was the last-digit test. Its log needs a login; round 1's evidence is indirect.
2. How often the whole suite gets stuck. It did in all three whole runs of this mission, and probably in the land check.

## Left out, and deviations

- My first version of the pool comparison measured nothing (a fault in the script). The table holds the rerun.
- The temp folders are removed. No push, no landing, no cluster command, nothing sealed opened. Refused commands: none.
