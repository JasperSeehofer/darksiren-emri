# PREREGISTRATION — Rank 1, amendment A1 (round 2: the expected Fisher)

*Mission M316, written 2026-12-10 before any number of the round-2 expected Fisher existed in any
file, log or message (C-14). Amends `.planning/missions/M192/PREREGISTRATION_RANK1.md` (md5
`90dc4200f95f82c8a64b26f302f739c6`), which stays byte-identical, as its line 4 requires ("an
amendment is a new dated file next to it"). This file is never edited after its commit; a change is
a new dated file. Its md5 is recorded in `.planning/research/THREAD.md`. Authored by the executor
(Opus, top tier, C-17). Items 2–12 and the verdict words are copied verbatim from the mission
contract (garden `wiki/meta/missions/M316-darksiren-rank1-expected-fisher.md`, § Scope item A);
this file may not change them.*

Words: **information channel** = where the H₀ information comes from (host association,
population); **likelihood channel** = the repo's 1D/2D estimator channels (C-23, C-30). F_exp =
the expected Fisher, the information averaged over catalogues drawn from the calibrated model. OPG
= the outer product of per-event scores. σ_h,cond / σ_h,marg / R_GLADE as in the parent §1.

**Everything not changed here stands as the parent registers it** (model §1, calibrations §2 except
where item 5 re-runs them at the new z_max, priors §3, scenarios and information channels §4, the
kill criterion and the 1.30 line §5, the licence §8). **Host rules:** the mission page's § Host
rules replace the parent's §7 host line ("nice -n 10, < 2 GB RSS"): every computation runs at
`nice -n 19`, one thread, one compute process at a time, peak memory under 1.5 GB enforced by a
kernel ceiling (`systemd-run --user --scope -p MemoryMax=1536M -p MemorySwapMax=0`), a self-check of
`ru_maxrss` every 100 events with a stop above 1.4 GB, and a host-memory floor of 2,500 MB
available before each compute step.

## 1. Authority

The owner's two answers of 2026-12-09 23:30 on card `m192-rank1-read-2026-12-09` (filed on the
garden page `M192-darksiren-rank1-information-budget` § Status log), quoted:

- **Q1, approve the Rank-1 derivation: "Approve with changes".** What the chip promised: *"Changes
  (a)-(d) on the page go into a round-2 amendment that re-derives and re-runs; the current read
  stays on record."* The changes, from the independent read (garden
  `wiki/analyses/darksiren-rank1-independent-read-2026-12-09.md`): (a) an expected Fisher on
  model-drawn data, with distance errors drawn as a function of distance; (b) population and α
  integrated to z ≈ 3, where P_det ≈ 0, not cut at 1.3 × the largest table z; (c) the comb divided
  by its exact expectation, as the code already does; (d) § 1.5 corrected, and the N = 139 and
  bin-misfit claims dropped.
- **Q2, what round 2 adds: "Expected Fisher + joint likelihood".** What the chip promised: *"Round 2
  registers changes (a) and (b) and a κ-prior scan, reads R from the expected Fisher, then adds the
  joint likelihood."*

