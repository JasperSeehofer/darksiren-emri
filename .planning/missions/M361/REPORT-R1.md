# M361 R1 report: dark siren failing test

## Budget

| reading | meter |
|---|---|
| start, Fri Dec 18 10:13:16 AM CET 2026 | empty output (no state yet) |
| before this report, Fri Dec 18 11:56:52 AM CET 2026 | M361-darksiren-failing-test cc tokens 510k cap 1.5M wall 1h43m/5.0h cost: known warned - capped - at 2026-12-18T11:56:06+01:00 |

Asked 1.0 M, cap 1.5 M, wall 5 h.

**Stopped, as scope 6 asks. No test and no code is changed.** One test compares a stored result to the last bit, and that bit depends on the processor. Every repair found either loosens the test or changes the number it expects. The stop card `m361-r1` puts the choice to the owner.

**Not proven: that this is the test that failed on GitHub.** The public records give only "Process completed with exit code 1"; the log needs a login. The evidence is indirect (§ The cause).

## Scope 1: the rule

The test folder is not frozen.
- C-26: "`darksiren_emri/` tree `71acb98b…`, dirty count 0; strict HEAD == H_code; no code change before T-1".
- Erratum E-4: "**No code change under `darksiren_emri/` before the unseal row (R24).**" and "Scripts outside `darksiren_emri/` (the draw script, the sealed submit and sbatch, the reader) are not physics. They are pinned by their own blob hashes".
- Neither asks for a record row for a test change. Nothing changed, so no row was appended.

## Scope 2: since when

Public records, read only, 14 requests of 20.

| run on main | commit | format step | test step |
|---|---|---|---|
| 2026-08-26 14:23Z | `6e1bc488` | green (whole run green) | **last green** |
| 2026-10-20 to 2026-12-16, 11 runs | `16418659` … `9a7fde5b` | red | **skipped in all 11** |
| 2026-12-17 23:32Z | `46f0f82a` | green | **first red** |

`46f0f82a` is the first red one only because the format step hid the tests before it. The failing comparison came with `d40fe5c8` (2026-08-28), after the last green run; it is already in `16418659`.

## Scope 3: the run as GitHub does it

Fresh home, worktree root, main checkout's `.venv`. `darksiren_emri` resolves to this worktree's own folder. The 184 installed packages all match `uv.lock`.

| run | result |
|---|---|
| whole selection (2,131 tests) | 2068 passed, 31 skipped, **0 failed**, then stuck in `test_run_cell_venue_grain_dispatch_and_equality` |
| `test_venue_transfer.py` without that test, which covers everything the first run had not reached | 58 passed |

The stuck test is the known hanging one. It stood still for over ten minutes, the parent waiting for a forked child that waited on a lock. I interrupted it before the 2400 s bound. It is not the cause of the red step: GitHub's step ended by itself after six minutes.

## The cause

GitHub's machines may have a smaller processor than this host. numpy picks its arithmetic by processor, and this host has AVX-512. I switched that off and ran the test files changed since the last green run, plus the two files with stored results: **1 failed, 462 passed, 2 skipped**.

```
FAILED darksiren_emri_test/bayesian_inference/test_theta_hook.py::test_default_path_pins_prechange_values[near_offset_lr_3d]
E   AssertionError: assert [np.float64(<n>), 0.0, 0.0] == [<n>, 0.0, 0.0]
E     At index 0 diff: np.float64(<n>) != <n>
```
The two values differ in the sixteenth to seventeenth digit. The same file, one library narrowed at a time:

| narrowed | result |
|---|---|
| nothing | 20 passed |
| numpy (`NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL"`) | **1 failed**, 19 passed |
| OpenBLAS only | 20 passed |
| the C maths library only | 20 passed |
| all three, three times | **1 failed**, 19 passed, each time |

What the test checks: that the added option leaves the standard calculation unchanged. It compares with `==` against a result captured once, on one machine. `test_kernel_parity.py` stores a result for the same case; its first value is exactly the one the narrowed run gives, and it allows a relative difference of 1e-9. So both last digits were already in the repository. The frozen code is not at fault.

GitHub assigns different processors from run to run, so the check may pass on some runs and fail on others without any change.

## Scope 4: a fresh environment

Exported to a temp folder, `uv sync --extra cpu --extra dev` (exit 0). The lock file did not change, so GitHub resolves the versions the lock holds. Same selection with `uv run pytest`, numpy narrowed:

| run | result |
|---|---|
| whole selection without the known hanging test | **1 failed: the same test**; 2056 passed, 31 skipped, then stuck |
| `test_venue_transfer.py` without the known hanging test, which covers the rest | 58 passed |

So one test fails in the whole selection, and only that one.

**New: the hang is wider than one test.** This run stood still in `test_hgrain_record_byte_identical_to_seed_grain[real_k-zero-3]`, in the same file and in the same way (a forked child waiting on a lock). When the file runs on its own, that test passes.

## Scope 6: why it stops

| repair | why it is not this round's |
|---|---|
| allow a relative difference of 1e-9, as the sister test does | a wider tolerance counts as loosening |
| store the second result too and accept either | changes the numbers a test expects |
| run the comparison only on processors like the one it was captured on | a skip |

The card offers the first two. The third is left off: it would leave the comparison unchecked on GitHub. The other tests in the file, which compare the calculation with itself, pass either way.

## Scope 7: the fingerprint

```
start  71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d
end    71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d
```

## Scope 8: the trial merge with the format round

`git merge-tree --write-tree HEAD mission/M351-darksiren-format-one-file` (at `6ae4ddcd`) → exit 1, two conflicts: `CHANGELOG.md` and `docs/gates/PHYSICS-GATE-LEDGER.md`. Both are the ones M355 already named (keep both sides). This round adds none.

## Card pre-flight

Card `m361-r1`, stopped shape, in `publish-round-r1/`, not published. Temp copy of the live index, since removed.
```
publish-preview.sh … --live-repo <temp> --no-check
SKIPPED (--no-check): reachability not verified
  exit 0
previews-lint.mjs <temp>/app/public/previews/index.json
  19 notes on older cards only, no line names m361-r1
  exit 0
71-card-size.sh check entry.json
m361-r1	228
  exit 0
```
The summary has 60 words (limit 60).

## Least certain

1. That GitHub's failure is this test. With a login, the log of job `154764083610` settles it.
2. That it is the only one there. Switching off instructions here imitates a smaller processor; it is not GitHub's machine.

## Left out, and deviations

- The hanging test is not repaired. It can still hold up the check.
- The temp folder (the runs and the fresh environment) and the card's temp tree are removed.
- Two whole runs were started, of three allowed; both got stuck and were interrupted by me. The tests they had not reached were run separately.
- In the fresh run numpy was narrowed and the hanging test left out. The page asks for the plain selection; narrowing was the point of the run, since the plain one is green here.
- The start message asked for subagents; the mission page forbids helpers, so none was used.
- No push, no landing, no cluster command, nothing sealed opened. Refused commands: none.
