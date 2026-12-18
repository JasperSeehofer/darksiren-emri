Verdict: PASS
Verifier: claude-opus-5-5 rung=medium session=981912a5-1f69-4586-9290-7c8a0eeddb3e

The round took the stopped branch of the done criterion: nothing repaired, finding named, choices staged. No blocking finding. Checked at HEAD 3c1970b6 against main 46f0f82a.

## Scope items
- Scope 1, the rule: done. `.planning/research/CONVENTIONS.md:63` (C-26) and `.planning/missions/M162-t1-governance-package/publish-round-r1/ERRATUM_m2_R27_R28.md:212` freeze `darksiren_emri/` only; the quotes at `.planning/missions/M361/REPORT-R1.md:19` are accurate. No record row is asked for.
- Scope 2, since when: done. Read again from the public run records: `6e1bc488` is the last green test step; in all 11 red runs from `16418659` to `9a7fde5b` the format step failed and the test step was skipped; `46f0f82a` is the first red test step (step 9, 23:33:41Z to 23:39:43Z). The annotation says only "Process completed with exit code 1". `d40fe5c8` is an ancestor of `16418659` and not of `6e1bc488`, as reported.
- Scope 3, the run as GitHub does it: done, with a limit the report states (`.planning/missions/M361/REPORT-R1.md:41`): the whole run got stuck in the known hanging test and the rest was run separately. I did not repeat the un-narrowed whole run.
- Scope 4, fresh environment: done per the report (`.planning/missions/M361/REPORT-R1.md:71`). I did not rebuild it. I ran the selection in the main checkout's environment with numpy narrowed: without the venue file 1 failed, 2040 passed, 31 skipped in 314 s; the venue file without the hanging test 58 passed. The one failure is the test the report names.
- Scope 5, repair: not applicable, the round stopped under scope 6.
- Scope 6, stop instead of weakening: done. `darksiren_emri_test/bayesian_inference/test_theta_hook.py:93` compares with `==` against the value stored at line 64. A tolerance, a second stored value or a processor condition is each something the page reserves for the owner. Nothing under the test folder changed.
- Scope 7, fingerprint: done. HEAD and main both give `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`; the test folder is also identical to main (`88e2043f`). The diff against main is four added files in the mission folder, 0 removed lines.
- Scope 8, trial merge: done. Repeated: exit 1, conflicts in `CHANGELOG.md` and `docs/gates/PHYSICS-GATE-LEDGER.md` only. This round touches neither.
- Card: done. Stopped shape, one ruling question, first chip "Leave it for now", summary 60 words, no analysis number, internal id or file name in the visible text. Pre-flight repeated on a temp copy: publish exit 0, lint exit 0 with no line naming this card, size check exit 0.

## The failing test, run again
- On main (exported) and on the branch: 61 passed as is; 1 failed, 60 passed with numpy narrowed (once on main, twice on the branch). The failure is `test_default_path_pins_prechange_values[near_offset_lr_3d]`, in the last two of 17 digits.
- OpenBLAS narrowed alone: 61 passed. This supports numpy as the cause.
- `darksiren_emri_test/bayesian_inference/golden/kernel_parity_pins.json:131` holds exactly the first value the narrowed run gives, and `darksiren_emri_test/bayesian_inference/test_kernel_parity.py:52` allows 1e-9, as reported.

## Notes, not blocking
- `.planning/missions/M361/REPORT-R1.md:14`: it is not proven that this test is the one that failed on GitHub; only the log of job 154764083610 settles it. The report says so and the card says "very likely".
- `.planning/missions/M361/publish-round-r1/entry.json:18`: choosing a repair may not end the mails for good. The known hanging test can still turn the check red. The report says this (`.planning/missions/M361/REPORT-R1.md:126`); the card does not.
- `.planning/missions/M361/REPORT-R1.md:111`: the lint output is summarised, not pasted in full as the dispatch prompt asks. My repeat agrees with the summary.

## Known traps
A-100: no — the branch holds two ordinary commits and no merge, push or landing; main is still 46f0f82a.
