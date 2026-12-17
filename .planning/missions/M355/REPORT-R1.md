# M355 R1 report: dark siren check exclusion

## Budget

| reading | meter |
|---|---|
| start, Thu Dec 17 10:09:47 PM CET 2026 | empty output (no state yet) |
| before this report, Thu Dec 17 10:11:25 PM CET 2026 | M355-darksiren-check-exclusion cc tokens 117k cap 0.8M wall 0h01m/2.0h cost: known warned - capped - at 2026-12-17T22:10:58+01:00 |

Asked 0.5 M, cap 0.8 M, wall 2 h.

**Finished. The format step passes with the exclusion, the approval row is on the branch, and the frozen code is untouched.**
For the overseer: the later landing of the format round **will conflict in two files, the ledger included**. The page expected the ledger to merge cleanly. Keeping both sides resolves each (§ Scope 4).

**The last commit is blocked.** The changes of scopes 1 to 3 are committed (`17f8ee61`). This report, the staged card and the last lines of CLOCK.txt are complete on disk but not committed: git finds a leftover lock, `/home/ops/Repositories/darksiren-emri/.git/worktrees/M355-darksiren-check-exclusion/index.lock` (0 bytes, 22:10:59). At 22:13:37 it was unchanged, and no git process was running. It appeared while this round's card pre-flight ran; what left it is not known. It was not removed, because this session's rules forbid editing files under that checkout. To finish, from the worktree root:
```
rm /home/ops/Repositories/darksiren-emri/.git/worktrees/M355-darksiren-check-exclusion/index.lock
git add -f .planning/missions/M355 && git commit -m "M355 R1: 4 and 5, card staged, REPORT-R1"
```

## Scope 1: the approval row

`git diff main --numstat -- docs/gates/PHYSICS-GATE-LEDGER.md` → `1 0`. `cmp` of the two added lines: identical. Nothing else was taken from `036e45e5`.

On this branch:
```
+| 2026-12-16 | 1cf0dabf | presented | APPROVED (author, card m344-r1 Q1, 20:58: "Approve the method") | analysis/rank1/misfit.py; analysis/rank1/misfit_readout.py (no physics-trigger file; nothing under darksiren_emri/ changes — R24/C-26) | Supersedes the PENDING-AUTHOR row of 2026-12-16 for M344 (D6, docs/derivations/rank1_information_budget_ADDENDUM_A6_20261216.md); booked 2026-12-17 by mission M351 on its mission branch. Covers D6 and the M344 files computed under it as filed (results/misfit_r1_20261216/); those files are not edited and their own text still says provisional. Not covered: the cause of the misfit (stays open), the detection-model lead, any change of population law, anything the card did not ask, any vault row. Rows above not edited. |
```
In `036e45e5`:
```
+| 2026-12-16 | 1cf0dabf | presented | APPROVED (author, card m344-r1 Q1, 20:58: "Approve the method") | analysis/rank1/misfit.py; analysis/rank1/misfit_readout.py (no physics-trigger file; nothing under darksiren_emri/ changes — R24/C-26) | Supersedes the PENDING-AUTHOR row of 2026-12-16 for M344 (D6, docs/derivations/rank1_information_budget_ADDENDUM_A6_20261216.md); booked 2026-12-17 by mission M351 on its mission branch. Covers D6 and the M344 files computed under it as filed (results/misfit_r1_20261216/); those files are not edited and their own text still says provisional. Not covered: the cause of the misfit (stays open), the detection-model lead, any change of population law, anything the card did not ask, any vault row. Rows above not edited. |
```

## Scope 2: the one step of the check

```diff
diff --git a/.github/workflows/ci.yml b/.github/workflows/ci.yml
index 310666bd..2749af83 100644
--- a/.github/workflows/ci.yml
+++ b/.github/workflows/ci.yml
@@ -25,8 +25,11 @@ jobs:
       - name: Ruff lint
         run: uv run ruff check darksiren_emri/ darksiren_emri_test/
 
+      # Leaves out darksiren_emri/bayesian_inference/bayesian_statistics.py: it is not in the house
+      # format, and the code under darksiren_emri/ is frozen until the blind test is opened (C-26).
+      # Remove the --exclude when the format fix has landed after the unseal.
       - name: Ruff format check
-        run: uv run ruff format --check darksiren_emri/ darksiren_emri_test/
+        run: uv run ruff format --check --exclude darksiren_emri/bayesian_inference/bayesian_statistics.py darksiren_emri/ darksiren_emri_test/
 
       - name: mypy
         run: uv run mypy darksiren_emri/ darksiren_emri_test/
```
Run with the main checkout's `.venv/bin/ruff`, from the worktree root:
```
ruff 0.15.5
OLD  ruff format --check darksiren_emri/ darksiren_emri_test/
Would reformat: darksiren_emri/bayesian_inference/bayesian_statistics.py
1 file would be reformatted, 230 files already formatted
exit 1
NEW  ruff format --check --exclude darksiren_emri/bayesian_inference/bayesian_statistics.py darksiren_emri/ darksiren_emri_test/
230 files already formatted
exit 0
yaml.safe_load(.github/workflows/ci.yml)   exit 0
```

