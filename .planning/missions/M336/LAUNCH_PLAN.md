# The blind test (T-1, stage (m2)): launch plan, from the Land tap to the verdict

Mission M336, round 1, 2026-12-15; brought up to date in round 2 the same day, and by mission M337 on 2026-12-15.
A plan, not a rule: the rules are `ERRATUM_m2_R27_R28.md`, `UNSEAL_CEREMONY_m2.md`, `PREREG_EXP-MTC-T1.md`
(ratified 2026-10-20), `ERRATUM_m2_20261215.md` (ratified 2026-12-15) and `ERRATUM_m2_20261215_pairing.md`
(ruled 2026-12-15 19:42). Where this plan and a rule differ, the rule binds.
Steps 0, 2 and 3 are done and the package is landed (step 1); no step from 4 on has run. **"Round 2" below** means the round that builds the reader and the
sealed submit. The mission's own round 2 only booked the reads and the ratification, so that work comes after it.

**Deadline: verdict by 2027-01-31, end of day Europe/Berlin; launch by 2027-01-15.** This is the
author's answer of 2026-12-15, "Verdict by 31 January" (block X2 of the new note, ratified
2026-12-15 15:37). From 15 December that leaves 31 days for steps 0 to 14, and 16 days for steps 15 to 25.
The run crosses about 2027-01-28, so **the owner extends the workspace before the launch** (X4).

**Of the three things between the Land tap and the first GPU job, none is open:**
1. the author's ratification of the note: done, 2026-12-15 15:37 (`RATIFICATION.md`);
2. the seeds of the pool's tasks 0–19: read on the cluster (`P2_PARAMS.env`; the link of task 0 was read,
   tasks 1–18 are inferred, see `reads/READS_RECORD.md`);
3. his ruling on the pairing check: given 2026-12-15 19:42, "Compare the shared columns"; written as
   `ERRATUM_m2_20261215_pairing.md` and applied by `p2_pairing_gate.py` (mission M337).

## 1. The steps in order

Who: **owner**; **runner** (the session on his laptop that he starts and tasks himself); **brain** (a
mission executor on the brain host); **reader** (a fresh session that sees the whitelist only);
**verifier** (top tier); **overseer**.

