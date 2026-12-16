# PREREGISTRATION — dark-siren misfit diagnosis, round 1 (mission M344)

*Committed on its own before any number of items 2–3 exists (C-14). Never edited after its commit; an
amendment is a new dated file. Its md5 goes into `.planning/research/THREAD.md`. Provisional until the owner
approves the derivation addendum D6 (C-10).*

**Authority.** The owner's words: next-step card, 2026-12-16 15:25:40, "The misfit diagnosis"; start card
`misfit-start-2026-12-16`, 18:20, "Start, limit 2.6 M" (no cuts from the start). Everything else is the
overseer's or the drafter's (ORCHESTRATOR-DERIVED / DRAFTER-DERIVED): § 1 copies the mission page, § 2 is the
executor's.

## 1. Copied verbatim from the mission page: Scope items R, D6, 2, 3 and 4, and the cut order

R. **The registration, before any number** (C-14). `.planning/missions/M344/PREREGISTRATION_MISFIT_<YYYYMMDD>.md` (force-added), its own commit, md5 into THREAD.md, its commit quoted in REPORT-R1. It copies items 2–4 of this page verbatim with the hypotheses, computations, signatures, thresholds, seeds, words and their order (first match wins) and the cut order, and may not change them. It adds only predictions per row and what rounds 1–3 and M342 already showed. Fixed now:
   - **Data.** The seed61000 table, noise seed 192000, round 3's realisation (`joint_likelihood.table_data`), **population-only information channel** (C = 1; its MAP equals the full one, at about 0.05 s per evaluation). seed62000 the same, as the replication.
   - **The four hypotheses** (each a candidate, none a finding until its rule fires):
     **H1 — redshift law.** The simulation's redshift law (mass-binned polynomial dN/dz, cut at z = 1.5) lies outside dV/dz·(1+z)^(κ₀+κ−1); κ₀ −1.45 against the mock's ≈ (1+z)^1.3 already shows a large tilt; h absorbs the rest through z(d̂, h).
     **H2 — mass law.** The simulation's mass law (R_emri's +1.02/+0.47/−0.25 broken power law times the mass-dependent dN/dz weights) lies outside φ(s) with its kink at 1e5; the score in s at the fiducial (435.8) and the golden fit's s +0.77 at the true h show the mass law misfits whatever h is; through (1+z)^(−s) and α it pulls h.
     **H3 — detection model.** The lognormal horizon fitted on the detected table (`budget.fit_selection`, `:225–238`) is not the simulation's detection (SNR ≥ 20 from waveforms with fixed spin, eccentricity, sky and inclination, plus the plunge window); α(h) then has a wrong h-dependence; model-drawn sets cannot show it because they are drawn with the same fitted detection.
     **H4 — the draw.** The simulation's emcee draw does not follow its own nominal density (the repo's own note: "seed-dependent equilibrium drift", per-task chains of about 25 events, `cosmological_model.py:314–329`), so even the true law misdescribes the table.
   - **The computations** (one each; the likelihood is the approved one with only the population density, and its α, replaced):
     **C0, control, never a hypothesis.** At the population-only dark MAP: ln L on the doubled per-event grid (321 nodes, width 2) and on a doubled α grid, against the standard; and the simulation's distance relation (`darksiren_emri` at h = 0.73, Ω_m 0.2726) against `budget.Cosmo.dL` on z ∈ [0.01, 1.5].
     **Reproduction.** The population-only dark MAP on seed61000 reproduces round 3's h 0.3658 within 0.001 (three starts as D3).
     **B1, whole law (tests H1 ∪ H2 against H3 ∪ H4).** Population density = the simulation's own (M, z) law, tabulated once from `Model1CrossCheck.emri_distribution` on a (log₁₀ M, z) grid and checked against direct calls at 50 points (relative 1e-6), zero outside the band and beyond z = 1.5; h the only free parameter; detection probability the landed fitted one. MAP (starts h 0.73, 0.85, 0.61), Laplace s.d. σ_B1, P_B1 = (h_MAP − 0.73)/σ_B1 (C-21) and P_LR.
     **B2, mass law only (H2).** z density = the model's ppop(κ₀ + κ), κ free at D3's prior; mass density = the simulation's law marginalised over z (0–1.5). Free (h, κ). Same outputs.
     **B3, redshift law only (H1).** z density = the simulation's law marginalised over M; mass density = φ(s), s free at its prior. Free (h, s). Same outputs.
     **Self-check of each variant** (defect test, never a finding): 8 sets drawn from the variant's own law with the landed detection, distance errors and noise as `expected_fisher.draw_events` (the free nuisance at its prior centre; seeds 194000 + 100·v + k, v = 1, 2, 3, k = 0…7); the variant's fit on each. It holds if every start ends with Powell's success true and |mean h_MAP − 0.73| ≤ 3 × (s.d. of the 8 h_MAP)/√8.
     **A, predictive checks** (descriptive, beside): at the fiducial with κ₀, the KS distance between the table and the model's predicted detected distribution of (A1) z, (A2) log source mass, and (A3) the detection-model PIT, p_i = F_i(ln(SNR_i/20)), where F_i is the lognormal horizon truncated at the event's own d_L (independent of the population law); each against the same statistic over the 32 model-drawn sets of round 3's band (seeds 192200–192231).
     **H4 test (conditional, see the rule).** 64 fresh `Model1CrossCheck` samplers as landed (50 walkers, 10,000 burn-in steps), seeds 193000–193063, the first 25 post-burn-in draws each (1,600 draws); the KS distance of the log M and z marginals against the nominal density (numerically integrated) and against the same KS over 32 sets of 1,600 independent inverse-CDF draws from that density (seeds 193100–193131). A probe first: one sampler's construction and draw; its limit 2 × its predicted time, a killed probe re-run once at double; if it is killed twice or needs anything not on this host (a catalogue file, a GPU, the network), H4 is "not tested".
   - **Per-variant reading.** The recovered share f_V = (h_V − h₀)/(0.73 − h₀), h₀ the reproduced dark MAP. **REMOVES** if |P_V| ≤ 3 and f_V ≥ 0.8; **PART** if 0.3 ≤ f_V < 0.8, or f_V ≥ 0.8 with |P_V| > 3; **NONE** if f_V < 0.3. A variant whose self-check misses is **NOT READ**.
   - **The finding word** (first match wins; seed61000 decides):
     **UNDEFINED** if the reproduction misses, or C0 moves ln L by more than 0.1 nat at the dark MAP or the distance relations differ by more than 1e-4 (relative), or a stop line fires before B1's MAP.
     **NOT SEPARATED** if B1 is NOT READ.
     If B1 REMOVES: **MASS LAW** if B2 REMOVES and B3 is read and does not; **REDSHIFT LAW** if B3 REMOVES and B2 is read and does not; **POPULATION LAW, EITHER MARGINAL** if both REMOVE; **POPULATION LAW, NOT SEPARABLE** if neither REMOVES (or either is NOT READ, said so).
     If B1 is PART or NONE, the H4 test and A3 run: **THE DRAW** if a marginal's KS exceeds all 32 independent-draw values; else **DETECTION MODEL** if A3's KS exceeds all 32 band values; else **NOT SEPARATED**. With B1 PART the word is prefixed "POPULATION LAW IN PART; the rest: ". If the H4 test did not run, the word carries "the draw not tested".
     **Replication** (seed62000, same computations): the word carries "on both tables" if seed62000 gives the same word, else "on seed61000 only; seed62000: <word>"; if seed62000 was cut, "seed62000 not run".
     NOT SEPARATED always names what would separate (e.g. the production detection probability from the C-25 injection pool, cluster-only; a repaired φ).
   - **Thresholds' sources**, stated in the file: |P| ≤ 3 is the rule the owner approved for M342, "The fit lands within 3 error bars of the true value" (start card of 2026-12-16, answer "Use these three"; its use here is the drafter's); f 0.8 / 0.3, the 1e-6 tabulation and 1e-4 distance tolerances and the "all 32" rank rules are the drafter's (DRAFTER-DERIVED).
   - **Chunks.** One fit (three starts), one Laplace matrix, one profile fit, one self-check set, one predictive check, one H4 sampler batch of 16: each one chunk, its output written atomically, skipped on a re-run when present. Chunks are for resuming and never a verdict input. A chunk the limit kills is logged and re-run once at double the limit, never read as a result.
