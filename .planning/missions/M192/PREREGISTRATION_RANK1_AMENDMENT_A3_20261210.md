# PREREGISTRATION — Rank 1, amendment A3 (round 3: the gap's cause and the joint likelihood)

*Mission M320, written 2026-12-10 **before any number of items 1 or 2 existed** in a file, a log or
a message (C-14). It amends `PREREGISTRATION_RANK1_AMENDMENT_A2_20261210.md` (md5
`e5dc9728fe5c4808d2cc743b95354d79`), `PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md` (md5
`d39098095ebd01544264b78eda6b8680`) and their parent `PREREGISTRATION_RANK1.md` (md5
`90dc4200f95f82c8a64b26f302f739c6`); all three stay byte-identical. This file is never edited after
its commit; its md5 is recorded in `.planning/research/THREAD.md`. Authored by the executor (Opus,
top tier, C-17).*

*Sections 2–5 are copied **verbatim** from the mission contract (garden
`wiki/meta/missions/M320-darksiren-rank1-joint-likelihood.md`, md5 at copy time
`c193cc89a67462c7ba73a9c1dd9dbf03`: § Context "Words", § Scope items 1 and 2 with the outcome table
and its Letters line, § Routing & budget "Cut order"); this file may not change them. Section 6
fixes only what the contract leaves named-but-open, and section 7 states the predictions. Every
other rule of the parent, A1 and A2 stands.*

## 1. Authority and standing

- The owner's answers of 2026-12-10: card `darksiren-joint-likelihood-2026-12-10` (08:58), **"Both,
  the Rank-1 model's first"** (the short round first, as a rehearsal of the method; the full-stack
  page drafted and held for after T-1), and card `m316-r2` Q2 (09:51), **"The joint likelihood round
  (the one you name on its own card)"**. Item 2 is reading 1 of that ruling: the Rank-1 model's own
  likelihood. Reading 2, the repo's full estimator, is not in this round (C-26).
- **A2 §5 did not promote the cause hunt under outcome (c), so item 1 is a new registered
  diagnostic the overseer added, not A2's registered consequence; the owner has not ruled on it.**
- The likelihood is the one the owner approved on card `m316-r2` Q1 (booked in
  `docs/RANK1_APPROVAL_20261210.md`). What is new in item 2 (the posterior estimator R_post, the
  Laplace R_Lap, the data-centred per-event z-grid, the frozen-table realisation as the data) is
  presented in `docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md` (D3) with its own
  ledger row, PENDING-AUTHOR. **Every number of items 1 and 2 is provisional (C-10).**
- **This is not a blind test.** The values below (§7) were known when this file was written:
  round 2's R_GLADE 3.18 (Monte Carlo error about 0.28 at K = 16), R_OPG 3.080 and R_H 2.838 at
  K = 128, g = −0.0785 ± 0.032; M316's fresh read (VERIFY-R2 finding 2) found the zero-mean score
  failing on its own K = 128 draws (h +4.05, κ −4.35 on seed61000; +2.31 / −2.26 on seed62000); and
  round 2's diagnostic row on the frozen table (observed information at the fiducial, noise seeds
  192000–192007): F_obs + P **not** positive definite on seed61000 (smallest eigenvalue −0.56), and
  R = 5.40 on seed62000.

## 2. Words (verbatim, contract § Context)

- **Words.** R_post = posterior s.d. of h with the four nuisances free ÷ posterior s.d. with them fixed at the fiducials. R_Lap = the same ratio from the curvature at the maximum (Laplace). Model band = the 2.5th–97.5th percentile of R_Lap over model-drawn sets: what the round-2 model predicts for one table. g as in A2.

## 3. Item 1 — the gap's cause (verbatim, contract § Scope item 1, with the outcome table)