| # | step | who | preconditions | queue and wall time (source) | if it fails |
|---|---|---|---|---|---|
| 0 | Cluster reads R-0 to R-5 (`READS_SHEET.md`) | owner gives the line; runner | the overseer's check of the sheet; the card that names the additions | **done** 2026-12-15, 15:39 to 15:41, no red line (`reads/READS_RECORD.md`) | a red R-2 line stops T-1; never a re-pin |
| 1 | Ratify the note (**done** 2026-12-15 15:37); Land the package (**done**, `ca18c2d0`); main is on `origin` | owner | fresh PASS of this round | — | not landed: no P2, no sealed scripts |
| 2 | Ruling on the pairing check (**done** 2026-12-15 19:42, "Compare the shared columns"; applied by mission M337) | owner | the card with the two facts and the options (published 2026-12-15 15:56) | — | no ruling: no pilot |
| 3 | `P2_PARAMS.env` on main | brain: written 2026-12-15 (seed 54000, 100 steps, mixture on); on main with step 1 | R-3/R-3b read plainly | — | ambiguous seeds go back to the author |
| 4 | P2: checkout to the landed commit, pre-flight, **pilot** task 0 | owner gives the line; runner (`P2_SHEET.md`) | 1, 2, 3; empty queue | queue not on record; ≤ 30 min (`cluster/inject.sbatch:19`); tasks of 100 events took ≤ 8:06 min (`PILOT3_READOUT.md`) | not READY, or git refuses the move: stop, owner |
| 5 | Pilot check: `p2_pairing_gate.py --pilot` | brain, never the overseer | `P2_PILOT.DONE` | minutes, CPU | below 95 %: pool stops, author rules |
| 6 | P2 tasks 1–19; fetch; checkout restored | runner | verdict file says `GO` | queue not on record; ≤ 30 min per task; ≤ 10 GPU-h in all (`POOL_OPTION_MEMO_m2.md:70`) | a task not COMPLETED: stop, new sheet |
| 7 | **Round 2**: the gate on all 20 tasks, once, with its diagnostic read beside the verdict (§ 8); the reader with its instrument check; the resolved-flag check; the sealed submit and its job scripts, with tests | brain | `P2.DONE`; the note ratified; the reads green | hours of one session; not on record | gate FAIL or unpaired: P1 (§ 6) |
| 8 | Round 2 lands; main is on `origin` | owner | fresh PASS | — | — |
| 9 | H_code chosen (§ 2); checkout moved to it | owner chooses; runner moves | 8; all L-0 items (§ 3); empty queue | — | git refuses the move: stop, owner |
| 10 | Pre-flight at H_code (§ 4) | runner | 9 | minutes | not `READY ✓`: no submission (C-19) |
| 11 | **Pre-draw row** committed | brain | 9, 10; gate value; blob hashes; BASE_SEED; N_tasks | — | no row, no draw |
| 12 | **The draw** (§ 5) | owner, his own terminal | 11 | seconds | refused: nothing is drawn, the one draw is not used up |
| 13 | **Post-draw row** committed | brain | the receipt the owner pastes | — | no row, no submission |
| 14 | Submit the sealed chain | runner (or owner: open [RULE] for round 2) | 13 | — | a submit that fails before any job exists is repeated unchanged |
| 15 | Simulate, N_tasks on GPU | cluster | 14 | 30 min per task (`cluster/simulate.sbatch:36–38`); N_tasks still not on record after R-1 (§ 9); GPU queue not on record | § 6 |
| 16 | Merge, then prepare | cluster | `afterany` on 15 | ≤ 30 min, 1 core (`cluster/merge.sbatch:24`) | § 6 |
| 17 | Evaluate, 55 nodes | cluster | 16 | 55 × 16 cores × about 6.3 min ≈ 92 core-h, cap 94 (`POOL_OPTION_MEMO_m2.md:133`); limit 45 min per task (`cluster/a18_ma1d_headreadout_iiib.sbatch:72`) | § 6 |
| 18 | Monitoring | runner | from 14 | `squeue` and `sacct` only (§ 4) | — |
| 19 | Retrieval, whitelist only, with md5s | runner | 17 complete, 55 of 55 | minutes | a wrong md5: fetch again |
| 20 | Resolved-flag check | committed script from round 2; prints pass or fail and a token count | 17 | seconds | red: NO-READ |
| 21 | **Pre-unseal read**: instrument check first, then the moments | reader | 19 | minutes | instrument check void: NO-READ |
| 22 | `PRE_UNSEAL_MOMENTS_m2.json` committed; its sha256 in a ledger row | brain | 21 | — | no row, no unseal |
| 23 | **Unseal** (§ 5) | owner, his own terminal | 22 | seconds | sealed file lost: NO-READ |
| 24 | Commitment check; ceremony gates G-1 to G-4, g-population | runner fetches; verifier checks | 23 | minutes | any red: NO-READ |
| 25 | **The cell**, by E-2 then E-3 | verifier | 24 | minutes | moments differ from 22: fix, not a re-read |
| 26 | Disposition card | overseer; owner rules | 25 | — | no consequence without his ruling |

A verdict exists at step 25, when the unseal row holds a banked cell (E-7).

## 2. H_code

- **Proposed; the author chooses it on the launch round's card:** a commit on main that holds round 2's
  scripts, with `git rev-parse H_code:darksiren_emri` =
  `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`. It is recorded in the pre-draw row.
- The move, through `cluster/agent_ssh.sh run`, in `~/darksiren-emri`: `git fetch origin`, then
  `git checkout --detach <40-hex H_code>`. **Never by a branch name:** the cluster's own `main` may
  still be the old main, whose `darksiren_emri` tree is `91446066…` (`THREAD.md:106–107`).
- The owner's modified file (`cluster/graph1_s0b_truth_hbounds060.sbatch`) is saved first and restored
  at the end, as M329 did. Git **will** refuse the move while his edit is in place. Clearing it is his
  act, or the runner's on his word in that session. Any other refusal is a stop for him.
- The checkout stays at H_code from the draw through the last sealed job. The ledger rows are
  committed on the brain host after H_code; they never move the cluster checkout.

