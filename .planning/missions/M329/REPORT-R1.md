# REPORT-R1 — M329, the long cluster chain read out (amendment A4)

**Headline.** The word on record is **DIFFERS (A4), below: R_Lap(table) outside on the same side: round 1's misfit is a candidate, not a finding; provisional (C-10)**. On the seed61000 table, F_A4 = **2.483 ± 0.057** (Monte Carlo error; one table, provisional), against the model band 2.541–4.463. Round 3's UNDEFINED stays on record beside it. (`results/rank1_a4_20261213/A4_READOUT.json`, row 7 of A4 §10)

**The word is a close call.** F_A4 lies 0.058 below the band's lower edge, which is 1.02 Monte Carlo errors. The edge is itself uncertain: it comes from 32 simulated tables, and round 3's bootstrap interval for it is 2.258–2.841 (`results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json`, `band.boot_p2_5`), which contains F_A4. A4 §12 said before the run that Monte Carlo noise might decide the word. A4 reads the point value, so the word is DIFFERS; it is not strong evidence of a difference.

**Rulings it was read under.**
- Width variant **A**, the owner's words: "A new grid width — If we see room for improvement we can go for the new grid width. Otherwise we can also stick to the curvature width". The grid width decides. The curvature width is only printed beside it.
- Ruling (i), the owner's words: "Read within a stated tolerance — and only if we can explain why it mismatches." It was not needed, because both jobs matched round 3 bit for bit.
- Settling: A4 §9's default, settled only at a check made by 600 minutes (36,000 s).
- Under variant A nothing is skipped.

## What was read

| quantity | value | source |
|---|---|---|
| chain | settled at 1,750 steps, 14,906 s of 36,000 s; τ_max 53.11 (30 τ_max = 1,593), last change 2.7 %; the code's own flag agrees | `joint/headline_seed61000/chain_log.jsonl` |
| s.d. of h, population free | 0.04211; mean h 0.3759; 99 % interval 0.2877–0.5004, clear of the support | `A4_READOUT.json` |
| σ_A4, the new denominator | 0.016958; mass near the edges 9e-16 | `factor/best_fit_width.json` |
| check at the fiducials | 0.03838280800741192, bit-identical to round 3 | `factor/best_fit_width.json` |
| flag: non-Gaussian | true (F_A4 / R_Lap(table) − 1 = +0.152; R_Lap(table) 2.1562) | `A4_READOUT.json`; the ratio by hand check |

Beside it, never deciding (all from `A4_READOUT.json`):
- Curvature width (0.016690): 2.523 ± 0.058, also below the edge, by 0.018.
- Registered R_post (denominator at the fiducials, 0.038383): 1.097 ± 0.025.
- κ curve at prior widths 0.125 / 0.25 / 0.5: 1.585 / 2.004 / 2.483 with the new denominator, and 0.700 / 0.885 / 1.097 with the fiducial one. The file marks every point as not resolved.

## Comparisons with round 3

- **Step S** (job 9415023): PASS, bit-identical on A4 §6 (a) to (c) (`first_block/COMPARISON.json`). It ran on an Intel Xeon Platinum 8358; round 3 ran on an AMD EPYC Genoa (CHECKPOINT-2).
- **Step L** (job 9424493), at 1,000 steps: PASS, bit-identical. `pre_chain.json` is byte-identical, the chain-log lines at 250, 500, 750 and 1,000 steps are equal, and the 893 stored steps both chains share (107–999) are equal (`joint/COMPARISON.json`). This run is round 3's chain, finished.

## D3 is booked; D4 is not approved

The APPROVED row for D3 is in the gate ledger (`fb245eac`). It covers D3 and the round-3 files as filed. It does not cover D4 or any A4 number: **every A4 number stays provisional while D4 is PENDING-AUTHOR.** The last line of `A4_READOUT.md` ("D3 and D4 await the owner") is out of date: only D4 does. That line is fixed text in `a4_readout.py:272`; neither the code nor the generated file was edited.

## Least-confident decisions

