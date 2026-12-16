# PREREGISTRATION — Rank 3, round 1: golden events (mission M342)

*Committed on its own before any number of items 1 or 2 exists (C-14). Never edited after its
commit; an amendment is a new dated file. Its md5 goes into `.planning/research/THREAD.md`. It cites
the Rank-1 parent (`.planning/missions/M192/PREREGISTRATION_RANK1.md`, md5 `90dc4200…`) and A1–A4,
all unchanged. Provisional until the owner approves the derivation addendum D5 (C-10).*

**Authority.** The owner's words: card `m320-r3` Q2 (2026-12-13 21:21), "Golden events: what 20
well-placed hosts buy (Rank 3)"; start card `golden-events-start-2026-12-16` (2026-12-16 10:51),
thresholds "Use these three", telescope time "Information half only", start "Start, limit 4.3 M".
Everything else here is ORCHESTRATOR-DERIVED: §§ 1–2 copy the overseer's mission page, § 3 is the
executor's.

## 1. Copied verbatim from the mission page, scope item R ("Fixed now")

   - **Well placed** = round 1's rule unchanged: rank by `kexp` at the LSST mass limit (`budget.py:340–345`), the N smallest. The same N events are golden in every base. Beside it, never deciding: the same rank computed from observed quantities only (z from d̂ at h = 0.73, noise seed 192000), and the overlap of the two lists.
   - **20** decides. N ∈ {0, 5, 10, 20, 40} is printed as the curve (C-33).
   - **Base**: GLADE+ today for every non-golden event (C-29, like-for-like with round 3); round 1's LSST base printed beside for continuity.
   - **Host model**: round 1 §4 unchanged (σ_z = 0.001(1+z), one identified host, f_cat = 1).
   - **Precision rows** (expected Fisher, C-32): σ_h,cond(N), σ_h,marg(N), R(N) = σ_h,marg/σ_h,cond, at round 1 §3's priors with Ω_m fixed, mean over K = 64 model-drawn sets (A1's recipe, seeds 192200–192263, seed61000 calibration); the frozen tables' single-table values beside.
   - **Calibration rows** (round-3 joint fit, D3's estimator unchanged, A3 §6's three MAP starts): on the seed61000 table, noise seed 192000, GLADE+ today + 20 golden hosts: MAP, Laplace s.d. (marginal and conditional), R_Lap, and the pull P = (h_MAP − 0.73)/(Laplace marginal s.d.) (reference named, C-21). Beside P, the **profile pull** P_LR = sign(h_MAP − 0.73)·√(2 Δln L), Δln L the drop of the landed `lnpost` from the MAP to its maximum with h held at 0.73 (one 4-D Powell from the MAP, about 5 minutes; a new script outside `darksiren_emri/`, allowed by C-26). It stands in for a chain on golden hosts (about 4 h here), because on this table round 3's Laplace and chain disagreed (R_Lap 2.16, R_post 1.09). The same on 32 model-drawn sets (seeds 192200–192231, same construction) gives the band of R_Lap and of P (C-34). Beside, never deciding: the 20 golden events alone (population free), round 3's dark-only MAP h 0.366 and M329's settled posterior h 0.376 ± 0.042, with the golden MAP's difference from each in units of the combined s.d.
   - **Chunks.** One MAP start, one Laplace matrix, one profile fit, one band set, one (base, N) Fisher cell, the probe, the grid check: each one chunk, its output written atomically, skipped on a re-run when present. Chunks are for resuming and never a verdict input. A chunk the limit kills is logged and re-run once at double the limit, never read as a result. A MAP start's limit is 2 × (60 s + 3,000 × the probe's t_eval). "Not converged" means Powell's success false.
   - **Two words, reported separately** (each first match wins), so an UNDEFINED fit keeps item 1's answer.
     **Precision word** (item 1): **UNDEFINED** if item 1's reproduction check misses; **DOES NOT BUY** if σ_h,marg(20) > 0.022 (3 % of 0.73) or R(20) ≥ 1.30; **BUYS PRECISION** otherwise.
     **Calibration word** (item 2): **UNDEFINED** (checked first) if the grid check fails on the doubled grid too; the golden C bit-check misses; a seed61000 MAP start ends with success false or at a bound; the three starts disagree in h by more than 0.1 × σ_h,cond(20) (frozen seed61000 table, GLADE+ base, from item 1); the Laplace matrix is not positive definite; a stop line fires before the seed61000 Laplace; |P| and |P_LR| fall on different sides of 3; or more than 5 % of the band sets have |P| > 3. **NOT CALIBRATED ON THIS TABLE** if |P| > 3 and |P_LR| > 3. **CALIBRATED ON THIS TABLE** otherwise.
     The headline joins them: BUYS PRECISION with CALIBRATED ON THIS TABLE is the yes; DOES NOT BUY is the no; BUYS PRECISION with NOT CALIBRATED ON THIS TABLE is a no for a calibrated measurement and is said so.
   - **Thresholds' sources**, stated in the file: 3 % is the upper end of the advisor's "calibrated 2–3 %" for Rank 3; R 1.30 is Rank 1's registered kill line (`PREREGISTRATION_RANK1.md:140–144`, the outside reviewer's "marginalising changes σ_h by less than ~30 %"); |P| ≤ 3 is the drafter's three-standard-deviation convention, which no ruling on record fixes. All three stand as the owner answered on the start card.

