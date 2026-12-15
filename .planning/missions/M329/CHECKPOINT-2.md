# M329 — CHECKPOINT-2 (round 1 resume, brain executor), 2026-12-14 08:32 CET

**Why this checkpoint:** the gate S verdict is written (**GO**, 08:02 CET). After the GO, the page allows three
bounded ten-minute waits for `from-laptop/STEP_L_SUBMITTED.DONE`. They ran from 08:02 to 08:31 and the file did
not arrive. No `STOP.txt` arrived either. The long job's submission is **not confirmed** from the brain side.
The runner looks for the verdict every five minutes until about 10:59 CET (three hours after `STEP_S.DONE`, 07:59).

## What was compared

- **The hand-over.** `STEP_S.DONE` (07:59:01 CET) reports job **9415023**: COMPLETED, exit 0:0, partition `cpu_il`,
  node `uc2n624`. It was submitted 2026-12-13 23:32:02 CET (22:32:02 UTC), started 06:50:21, ended 07:56:15 and
  waited about 7 h 18 min in the queue. **Date token:** the UTC date of the first submission is 2026-12-13, so
  `rank1_a4_20261213` agrees with A4 §5. CHECKPOINT-1's possible [RULE] item about the token is therefore void.
- **The bank.** `from-laptop/first_block/` was copied to `results/rank1_a4_20261213/first_block/`. All 11 md5s
  match `MD5_cluster.txt`, which was taken on the cluster. `run_metadata.json` was force-added. Round 3's four pins
  were re-checked in place and are unchanged. Commit `3595064e`.
- **`step_s_time-v_9415023.txt` is absent.** **Rule applied: A4 §6.** It names what Step S needs and what is read:
  files (a)–(c), plus the job's record of node, processor and versions (`step_s_record_9415023.txt`, present).
  The timing file is in neither list. The fetch list in `A4-REGISTERED.DONE` names it, but that list is a list of
  what to fetch, not a requirement. The script writes the file only when `/usr/bin/time` is executable on the node.
  So the file is **not required**. It is not a lost job, and the comparison's `files_complete` is true.
- **The comparison** (`analysis.rank1.a4_compare --stage S`, run on the brain host under the host rules) wrote
  `first_block/COMPARISON.json`:
  - (a) `pre_chain.json` is byte-identical to round 3's (md5 `604cc8c97d4e9f004357e3cb671c9077` on both). The MAP h
    differs by 0.0 and R_Lap(table) by a relative 0.0.
  - (b) The chain-log line at 250 steps is equal in `steps`, τ, `tau_max` and `moved`.
  - (c) The stored samples for steps 88–249 are equal (`numpy.array_equal`, 162 steps). This job's own burn-in
    was 43; round 3's was 88.
- **Never read:** the job's R_post, posterior and κ curve (A4 §6).
- **Processor note for REPORT-R1.** The job ran on an Intel Xeon Platinum 8358 with scipy-openblas 0.3.31.dev
  (DYNAMIC_ARCH, Haswell kernel), numpy 2.4.3, scipy 1.17.1, emcee 3.1.6 and one thread. Round 3 ran on AMD EPYC
  Genoa with OpenBLAS 0.3.31.dev. The result is still **bit-identical**. The open question A4 §8 raised
  (cross-processor bit-equality) is answered "yes" for this first block.

## The verdict

- **Rule that decided:** "PASS: bit-identical to round 3 (A4 §6 (a)-(c))". The tolerance branch of ruling (i)
  was not needed, so no cause had to be documented. The run is "round 3's chain, finished". It does **not**
  carry "not bit-identical to round 3".
- **Verdict:** `to-laptop/STEP_S_VERDICT.txt`, first line `GO`. It was written 2026-12-14 08:02 CET by an
  atomic rename in the same folder.

## The long job (Step L)

- **Job id, submission time and latest expected end: not known yet.** `STEP_L_SUBMITTED.DONE` had not arrived
  by 08:31. Expected: the runner picks up the GO at its next five-minute look, which should have been by about
  08:07. It copies `step_l.sbatch` (md5 `2e5403a86c45f30110f93c9ccb2cdb7f`) unchanged to
  `$WORKSPACE/rank1_a4_20261213/joint/`, submits it once, and writes `STEP_L_SUBMITTED.DONE`.
- **Overseer:**
  1. Check `from-laptop/` for `STEP_L_SUBMITTED.DONE` or `STOP.txt`.
  2. If neither file is there by about 11:00 CET, the laptop session probably ended or slept. The owner
     restarts the runner on § Path step 7 only; the verdict file stays valid.
  3. The latest expected end is the job's start plus 12 h. The queue wait was 7 h 18 min for Step S, so
     expect the long job to end no earlier than the evening of 12-14, and possibly on 12-15.
  4. Spawn round 2 when `JOINT.DONE` and `RESTORED.DONE` are both there.
- **The brain session does not wait through the long job** (page item 7).

## For REPORT-R1 (round 2)

- **Step S's comparison:** PASS bit-identical. The cross-processor result is in the processor note above.
- **The restore:** the owner's edit to `cluster/graph1_s0b_truth_hbounds060.sbatch` was cleared at his
  instruction (23:31) and saved in `~/M329_restore` on the cluster (`STEP_S.DONE`). So item 9's "modified file as
  it was found" is satisfied by re-applying that copy, or it is noted as an author item (CHECKPOINT-1).
- **The meter:** at 08:01 the meter read `wall 8h54m/8.0h`. The max-wall appears to count across the gap from
  round 1's start (open question 3). Round 2 may need a fresh unit; this is for the overseer.
  Tokens were 1.06 M at this round's start.
- **Still open for round 2:** the workspace's new end date, 2027-02-11, goes into `DATA_INVENTORY.md` and the
  repo records.
