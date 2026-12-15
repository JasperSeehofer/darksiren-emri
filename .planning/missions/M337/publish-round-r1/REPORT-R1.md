FINISHED. M337 round 1: the pairing ruling is written down and applied, the copy line matches its sheet, the approval of D4 is booked.

**Done:** S0 to S5, one commit each. No command was refused. Nothing ran on the cluster, nothing was drawn, and
no ratified file was edited.

**Left for the owner:** the Land tap on card `m337-r1`.

**Left for the overseer:**
- The fresh check of this round.
- The pilot check's `GO` file has no committed producer yet. The sheet waits at most three hours for
  `P2_PILOT_VERDICT.txt`. The gate prints its verdict and writes JSON; nothing in the repo writes that file.
- One phrase in the copy line, see decision 1 below.

## Least-confident decisions

| # | option taken | alternative | what would change my mind |
|---|---|---|---|
| 1 | The copy line is word for word as the prompt gave it. It says "on any stop … ends without putting the checkout back". In the sheet this is true for a stop that writes `STOP.txt`. But if the brain side's verdict file says `STOP`, the sheet goes to step 6 and **does** put the checkout back | say "if something goes wrong" instead of "on any stop" | the overseer finding the phrase misleading. The sheet itself is clear, and the session follows the sheet |
| 2 | The gate refuses if the compared columns differ between tasks, as the prompt asked | compare each task on its own shared columns, which block X8 alone would allow | his wish to have such a pool judged rather than refused |
| 3 | The first card check ran with a one-line placeholder for this report, because the publish pre-flight fails on a missing linked file. The placeholder was then deleted | run the checks once only, after the report | nothing; the second run uses the real report |

## What was built

| item | commit | what |
|---|---|---|
| S0 | `13614550` | start checks, all green |
| S1 | `f7c6391f` | `ERRATUM_m2_20261215_pairing.md` with block X8; a new block at the end of THREAD.md |
| S2 | `805fb468` | `scripts/sealed_mock/p2_pairing_gate.py` applies block X8; one test deleted, four added |
| S3 | `f884db26` | `P2_LINE.txt`, `P2_SHEET.md`, `LAUNCH_PLAN.md`, new `DATED_NOTE_20261215.md` |
| S4 | `c5f0b2cd` | one row in the gate ledger |
| S5 | this commit | card `m337-r1` staged, this report |

## The rule as the gate applies it

- **Compared:** every column both files of a task have, except `h_inj`, `luminosity_distance`, `SNR` and `code_rev`.
  With the files on record that is `z, M, phiS, qS, z_cut, stratum`.
- **Listed, not compared:** columns only one side has. With the files on record: `p0` and `t_plunge_yr`, small pool only.
- **Unchanged:** at least 95 % of the small pool's rows must match; then the 1e-3 check on the matched rows.
- **Refused, with no verdict (exit 2):** `z` or `M` is not among the compared columns, or the compared set differs
  between tasks.
- **Diagnostic only:** `match_fraction_e5_literal`, the fraction under E-5 as worded.
- The output also names `pairing_rule`, `compared_columns` and `excluded_columns`.

New blob of the gate: `54a02d156e89d8b2dd707d679219214db23dad3c` (was `d4378708…`).
New blob of its test: `70fbeca8fb83cef385a1681871b643cb1795be59`.

## Proofs

- **Owner's words:** both answers stand on the vault's main exactly as the prompt quotes them.
- **Freeze:** `HEAD:darksiren_emri` = `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`, dirty count 0.
- **Ratified hashes:** the nine, the seven of erratum 2 and both file hashes recompute equal to THREAD.md.
  `ERRATUM_m2_20261215.md` is still `6f0386d9a4bf376db61c1ebac7c0abf756cdd83793bee5d2e53a8edf83bbb79e`.
- **The pairing note:** file sha256 `8238a874f8e361da012da503b085ca15608631aa80785a0e422c08b5d1e4bb2d`, block X8
  `beb55211847bb9809152aac273e0e25243d6125f44bc93fb003c699b8a155b4c`. Both recompute and stand in THREAD.md.
- **No ratified list names the gate or its test.** The search found two lines, both written by this round: one in
  the pairing note, one in THREAD.md's new block. No hash of either file was found.
- **Append-only:** 0 removed lines against main. THREAD.md 15 added, the ledger 1, the new note 31.
- **Law 10:** `git merge main` said "Already up to date" (main at `ca18c2d0`). No conflict.
- **Params:** `P2_PARAMS.env` md5 `34d498d01cc51184a246fb0ee534c721`, unchanged. The sheet's ten rules are byte-equal.