How they are read (the mission page's § Rulings in effect): Q1 authorises the re-derivation and the
re-run; it does **not** approve the derivation, and the gate row (`docs/gates/PHYSICS-GATE-LEDGER.md`,
round-1 row, PENDING-AUTHOR) does not move. The amended derivation is put to the owner on the
round's end card (`m316-r2`, Q1) as a [RULE]. Q2 is a **sequencing, not a cut**: the expected Fisher
runs in this round; the joint likelihood waits for the owner's one answer on which likelihood he
meant (the orchestrator's card `darksiren-joint-likelihood-2026-12-10`) and then runs as its own
round. The empty-catalogue control is not run in this round (its inputs are not on this host; their
source is unruled).

**This round is a registered re-derivation and re-run, not a blind test.** The independent read of
2026-12-09 already computed what this round re-runs: without the z_max edge its expected Fisher gave
R 3.26 (seed61000) and 3.24 (seed62000), and its κ-prior curve gave R ≈ 1.9, 3.2, 5.0 at σ_κ 0.25,
0.5, 1.0 with the 1.30 crossing near σ_κ ≈ 0.13. Those values were known to the author of this file
when it was written.

## 2. The estimator (change a), fixed by the mission page

F_exp = the mean over the K model-drawn sets of `fisher_opg` (`analysis/rank1/budget.py:539–544`,
the raw sum of per-event score outer products, s = ∇θ ln numerator_i − ∇θ ln α) on sets of N_T
events (N_T = 1,590 for seed61000 and 1,545 for seed62000). Scores are taken by central differences
with round 1's steps (PREREGISTRATION_RANK1.md:77–78), at θ₀ = round 1's fiducials (§1, §3), with κ₀
and the horizon re-fitted per table (item 5). The mean score per parameter is reported beside it.
σ_h,cond = (F_exp,hh)^(−1/2); σ_h,marg = [(F_exp + P)⁻¹]_hh^(1/2), P = diag(0, 1/σ_κ², 1/σ_s²,
1/σ_a², 1/σ_σrel²); R = σ_h,marg / σ_h,cond (PREREGISTRATION_RANK1.md:81–84 with F → F_exp). A1 may
not choose another estimator.

## 3. The regularity check and the zero-mean-score check

(registered, never decisive; the tolerances are fixed by the mission page, not by A1):

- Regularity check (registered, never decisive): F_H = mean over the same K sets of
  `budget.py:fisher` (negative Hessian). Regular = F_H + P positive definite and |R_H − R_OPG| ≤
  0.10 · R_OPG at σ_κ = 0.5, seed61000, FULL. If not regular, the word stands and carries
  "non-regular" wherever it appears, with a least-confident entry.
- Zero mean score (registered, never decisive): in the headline cell only (seed61000, GLADE+ today,
  FULL information channel), for each of the five parameters h, κ, s, a, σ_rel, the mean per-event
  score over all K · N_T model-drawn events lies within 3 s.e. of zero, where s.e. = the standard
  deviation of those per-event scores divided by √(K · N_T) (the events are independent draws). If
  any of the five does not, the word carries "non-regular" the same way. Every other cell's mean
  score is reported, never flagged. Why: the likelihood treats σ_dL as given while item 4 draws it
  from the true d_L and d_hor, so under these draws the zero mean and the information equality hold
  only up to that second-order link; a failure points at the draw recipe or the numerics, not at
  physics.
- A flag is never buried: if the word carries "non-regular", REPORT's headline sentence and the end
  card's first line say so, and the overseer does not recommend approving the gate row as filed.

## 4. The distance errors and the model-draw recipe (change a), fixed by the mission page

Each model-drawn event: (z, log₁₀M) from p_pop(z|κ₀) φ(M|s₀) on [1e-3, z_max] × [1e4, 1e7] M☉, M_z =
M(1+z); ln d_hor ~ N(μ_hor(ln M_z), σ_hor); kept iff d_L(z, 0.73) < d_hor; SNR = 20 d_hor/d_L; σ_dL =
d_L · c/SNR with c drawn from the table's SNR_i σ_dL,i/d_L,i; d̂ = d_L + σ_dL ε (fresh ε); M̂_z exact;
Σ_sky of a randomly drawn table row scaled by (SNR_row/SNR)²; impostors, comb and host cataloguing
drawn as in round 1 §1.

## 5. The integration range (change b)

Population and α to z_max = 3.0, not 1.3 × the table's largest z. κ₀ and the P_det horizon are
re-fitted at the new z_max by round 1's procedure (`PREREGISTRATION_RANK1.md` §2.1). If
P_det(d_L(3.0, 0.73), heaviest table M_z) > 1e-4, z_max = 4.0 for every row; REPORT prints both.
REPORT also prints the new κ₀ beside the mock's own rate (about (1+z)^1.3; not reconciled, the
read).

## 6. The comb normaliser (change c)

Divided by its exact expectation, the code's form, in text and code.

## 7. The grid and convergence, fixed by the mission page

α and every population integral on a global grid of 3,000 nodes, uniform in ln(1+z), on [1e-3,
z_max]; per-event numerators on round 1's as-run grids (161 nodes, ±10 σ_z + 1 % of z,
BUDGET_READOUT.md:144 (i)), clipped to [1e-3, z_max]. One registered convergence row: both node
counts doubled on the same draws; if R (σ_κ = 0.5, seed61000, FULL) moves by ≥ 1 %, the doubled grid
is the headline for every row.