1. **The gap's cause: two registered tests, one box.** seed61000, GLADE+ today, FULL, σ_κ = 0.5, A1's estimator and A2's bootstrap. Box: **90 min wall** from the A3 commit to the readout commit `results/rank1_r3_<YYYYMMDD>/gap_cause/GAP_CAUSE.md`, or the overseer's "close item 1" (sent when the round's meter passes 1.3 M with item 1 open: 0.3 M of start plus 25 % of 4.1 M), whichever first. Host guard waits (landing waits, memory-floor waits) pause the box clock; each pause is logged in CLOCK.txt with start and end read from `date` (the stop rule's elapsed time still counts them). A test not finished in the box reads "not tested".
   - **T0, the zero-mean-score check at K = 128 (registered, never decisive; carried from M316's fresh read, VERIFY-R2 finding 2).** For each of h, κ, s, a, σ_rel: the mean per-event score over all 128 × N_T events divided by its s.e. (the s.d. of the per-event scores ÷ √(128 · N_T)), as A1 item 3 defines it; |z| ≤ 3 passes. It runs on (i) A2's stored K = 128 scores, both tables (`results/rank1_r2_20261210/a2_settle/run_seed61000/sets.npz` and `…/run_seed62000/sets.npz`, no new draws; seed61000 decides the flag, seed62000 is reported) and (ii) T1's 128 altered sets. A3 states that the fresh read already found, on its own draws, h +4.05 and κ −4.35 on seed61000 (+2.31 / −2.26 on seed62000), so a fail on (i) is the expected reading. T0 changes no letter of the outcome table and no word. The readout prints (i) beside (ii), and if (i) fails and (ii) passes it adds "the mean-score failure goes away when the distance error no longer depends on distance (consistent with the link; not a T1 reading)". Its line goes under the gate note's **Provisional** list.
   - **T1, the σ_dL link.** A2's 128 sets (seeds 192200–192327) regenerated by A1's generator, as a new function in this round's module that repeats `expected_fisher.draw_events`' calls on the set's generator in number and order (the table-row c is still drawn, then replaced; `expected_fisher.py` is never edited), with one change: each event's σ_dL is the absolute σ_dL of a table row drawn uniformly by an independent generator seeded 192600 + k, so σ_dL no longer depends on the event's distance (the absolute draw is kept; the readout reports the share of events with σ_dL > d_L beside A3's expected share); the per-set seeds, z, M, d_hor and ε are A2's (the comb follows the new error volume). Then g_cut and its paired bootstrap s.e. as A2 §3. Also Δg = g_cut − g, with g A2's value on the same 128 seeds, and its paired bootstrap s.e. (A2 §3's resample indices, `default_rng(192400)`, applied to both runs). Reading, in this order, first match wins: **link** if Δg > 2 s.e.(Δg) and |g_cut| ≤ 2 s.e.(g_cut); **not the link** if Δg + 2 s.e.(Δg) < 0.04 (the change removes less than half the gap); **unresolved** otherwise. A3 states the expected s.e.(Δg) and says plainly that "unresolved" is the likely reading. T1 keeps A2's 128 sets: "unresolved" is a planned reading, and T1 is not extended to more sets inside this round.
   - **T2, the numerics.** A2's sets 1–32, every finite-difference step halved (the `STEP` dict at `budget.py:59`, overridden in-process from this round's new module and restored after; `budget.py` is never edited); paired changes on those sets Δ_H = R_H(½)/R_H − 1 and Δ_O = R_OPG(½)/R_OPG − 1. Reading, in this order, first match wins: **stop** if |Δ_O| ≥ 0.02 (the approved headline moves with its step); **numerics** if |Δ_H| ≥ 0.04 (half the gap); **not the numerics** otherwise.
   - Before either reading: sets 1–16 regenerated must equal A1's bit for bit (as A2 checked); a mismatch is a defect and reads **stop**. A2's outcome word is not re-read; T1 and T2 are new quantities. These are diagnostics on altered draws or steps, not physics changes, and no reported number is read from them.
   - **What each outcome does to item 2** (A3 copies this table):

   | outcome | when | item 2 |
   |---|---|---|
   | **P** proceed as is | T1 not the link or unresolved, T2 not the numerics; or the box closed | run as registered; the gate note says "cause not found among the registered candidates" (or "not tested in the box") |
   | **L** proceed, named correction | T1 link | the band median is read against R_H (curvature), R_OPG beside it; the coverage row is read against what the sandwich (F_H + P)⁻¹ F_OPG (F_H + P)⁻¹ predicts (A2's K = 128 matrices); every item-2 word carries "misspecified likelihood (distance-error link)"; the fix — a likelihood that models how the distance error depends on distance — goes into REPORT and the gate note as a [RULE] physics change; it is **not** built in this round |
   | **N** proceed, named correction | T2 numerics (so \|Δ_O\| < 0.02) | every item-2 curvature uses the halved steps; round 2's numbers stand as approved, the finding recorded; L and N combine |
   | **S** stop | T2 stop, or a regeneration defect | item 2 does not start; the finding heads the gate note, REPORT and the card (§ Card, the S form) |

   Letters: S overrides all; else L if T1 reads link and N if T2 reads numerics (both may hold); else P. A test "not tested" counts as neither.

## 4. Item 2 — the joint likelihood (verbatim, contract § Scope item 2)

2. **The joint likelihood, the Rank-1 model's own (reading 1).** New module(s) under `analysis/rank1/` importing `budget.py` and `expected_fisher.py` unchanged; tests in new files under `darksiren_emri_test/rank1/`.
   - **Model.** The approved likelihood: Σ_i ln numerator_i − N ln α (`budget.py:424–472`), A1's z_max 3.0, κ₀ (−1.45 seed61000, −1.40 seed62000) and the horizon parameters as round 2 fitted them (readout :69–70), comb divided by its exact expectation, GLADE+ today, FULL. θ = (h, κ, s, a, σ_rel); Ω_m fixed (C-1). Priors: round 1 §3 (κ 0.5, s 0.3, a 0.5 dex, σ_rel 0.2 dex, Gaussian about the fiducials); h flat on 0.73 ± 0.50 (± 4 σ_h,marg); nuisances bounded at ± 5 prior σ, σ_rel ≥ 0.05 dex.
   - **Data.** Each frozen table through round 1's realisation recipe with noise seed 192000 (the first diagnostic seed).
   - **Grid.** Per event, the z-grid is centred on z(d̂, h) at the h being evaluated, ± 10 σ_z + 1 % of z, A1's 161 nodes, clipped to [1e-3, z_max]; the catalogue field is round 1's own draw: a new function repeats `budget.build_comb`'s random calls in the same order and also returns each event's counts m and smoothed mean λ̂ on round 1's window zb, and the host's ẑ; its C on round 1's grid must equal `budget.realisation`'s bit for bit before any posterior (a mismatch is a defect and stops item 2). C at any z is then (G(z)·m + host term) / G(z)·λ̂ from those draws. Where a grid node lies outside zb, C = 1 there (no catalogue information, the field's expectation). The readout reports, for the seed61000 table, the share of chain samples with any event with f_cat > 0.01 outside its window. The band's sets use the same construction on A1's generator, with sets 1–16 bit-checked against A1. **Grid check, before any posterior:** on the seed61000 table at h ∈ {0.5, 0.73, 1.0} (nuisances at fiducial), ln L on this grid and on one with doubled nodes and doubled width agree within 0.1 nat; at h = 0.73 each score component agrees with A1's derivatives on A1's grid within 0.01 √F_ii (F = round 2's expected Fisher + P for that table), i.e. 1 % of the score's one-sigma scale. If not, the doubled grid serves every item-2 number.
   - **Estimators.** MAP by `scipy.optimize.minimize` (Powell) from the fiducial and from two restarts that A3 fixes; accepted if they agree within 0.1 σ_h,cond in h; if not, the restart with the highest log-posterior is used and the set is flagged "multimodal"; the readout counts flagged band sets, and a flagged seed61000 table puts the flag on the word. R_Lap from the curvature at the MAP (A1's steps, or halved under N) plus P; a set whose matrix is not positive definite gets R_Lap = +∞. R_post: `emcee` EnsembleSampler, 16 walkers started from the Laplace Gaussian (from round 2's F_exp + P around the MAP if that matrix is not positive definite), blocks of 250 steps, converged when the chain length ≥ 30 τ_max and τ_max moved < 5 % over the last two blocks; burn-in 2 τ_max; seeds 192800 (seed61000), 192801 (seed62000); wall limit 120 min and 60 min; a seed62000 chain that misses its limit reads "not converged" in its row and decides nothing. The conditional s.d. from a 401-node grid in h over the support. Reported beside: the 68 % half-width, the posterior mean of h and its pull (mean − 0.73)/s.d. (reference: the posterior s.d., C-21), never decisive.
   - **κ curve (C-33).** R_post at σ_κ ∈ {0.125, 0.25, 0.5} by reweighting the σ_κ = 0.5 chain to the narrower priors (effective sample size printed; a width whose ESS is below 500 reads "not resolved" and is named as next round), and σ_κ* by bisection if crossed. Widths 1.0 and 2.0 need their own run and reach the h support: named as next round.
   - **Model band.** On 64 model-drawn sets (A2's seeds 192200–192263, A1's recipe, seed61000 calibration): MAP and R_Lap per set → the band (percentiles by linear interpolation; +∞ sets count at the top; a seeded bootstrap interval for p2.5 and p97.5 printed beside it, which never decides a word), its median, the coverage (sets whose Laplace 68 % interval holds h = 0.73) and the pull distribution.
   - **Headline and comparison, fixed now.** Headline: **R_post on the seed61000 table**, ± its Monte Carlo error (batch means). Agreement, registered: **AGREES** if it lies inside the model band; **UNDEFINED** (checked first) if the chain does not converge in its limit or the 99 % interval touches the h support; else **DIFFERS** if outside, the side named (reading: the table's R lies outside 95 % of the model's single-table Rs, which a typical table does about one time in twenty; if R_Lap(table) lies inside the band the reading is "posterior not Gaussian", and only if R_Lap(table) is outside on the same side may the readout name round 1's misfit, as a candidate, not a finding). Flags: "non-Gaussian" if |R_post/R_Lap(table) − 1| > 0.10; "uninformative band" if p97.5/p2.5 > 3; item 1's L flag. Printed beside it, never deciding: R_GLADE 3.182, Monte Carlo error about 0.28 (approved), R_OPG 3.080 and R_H 2.838 (A2). **Consistency rows:** R_Lap(table) against the band (like for like); the band median against R_H and R_OPG; coverage against 0.68 (over-coverage is expected: the priors centre on the model's truth; the sandwich value under L); the seed62000 table's R_post and R_Lap beside 3.229; R_Lap on the seed61000 table over noise seeds 192000–192007 (how much one noise draw moves it); R_Lap in the population-only information channel. **The A1 verdict is not re-read (C-32).**
   - **Order:** probe (20 evaluations on the seed61000 table: wall and peak RSS only; if > 0.12 s each, the band drops to 32 sets and the seed62000 chain is cut, by that number alone; if the grid check adopts the doubled grid, the probe is re-run on it and that time decides; after the seed61000 MAP, if 64 × (3 s + its measured evaluation count × the probe's time) exceeds 90 min, the band drops to 32 sets, by that number alone) → grid check → seed61000 MAP, R_Lap, chain, conditional grid → band → κ reweighting → seed62000 → noise-seed and population-only rows. Output `results/rank1_r3_<YYYYMMDD>/JOINT_LIKELIHOOD_READOUT.md` + JSON, `run_metadata.json` per run (git-ignored by `.gitignore:37`: force-add it, as M192 and M316 did); the readout opens with the word and the headline.

## 5. Cut order (verbatim, contract § Routing & budget)

**Cut order** (first cut first): (1) the population-only row; (2) the noise-seed row; (3) the seed62000 chain (its R_Lap stays); (4) the band to 32 sets. **Never cut:** item 0; the gate note; A3 before numbers; item 1's T1 within its box; D3 and its row before item-2 code; the headline R_post with its grid check, band (≥ 32 sets), word and flags; the κ curve on seed61000; REPORT; the merge of `main` before it.

## 6. What the contract leaves named-but-open, fixed here before any number

**Item 1.**
- T1's table-row σ_dL: the absolute `sqrt(delta_luminosity_distance_delta_luminosity_distance)`
  of the seed61000 table (`budget.load_events`), the row index drawn as
  `numpy.random.default_rng(192600 + k).integers(0, N_T, N_T)` for set k = 0…127. Every other call
  of `expected_fisher.run_set` is repeated in number and order (the `c` draw is kept, then
  replaced). Scores over P6 and F_H over P5 exactly as A2 (`expected_fisher.derivatives`); g_cut
  and its s.e. by `a2_settle.gap` / `a2_settle.boot_se_g`. Δg's paired bootstrap: one generator
  `default_rng(192400)`, 1,000 resamples, each index vector `rng.integers(0, 128, 128)` applied to
  both runs, Δg recomputed on each; s.e. = their standard deviation.
- T2's halved steps: every entry of `budget.STEP` halved in-process for the run and restored
  after; sets 1–32 = seeds 192200–192231. R_H and R_OPG at the standard steps are A2's stored
  matrices for the same 32 sets (A2 `sets.npz`), used because sets 1–16 regenerated at the
  standard steps must equal A1's stored scores and F_H bit for bit (checked in the same run; a
  mismatch reads **stop**). T1's regeneration check: the true z of all 128 sets equals A2's stored
  `z` bit for bit (the draw is A1's; only σ_dL changes).
- T0's per-event scores are the first five columns (h, κ, s, a, σ_rel) of the stored P6 scores.

**Item 2.**
- **MAP restart points** (fixed from round 2's F_exp of seed61000, whose h–κ correlation is −0.992
  in F, i.e. h and κ rise together in the posterior, Δκ ≈ 3.8 Δh): restart A: h = 0.85,
  κ = +0.45; restart B: h = 0.61, κ = −0.45; s, a, σ_rel at the fiducials in both. Powell with the
  registered bounds, in scaled coordinates x = (θ − θ₀)/w with w = (0.124, 0.5, 0.3, 0.5, 0.2),
  `xtol = 1e-3`, `ftol = 1e-7`, `maxfev = 3000`. Agreement tolerance
  0.1 σ_h,cond with σ_h,cond = 1/√F_exp,hh of round 2 for the calibration used (0.0389 for
  seed61000 and every band set; seed62000's own value for its table).
- **R_Lap**: H = the negative Hessian of ln L (likelihood, without the prior) at the MAP by
  `budget.hessian_terms`' central-difference stencil with A1's steps (halved under N);
  R_Lap = √[(H + P)⁻¹]_hh · √H_hh, P as A1 item 2 at σ_κ = 0.5. H + P not positive definite →
  R_Lap = +∞. The Laplace 68 % interval is h_MAP ± √[(H + P)⁻¹]_hh; the pull
  (h_MAP − 0.73)/√[(H + P)⁻¹]_hh (reference: the Laplace marginal s.d., C-21).
- **The data-centred grid**: z_c = z(d̂_i, h) by `Cosmo.z_of_dL` at Ω_m fixed;
  σ_z = (σ_dL/d̂)(1 + z_c)/γ(z_c); nodes z_c ± (10 σ_z + 0.01 z_c), 161 nodes, clipped to
  [1e-3, z_max]. "Doubled" for the grid check = 321 nodes over ± (20 σ_z + 0.02 z_c).
- **C on that grid**: the numerator G·m and denominator G·λ̂ are evaluated exactly at the window's
  401 nodes zb and its 400 midpoints (801 nodes) and linearly interpolated between them; the host
  term is evaluated exactly. Check before any posterior: on the seed61000 table at
  h ∈ {0.5, 0.73, 1.0}, max |ln C_interp − ln C_exact| over every event and node ≤ 1e-3 and the
  ln L difference ≤ 0.01 nat; otherwise exact evaluation is used for every item-2 number.
- **Walkers and seeds**: 16 walkers drawn from N(MAP, (H + P)⁻¹) (or round 2's F_exp + P if H + P
  is not positive definite) by `default_rng(seed)`, a draw outside the bounds redrawn; emcee's
  `random_state` set from `numpy.random.RandomState(seed)`; seed 192800 (seed61000), 192801
  (seed62000). τ by `emcee.autocorr.integrated_time(..., quiet=True)` on the full chain after each
  block; τ_max over the five parameters; "moved < 5 %" = |τ_max(this block) − τ_max(previous
  block)| < 0.05 τ_max(this block).
- **Monte Carlo error of R_post (batch means)**: the post-burn-in chain split into 20 equal
  consecutive batches in step (all walkers pooled per batch); R per batch; error = s.d. of the 20
  values / √20.
- **"The 99 % interval touches the h support"**: the 0.5th percentile of h < 0.25 or the 99.5th
  > 1.21 (within 0.02 of the flat support [0.23, 1.23]).
- **Conditional s.d.**: the h-posterior with κ, s, a, σ_rel fixed at the fiducials, on 401 nodes
  uniform over [0.23, 1.23], normalised by the trapezoid rule; then recomputed on 401 nodes over
  its mean ± 8 s.d. (clipped to the support), which is the value used; the first grid's mass within
  0.02 of either edge is reported.
- **κ reweighting**: weights N(κ; 0, σ′)/N(κ; 0, 0.5) on the post-burn-in samples; ESS = Kish
  ESS × (1/τ_max) (the samples' integrated autocorrelation counted). σ_κ* by bisection on
  R(σ′) − 1.30 between the bracketing widths of {0.125, 0.25, 0.5}, 30 iterations, only where
  both ends have ESS ≥ 500.
- **Band**: per set, the table construction on A1's generator (`expected_fisher.run_set`'s
  `SeedSequence` spawn: draws, noise, GLADE+ comb generator `r_comb[0]`), N_T = 1,590, the
  seed61000 calibration. Sets 1–16 bit-checked against A1: true z equal to A1's stored `z`, and
  the fiducial GLADE+ scores computed on A1's grid from this round's field construction equal to
  A1's stored scores, bit for bit. Percentiles `numpy.percentile` (linear), +∞ as the top; the
  bootstrap interval of p2.5 and p97.5 by 1,000 resamples with `default_rng(192900)`.
- **Noise-seed row**: seeds 192000–192007, each the full round-1 recipe (d̂ and the comb from that
  seed), MAP and R_Lap. **Population-only row**: C ≡ 1 (`Model.scen = None`), noise seed 192000,
  MAP and R_Lap.
- **Host**: the probe's 0.12 s threshold is per log-posterior evaluation (likelihood, α, grid and
  C), measured as the mean of 20 evaluations at the fiducial on the seed61000 table.

## 7. Predictions (C-14; not blind, §1)

- **T0 (i)** on A2's stored K = 128 scores: **fail** on seed61000 (|z| > 3 in h or κ), as the fresh
  read found on its own draws. **T0 (ii)** on T1's sets: pass, with low confidence.
- **T1**: expected s.e.(Δg) ≈ 0.035 (each g carries ≈ 0.032; the two runs share z, M, d_hor and
  ε, so they are positively correlated). "Link" needs Δg > 0.07 with |g_cut| ≤ 2 s.e. while the
  whole gap is 0.079; **"unresolved" is the likely reading.** Expected share of events with
  σ_dL > d_L: below 1 % (absolute table σ_dL against model distances; computed in §8 from the
  table alone).
- **T2**: |Δ_O| < 0.005 and |Δ_H| < 0.02 → **"not the numerics"**; outcome letter **P**.
- **Grid check**: passes (round 2's grids converged to 6 × 10⁻⁸ in R).
- **Band** (seed61000 calibration): median R_Lap ≈ 2.8–3.1 (between R_H 2.84 and R_OPG 3.08),
  2.5–97.5 % range roughly 2–5; coverage ≥ 0.68 (priors centred on the truth).
- **Headline R_post on the seed61000 table**: **with low confidence.** Round 2's observed
  information on this table was not positive definite at the fiducial (smallest eigenvalue −0.56),
  and on seed62000 it gave R = 5.4: the table's likelihood is flatter along h–κ than the model's
  expectation. Expected: R_post ≥ 3, the "non-Gaussian" flag plausible; an **UNDEFINED** (99 %
  interval at the h support) or **DIFFERS (above)** would not surprise; AGREES is the
  plurality guess.
- **κ curve**: R_post rises with σ_κ; σ_κ* near 0.12–0.2 if crossed.

## 8. The one input computed for §7 (from the frozen table alone, before any item-1 or item-2 number)

The expected share of T1 events with σ_dL > d_L, estimated as the share of pairs (row j's
absolute σ_dL, row i's d_L) of the seed61000 table with σ_dL,j > d_L,i: **0.31 %** (table:
d_L ≥ 0.068 Gpc, σ_dL ≤ 1.75 Gpc; within the table itself σ_dL/d_L ≤ 0.24, share 0). Model draws
follow the table's distance distribution, so the T1 share is expected near 0.3 %.