| test run | result |
|---|---|
| S0: gate and M162 tests, before any change | 15 passed |
| S2: the same two files | 18 passed (10 + 8) |
| S5: the same two files, after the merge step | 18 passed |
| S5: gate tests with `INVOCATION_ID` and `JOURNAL_STREAM` set | 10 passed |
| S5: fast suite at `c5f0b2cd` | 2080 passed, 31 skipped, 30 deselected, 0 failed, 4:22 |

`ruff check`, `ruff format --check` and `mypy` are clean on both Python files. For the test file, mypy has to run
inside `scripts/sealed_mock` with `MYPYPATH=.:<worktree>` and `--explicit-package-bases`. From the worktree root
it cannot find the module `p2_pairing_gate`. That import line is older than this round.

`git diff --name-status main...HEAD` before this commit:

```
A	.planning/missions/M336/DATED_NOTE_20261215.md
M	.planning/missions/M336/LAUNCH_PLAN.md
M	.planning/missions/M336/handover/P2_LINE.txt
M	.planning/missions/M336/handover/P2_SHEET.md
A	.planning/missions/M337/CLOCK.txt
M	.planning/research/THREAD.md
M	docs/gates/PHYSICS-GATE-LEDGER.md
A	results/campaign51_20260728/realistic_20260729/graph1_20260901/exec/r-sealed-mock/ERRATUM_m2_20261215_pairing.md
M	scripts/sealed_mock/p2_pairing_gate.py
M	scripts/sealed_mock/test_p2_pairing_gate.py
```

This commit adds files under `.planning/missions/M337/` only.

## Changed lines

### `handover/P2_LINE.txt`

Why: the sheet's steps 1 to 6 do exactly this, in this order. The old line named only the first task; the fresh
check of M336 round 2 said "He would approve 1 GPU task and get up to 20."

```
- Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it moves the cluster checkout, checks READY, submits one test task and puts the checkout back; results only into /home/ops/handover/M336/from-laptop/ there.
+ Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it saves your edit of one cluster file and asks you before setting it aside, moves the cluster checkout, checks READY, submits one test task, waits up to three hours for a GO from the brain host, submits the other nineteen only on that GO, and puts the checkout and your edit back; on any stop, or with no verdict within three hours, it tells you and ends without putting the checkout back; results only into /home/ops/handover/M336/from-laptop/ there.
```

### `handover/P2_SHEET.md`, lines 9–12

Line 8, the first of the five, is the same in both versions.

```
- then): the author ratified the dated note (done, 2026-12-15 15:37); the package is landed on main and main
- is on `origin`; `P2_PARAMS.env` is on main (it lands with the package); **still open on 2026-12-15:** the
- author has ruled which columns the pairing check compares (REPORT-R1,
- first [RULE] item: as worded, the check cannot pass).
+ then): the author ratified the dated note (done, 2026-12-15 15:37); the author ruled which columns the
+ pairing check compares (done, 2026-12-15 19:42: "Compare the shared columns"; the brain side applies it,
+ nothing in this sheet changes for it); the package and the round that applied the ruling are landed on
+ main and main is on `origin`; `P2_PARAMS.env` is on main. `P2_SHEET.DONE` names the landed commit.
```

### `LAUNCH_PLAN.md`

Top lines:

```
- Mission M336, round 1, 2026-12-15; brought up to date in round 2 the same day. A plan, not a rule: the
- rules are `ERRATUM_m2_R27_R28.md`, `UNSEAL_CEREMONY_m2.md`, `PREREG_EXP-MTC-T1.md` (ratified 2026-10-20)
- and `ERRATUM_m2_20261215.md` (ratified 2026-12-15). Where this plan and a rule differ, the rule binds.
- Only step 0, the cluster reads, has run. **"Round 2" below** means the round that builds the reader and the
+ Mission M336, round 1, 2026-12-15; brought up to date in round 2 the same day, and by mission M337 on 2026-12-15.
+ A plan, not a rule: the rules are `ERRATUM_m2_R27_R28.md`, `UNSEAL_CEREMONY_m2.md`, `PREREG_EXP-MTC-T1.md`
+ (ratified 2026-10-20), `ERRATUM_m2_20261215.md` (ratified 2026-12-15) and `ERRATUM_m2_20261215_pairing.md`
+ (ruled 2026-12-15 19:42). Where this plan and a rule differ, the rule binds.
+ Steps 0, 2 and 3 are done and the package is landed (step 1); no step from 4 on has run. **"Round 2" below** means the round that builds the reader and the
```

The three things before the first GPU job:

```
- **Of the three things between the Land tap and the first GPU job, one is open:**
+ **Of the three things between the Land tap and the first GPU job, none is open:**
- 3. **open:** his ruling on the pairing check. As E-5 is worded it cannot pass: it compares the generating
-    commit, and two columns that tasks 0–19 do not have (REPORT-R1, first [RULE] item).
+ 3. his ruling on the pairing check: given 2026-12-15 19:42, "Compare the shared columns"; written as
+    `ERRATUM_m2_20261215_pairing.md` and applied by `p2_pairing_gate.py` (mission M337).
```