## 8. Priors

Round 1's §3 unchanged (κ 0.5, s 0.3, a 0.5 dex, σ_rel 0.2 dex, h flat; Ω_m fixed at C-1, free only
in its sensitivity row).

## 9. The κ-prior scan, as a registered curve

R_GLADE(σ_κ) with the other priors at §3, on at least σ_κ ∈ {0.125, 0.25, 0.5, 1.0, 2.0}, plus the
crossing width σ_κ* where R = 1.30, found by bisection on R(σ_κ) − 1.30 with F_exp fixed. **The
headline is σ_κ = 0.5, round 1's registered width. Every other width is sensitivity and never
decides the verdict.**

## 10. Scenarios, information channels, sets and seeds

Scenarios and information channels as round 1: GLADE+ today first, LSST+Euclid photometry, pointed
spectroscopy (N = 20); full, population only, association increment. Tables: seed61000 decides,
seed62000 is the second table. K = 16 sets of N_T events per table and scenario; seeds 192200–192215
(seed61000) and 192300–192315 (seed62000); s.e. = bootstrap over sets, 1,000 resamples, seed 192400
(the Monte Carlo error of the expectation, not data noise). The probe is one set of the LSST+Euclid
scenario on seed61000, seed 192299, scores and Hessian; it prints only wall time and peak RSS. If
probe wall × 16 × 2 tables × 3 scenarios > 6 h, then K = 8 for every row, decided by that product
alone.

## 11. Robustness rows, each cut-able

The Pozzoli-like count N = 139, computed only by scaling (F_exp × 139/N + P), never by subset
medians; Ω_m free; all priors × 0.5 and × 2; redshift-bin rows only as additive per-bin expected
information (round 1's bin rows carried the whole-sample α curvature and are bookkeeping, not Fisher
matrices — the read).

## 12. One diagnostic row, never decisive

The observed information on the frozen table with (b) and (c) applied, otherwise as round 1.

## 13. The verdict words (verbatim from the mission page)