## 2. Copied verbatim from the mission page, items 1 and 2, the cut order and the host-rule lines

1. **Precision (Fisher).** New module(s) under `analysis/rank1/` importing `budget.py` and `expected_fisher.py` unchanged; tests in new files under `darksiren_emri_test/rank1/` (no new test runs a MAP: they join the fast suite). Frozen tables first (seconds), then the expected Fisher over 64 sets for N ∈ {0, 5, 10, 20, 40} on the GLADE+ base, then the LSST base, one (base, N) cell per chunk. Check before any reported number: at N = 20 on the LSST base, the frozen-table σ_h,cond reproduces round 1's 0.0037 and the expected Fisher reproduces round 2's 0.0022 within 1 %; a miss is a defect and stops the item (REPORT says so).
2. **Calibration (joint fit).** A new field-draw function for golden hosts, taking the golden mask computed at the LSST limit; its C bit-identical to `budget.build_comb` on round 1's grid, on the LSST base (N = 20) and on GLADE+ with N = 0, before any posterior (a mismatch makes the calibration word UNDEFINED and stops item 2). Grid check as M320 item 2 (ln L within 0.1 nat on doubled nodes and width at h ∈ {0.5, 0.73, 1.0}; else the doubled grid serves). Order: probe (20 evaluations; time per evaluation logged) → grid check → seed61000 MAP (three starts, three chunks), Laplace, P → profile pull P_LR → golden-only fit → band (32 sets, at most two at a time) → seed62000 MAP and Laplace. Exact C throughout (the interpolated-C [RULE] of REPORT-R3 is unruled). Output `results/rank3_r1_<YYYYMMDD>/GOLDEN_READOUT.md` + JSON, opening with the two words and σ_h,marg(20); `run_metadata.json` per chunk, force-added.

**Cut order** (first cut first): (1) the seed62000 fit; (2) the LSST-base rows; (3) the band to 16 sets. **Never cut:** the registration before numbers; D5 before code; item 1's reproduction check and its GLADE+-base curve; the seed61000 joint fit with its grid check and profile pull; the band (≥ 16 sets); both words; REPORT-R1; the merge of `main` before it.

1. Every numerical run: `systemd-run --user --scope --quiet -p MemoryMax=1536M -p MemorySwapMax=0 -p RuntimeMaxSec=<limit> -- nice -n 19 env OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -v <python> …`, seeded, one thread, **at most two at once**; each starts only when `awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo` prints at least 3000 and `systemctl --user list-units --no-legend --plain 'mission-land-*' | awk '{print $1}' | grep -v '^mission-land-check-'` prints nothing (no land unit active). Else wait in foreground calls of at most 10 minutes, each logged in CLOCK.txt with `date`; never end a turn waiting.
2. Chunks are for resuming, never verdict inputs: a chunk's limit is 2 × its predicted time (a MAP start's 2 × (60 s + 3,000 × t_eval)); a killed chunk is logged and re-run once larger, never read as a result. On "pause" from the overseer (a blind-test round must start), kill the running chunks, start none, wait in logged foreground calls until "resume", then re-run them; the waits count against max-wall.
3. Stop after **4 h of elapsed compute**: no new chunk starts; the round applies the cut order and goes to N with what exists.