## Scope 3: what the repository's rules ask for

- **The freeze rule asks for nothing.** C-26: "`darksiren_emri/` tree `71acb98b…`, dirty count 0; strict HEAD == H_code; no code change before T-1". The erratum it points to, E-4: "No code change under `darksiren_emri/` before the unseal row (R24)"; for code outside the folder it pins only the draw script, the sealed submit and the reader. So there is no CONVENTIONS, THREAD or further ledger row.
- **The commit gate asks for a CHANGELOG entry.** `CLAUDE.md` makes `/pre-commit-docs` mandatory, and it says: "Every commit should have a changelog entry unless it is trivially small (typo fix, comment-only change)". This change alters what the check does, so one entry was added (`5 0`).
- The same table asks for `/check` (with the test suite) before a commit. Not run: the page forbids the suite and the type check here.

## Scope 4: the trial merge with the format round

`git merge-tree --write-tree HEAD mission/M351-darksiren-format-one-file` (at `6ae4ddcd`) → **exit 1, two conflicts**. No checkout was touched.

| file | result | what to do at that landing |
|---|---|---|
| `docs/gates/PHYSICS-GATE-LEDGER.md` | **CONFLICT** | keep both sides |
| `CHANGELOG.md` | **CONFLICT** | keep both sides: both rounds add an entry at the same place |
| `darksiren_emri/bayesian_inference/bayesian_statistics.py` | clean | folder becomes `b72d7483…`, the format round's recorded hash |
| `.planning/research/CONVENTIONS.md`, `.planning/research/THREAD.md` | clean | nothing |
| `docs/FREEZE_REFORMAT_20261217.md`, `.planning/missions/M351/` (11 files) | clean, new files | nothing |
| `.github/workflows/ci.yml` | not touched by that round | the exclusion stays until it is taken out |

**Why the ledger conflicts.** Both branches add the same approval row, and the format round then adds its own row directly below. Git sees two different additions at one place. The conflict block holds only that second row, with an empty side on ours. It comes from scope 1 itself: the same trial from `9b463673`, before the CHANGELOG entry, conflicts in the ledger too. Avoiding it would mean merging `036e45e5` itself, which brings that mission's clock file; the page rules this out.
Tested: `git merge-file --union` on the ledger gives exactly the format branch's version, so no row is doubled. On the CHANGELOG it gives both entries.
This holds for today's main. Rows that land in between will widen the conflict.

## Scope 5: the fingerprint

```
start  71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d
end    71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d
```
`git diff main --stat`, with the mission folder left out:
```
 .github/workflows/ci.yml          | 5 ++++-
 CHANGELOG.md                      | 5 +++++
 docs/gates/PHYSICS-GATE-LEDGER.md | 1 +
 3 files changed, 10 insertions(+), 1 deletion(-)
```
No path under `darksiren_emri/`. Removed lines: ledger 0, CHANGELOG 0; THREAD and CONVENTIONS not changed.

## Card pre-flight

Card `m355-r1`, staged in `publish-round-r1/`, not published. Run on a temp copy of the live index, since removed.
```
publish-preview.sh … --live-repo <temp> --no-check
  SKIPPED (--no-check): reachability not verified      exit 0
previews-lint.mjs <temp>/app/public/previews/index.json
  no line names m355-r1; notes on older cards only     exit 0
71-card-size.sh check entry.json
  m355-r1	228                                          exit 0
```
The summary has 57 words (limit 60).

## Least certain

1. The CHANGELOG entry. The freeze rule does not ask for it; the commit gate does. Without it, that landing has one conflict instead of two.
2. The new command was run here, not on GitHub. The first run after the landing is the real proof.

## Left out

- The hanging test (`test_run_cell_venue_grain_dispatch_and_equality`) is untouched and can still cause a failure mail.
- No test suite, no mypy, no push, no landing, no cluster command, nothing sealed opened.
- The start message asked for subagents; the mission page forbids helpers, so none was used.
- Refused commands: none.
