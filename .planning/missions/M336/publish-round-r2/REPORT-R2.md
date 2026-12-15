FINISHED. M336 round 2: the reads are checked in, the pool's seeds are written, the ratification is booked.

**Open for the owner:**
- **The pairing check ([RULE] 1) is still open.** The card of 15:56 had no ruling line on the mission page at
  16:25 or at 16:31. The gate and the comparison rule are unchanged; the small test pool waits.
- Questions 6, 7, 9 and the link question below, each for a later card.
- N_tasks of the sealed simulation: R-1 did not show it plainly.
- Still owed: the workspace convention row that supersedes C-27 (CONVENTIONS.md was read-only here).

**One refused command:** the removal of this round's temp folder. `/tmp/m336-ADeSuH` (44 MB) is still there; see
Refused commands.

**One thing for the overseer before the P2 card:** the line in `handover/P2_LINE.txt` is word for word as the
round's prompt gave it. It says the session "submits one test task and puts the checkout back".
`P2_SHEET.md` goes further: after a `GO` it submits tasks 1–19, and only then puts the checkout back. The
line and the sheet should agree before he gets the line; I changed neither.

## Least-confident decisions

| # | option taken | alternative | what would change my mind |
|---|---|---|---|
| 1 | `P2_PARAMS.env` is written although only the link of task **0** was read. That pool tasks 1–18 are the seed-54000 run's tasks 1–18 is inferred from tasks 0 and 19 (stratum counts equal) and that run's 60 metadata files. A wrong inference would show as FAILED (unpaired) on the full pool, not in the pilot | no file until all 20 links are read | his answer to the link question below |
| 2 | The gate's doc text says "the stricter reading, except in the last point". Logic unchanged | compare between the bin centres too, which changes the check | his wish for a finer comparison than E-5 names |
| 3 | The launch plan keeps the words "Round 2" for the round that builds the reader, with a note at its top | renumber every step | a reader mistaking the two |
| 4 | The end card carries the Land question itself | Land only through the rail, as for round 1 | this round asks no ruling, and cards m307-r1, m323-r1 and m331-r1 have this shape |

## What was built

| item | commit | what |
|---|---|---|
| 0 | `52269956` | start checks, all green |
| 1 | `007b82c6` | `reads/READS_RECORD.md`, with byte copies of `READS.txt`, `READS.DONE`, `MD5_cluster.txt` |
| 2 | `975696e5` | `P2_PARAMS.env` and `.md5`: `BASE_SEED=54000`, `INJ_STEPS=100`, `INJ_MIXTURE=1` |
| 3 | `034185b4` | `RATIFICATION.md`; the block "T-1, erratum 2 RATIFIED" at the end of THREAD.md |
| 4 | `a8b98154` | pairing ruling not filed; log only |
| 5 | `072a166f` | doc text of `scripts/sealed_mock/p2_pairing_gate.py`; `LAUNCH_PLAN.md` § 8 |
| 6 | `ce7765d7` | `LAUNCH_PLAN.md`, `handover/P2_SHEET.md`, `handover/P2_LINE.txt` |
| 7 | this commit | card `m336-r2` staged, this report |

## The reads

31 steps: 14 MATCH, 0 MISMATCH, 17 READ. **No red line.** Every step is in `reads/READS_RECORD.md`.

| read | result |
|---|---|
| R-0 cluster state | 7 of 7 expected values equal; queue empty; workspace ends 2027-02-11 21:03:35, 2 extensions |
| R-1 size and cost | seed61000: metadata count 1, not a task count. The `sacct` table is the h = 0.67 run: 100 simulate tasks at their 30-minute limit, 41 evaluate tasks of about 3 minutes |
| R-2 fingerprints | 4 of 4 equal |
| R-3 seeds | no seed printed, so R-3b was run |
| R-3b source of tasks 0–19 | task 0 links into the seed-54000 run; 100 steps; mixture on; commit `a9f29e82` |
| R-4 anchor table | md5 equal on the cluster, the laptop and here |
| R-5 twenty pool files | 20 of 20 equal to the cluster list and to `POOL_MANIFEST.md5`; 100 rows each |

Nothing beyond the sheet's named outputs was in the folder.

## Proofs

- Freeze: `HEAD:darksiren_emri` = `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`, dirty count 0.
- The nine ratified hashes and the seven of erratum 2 recompute equal to THREAD.md. The erratum file's sha256
  is unchanged and the file was not edited.
- Against `main`: 0 removed lines in `.planning/research`, the package folder and `docs`; THREAD.md 45 added
  over both rounds. THREAD.md is the only file that is modified and not new.
- Law 10: `git merge main` said "Already up to date" (main at `470023db`). No THREAD.md conflict.
- Tests: gate and M162 tests 15 passed. Fast suite 2061 passed, 31 skipped, 30 deselected in 4:16, at `ce7765d7`; no
  code file changed after that.
- `p2_pairing_gate.py`: ruff check, ruff format --check and mypy clean. Without its module docstring its
  syntax tree equals that of `54069ff1`.

## [RULE] items of round 1, state now

