Verdict: FIX

Branch `mission/M409-rank1-note-living` at `a9601e83`, base `c8d70d9f` (main has not moved). Two things need repair, both small and both in the text or its print layout. The numbers, hashes, approvals and tests hold.

## To fix (these set the verdict)

- **F1, never-cut item: printed, the misfit is on page 2, not page 1.** `paper/rank1_note/NOTE.template.md:33` (`paper/rank1_note/NOTE.md:35`). I printed `paper/rank1_note/NOTE.html` with headless Chromium at default settings, on Letter and on A4. Both times page 1 ends inside or just after the catalogue table, and "h = 0.376 ± 0.042 … made with 0.73" stands on page 2, below the figure. Page 1 holds only the line "The model does not describe our own simulation well: see below" (`paper/rank1_note/NOTE.template.md:13`), with no number. The page asks for the misfit on the first page in words like "h ≈ 0.38 … made with 0.73", lists that as never cut, and names the HTML as the way to a PDF. Registration § 2.5.6 grades "the misfit missing from the first page" as fatal. `REPORT-R1.md:5-6` therefore states something the printed note does not do. T7 cannot see this: it only checks that the claims stand before "The model in one page". Repair: put the two or three misfit sentences with both numbers directly under "The answer" (or right after the 3.18 paragraph), print again, and check page 1.
- **F1b, same cause: other first-page claims also print on page 2.** `paper/rank1_note/NOTE.template.md:25-27`: the curve over the prior width, the 139-event factor (N5) and the fall from 3.08 to 1.000 (N1). Registration § 2.4 rule 1 wants N1 and N5 on the first page; `REPORT-R1.md:122` says N1 is there. A print style in `paper/rank1_note/build.py` (smaller type and margins, `@media print`) or a shorter page 1 would do it. If they cannot all fit, the misfit goes first and REPORT must say what stands on page 2.
- **F2: "How to check us" names a commit at which the check does not exist.** `paper/rank1_note/NOTE.template.md:98` gives commit `c8d70d9f`, then the command `python paper/rank1_note/build.py --check`. `git cat-file -e c8d70d9f:paper/rank1_note/build.py` fails: that commit is the base before this branch. An outsider who checks out the named commit gets "file not found" on both the first command and half of the second. Repair: say that the result files are as of `c8d70d9f` and that the note and its check are on `main`.
- **F3, follows from F1: the card repeats the claim and gives a wrong length.** `.planning/missions/M409/publish-round-r1/entry.json:7`: "The note is two pages … it says on page one that the model misses the simulated truth". It prints as 13 pages, about 5 of them before the appendix. The wording comes from the mission page's own example, but it is not true of this note. Repair: state the real length, and copy the rebuilt `NOTE.html` and REPORT into the card folder.

## Scope items

- **0 start checks: done.** Base is an ancestor of HEAD; freeze hash `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d` is the same on HEAD and on main.
- **R registration: done.** `910786d9` comes before `33524230` (build), `8586256a` (`paper/rank1_note/claims.json`) and `ca7eae40` (text). The builder's session log agrees: judge call 20:51, registration commit 20:58:01, first claims script 20:59:40. The judge was called with model `fable`.
- **1 build and tests: done.** `darksiren_emri_test/rank1_note/test_note_build.py`: 25 passed with `INVOCATION_ID=x JOURNAL_STREAM=x`; `red-first.txt` shows 25 failed on the stub. `paper/rank1_note/build.py` has 334 lines against "about 300"; REPORT says so.
- **2 claims file: done.** I traced all 103 rows of `paper/rank1_note/claims.json` with my own Python, not `build.py`: every sha256 matches, every JSON value rounds to what is printed, every text line occurs exactly once.
- **3 text and figure: partly.** All sections are there and the text is about 1,800 words (1,796 by the builder's count, 1,807 by mine). Not met: F1, F1b, F2.
- **4 two attacks: done.** 20 + 13 findings, each with a line in `ANSWERS.md`; none closed without an answer. Neither reader looked at the printed page.
- **5 planted faults: done.** The three refusals are in `planted-faults.txt` and REPORT.
- **N close: partly.** THREAD.md has one append and no removed line; the card passes its checks; its summary needs F3.

## Checks I ran

- Ten claims read from text to file, five from "The answer": 3.18 (3.18245), 3.23 (3.22911), 0.1239 (0.123947) and 1.40 (1.40368) in `results/rank1_r2_20261210/expected_fisher.json`; 1.000 (1.00032) in `results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json`; 0.376 (0.375867) and 2.48 (2.48316) in `results/rank1_a4_20261213/A4_READOUT.json`; 0.719 (0.719004) in `results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json`; 0.309 (0.308997) in `results/misfit_r1_20261216/MISFIT_READOUT.json`; 0.0023 (0.002314) in `results/rank3_r1_20261216/GOLDEN_READOUT.json`. All agree.
- Approvals: `docs/gates/PHYSICS-GATE-LEDGER.md:132`, `:135`, `:136`, `:138`, `:140` read in full. Each is "APPROVED (author …)" with the quoted words, and each claim lies under the approval it names. The two uncovered things (the misfit's cause, the calibration word) are told as open and "undefined".
- My own faults in a temp copy: 0.719 to 0.718 refused; approval removed from `lsst-factor` refused; "We saw 4 cases" refused with its line; ledger line 136 changed, refused. The untouched copy passes.
- Forbidden text: no withdrawn headline, no claim to be first, no misfit-round word, no "± 0.025" or "± 0.03" on 3.18, no round-1 number, no recipient, no mail address.
- `build.py --check` on the real tree: exit 0. ruff check, ruff format --check (with the `--exclude` of `.github/workflows/ci.yml`) and mypy (233 files): exit 0.
- Diff: only new files plus the append to `.planning/research/THREAD.md`. Nothing under `darksiren_emri/` changed.
- Card pre-flight on a throw-away tree: publish script, lint and size check all exit 0; summary 56 words.
- Fast suite, under the host's test turn: **not one clean run.** 2084 passed, 31 skipped, 0 failed, then it hung at 97 % in `darksiren_emri_test/validation/test_venue_transfer.py` (a forked child waiting on a lock, no CPU for over 9 minutes). I stopped my own run and ran that file and the two after it unaided: 74 passed in 13 s. That covers the missing 41 tests: 2125 passed in total, the builder's figure.

## Notes, not blocking

- `darksiren_emri_test/validation/test_venue_transfer.py`: the hang hit both the builder's run and mine. The file is older than this branch and untouched by it, but the landing's 20-minute limit can refuse the Land tap because of it.
- `paper/rank1_note/build.py:140`: the digit check sees only 0-9. Superscripts, "½" and numbers written as words ("twenty hosts") pass undeclared. The page asks for digits, so this meets T5.
- `paper/rank1_note/NOTE.template.md:81`: "the simulation drew a larger share from the catalogue" rests on the unregistered part of `results/misfit_r1_20261216/MISFIT_READOUT.md:84` and has no row in the appendix. No number is printed.
- `paper/rank1_note/figure.svg`: the dashed truth line runs through two of the fit labels and the "0.719 ± 0.038" text; readable, not pretty.
- `.planning/missions/M409/preflight-r1.txt:40`: the pasted lint output carries chip texts of other private cards into a public repository. The page asked for the paste, and earlier rounds on main hold the same kind of lines.
- `REPORT-R1.md`: the owner should see the judge's fault F1 (the tie called "second-order" in A1). REPORT says plainly that READY depends on that step reading "holds under a stated assumption".

## Known traps

- A-206: not applicable — nothing was backed out of a working tree during a landing in this round.