## 3. Executor's part

### 3.1 What rounds 1–3 already showed (so these predictions are not blind)

σ_h,cond at N = 20 on the LSST base: 0.0037 (round 1, frozen table) and 0.0022 (round 2, expected
Fisher); R 1.006 and 1.001. GLADE+ today with no golden host: R about 3.1, σ_h,marg about 0.12.
Dark-only joint fit on seed61000: MAP h 0.366, s +0.82 (round 3); settled chain h 0.376 ± 0.042 (M329).

### 3.2 Predictions (never a criterion)

| row | prediction |
|---|---|
| Reproduction check | both within 1 % (same recipe, same seeds) |
| N curve, GLADE+ base, expected Fisher | σ_h,cond about 0.039 / 0.004 / 0.003 / 0.0022 / 0.002 at N = 0 / 5 / 10 / 20 / 40; R about 3.1 at N = 0 and ≤ 1.02 from N = 5 |
| GLADE+ against LSST base | equal within a few percent for N ≥ 5: the golden events carry the information |
| Frozen tables, N = 20 | σ_h,cond 0.003–0.004, R ≤ 1.02 |
| Precision word | BUYS PRECISION |
| List from observed quantities | at least 17 of the 20 events in common |
| Grid check | the standard grid fails at h = 0.5 and 1.0: a golden event's likelihood peak at those h lies between z(d̂, h) and the host's z, possibly off the grid. Whether the doubled grid passes is open, and is the main risk of an UNDEFINED calibration word |
| seed61000, N = 20 | h_MAP within 0.015 of 0.73, pulled low by about one s.d. by the misfitting dark events; s stays near +0.8; R_Lap 1.00–1.05; \|P\| and \|P_LR\| below 3 |
| Golden only | h_MAP within 3 s.d. of 0.73, R_Lap ≤ 1.01 |
| Band (32 sets) | P with mean near 0 and s.d. near 1; at most one set with \|P\| > 3 |
| seed62000 | as seed61000 |
| Calibration word | CALIBRATED ON THIS TABLE, if the grid check holds |

### 3.3 How the executor reads what §§ 1–2 leave open

None of these changes a rule, threshold or seed above. If one is judged to, the text above wins.

1. **Reproduction check.** Frozen: round 1's own recipe (`budget.fit_kappa0`, `budget.realisation`'s
   draw order, seeds 192000–192007, negative Hessian), compared with the stored value in
   `results/rank1_20261110/budget.json`. Expected Fisher: the first 16 of the 64 sets, because round 2
   used K = 16 (seeds 192200–192215, generator `r_comb[2]`), compared with the stored value in
   `results/rank1_r2_20261210/expected_fisher.json`. The K = 64 mean is reported beside.
2. **Precision rows** are the mean of `budget.fisher_opg` per set over (h, κ, s, a, σ_rel). The comb
   generator is `r_comb[0]` on the GLADE+ base and `r_comb[2]` on the LSST base, for every N.
3. **Frozen-table rows**: observed information (negative Hessian, `expected_fisher.derivatives`) with
   round 2's calibration and grids, as A1's diagnostic row; mean over seeds 192000–192007, each seed
   drawing d̂ and then the comb. The σ_h,cond(20) of the three-start rule is this row on the seed61000
   table, GLADE+ base.
4. **Golden n̄** uses the base's own mass limit, as `build_comb` does; the mask always comes from the
   LSST limit and the true z.
5. **Grid check on the doubled grid**: 321 nodes at width 2 against 641 nodes at width 4, same 0.1 nat.
6. **At a bound**: within 10⁻³ of a bound in Powell's scaled coordinates.
7. **Golden-only fit**: the same 20 events, d̂ and hosts, with N = 20 in the N ln α term.
8. **Band**: a set whose Laplace matrix is not positive definite counts as |P| > 3. With 32 sets, two
   such sets exceed 5 %. Each set runs the three starts and reports its best; the chunk is the set.
9. **Profile fit**: `xtol`, `ftol` and `maxfev` as the MAP. If it does not converge, or finds a higher
   ln posterior than the MAP, that is flagged beside the word.