| # | item | state |
|---|---|---|
| 1 | the pairing check cannot pass as worded | **open**, the owner's card |
| 2 | X5, the instrument check's table | settled by his ratification, 15:37 |
| 3 | X6, two launch rows | settled by his ratification, 15:37 |
| 4 | X7, the pilot and where P2 runs | settled by his ratification, 15:37: option (a), nothing more |
| 5 | the gate's strict readings | ORCHESTRATOR-DERIVED: add the fresh check's note. Done in the doc text and the launch plan |
| 6 | a FAIL that could be rounding | **open**, the owner's, question below |
| 7 | partition and time limit | ORCHESTRATOR-DERIVED: stays open, because no read shows a partition fact. Question below |
| 8 | `P2_PARAMS.env` | ORCHESTRATOR-DERIVED: write it from the reads. Done |
| 9 | the sealed submit and hygiene rule 8 | **open**, the owner's, question below |

## Questions for later cards, one topic each

**From item 6.** The small test pool fails if the two detection surfaces differ by more than 0.001. One row
crossing one distance point can do that, and how exactly the GPU repeats a signal strength is not on record.
What should happen if it fails by a small amount?
- It counts as a fail, as the rule is written; the fresh pool follows (up to 250 GPU-hours).
- You see the size and the cause first, and then rule.
- A written rule for rounding is set before the pool runs.

**From item 9.** The script that submits the sealed run must read the sealed file, but your laptop session may
not open that folder. Who submits?
- You, in your own terminal.
- The laptop session, through the committed script only, run unchanged, which prints nothing of the value.

**From item 7.** The test pool is set to one GPU queue (`gpu_a100_short`) and 30 minutes per task. We have not
read that queue's own limit. May the sheet start with one read-only look at it?
- Yes: go on only if the limit is at least 30 minutes and the queue is up; otherwise the session stops and
  asks you.
- No: submit as it is.

Proposed command, not in the sheet: `cluster/agent_ssh.sh run 'sinfo -p gpu_a100_short -o "%P %a %l"'`.

**From item 2 of this round.** We read where the first of the twenty old pool files comes from; the other
files' source is inferred. Should the next laptop sheet read all twenty links, in one line, before the pool?
- Yes, read them first.
- No, accept the inference; a mistake would show when the full pool is compared.

## Changed lines

Line numbers are those of the new files.

`LAUNCH_PLAN.md`:
- 3–7: ratification state, "only step 0 has run", what "Round 2" means; 10–11: X2 ratified;
  14–18: two of the three things are done, the pairing ruling is open.
- Table rows 0 (reads done), 1 (ratified; failure cell now "not landed"), 2 (card published, no answer), 3
  (params written), 7 (read the diagnostic beside the verdict), 15 (N_tasks still not on record).
- § 3: the rows for erratum 2 and for R-1 to R-3.
- New § 8 (reading the gate's result) and § 9 (what R-1 shows).

`handover/P2_SHEET.md`:
- 9–11: which start conditions are met, and that the pairing ruling is open.
- 23: `POOL_CODE_REV` in the params file is for the record only.

The ten hygiene rules are unchanged, word for word. `P2_SHEET.md` was not handed over; nothing was written to
`to-laptop/`.

## For the overseer

- `handover/P2_LINE.txt` holds only the line, for the copy field of the P2 card (his comment of 15:38).
- The P2 card still waits for the pairing ruling, the landing, and the line and the sheet agreeing (see top).
- `VERIFY-R1.md` and `publish-round-r1/report.html` lie uncommitted in the worktree; I left both alone.

## Budget

Mission totals; stop lines of this round: 2.5 M, 2.8 M, 3.0 M. None was reached.

| before | time | meter |
|---|---|---|
| start | 16:24 | 1.47M |
| item 1 | 16:24 | 1.47M |
| item 2 | 16:25 | 1.70M |
| item 3 | 16:25 | 1.70M |
| item 4 | 16:25 | 1.79M |
| item 5 | 16:26 | 1.79M |
| item 6 | 16:26 | 1.86M |
| item 7 | 16:27 | 1.86M |
| report | 16:32 | 1.94M |

No subagent was used.

## Host log

Every test run followed the host rules: one at a time, one thread, 1536 MB, temp HOME, no landing running.
Free memory was 3186 MB before the gate tests and 3325 MB before the fast suite. The temp root
`/tmp/m336-ADeSuH` is left behind (next section).

## Refused commands

1. The call that was to close the round, because it removed the temp root through a shell substitution:
   "Dangerous rm operation detected: the target is the output of a command substitution and cannot be checked
   before the command runs." Nothing of that call ran. The other steps were run again without the removal; the
   removal itself was not retried, by this round's rule. The folder holds only this round's test log, temp HOME
   and temp files. To remove it: `rm -rf /tmp/m336-ADeSuH`.

## Card checks

```
## card-size
m336-r2	228
rc=0
## publish pre-flight
[mise version warnings and 9 lint notes about older live cards left out]
SKIPPED (--no-check): reachability not verified
rc=0
## lint
rc=0
lint lines naming m336-r2: 0
```

Question 279 characters; consequences 43 and 123. The three checks ran again after this report was copied
into the card folder. The temporary check folder is deleted; no live card was published.
