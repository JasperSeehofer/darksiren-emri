# M329 — CHECKPOINT-1 (round 1, brain executor), 2026-12-14 01:01 CET

**Why this checkpoint:** the page's wait limit for Step S was reached. I made 12 bounded waits of up
to ten minutes each (23:13 to 01:01 CET) and `from-laptop/STEP_S.DONE` did not arrive. No gate S
verdict has been written. **Step L has not been submitted and must not be submitted** until
`to-laptop/STEP_S_VERDICT.txt` starts with `GO`. The overseer spawns the resume round with round 1's
prompt and this file.

## Done in round 1 (branch `mission/M329-darksiren-cluster-chain-a4`, base `main` 470023db)

| item | commit | what |
|---|---|---|
| 1 | `2ef2e028` | A4 committed verbatim from the approved draft (md5 `fa681176…`). The only changes are the slots: width variant A with the owner's words, ruling (i), and the approval of 2026-12-13 21:27. A4 md5 `1d84224a5a52ad8393bfedacce247e5d`, with a pointer in THREAD.md. The md5s of the parent, A1, A2 and A3 are unchanged. |
| (scripts) | `29798e0b` | `step_s.sbatch` (`e651bb04c2d4105d0e12d3adba348cfe`) and `step_l.sbatch` (`2e5403a86c45f30110f93c9ccb2cdb7f`) are copied in `.planning/missions/M329/jobs/`. They were handed to `to-laptop/` with their `.md5` files, then `A4-REGISTERED.DONE` was written (22:09:19Z). |
| 2 | `8b870cba` | D4, `docs/derivations/rank1_information_budget_ADDENDUM_A4_20261213.md`, and its ledger row `presented / PENDING-AUTHOR`. |
| 3 | `934f0a27` | New files: `analysis/rank1/a4_best_fit_width.py` (variant A denominator), `a4_compare.py` (A4 §6–§8) and `a4_readout.py` (§9, §10), with 19 tests in `darksiren_emri_test/rank1/test_a4_*.py`. Tests, ruff, format check and mypy are clean on the new files. Comparing round 3's folder against itself gives PASS. |
| 4 | (cluster runner) | `from-laptop/PREFLIGHT.txt` (md5 `037a610b…`) and `PREFLIGHT.DONE` (23:31:42). The cluster checkout is at `a6160929` (detached) with both trees as pinned and a clean `analysis/` and `darksiren_emri_test/`. Repo pre-flight: READY ✓ (one pre-existing warning: 72 unregistered dataset dirs). `workspace_check`: OK ✓. Venv versions: Python 3.13.3, numpy 2.4.3, scipy 1.17.1, emcee 3.1.6. Queue empty. `emri2` expires 2027-02-11 21:03:35. |

`git diff --name-status main...HEAD` shows only added files plus appends to THREAD.md and the
ledger. Removed lines: 0. Freeze tree `darksiren_emri` is `71acb98b…`.

## Events worth the record

- **23:27, runner stop.** Git refused `git checkout --detach a6160929`. The cause was the owner's
  uncommitted edit to `cluster/graph1_s0b_truth_hbounds060.sbatch`: `PIN_COMMIT` had been replaced
  by `d9e50179` in two lines (md5 `9d38c636…`; the diff is in PREFLIGHT.txt). **23:31, resolved:**
  "owner had the runner clear the edit". The checkout then went through. **Consequence for item 9:**
  the restore cannot leave "the modified file as it was found", because the edit is gone at his
  instruction. The diff is on record so he can re-apply it. This is a [RULE]/author note for
  REPORT-R1, not a stop.
- **Date token.** Both scripts fix `rank1_a4_20261213` (A4 §5: the UTC date of the first
  submission). If Step S was submitted after 2026-12-14 00:00 UTC (01:00 CET), the folder name and
  A4 §5's rule disagree. The resume round reads the submission time in `STEP_S.DONE` and, if they
  differ, records it as a [RULE] item. It does not rename anything.
- **Not known:** whether Step S was submitted, its job id and its state. The runner has not written
  any file since `PREFLIGHT.DONE`.

## What the resume round does (finish item 5 from the fetch on, then items 6–7)

1. Read `from-laptop/` for `STEP_S.DONE`, `STOP.txt` or a new note. Wait at most 12 bounded calls
   of up to ten minutes. If the wait runs out again, update this checkpoint and end.
2. Copy `from-laptop/first_block/` to `results/rank1_a4_20261213/first_block/`. Check every md5
   against the runner's list, which was taken on the cluster. Force-add `run_metadata.json`.
3. On the brain host, under the host rules, run
   `python -m analysis.rank1.a4_compare --new results/rank1_a4_20261213/first_block/headline_seed61000 --stage S --out results/rank1_a4_20261213/first_block/COMPARISON.json`.
   Read only (a)–(c) and the record of node, processor and versions. **Never** read the job's
   R_post, posterior or κ curve (A4 §6).
4. Write `to-laptop/STEP_S_VERDICT.txt`. The first line is exactly `GO` or `STOP`:
   - `GO` if the rule is "PASS: bit-identical".
   - Under ruling (i), "Read within a stated tolerance — and only if we can explain why it
     mismatches.": `GO` only if `within_tolerance` holds **and** a cause is documented from
     `step_s_record_<job>.txt`, namely the processor model, numpy's BLAS from `show_config`, and
     threadpoolctl, against round 3's AMD EPYC Genoa with OpenBLAS 0.3.31.dev. Write the cause into
     the file. A run read this way carries "not bit-identical to round 3 (read as a new chain)".
   - Otherwise `STOP`. The word is MISMATCH (A4 §10 row 2). Follow item 5's stop condition: the
     runner restores the checkout, then items 10–11 run on what exists.
   - Files missing: write `STOP` with the reason "files missing". Hand over a second script for
     `first_block/headline_seed61000_2/` (A4 §6: once, unchanged except the folder).
5. After a `GO`, wait at most three ten-minute calls for `STEP_L_SUBMITTED.DONE`. Record the job
   id, the submission time and the latest expected end (start + 12 h) in this file's successor.
   Commit "M329 R1: checkpoint". End the session. No session waits through the long job.

## For round 2 (unchanged from the page)

Do items 8–11 as the page says. The command for the variant A denominator is
`python -m analysis.rank1.a4_best_fit_width --pre_chain results/rank1_a4_20261213/joint/headline_seed61000/pre_chain.json --out results/rank1_a4_20261213/factor`.
It runs the fiducial check first, which must reproduce 0.03838280800741192 bit for bit. Then run
`python -m analysis.rank1.a4_readout --a4 results/rank1_a4_20261213 [--not_bit_identical]`.

## Least-confident decisions so far

- The width-variant line gives the letter A followed by the owner's full answer verbatim,
  including "Otherwise we can also stick to the curvature width". The registered reading is the
  overseer's of 22:08: the grid width decides, and the curvature width is printed beside it and
  never chosen after a look. D4 says this too.
- Partition `cpu_il` was chosen by me for both jobs (A4 §3 requires a CPU partition that is not
  `dev_*`, the same for both jobs).
- The formatting of the four new files was applied from `ruff format --diff` with `patch`. The
  formatter never wrote to the tree.
