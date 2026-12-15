FINISHED. M337 round 2: the copy line now agrees with its sheet, and two wordings in the sheet are exact.

**Done:** R2-a to R2-e. No command was refused. No code, rule, rule note, ledger row, parameter file or job
script changed. Nothing ran on the cluster and nothing was drawn. No tests run: no code changed.

**Left for the owner:** the Land tap on card `m337-r2`, which replaces `m337-r1`.

**Left for the overseer:** the fresh check of this round; the pilot check that writes `P2_PILOT_VERDICT.txt`.

## Least-confident decisions

| # | option taken | alternative | what would change my mind |
|---|---|---|---|
| 1 | Section 4 of the dated note also says which older sentences it supersedes: the "New" line of section 2, and "a stop, or no verdict within three hours, ends without the restore". The prompt did not ask for that sentence | leave the reader to work it out from the new line | the overseer wanting section 4 limited to the listed points |
| 2 | Step 4 of the sheet is word for word as given. It treats an empty verdict file as "no file yet", but a file whose first line is blank as "anything else", which skips the nineteen | none taken; the brain side can avoid both by writing the file elsewhere and moving it into place in one step | a verdict file that is written in several steps |
| 3 | The first card check ran with a one-line placeholder for this report, because the pre-flight needs every linked file. The placeholder was then deleted, as in round 1 | run the checks only after the report | nothing; the second run uses this report |

## Commits

| items | commit | what |
|---|---|---|
| R2-a to R2-d | `635873b5` | `P2_SHEET.md` steps 3 and 4, `P2_LINE.txt`, section 4 of `DATED_NOTE_20261215.md`, `CLOCK-R2.txt` |
| R2-e | this commit | card `m337-r2` staged, this report, `CLOCK-R2.txt` |

## Every changed line

### `handover/P2_SHEET.md`: `git diff -U0 b9fe1bb4`, two hunks

```
@@ -123,2 +123,11 @@
-`P2_PILOT.DONE` (your file-writing tool, sent last): job id, state, elapsed time, node, partition,
-`<DATE>`, `<LANDED>`.
+`P2_PILOT.DONE` (your file-writing tool, sent last), exactly these seven lines and nothing else:
+
+```
+job: <JOBID_A>
+state: COMPLETED
+elapsed: <hh:mm:ss>
+node: <node>
+partition: <partition>
+date: <DATE>
+landed: <LANDED>
+```
@@ -128,6 +137,10 @@
-The brain side runs the pairing check on task 0 and writes `to-laptop/P2_PILOT_VERDICT.txt`. Look at
-most every five minutes, for at most three hours, with
-`ssh ops@10.44.0.1 'head -1 /home/ops/handover/M336/to-laptop/P2_PILOT_VERDICT.txt'`. Past three hours
-tell the owner and end; he starts you again when the verdict is there. The checkout stays where it is.
-- First line exactly `GO`: step 5.
-- Anything else: no stage B; go to step 6.
+The brain side runs the pairing check on task 0 and writes `to-laptop/P2_PILOT_VERDICT.txt`. The file
+is not there when you start to look; it comes later. Look at most every five minutes, for at most three
+hours, with
+`ssh ops@10.44.0.1 'head -1 /home/ops/handover/M336/to-laptop/P2_PILOT_VERDICT.txt'`.
+- No file yet ("No such file or directory", or no output), or the brain host does not answer: that is
+  not a verdict. Keep looking.
+- The file is there and its first line is exactly `GO`: step 5.
+- The file is there and its first line is anything else: no stage B; go to step 6.
+- Three hours without a file: tell the owner and end; he starts you again when the verdict is there.
+  The checkout stays where it is.
```

### `handover/P2_LINE.txt`: one line, trailing newline kept

```
-Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it saves your edit of one cluster file and asks you before setting it aside, moves the cluster checkout, checks READY, submits one test task, waits up to three hours for a GO from the brain host, submits the other nineteen only on that GO, and puts the checkout and your edit back; on any stop, or with no verdict within three hours, it tells you and ends without putting the checkout back; results only into /home/ops/handover/M336/from-laptop/ there.
+Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it saves your edit of one cluster file and asks you before setting it aside, moves the cluster checkout, checks READY, submits one test task, waits up to three hours for a verdict from the brain host, submits the other nineteen only on a GO, and puts the checkout and your edit back; if the brain host says anything but GO, it skips the nineteen and still puts both back; if something goes wrong, or with no verdict within three hours, it tells you and ends without putting them back; results only into /home/ops/handover/M336/from-laptop/ there.
```