D6. **Derivation addendum and gate row, before any new code** (C-10/C-11). `docs/derivations/rank1_information_budget_ADDENDUM_A6_<YYYYMMDD>.md`, at most one page: the five C-10 items for the three variant population densities (whole law, mass-only, redshift-only), their α, and the tabulation of the generator's density (the likelihood's form is the approved one). One ledger row `presented | PENDING-AUTHOR`, naming the new module(s), noting nothing under `darksiren_emri/` changes. Every number of this round is provisional until the owner approves D6.
2. **Control and reproduction.** C0 and the reproduction on seed61000; any miss makes the word UNDEFINED and the round goes to N with what exists.
3. **The variants.** New module(s) under `analysis/rank1/` importing `budget.py`, `expected_fisher.py` and `joint_likelihood.py` unchanged; tests in new files under `darksiren_emri_test/rank1/` (no new test runs a MAP). Order: tabulation and its check → B1 self-check → B1 on seed61000 (MAP, Laplace, P, P_LR) → B2 and B3 likewise → the predictive checks A1–A3 → the H4 test when the rule calls it → seed62000 (reproduction, B1–B3) → beside, never deciding: B1 with the detection probability refitted under the whole law. Output `results/misfit_r1_<YYYYMMDD>/MISFIT_READOUT.md` + JSON, opening with the word, then the table of fits; `run_metadata.json` per chunk, force-added.
4. **Read-out and figure.** The word, every row not cut, the predictions against results, and the figure of § Card. The read-out states what it cannot show (see § Reporting contract).

