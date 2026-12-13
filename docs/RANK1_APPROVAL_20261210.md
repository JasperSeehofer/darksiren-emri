# Rank 1 — the owner's approval of the amended derivation (booked 2026-12-10)

*Booked by mission M320 (Rank 1, round 3), item 0, on branch
`mission/M320-darksiren-rank1-joint-likelihood`. This note is never edited after its commit; a
later change is a new dated file. Its ledger row is the APPROVED row of 2026-12-10 in
`docs/gates/PHYSICS-GATE-LEDGER.md` (commit-ref `830b8a11`), which supersedes the two
PENDING-AUTHOR rows above it (2026-11-10, M192 item 2; 2026-12-10, M316 A1); those rows are not
edited.*

## The approval, verbatim

Card `m316-r2`, Q1, answered 2026-12-10 09:51: **"Approve the amended derivation"** (filed on the
garden page `M316-darksiren-rank1-expected-fisher` § Status log). It was given against the card's
stated advice ("I do not recommend approving the gate row as filed"); it is his ruling and is booked
as given. Tag: [RULE] (ratified).

## Covers

The Rank-1 derivation `docs/derivations/rank1_information_budget.md` **as amended by**
`docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md` and **corrected by** the erratum
`docs/RANK1_ERRATUM_20261210.md` (E-1…E-4), as filed in round 2 (mission M316), with A1's K = 16
regularity trip and A2's "unsettled at K = 128" on record. Code under it:
`analysis/rank1/budget.py` and `analysis/rank1/expected_fisher.py` (no physics-trigger file;
nothing under `darksiren_emri/` changes — R24 / C-26).

## Lifts "provisional" from

- that derivation;
- the round-2 numbers computed under it, as filed: the A1 readout
  (`results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md`) and the A2 settle run
  (`results/rank1_r2_20261210/a2_settle/`), flags and wording unchanged — **"ABOVE; regularity
  tripped at K = 16 (A1), unsettled at K = 128 (A2)"**.

The K = 16 standard error understated the Monte Carlo error, and this is recorded in numbers: the
headline **R_GLADE = 3.18 (seed61000) carries a Monte Carlo error of about 0.28 at K = 16** (the
K = 128 bootstrap s.e. of R_OPG, 0.099, × √8; readout :161–164 and M316's fresh read VERIFY-R2,
finding 1), not the ± 0.025 printed at readout :3. The word holds at that error
(3.18 − 2 × 0.28 ≈ 2.6 > 1.30).

## Does not lift it from

- **round 1's numbers** (`results/rank1_20261110/**`, computed before the changes): they stay as
  landed, superseded or withdrawn as the erratum says;
- the post-hoc file `results/rank1_r2_20261210/POSTHOC_REGULARITY.md` (never registered);
- **every number of round 3** (mission M320, items 1 and 2) until the owner approves round 3's
  derivation addendum (D3);
- any vault row.

By C-12, the approval does not propagate to any decision whose inputs did not exist when it was
given (09:51, 2026-12-10).

## Registered files

Registered files are not edited; their "provisional" wording stays as filed, and this note is the
pointer that lifts it for the scope above.