### `DATED_NOTE_20261215.md`: section 4 appended, after one empty line

The section quotes the old and the new copy line in full, exactly as shown above. The rest of it reads:

> ## 4. Round 2, 2026-12-15: the copy line again, and two sheet wordings
> The copy line of section 2 is replaced again. The lines above stay as written; this section supersedes the "New" line of section 2 and its sentence "a stop, or no verdict within three hours, ends without the restore".
> - Old `handover/P2_LINE.txt` (commit `b9fe1bb4`): (the old line above)
> - New: (the new line above)
> - Why: the independent check of round 1 found that "on any stop … ends without putting the checkout back" disagrees with the sheet when the brain side's verdict is not `GO`. In that case the sheet goes to step 6 and restores the checkout and his edit.
> - Sheet, step 3 (`handover/P2_SHEET.md`): `P2_PILOT.DONE` now has a fixed form of seven lines (`job`, `state`, `elapsed`, `node`, `partition`, `date`, `landed`).
> - Sheet, step 4: a missing verdict file, or a brain host that does not answer, is not a verdict; the session keeps looking, for at most three hours. What follows `GO`, any other first line, or three hours without a file is as before.
> - Not changed in round 2: no code, rule note, ledger row, parameter file or job script.
> - New md5: `P2_SHEET.md` `e89a4b2153793ce2ac96c4cf603ffaa7` (was `a94ea80b23b842f9f24d0e3e5231ec56`); `P2_LINE.txt` `5a4e2a4a23f162fad1aed960fe781f5e` (was `57bdaf7c27a4c0249c7b48462bd877ad`).
> - No committed record held a hash of the old sheet or the old line (md5, sha256 and blob searched at `b9fe1bb4`, no hit), so no record is out of date on that account.

## Proofs

- **Start checks a to f:** all as expected; outputs in `CLOCK-R2.txt`. **Check f:** `git grep` at `b9fe1bb4` for the
  md5, sha256 and blob of the old sheet and line printed nothing (rc 1).
- **Files touched:** `git diff --stat b9fe1bb4 635873b5` lists four files:
  `DATED_NOTE_20261215.md` (11 added), `P2_LINE.txt` (1 line replaced), `P2_SHEET.md` (21 added, 8 removed),
  `CLOCK-R2.txt` (new).
- **Append-only:** `git diff --numstat b9fe1bb4` on the dated note gave `11 0`.
- **Gate:** blob `54a02d156e89d8b2dd707d679219214db23dad3c`, unchanged.
- **Freeze:** `HEAD:darksiren_emri` = `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`, dirty count 0.
- **Law 10:** main (`ca18c2d0`) is already an ancestor of the branch, so no merge was needed.

## Card `m337-r2`

Against `m337-r1`, only the id, the three links and the summary differ; the date is the same day. In the summary
the stop sentence is replaced and one sentence is added, both as the prompt asked.

Checks, first run (22:31:53, with the placeholder):

```
m337-r2	228
size rc=0
SKIPPED (--no-check): reachability not verified
preflight rc=0
lint rc=0
```

The lint printed only notes about older cards, none about this one. The second run, with this report in the folder,
comes after this text is written; its output is at the end of `CLOCK-R2.txt`. `.card-check/` is deleted after each run.

## Budget

| when (2026-12-15) | before | mission total |
|---|---|---|
| 22:30:52 | start | 0.708 M |
| 22:31:03 | R2-a to R2-c | 0.708 M (meter not refreshed) |
| 22:31:33 | R2-d | 0.817 M |
| 22:31:53 | R2-e | 0.817 M |
| 22:31:58 | this report | 0.817 M (last refreshed 22:31:28) |

Below the 0.95 M line at every reading. Cap 1.5 M.

## Refused commands

None.
