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
