# Pairing note to the (m2) sealed-mock registration: the columns of P2-0

Date: 2026-12-15. Written by mission M337, round 1.
Author of record for every scientific decision: Jasper Seehofer.
**Status: RULED by the author's answer on card darksiren-pairing-check-rule-2026-12-15 (2026-12-15 19:42 CET); binds from that tap.** The block below holds only what follows from his answer. The section "Implementation notes" after it is not rule text. Once written, this note is append-only: a change is a new dated note, never an edit.

Adds to: `ERRATUM_m2_R27_R28.md` (block E-5) and `ERRATUM_m2_20261215.md` (block X7). **Neither file is edited**; E-5's text and hash stand. Where this note is silent, they bind as they stand.

Conventions as in erratum 2: [DOC] means read from a committed file, cited. [RULING] means the author's words, quoted. ORCHESTRATOR-DERIVED means a reading or a choice made here, not the author's words. The block between `RULE-BLOCK` markers is hashed in `.planning/research/THREAD.md`.

## X8. The columns of the pairing check

<!-- RULE-BLOCK:X8-p2-pairing-columns BEGIN -->
[RULING] Card `darksiren-pairing-check-rule-2026-12-15`, answered by the author on 2026-12-15 at 19:42 CET.
Question: "The pairing check you ratified (E-5) cannot pass as worded: old pool files carry another code stamp and lack two columns that new files have. Rule it to compare every column both sides have, except the three named ones and the code stamp?"
Answer: "Compare the shared columns"

1. P2-0 compares every column that both files of a task have, by the files' own column names, except `h_inj`, `luminosity_distance` and `SNR` (the three that E-5 names) and the code stamp `code_rev`.
2. A column that only one of the two files has is listed, not compared.
<!-- RULE-BLOCK:X8-p2-pairing-columns END -->

**The files on record** [DOC]. The pool of record's task files have the header `z,M,phiS,qS,SNR,h_inj,luminosity_distance,z_cut,code_rev,stratum` (`.planning/missions/M336/reads/READS.txt:347`, task 0); tasks 0–59 carry `code_rev` `a9f29e82dee4d52668297459a11a2de85a1fbd22`. A pool generated now writes `_INJECTION_COLUMNS` (`darksiren_emri/main.py:875–897`), which adds `t_plunge_yr` and `p0`. So the compared columns are `z, M, phiS, qS, z_cut, stratum`, and `t_plunge_yr` and `p0` are listed as columns of the small pool only.

## Implementation notes (ORCHESTRATOR-DERIVED, not rule text)

How the gate `scripts/sealed_mock/p2_pairing_gate.py` applies the block above. These are the choices of this mission's overseer, not the author's words.
- Row matching, as the gate landed with mission M336: a row matches when every compared column is equal as text in the CSV files; each row of the pool of record is used at most once; tasks are never mixed.
- The gate refuses and gives no verdict when `z` or `M` is not among the compared columns, or when the compared set differs between tasks. A refusal produces no verdict; what follows is the author's decision.
- E-5's literal fraction (every column except its three, a column on one side only counting as unequal) is printed beside the verdict as a diagnostic, `match_fraction_e5_literal`. It does not bear on the verdict.

*Stamp: mission M337, 2026-12-15. No cluster command, no draw, no simulation, no edit of a ratified file, no edit under `darksiren_emri/`.*
