# Dated note, 2026-12-15: the pairing ruling and the copy line

Mission M337, round 1. Append-only. The records named here are not edited; this note supersedes what they say about the state of things, as of the date above.

## 1. The pairing ruling is given and applied
- Card `darksiren-pairing-check-rule-2026-12-15`, answered 2026-12-15 19:42 CET: "Compare the shared columns" (question verbatim in `ERRATUM_m2_20261215_pairing.md`, block X8).
- Applied by `scripts/sealed_mock/p2_pairing_gate.py` from commit `805fb468` (blob `54a02d156e89d8b2dd707d679219214db23dad3c`).
- Out of date, left as written: `REPORT-R2.md` ("The pairing check ([RULE] 1) is still open", and [RULE] item 1 "open"); `REPORT-R3.md` ("Filed since round 2 and NOT applied here"); `RATIFICATION.md` § Not covered; the summary of card `m336-r2` ("Your ruling on the pairing check was not on record when this was written").

## 2. The copy line now says what its sheet does
- Old `handover/P2_LINE.txt`: "Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it moves the cluster checkout, checks READY, submits one test task and puts the checkout back; results only into /home/ops/handover/M336/from-laptop/ there."
- New: "Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it saves your edit of one cluster file and asks you before setting it aside, moves the cluster checkout, checks READY, submits one test task, waits up to three hours for a GO from the brain host, submits the other nineteen only on that GO, and puts the checkout and your edit back; on any stop, or with no verdict within three hours, it tells you and ends without putting the checkout back; results only into /home/ops/handover/M336/from-laptop/ there."
- Why: the sheet's steps 1 to 6, which were checked, save his edit of one cluster file and ask him before clearing it, move the checkout, submit task 0, wait at most three hours for `GO` from the brain side, submit tasks 1 to 19 only on `GO`, and then restore the checkout and his edit; a stop, or no verdict within three hours, ends without the restore. Ratified X7 gives the same order (pilot, then tasks 1 to 19 only on a match of at least 95 %). The old line named only the first task and the restore.

## 3. Unchanged
`P2_PARAMS.env` and its `.md5` (`34d498d01cc51184a246fb0ee534c721`): the column rule does not touch the seeds. `cluster/t1_m2_p2_inject.sbatch` is unchanged.

## 4. Round 2, 2026-12-15: the copy line again, and two sheet wordings
The copy line of section 2 is replaced again. The lines above stay as written; this section supersedes the "New" line of section 2 and its sentence "a stop, or no verdict within three hours, ends without the restore".
- Old `handover/P2_LINE.txt` (commit `b9fe1bb4`): "Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it saves your edit of one cluster file and asks you before setting it aside, moves the cluster checkout, checks READY, submits one test task, waits up to three hours for a GO from the brain host, submits the other nineteen only on that GO, and puts the checkout and your edit back; on any stop, or with no verdict within three hours, it tells you and ends without putting the checkout back; results only into /home/ops/handover/M336/from-laptop/ there."
- New: "Fetch /home/ops/handover/M336/to-laptop/P2_SHEET.md from the brain host (ops@10.44.0.1), check it against P2_SHEET.md.md5, then do exactly what it says: it saves your edit of one cluster file and asks you before setting it aside, moves the cluster checkout, checks READY, submits one test task, waits up to three hours for a verdict from the brain host, submits the other nineteen only on a GO, and puts the checkout and your edit back; if the brain host says anything but GO, it skips the nineteen and still puts both back; if something goes wrong, or with no verdict within three hours, it tells you and ends without putting them back; results only into /home/ops/handover/M336/from-laptop/ there."
- Why: the independent check of round 1 found that "on any stop … ends without putting the checkout back" disagrees with the sheet when the brain side's verdict is not `GO`. In that case the sheet goes to step 6 and restores the checkout and his edit.
- Sheet, step 3 (`handover/P2_SHEET.md`): `P2_PILOT.DONE` now has a fixed form of seven lines (`job`, `state`, `elapsed`, `node`, `partition`, `date`, `landed`).
- Sheet, step 4: a missing verdict file, or a brain host that does not answer, is not a verdict; the session keeps looking, for at most three hours. What follows `GO`, any other first line, or three hours without a file is as before.
- Not changed in round 2: no code, rule note, ledger row, parameter file or job script.
- New md5: `P2_SHEET.md` `e89a4b2153793ce2ac96c4cf603ffaa7` (was `a94ea80b23b842f9f24d0e3e5231ec56`); `P2_LINE.txt` `5a4e2a4a23f162fad1aed960fe781f5e` (was `57bdaf7c27a4c0249c7b48462bd877ad`).
- No committed record held a hash of the old sheet or the old line (md5, sha256 and blob searched at `b9fe1bb4`, no hit), so no record is out of date on that account.
