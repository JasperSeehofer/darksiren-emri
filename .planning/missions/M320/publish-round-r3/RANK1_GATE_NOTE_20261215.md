# Rank 1 — gate note for 15 December 2026

*One page, the Rank-1 input to the 15 December gate (PROP-20261207-05). Written by mission M320
(Rank 1, round 3). Lines are only ever added; lines under **Open** are never edited or removed —
when one closes, a line "closed: see Provisional" is appended under it.*

## Approved

- The owner approved the amended Rank-1 derivation on 2026-12-10 (card `m316-r2`, Q1: "Approve the
  amended derivation"); record `docs/RANK1_APPROVAL_20261210.md`, ledger row APPROVED of
  2026-12-10.
- Approved numbers (round 2, as filed): the population carries the H₀ information. With GLADE+
  today, letting the population float widens the H₀ error by a factor R = 3.18 (seed61000; Monte
  Carlo error about 0.28 at K = 16) and 3.23 (seed62000). Word: "ABOVE; regularity tripped at
  K = 16 (A1), unsettled at K = 128 (A2)". The factor depends on the rate-evolution prior width:
  1.31 / 1.90 / 3.18 / 5.08 / 6.68 at σ_κ 0.125 / 0.25 / 0.5 / 1 / 2; it falls to 1.30 at
  σ_κ ≈ 0.12.
- Not approved: round 1's numbers; the post-hoc regularity file; every round-3 number below.

## Provisional

(Round 3's numbers, each added as it lands; all provisional until the owner approves round 3's
derivation addendum D3.)

- **The gap's cause (item 1, outcome P): cause not found among the registered candidates.** The
  finer-step re-run moves R by 0.1 % or less, so the numerics are ruled out. Cutting the link between
  an event's distance error and its distance reads "unresolved" by the registered rule. It does remove
  the gap, but it also moves the whole model into a regime where the population no longer widens
  the H₀ error (R ≈ 1.00 instead of ≈ 3.1). That is worth the owner's eye: round 2's factor of
  about 3 depends on how the distance errors scale with distance. Readout
  `results/rank1_r3_20261210/gap_cause/GAP_CAUSE.md`.
- Zero-mean-score check (never decisive): fails on round 2's 128 stored model sets (κ −3.2 s.e. on
  seed61000, h +4.5 / κ −4.8 on seed62000), passes once the distance error no longer depends on
  distance — consistent with the distance-error link, not a test of it.
- **The joint fit on the frozen table (item 2, seed61000): word UNDEFINED.** The sampler did not
  settle within its 120-minute limit (1,000 steps, autocorrelation time 44 steps; the host was
  heavily loaded). What it shows, provisionally: when h and the population are fitted together
  with the Rank-1 model's own likelihood, the table pulls h to about 0.38 (spread 0.04), far from
  the simulation's true 0.73, and pushes the mass-function slope 4 prior widths from its centre.
  With the population held at its true values, h comes out at 0.72 ± 0.04. So the Rank-1 model
  does not describe this table well, and the joint fit inherits that misfit. The ratio of the two
  widths is 1.09 from the sampler and 2.16 from the curvature at the best fit (the "non-Gaussian"
  flag). Readout `results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md`.
- What the model expects for one table (32 simulated tables): the widening factor at the best fit
  lies between 2.5 and 4.5 (median 3.0, close to round 2's approved 3.18). The frozen table gives
  2.16, just below that range, and the same within ± 0.15 over eight noise draws. On the model's own
  tables the joint fit returns h = 0.73 ± 0.06. The frozen table's 0.37 is about 6 of those spreads
  away, its mass-function slope about 27. The second table (seed62000) fits h at 0.29.

## Open

- The cause of the 8–11 % gap between the two Fisher estimates of round 2 (curvature vs
  outer product of scores).
- The joint fit of h and the population with the Rank-1 model's own likelihood on the frozen table.
- The fit with the repo's full code (the full stack) waits for T-1, on its own page.
- The empty-catalogue control: not run; where its inputs come from is not ruled.
- Rank 1 does not answer kill criterion 3: that needs a blind-mock verdict or the owner's ruling.
- A converged joint-fit chain on the frozen table (this round's stopped at 1,000 steps, its time
  limit, on a loaded host) and the second table's chain (cut by the time rule).
- Why the frozen tables sit so far from the Rank-1 model (best-fit h ≈ 0.3–0.4, mass-function slope
  ≈ +0.8): a candidate explanation for, and a caution on, every Rank-1 number, including round 2's.