**Cut order** (first cut first): (1) the seed62000 replication; (2) the H4 test (reported "not tested"); (3) the self-checks to 4 sets per variant. **Never cut:** the D5 row; the amendment with its fresh read; the registration before numbers; D6 before code; C0 and the reproduction; B1, B2 and B3 on seed61000 with their self-checks (≥ 4 sets); the word; REPORT-R1; the merge of `main` before it.

## 2. Executor's part

### 2.1 What rounds 1–3 and M342 already showed (so the predictions are not blind)

seed61000, population only: MAP h 0.3658, κ −1.102, s +0.819, Laplace s.d. 0.0358; FULL the same. Population held
at the fiducials: h 0.719 ± 0.038. 32 model-drawn sets: h_MAP 0.730 ± 0.061, s −0.42 ± 0.05. seed62000: h 0.29.
With 20 golden hosts: h 0.7264 ± 0.0037, κ +1.13, s +0.77. κ₀ fitted from the tables: −1.45 and −1.40.

### 2.2 What the start check found in the code, before this file (no number of items 2–3)

The page's Context says the frozen tables came from `Model1CrossCheck.emri_distribution` (`main.py:1133–1155`).
Those lines are in `injection_campaign`. The tables came from `data_simulation` at commit `03cfe80`
(`cluster/datasets.yaml:156`), which draws its hosts with `dark_siren_injection.draw_mixture_hosts`
(`main.py:374–520` there, `:586` in the frozen tree; the same lines in both trees):

- dark hosts, 1,514 of 1,590 events on seed61000 and 1,457 of 1,545 on seed62000:
  z ∝ (1 − f_k(z)) · dV/dz /(1+z) with z < 1.5, and log M from `mbh_mass_function` × `R_eff_per_mbh`, which is
  the Rank-1 φ at s = −0.43 with its kink at 1e5;
