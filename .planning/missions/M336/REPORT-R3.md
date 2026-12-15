FINISHED. M336 round 3, the automatic fix round: main is merged, the THREAD.md conflict is resolved, the suite passes.

It was started by the owner's refused Land tap of 2026-12-15 19:43. Nothing else was changed.

**Filed since round 2 and NOT applied here:** his ruling on the pairing check, 2026-12-15 19:42, card
`darksiren-pairing-check-rule-2026-12-15`: "Compare the shared columns". This round was limited to the
conflict. The gate still applies E-5 as worded, and `P2_SHEET.md`, `LAUNCH_PLAN.md`, `REPORT-R2.md` and the
card `m336-r2` still call the ruling open. The dated note, the gate change and its tests are owed to the next
round, **before the pilot**: until then the gate would read 0 % matched.

## What was done

| commit | what |
|---|---|
| `922e34ab` | merge of main (`fcd9e679`, with M329 landed) into the branch; no rebase |
| this commit | this report |

**The conflict.** Only `.planning/research/THREAD.md`. Both sides had appended at the end of the same base
(`470023db`). Both appended blocks are kept byte for byte, main's first: M329's amendment A4 paragraph, then
this mission's two T-1 blocks. The text of both was first checked to be the base plus an append.

## Proofs on the merged tree

- THREAD.md: no conflict marker left. 0 lines removed against main (45 added) and 0 against this branch's
  round-2 tip (2 added).
- Against main, THREAD.md is the only modified file; every other difference is an added file.
- Freeze: `HEAD:darksiren_emri` = `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`, dirty count 0.
- The nine ratified block hashes, the seven of erratum 2 and both file hashes recompute equal to THREAD.md.
- Gate and M162 tests: 15 passed.
- Fast suite at `922e34ab`: **2080 passed, 31 skipped, 30 deselected**, 4:59, no failure. Round 2 had 2061
  passed; the 19 more came with the merge. As nothing failed, no comparison with main was needed.
- Main was still `fcd9e679`, contained in the branch, at 20:22.

## Budget and host

Meter 2.37M at the start (20:13), 2.66M at 20:22; cap 4.3 M. The tests ran one at a time, one
thread, 1536 MB, temp HOME, with 3649 MB free and no landing proper running. This round's temp folder is removed.
`/tmp/m336-ADeSuH` of round 2 is still there and was not touched.

Refused commands: none. No card staged, no VERIFY file written, nothing pushed or landed.