## 3. Preconditions of the draw (L-0)

| item | state on 2026-12-15 |
|---|---|
| erratum 1 ratified, hashes in THREAD | done; nine hashes recomputed equal today |
| erratum 2 (`ERRATUM_m2_20261215.md`) ratified | done, card `m336-r1`, 2026-12-15 15:37 |
| M65 landing (`387cf33f` in main) | done |
| H_code on main with the frozen tree | after round 2 lands |
| R-1 to R-3 green | run 2026-12-15; R-2 4 of 4 equal; R-1 and R-3 had no expected value |
| P2 run and gated, or P1 chosen | waits on steps 4–6 |
| pre-flight `VERDICT: READY ✓` | at step 10 |
| reader, sealed submit and job scripts committed, blob hashes noted | round 2 |
| workspace `emri2` long enough (ends 2027-02-11 21:03:35) | the owner extends before about 2027-01-28 |

## 4. Pre-flight and monitoring

**Pre-flight.** `ssh bwunicluster 'bash -s' < cluster/preflight.sh`, run by the runner from a clone at
H_code, must say `VERDICT: READY ✓` before the submit (C-19). At `d9e50179` it says NOT READY (that
commit names the expired workspace `emri`), so it is run only after the move. Same script through the
wrapper: `cluster/agent_ssh.sh run 'bash ~/darksiren-emri/cluster/preflight.sh'`.

**Monitoring the sealed run:**
- `squeue` and `sacct` only, with the fixed field list
  `--format=JobID,JobName,State,Elapsed,ExitCode,NodeList`.
- Never `sacct --env-vars`, never the field `SubmitLine`, never `scontrol show job`, never
  `scontrol write batch_script`.
- Never `ls` of the run directory: the true value is in a log file's name there.
- Retrieval copies by explicit path only: `simulations/posteriors*/h_*.json` and
  `simulations/diagnostics/event_likelihoods.csv`, with an md5 list taken on the cluster. Never the run
  directory, never `logs`, `run_metadata_*`, `provenance_*` or a CRB file.
- Simulate tasks that end in TIMEOUT are normal. They run to their limit, and the merge follows with
  `afterany` (`cluster/simulate.sbatch:30–35`).

## 5. The three commands that touch the seal (L-1, U-1, U-2)

**The draw: the owner, in his own terminal, logged in on the cluster login node. Never in the laptop
runner's session, never through `agent_ssh.sh`.**

```
cd ~/darksiren-emri && source cluster/modules.sh && source "$VENV_PATH/bin/activate" && python scripts/sealed_mock/draw_sealed_h.py draw --erratum results/campaign51_20260728/realistic_20260729/graph1_20260901/exec/r-sealed-mock/ERRATUM_m2_R27_R28.md --params-sha256 0df280258bc1523f1c5c91cb1fd11745e595843e438dd3175293908c23200715 --h-code <H_code>
```

- Why his own terminal: the script refuses only when `CLAUDECODE` or `CLAUDE_CODE_ENTRYPOINT` is set in
  its own environment. ssh does not carry the laptop session's environment to the cluster, so a draw
  sent through `agent_ssh.sh` would **not** be refused.
- Why the venv's Python: the script needs Python 3.11 or later (`datetime.UTC`). The cluster venv has
  3.13.3.
- It prints the public receipt only: commitment, params hash, H_code, time. He pastes that receipt.

**The unseal (U-1): the owner, same place, after step 22.**

```
python scripts/sealed_mock/draw_sealed_h.py unseal --commitment <launch-row commitment>
```

It prints h_inj, the salt, both commitments and `match`. He pastes it into the unseal row together with
the sha256 of `PRE_UNSEAL_MOMENTS_m2.json`.

**The check (U-2, G-3): anyone, from the quoted values.** It must print `match: true`.

```
python scripts/sealed_mock/draw_sealed_h.py verify --h-inj <6dp> --salt <hex> --commitment <launch-row value>
```

## 6. Failure paths