- the other 76 and 88: GLADE+ galaxies, weighted by R_eff(M)/(1+z).

So the law B1, B2 and B3 test as registered is not the one these tables were drawn from, and the H4 test samples a
chain that did not make them. The law that did is nearly inside the Rank-1 family (s = −0.43, κ₀ + κ = 0, cut at
z = 1.5). § 1 stays as it is and decides the word. The read-out and REPORT-R1 state this next to the word, and
it goes to the author as a [RULE]. Any row for the law that did make the tables is labelled "not registered"
and decides nothing.

### 2.3 Predictions (never a criterion)

| row | prediction |
|---|---|
| Reproduction, C0 | hold: h within 1e-4; ln L moves by less than 0.1 nat; distances agree to 1e-5 |
| B1 | does not REMOVE: the tabulated law is not the tables' law; PART or NONE, \|P\| > 3 |
| B2, B3 | neither REMOVES |
| Self-checks | all three hold |
| A1, A2 | A1 moderate (κ₀ was fitted to the same z); A2 far outside the 32 sets (score in s 435.8) |
| A3 | outside all 32 sets: the fitted horizon is a lognormal of constant width, the simulation's is not |
| H4 test | runs; no marginal exceeds the 32 independent sets |
| Word | DETECTION MODEL, with or without the prefix "POPULATION LAW IN PART; the rest: " |
| seed62000 | the same word |

### 2.4 How the executor reads what § 1 leaves open

None of these changes a rule, threshold or seed above. If one is judged to, § 1 wins.

1. **Densities.** `emri_distribution` is sampled in (log₁₀ M, z) without a Jacobian, so it is a density per dex of
   source mass and per unit z, with no h in it. It is set to 0 where the landed `_log_probability` rejects
   (outside 1e4–1e7 M☉, z ≥ 1.5, or a non-positive polynomial). Every law is normalised over its own support.
2. **Cut laws.** For B1 and B3 the per-event grid and the α grid are clipped at z = 1.5 instead of 3.0. B2 keeps
   z_max 3.0.
3. **Tabulation.** Between its breaks the law is R_emri (a power law) times a function linear in log₁₀ M. The table
   holds that function at the mass nodes 4, 4.5, 5, 5.5, 6, 6.5 and 7 on a fine z grid, and R_emri at its breaks;
   every entry comes from a call to the landed functions. The 50 check points are drawn with seed 194000.
4. **C0, α grid.** "Doubled" means 6,000 z nodes and 241 mass nodes against 3,000 and 121. The z-only doubling is
   printed beside.
5. **Starts.** B1: h 0.73, 0.85, 0.61. B2: D3's three starts, (0.73, 0), (0.85, +0.45) and (0.61, −0.45) in (h, κ).
   B3: the same three h with s = −0.43. Powell's options, the scaling and the bounds are D3's.
6. **P_LR** is D5's: the signed root of twice the drop of ln posterior from the MAP to its maximum at h = 0.73.
   For B1 that is the likelihood itself. **σ_V** is the Laplace marginal s.d. at the MAP with the landed steps. A
   variant whose matrix is not positive definite, or whose starts do not all converge, is reported with that flag;
   it then has no P and cannot REMOVE.
7. **Self-check sets** hold the table's number of events and take (z, log M) from the variant's law; detection,
   distance error and noise follow `draw_events` and `band_set`. The s.d. uses n − 1.
8. **Predictive checks.** The predicted distribution is the landed model's detected density at the fiducial with κ₀.
   The table's z is z(d_L, 0.73). The same formula is applied to the 32 sets.
9. **H4 sampler seeds** set both the `rng` argument and NumPy's global state, which emcee reads.
10. **Beside row.** "Refitted under the whole law" means `fit_selection` with its weights 1/N_pop(< z_hor) taken
    from the whole law's z marginal.
11. **The two tables** each use their own calibration, seed62000 as round 3 did.