1. **How much the word can carry.** See "The word is a close call". Reading DIFFERS as a finding would overstate it.
2. **The D3 row's text.** The page gives none, so it follows the round-2 prompt. The commit-ref is the presenting commit (`945ec985`), as in the 2026-12-10 APPROVED row.
3. **[RULE] What counts as "a documented cause".** The overseer fixed this on 2026-12-15, before any number was seen: a difference counts as explained only if the two jobs' records differ in processor model, library version or BLAS. It was not used, but the owner can overturn it.
4. **The card asks one question.** The page's second question ("what next") was dropped by overseer ruling of 2026-12-15, because the owner answered it on card `m320-r3`. The page's replacement question would also have served rows 4 and 5; that reading was not needed.
5. **The `DATA_INVENTORY.md` line sits at the end of the file,** not in its tables, because only appends are allowed. The old dates at lines 29 and 409 are still there.
6. **The Law-10 merge** ("no merge" in the page's Non-goals is read as "no merge into main"). `main` had not moved from 470023db, so it changed nothing.
7. **The Monte Carlo error** is A4's registered one: 20 batches of 82 steps, each only about 1.5 τ long. In my scratch check (not filed), longer batches gave 0.046–0.062 and an effective-sample estimate for a Gaussian gave 0.079. On any of these, F_A4 is within about 1.3 errors of the edge.

## Checks on the read-out

- **Hand check** (scratch script, not filed): settling, burn-in, s.d. of h, F_A4 and its error, the 99 % interval, the curvature ratio, the flag and the row all reproduce.
- **Adversarial self-check** (one top-tier subagent, read-only): the word stands and every number it checked reproduces. That includes the band edges from the 32 sets and σ_A4 from a 49-point grid (0.0169579). It did not check τ from the full chain (the burn-in is not stored), the full 802-evaluation run, how the band sets were generated, D4 or the tests.
- **Two defects, neither changes the word or is fixed here:**
  - `A4_READOUT.md` omits σ_A4, its edge mass and the κ curves, though A4 §10 asks for both denominators. They are in the JSON and in the table above.
  - `a4_readout.py` does not read `COMPARISON.json`; the mismatch status is set by hand.

## Budget

| reading | mission total |
|---|---|
| before this round (overseer, 12-15 08:36) | 1.27 M |
| after step 4 (16:52) | 1.41 M |
| after step 7 (17:04) | 1.50 M |
| after step 9 (17:10) | 1.75 M |
| before the card checks | 1.75 M (17:11, the meter had not refreshed since 17:10) |

The page prices round 2 at 0.7 M (0.2 + 0.2 + 0.3). The cap is 3.8 M; the fresh verifier still has to come out of it. The meter's wall figure (about 42 h) counts across the gap between rounds. This round started at 16:51:38.

## Items

| item | status | commit |
|---|---|---|
| 1 A4 registered | done (round 1) | `2ef2e028` |
| job scripts | done (round 1) | `29798e0b` |
| 2 D4 and its ledger row | done (round 1), PENDING-AUTHOR | `8b870cba` |
| 3 new code and tests | done (round 1) | `934f0a27` |
| 4 cluster pre-flight | done by the cluster runner | recorded in CLOCK.txt |
| checkpoint 1 | done | `f41fca7b` |
| 5 Step S and comparison | done, GO | `3595064e` |
| 6 Step L submitted | done by the cluster runner, 12-14 09:02:03 | `STEP_L_SUBMITTED.DONE` (hand-over) |
| 7 checkpoint 2 | done | `57b2d373` |
| 0 D3 approval booked | done (round 2) | `fb245eac` |
| 8 Step L banked, 9 restore recorded | done (round 2) | `7b118cdc` |
| 7L comparison at 1,000 steps | done (round 2), PASS | `25cf9476` |
| 10 denominator and read-out | done (round 2) | `b74d30ff` |
| 11 this report and the end card | done (round 2) | this commit |

**Final checks, at `b74d30ff`:**
- Fast suite: 2,080 passed, 31 skipped, in one piece. The 19 A4 tests pass again with the service variables set.
- ruff, format check and mypy are clean on the six new files.
- Against `main`: only added files, plus appends to THREAD.md, the gate ledger and DATA_INVENTORY.md; 0 removed lines.
- The freeze tree is `71acb98b…`, 0 dirty. Round 3's folder is identical to `a6160929`'s. The md5s of the parent registration and A1 to A4 are unchanged.

## Pre-flight record

| | Step S | Step L |
|---|---|---|
| job, node | 9415023, uc2n624 | 9424493, uc2n610 |
| partition | cpu_il | cpu_il |
| processor | Intel Xeon Platinum 8358 | Intel Xeon Platinum 8358 |
| Python, numpy, scipy, emcee | 3.13.3, 2.4.3, 1.17.1, 3.1.6 | the same |
| BLAS | scipy-openblas 0.3.31.dev | the same |
| submitted → started → ended (CET) | 12-13 23:32:02 → 12-14 06:50:21 → 07:56:15 | 12-14 09:02:03 → 09:02:47 → 13:25:34 |
| peak memory (MaxRSS) | 230,027 K | 227,522 K |

Sources: `step_s_record_9415023.txt`, `step_l_record_9424493.txt`, `STEP_S.DONE`, `JOINT.DONE`. Both jobs ran at `a6160929` with the registered trees. `step_l_time-v` does not exist, as with Step S; it is not required.

## Host log (round 2)

| step | end (12-15) | wall | peak RSS |
|---|---|---|---|
| comparison at 1,000 steps | 16:52:15 | 0.26 s | 37 MB |
| denominator and its check | 17:03:30 | 11 min 09 s | 241 MB |
| read-out | 17:03:44 | 0.83 s | 90 MB |
| fast suite | 17:10:49 | 4 min 33 s | 1,385 MB (limit 1,536 MB) |

- No waits for the host and no refused command.
- **My slip:** the hand check, mypy and the A4-test rerun ran under the memory limit but without a logged start, memory reading or peak RSS, so the host rule was not fully followed. The readings nearest to them were 3,134–3,655 MB free.
- Earlier runner stops, both resolved by the owner: git refused the checkout on 12-13 at 23:27 (`STOP_R2_resolved.txt`); the cluster login socket was gone on 12-14 at 08:59 (`STOP_L_socket_resolved.txt`).

## Restore and workspace records

- **Restore** (`RESTORED.DONE`, 12-15 12:05:44): the cluster checkout is back at `d9e50179` on `fix/p32d-classg-venue-repair`. The owner's modified file is as it was found (md5 `9d38c636…`), with 706 dirty entries as found. Left on the cluster: `~/M329_restore/` and the run folder.
- **Workspace:** `DATA_INVENTORY.md` now names the run folder and the new end date, 2027-02-11 21:03:35.

## Job shape for the next run

The overseer's reading of the owner's point of 2026-12-14:

(1) time limit = measured need plus a small margin;
(2) a time-budgeted chain is planned as resumable chunks of 2 to 3 hours chained by job dependency, with the random state saved and one test that a restart gives the identical result, and this is in scope before any registration;
(3) independent pieces (seeds, events, host sets) run as a job array;
(4) several partitions in one submission only after one short test job on each, and a bit-identity gate either pins one partition for the compared step or is registered as a tolerance;
(5) the start card states the job shape and the expected wait.

From the record: Step S asked for 1 h 30 and waited 7 h 18 min. Step L asked for 12 h, waited 44 seconds and used 4 h 23 min. Two jobs do not show how waiting time depends on the length asked for.

## What this run cannot show (A4 §11)

- Why the fit sits at h ≈ 0.37 with the mass-function slope at about +0.82. The optimiser finds that point before the chain starts, so a finished chain closes the row without explaining it.
- Anything blind: round 3's numbers were known when A4 was written.
- An answer to kill criterion 3.
- Anything about the seed62000 chain or band sets 33–64. Not run, not claimed.
- A number free of "provisional".

## Items for the author

1. **[RULE]** Approve the write-up of the factor (D4)? This is the card's question. Until then every A4 number is provisional.
2. **[RULE]** The overseer's test for "a documented cause" (least-confident 3). Unused here; it stands only if you let it.
3. **[DO]** Correct the old end date in `cluster/datasets.yaml:24` (it says 2026-11-22; it is 2027-02-11). An append-only round could not edit that file.
4. **[DO]** In a later round, fix the two read-out defects and the out-of-date closing line.

The restore left nothing different in the cluster checkout.

## Card checks

- Card size check: exit code 0 (2026-12-15 17:11:53).
- Publish pre-flight and lint against a temporary copy, never the live checkout: exit code 0 (2026-12-15 17:11:54).
- The size check was run again after this report was copied into the card folder; its result is in CLOCK.txt.