| event | what follows |
|---|---|
| P2 FAIL, or FAILED (unpaired), before the draw | **P1**: a fresh sealed pool, ≤ 250 GPU-h. Its own [DO], its own round. Nothing has been drawn |
| pilot below 95 % | the pool stops; the author rules between a script fault and P1 (X7) |
| any red gate (E-6) | NO-READ: nothing is banked, the seal is spent |
| a lost or failed sealed job | diagnosed by exit code and `sacct` only; resubmitted unchanged (same H_code, same seed) by the sealed submit's resubmit mode; never with a changed input (B-2) |
| a log is needed for the diagnosis | the author reads it, or it waits for the unseal |
| the sealed file is lost before the unseal | NO-READ, the seal is spent |
| an agent opened forbidden material | blindness breach: NO-READ, the seal is spent |
| the workspace nears its end | the owner extends before about 2027-01-28; after that the pre-flight says NOT READY and blocks every submission and resubmission |
| the laptop or its login socket drops | submitted jobs keep running; the owner logs in again and restarts the runner |

## 7. Job shape, against the owner's rule of 2026-12-14

His rule: the time limit is the measured need plus a small margin; independent pieces go as an array of
short jobs; several partitions only after one short test job on each.

| job | shape | against the rule |
|---|---|---|
| P2 pilot, then pool | array of 1, then 19 tasks; 1 GPU; 30 min; `gpu_a100_short` | one partition (the pairing compares with rows made on A100s); the test job comes first. **The limit is above the need:** 100 events took ≤ 8:06 min. It stays at 30 min until the author says otherwise, as the registered cost (≤ 10 GPU-h) assumes it |
| sealed simulate | array of N_tasks; 1 GPU; 30 min | tasks fill their limit by design. `simulate.sbatch` names four partitions; one test job on each is owed first, or one partition. Round 2 states it |
| merge and prepare | 1 core; 30 min; `cpu,cpu_il` | short |
| evaluate | array of 55; 16 cores; 45 min; `cpu_il` | need about 6.3 min per task: round 2 proposes a shorter limit |

Queue times on record for this account (CPU only): 7 h 18 min for a 1.5-hour one-core job
(2026-12-13/14), 44 s for a 12-hour job (2026-12-14). **No GPU queue time is on record;** the pilot
gives the first one.

## 8. Reading the gate's result (added 2026-12-15, round 2)

Whoever runs `p2_pairing_gate.py` on the full pool reads
`diagnostics_not_verdict_bearing.max_rel_diff_SNR_times_dL` in its JSON **beside** the verdict, and reports
both. The gate compares the two surfaces at d_L bin centres only. A row whose horizon moves but stays between
two centres does not show in the verdict: in the fresh check of round 1, one row with its SNR raised by 40 %
gave PASS at 5.6e-16, and the diagnostic showed 0.4. How closely the GPU repeats an SNR is not on
record, so no normal value can be named yet. The diagnostic does
not change the verdict; a large value beside a PASS is reported to the author.

Since mission M337 (2026-12-15): P2-0 compares the columns both files of a task have, except `h_inj`,
`luminosity_distance`, `SNR` and `code_rev` (`ERRATUM_m2_20261215_pairing.md`, block X8). The JSON names them
under `compared_columns` and lists the columns only one side has; E-5's literal fraction is printed as
`match_fraction_e5_literal`, a diagnostic. If the compared columns lack `z` or `M`, or differ between tasks,
the gate refuses (exit 2): a refusal produces no verdict; what follows is the author's decision. The refusal,
the row matching and the literal diagnostic are choices of mission M337, not his words (the note's
implementation notes).

## 9. What read R-1 shows (added 2026-12-15, round 2)

Source: `reads/READS.txt`, R-1.1 and R-1.2.

- **The run of record, seed61000: N_tasks was not read plainly.** The count of `run_metadata_*.json` under
  `run_20260729_seed61000/simulations/` is 1, which is not a task count. The number of simulate tasks for the
  sealed run is still to be proposed in round 2 and ruled by the author.
- **Another run, for scale only: h = 0.67, seed 64000** (jobs 6090909 to 6090912). 100 simulate tasks, each
  at its 30-minute limit (TIMEOUT, 00:30:00 to 00:30:29), about 50 GPU-h; 41 evaluate tasks on 16 cores,
  about 3 minutes each (00:02:52 to 00:04:15); merge 27 s; combine 2 min 4 s.
- No partition was read: the table has no such column.