- **ABOVE** — R_GLADE, FULL information channel, all events, GLADE+ today, is defined at σ_κ = 0.5,
  R − 2 s.e. ≥ 1.30 on seed61000, and the seed62000 row is ≥ 1.30. Population dominance stands
  (round 1's CONFIRMED rule).
- **BELOW** — R_GLADE, FULL information channel, all events, GLADE+ today, is defined, R + 2 s.e. <
  1.30, and the seed62000 row is < 1.30. H-MTC-popdom is refuted (round 1's REFUTED rule).
- **STRADDLES** — R_GLADE is defined, but neither of the above holds. INCONCLUSIVE, naming the
  condition that failed.
- **UNDEFINED** — F_exp + P has a smallest eigenvalue ≤ 0 at σ_κ = 0.5 on seed61000. INCONCLUSIVE,
  with the reason.

The seed62000 row is F_exp built on the model calibrated to the seed62000 table; its point value is
compared, without s.e. Any of the four words carries "non-regular" when item 3 says so. The kill
criterion of the parent (§5, the 1.30 line, the reviewer's judgment) is unchanged; only the
estimator it is read from changes. **A BELOW or an UNDEFINED is a full result.** It gets the same
place, the same table and the same length in the note, the REPORT and the card as an ABOVE. Every
word carries "provisional" until the gate row moves.

## 14. Cut order (from the mission page § Routing & budget)

Run order: the headline cells first — both tables, GLADE+ today, FULL and population-only, with the
regularity, mean-score and convergence checks and the κ curve; then the LSST+Euclid and
pointed-spectroscopy rows; then the robustness rows, the diagnostic row and the bin rows. Cut order
(first cut first): (1) the redshift-bin rows; (2) the diagnostic row on the frozen table; (3) the
Ω_m-free, priors × 0.5 / × 2 and N = 139 rows; (4) the LSST+Euclid and pointed-spectroscopy rows. If
probe wall × 8 × 2 tables × 3 scenarios > 5 h, rows (1)–(4) are cut before they start, and REPORT
lists them as next round. Never cut: this amendment registered before the run; the corrections E;
the headline R_GLADE on both tables with its verdict word, its regularity and mean-score checks, its
convergence row, and the κ curve; the REPORT; the merge of `main` into the branch before the REPORT.

## 15. Predictions (C-14), stated against the read's values

The read already computed these values (§1 above); the predictions are therefore not blind and
carry no evidential weight beyond recording what the executor expected.

- **Headline:** R_GLADE(σ_κ = 0.5) ≈ 3.2 on both tables (read: 3.26 / 3.24, noise-free draws,
  integrated to z ≈ 3), so the word is predicted **ABOVE**. The distance-dependent errors of item 4
  (the read's recipe A used noise-free draws; its recipe N resampled σ_dL/d_L regardless of
  distance) may move R by up to ±15 %; a value below 2.5 or above 4 on seed61000 would be a
  surprise worth a least-confident entry.
- **σ_h,cond (GLADE+, FULL)** ≈ 0.04–0.05 on both tables (the table's observed information gave
  0.048–0.056); population share of the conditional h information ≥ 0.99 for GLADE+ today.
- **κ curve:** R ≈ 1.9 at σ_κ 0.25, ≈ 3.2 at 0.5, ≈ 5.0 at 1.0 (read, closed form with ρ = −0.991,
  F_κκ = 43.3), and σ_κ* ≈ 0.13 (read: 0.128). The curve rises monotonically in σ_κ.
- **Pointed spectroscopy (N = 20):** σ_h ≈ 0.0036 (0.5 %), R ≈ 1.01. LSST+Euclid: R between GLADE+
  and spectroscopy.
- **Regularity (item 3):** on model-drawn data the information equality should hold, so F_H + P is
  predicted positive definite and |R_H − R_OPG| ≤ 10 % — **with low confidence**: the read's recipe A
  found its model draws non-regular (E[−H] not positive definite, corr(h, κ) −1.34) while their OPG
  was regular. If the flag trips, that repeats the read rather than contradicts it.
- **Zero mean score:** predicted to pass on all five parameters, with h and κ the most likely to
  fail (the σ_dL link of item 3 acts through d_L, which both h and κ tilt).
- **N = 139 (scaled):** R large (≳ 5) or undefined; the scaled minor sits near the positive-definite
  boundary (read: F_hh 400 vs 442 flips it).
- **κ₀** at z_max = 3.0 ≈ −1.3 (round 1: −1.35), not the mock's ≈ +1.3.

## 16. Provisional

"Every number in this round is provisional until the owner approves the amended derivation (C-10)."

## 17. Items for the author (C-12)

- **[RULE]** Approve the amended derivation (`docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md`
  with the erratum `docs/RANK1_ERRATUM_20261210.md`); until then every round-2 number is
  provisional (end card `m316-r2`, Q1).
- **[RULE]** What the next Rank-1 round does (end card `m316-r2`, Q2); the joint likelihood waits for
  the owner's answer on which likelihood he meant.