Table rows 1 and 2, and the row in § 3:

```
- | 1 | Ratify the note (**done** 2026-12-15 15:37); Land the package; main is on `origin` | owner | fresh PASS of this round | — | not landed: no P2, no sealed scripts |
+ | 1 | Ratify the note (**done** 2026-12-15 15:37); Land the package (**done**, `ca18c2d0`); main is on `origin` | owner | fresh PASS of this round | — | not landed: no P2, no sealed scripts |
- | 2 | Ruling on the pairing check | owner | the card with the two facts and the options (published 2026-12-15 15:56; not answered when round 2 read the page) | — | no ruling: no pilot |
+ | 2 | Ruling on the pairing check (**done** 2026-12-15 19:42, "Compare the shared columns"; applied by mission M337) | owner | the card with the two facts and the options (published 2026-12-15 15:56) | — | no ruling: no pilot |
- | P2 run and gated, or P1 chosen | waits on steps 1–6 |
+ | P2 run and gated, or P1 chosen | waits on steps 4–6 |
```

Added at the end of § 8:

```
+ Since mission M337 (2026-12-15): P2-0 compares the columns both files of a task have, except `h_inj`,
+ `luminosity_distance`, `SNR` and `code_rev` (`ERRATUM_m2_20261215_pairing.md`, block X8). The JSON names them
+ under `compared_columns` and lists the columns only one side has; E-5's literal fraction is printed as
+ `match_fraction_e5_literal`, a diagnostic. If the compared columns lack `z` or `M`, or differ between tasks,
+ the gate refuses (exit 2): a refusal produces no verdict; what follows is the author's decision. The refusal,
+ the row matching and the literal diagnostic are choices of mission M337, not his words (the note's
+ implementation notes).
```

## The ledger row, as written

```
| 2026-12-15 | 8b870cba | presented | APPROVED (author, card m329-r1 Q1, 19:40: "Approve the definition") | analysis/rank1/a4_best_fit_width.py (no physics-trigger file; nothing under darksiren_emri/ changes — R24/C-26) | Supersedes the PENDING-AUTHOR row of 2026-12-13 for M329 amendment A4 (D4, docs/derivations/rank1_information_budget_ADDENDUM_A4_20261213.md); booked 2026-12-15 by mission M337 on its mission branch. Covers D4 and the A4 files computed under it as filed (results/rank1_a4_20261213/); those files are not edited and their own text still says provisional. Not covered: anything the card did not ask, any vault row. Rows above not edited. |
```

`8b870cba` is the commit that presented D4 and its PENDING-AUTHOR row. All earlier ledger lines are byte-equal.

## [RULE] items

None asks for a new answer. Each is ORCHESTRATOR-DERIVED: a choice of this mission, not the author's words.

1. Row matching: equality of the text in the files, each row of the old pool used at most once, tasks never mixed.
2. The two refusals, which give no verdict. What follows a refusal is the author's decision.
3. The literal E-5 fraction is kept as a diagnostic beside the verdict.
4. `match_fraction_draw_columns` is removed from the output. It would now equal `match_fraction`.
5. The sentence "Covers … Not covered …" in the ledger row. It follows the form of the D3 row.

## Budget

Budget 0.9 M, stop lines 0.8 M and 1.0 M, cap 1.5 M. No stop line was reached. No subagent was used.

| before | time (15 December) | meter |
|---|---|---|
| first act | 21:40:32 | the call printed nothing |
| S0 | 21:41:02 | 166k |
| S1 | 21:41:21 | 166k |
| S2 | 21:41:39 | 166k |
| S3 | 21:42:41 | 249k |
| S4 | 21:43:30 | 302k |
| S5 | 21:43:31 | 302k |
| this report | 21:48:35 | 429k |

The meter updates about once a minute, so a reading can lag.

## Host log

- Every test run was single-threaded, under the 1536 MB ceiling, with a temp HOME, and one at a time.
- Free memory before the runs: 3291, 3379, 3700, 3622 and 3748 MB. No landing was running.
- While the fast suite ran, I ran ruff, mypy, the hash script and the first card check beside it. These are not
  test runs, and they ran without the memory ceiling.
- The temp root was `/tmp/m337-TpHz60`; CLOCK.txt's last lines record its removal.

## Refused commands

None.

## Card checks

Run twice: before this report was written, and again after it was copied into the card folder. The output below
is the first run's, without the mise version warnings; the second run's is in CLOCK.txt.

```
## card-size
m337-r1	228
rc=0
## publish pre-flight
SKIPPED (--no-check): reachability not verified
rc=0
## lint
rc=0
lint lines naming m337-r1: 0
```

The question has 250 characters, the consequences 43 and 110. The temporary check folder is deleted. No live card
was published. The UI rubric was not run and is not claimed.
