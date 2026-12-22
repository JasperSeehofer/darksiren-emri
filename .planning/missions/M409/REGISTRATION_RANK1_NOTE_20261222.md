# Registration — the two-page note (2026-12-22)

**The results are already known. This file does not predict anything: it registers what the note may say, in which words, and how it will be attacked.**
Written by the research judge before any claims file or note text exists. It is not edited after its commit; a change is a new dated file.
Paths are relative to the repository root. "deriv" = `docs/derivations/rank1_information_budget.md`; "A1…A6" = its addenda `..._ADDENDUM_A1_20261210.md`, `A3_20261210`, `A4_20261213`, `A5_20261216`, `A6_20261216`; "erratum" = `docs/RANK1_ERRATUM_20261210.md`; "R2 read-out" = `results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md`.
The judge has no shell: nothing was run, and no file hash was computed. The executor records the sha256 of every file named in Part 2 in the claims file; a claim whose file no longer has that hash fails.

---

## Part 1 — the derivation read

Each step ends with one of three words: **holds**, **holds under a stated assumption**, **does not hold**. "First page" names the claims of Part 2 that the step carries. Faults are reported, not repaired.

### (a) The per-event likelihood and its normaliser α

| step | what is claimed | where | word |
|---|---|---|---|
| a1 | Rate density ∝ (dV_c/dz)(1+z)^(κ₀+κ−1) × φ(M per dex); the −1 is time dilation. The exactly measured detector-frame mass turns the mass integral into φ(M̂_z/(1+z)) with no Jacobian, because φ is per dex. | deriv :18–29; code `analysis/rank1/budget.py:221–222, :435–441` | **holds** |
| a2 | The h-dependence of dV_c/dz is a constant factor h⁻³ and cancels between numerator and α. | deriv :106–113; code `budget.py:434` and `expected_fisher.py:94` both use the trial h | **holds** |
| a3 | Detection sits in the numerator and in α: L_i = ∫dz ρ_i N(d̂_i; d_L, σ_i) P_det / α, α = ∫dz p_pop ∫dlogM φ P_det. | deriv :31–34, :57–59; code `budget.py:448–452`, `expected_fisher.py:82–103` | **holds under a stated assumption**: detection is decided by the true parameters and a hidden horizon, not by the noisy d̂ (deriv :31); the horizon is lognormal and fitted on the same table (deriv :138). |
| a4 | The host mixture ρ_i = p_pop φ [f_cat C_i + 1 − f_cat], with C_i the catalogue comb divided by its expectation, so that a field without the host carries no information and α needs no catalogue term. | deriv :55, :66; A1 :125–129; code `budget.py:388–400, :442–447` | **holds under a stated assumption**: Poisson field, no clustering, equal weight for every catalogued galaxy, catalogue depth evaluated at h = 0.73 (deriv :136–139). The first text of the normaliser (deriv :61–63) **does not hold**; erratum E-2 (:40–53) corrects it and the code always used the correct form. No number rests on the wrong text. |
| a5 | The distance error σ_dL is treated as a given number. In the model draws it is tied to the distance (σ_dL = d_L·c/SNR). A1 calls this "a second-order link". | A1 :75–78; code `expected_fisher.py:202–204` | **holds under a stated assumption** (σ_dL carries no information on the parameters). The size "second-order" is asserted, not derived, and the repository's own later tests speak against it: see fault F1. |

### (b) The expected Fisher matrix, the two widths, and R

| step | what is claimed | where | word |
|---|---|---|---|
| b1 | F_exp = mean over K model-drawn sets of Σ_i s_i s_iᵀ, s_i = ∇ln numerator_i − ∇ln α. It is positive semi-definite by construction. | A1 :26–31; code `budget.py:539–544`, `expected_fisher.py:251–256` | **holds** |
| b2 | F_exp is the Fisher information of the model (the information equality), so it is the object a forecast uses. | A1 :33–40 | **holds under a stated assumption**: the draws must come from the same model the likelihood describes, which needs a5. Where that fails the score has no zero mean and the two Fisher estimates (outer product, curvature) need not agree. |
| b3 | σ_cond = F_hh^(−1/2); σ_marg = [(F+P)⁻¹]_hh^(1/2), P the diagonal prior precision (none on h); R = σ_marg/σ_cond ≥ 1. | deriv :76–78; code `budget.py:553–580` | **holds under a stated assumption**: local, Gaussian approximation at the assumed parameter values (deriv :136). |
| b4 | The filed widths follow from the filed matrix. | R2 read-out :41 | **holds** — checked by hand from the (h, κ, s) block: 1/√659.3 = 0.0389; with priors 0.5 and 0.3 the Schur complement gives σ_marg = 0.124 and R = 3.18; with σ_κ = 0.125 it gives R = 1.31; corr(h, κ) = −0.992; 1/√F_κκ = 0.15. |
| b5 | Integration to z_max = 3.0; κ₀ and the horizon re-fitted there. | A1 :99–109; code `expected_fisher.py:106–125, :142–167` | **holds under a stated assumption**: κ₀ and the horizon are fitted on the table itself with h fixed at the true 0.73 (`expected_fisher.py:118`, `budget.py:227–231`). |
| b6 | The error of R is a bootstrap over the K sets. | A1 :38 | **holds**, but at K = 16 it understated the error (0.025 against about 0.28; R2 read-out :161–164). Already ruled; see excluded numbers. |

### (c) The slope–evolution identity, as corrected

| step | what is claimed | where | word |
|---|---|---|---|
| c1 | (∂_s + ∂_κ) ln[p_pop φ] = ln(M̂_z/10⁵) − ∂_s ln Z: the −ln(1+z) from the mass slope cancels the +ln(1+z) from the rate, on both branches of φ. | A1 :138–145; erratum :22–25 | **holds** (re-derived). |
| c2 | Hence (∂_s + ∂_κ) acting on the integrand multiplies it by a per-event constant, so ∂_h(∂_s + ∂_κ) ln numerator_i = 0, and F_hs + F_hκ = N ∂_h(∂_s + ∂_κ) ln α, with the kink, the mass edges, the catalogue term and the mass-dependent selection included. | A1 :145–152; erratum :26–30 | **holds** (re-derived; the catalogue factor, the distance kernel and P_det carry no s and no κ). |
| c3 | Score form: s_s + s_κ = ln M̂_z − E_det[ln M_z]; for mass-independent selection ∂_s ln α = 0. | A1 :153–158; erratum :30–34 | **holds**. The round-1 text (deriv :87–91, :125–126) **does not hold**; the erratum corrects it. The identity is a test anchor only: no number in the note rests on it. |

### The definitions the later claims rest on

| step | what is defined | where | word |
|---|---|---|---|
| d1 (A3) | Joint posterior: likelihood unchanged, h flat on [0.23, 1.23], Gaussian priors 0.5 / 0.3 / 0.5 dex / 0.2 dex cut at ±5 widths. R_post = s.d.(h) of the chain ÷ s.d.(h) with the population at its assumed values. R_Lap from the curvature at the best fit. | A3 :30–36; code `joint_likelihood.py:295–327, :404–450` | **holds** as a definition. That R_post, R_Lap and the Fisher R agree **holds under a stated assumption** (Gaussian posterior, A3 :45–50); the flag "non-Gaussian" is set on the table, so they are three different numbers there. |
| d2 (A4) | F_A4 = s.d.(h) of the chain ÷ s.d.(h) with the population held at the table's best fit. | A4 :21–31 | **holds** as a definition. It is not bounded below by 1 (A4 :36–39). The model's range it is set beside (2.54–4.46) is a range of R_Lap, a different estimator. |
| d3 (A5) | Golden events: the N events with the fewest expected candidates get one host with a spectroscopic redshift, σ = 0.001(1+z), f_cat = 1. | A5 :15–32; code `budget.py:340–357` | **holds under a stated assumption**: the host is identified with certainty (A5 :31), and the choice of the N events uses the true redshift (A5 :16). |
| d4 (A5) | Profile pull P_LR = sign·√(2Δ), Δ the drop of the log posterior from the best fit to the best point at h = 0.73. | A5 :36–42 | **holds under a stated assumption**: a regular likelihood (Wilks). |
| d5 (A6) | Three variant population laws put into numerator and α alike; KS distances against 32 model-drawn sets; a detection check that should be uniform "whatever the population". | A6 :13–43 | **holds** as definitions. The premise behind the round's registered word — that the tables were drawn from the tabulated law — **does not hold**, by the file's own account (A6 :46–48; `results/misfit_r1_20261216/MISFIT_READOUT.md:5–8`); that word is excluded below. The detection check **holds under a stated assumption**: the fitted horizon itself uses the population law (read-out :67). |

### Faults found (reported, not repaired)

- **F1 — serious, behind the first-page factor.** A1 :76–78 calls the tie between distance error and distance second-order. The filed tests say otherwise: with 128 sets the mean-score check fails (κ at −3.2 standard errors on the first table; h +4.5, κ −4.8 on the second) and passes once the tie is cut (`results/rank1_r3_20261210/gap_cause/GAP_CAUSE.md:21–23`); with the tie cut, R falls from 3.08 to 1.000 in both estimators (:32–33, :40–46). No file explains this. Steps a5 and b2 therefore hold only under their assumption, and the note must say what happens when it is dropped (claims N1, N2).
- **F2 — serious.** "With the population held at its assumed values the table gives h = 0.72" is partly circular: those values (κ₀, the horizon) were fitted to the same table at h = 0.73 (step b5). The note says so wherever it gives that number.
- **F3 — small.** Two round-1 statements do not hold (a4, c3). Both are corrected by the erratum and no number rests on them.
- **F4 — small.** F_A4 is compared with a range built from a different estimator (d2), on a table whose best fit sits at h ≈ 0.37.

**No step behind a first-page claim reads "does not hold".** Steps a3, a4, a5, b2, b3, b5 hold only under the assumptions named; the note states each of them in its model section or its doubt section.

---

## Part 2 — the registration

### 2.1 Approvals

| id | ledger line (`docs/gates/PHYSICS-GATE-LEDGER.md`) | covers | does not cover |
|---|---|---|---|
| A-R2 | 132 | deriv + A1 + erratum; the round-2 numbers as filed (R2 read-out, `a2_settle/`) | round 1; `POSTHOC_REGULARITY.md` |
| A-R3 | 135 | A3; the round-3 files as filed (`results/rank1_r3_20261210/`) | A4 |
| A-A4 | 136 | A4; `results/rank1_a4_20261213/` | anything the card did not ask |
| A-RK3 | 138 | A5; `results/rank3_r1_20261216/` | the calibration word (stays "undefined") |
| A-MIS | 140 | A6; `results/misfit_r1_20261216/` | the cause of the misfit; the detection lead; any change of law |

`docs/RANK1_GATE_NOTE_20261215.md` calls round 3 "not approved"; ledger lines 135, 136, 138, 140 are later and supersede it. The approved files still say "provisional" in their own text; the note does not copy that word.

### 2.2 The claims

P = first page; B = body or appendix. JSON pointers were read by the judge unless marked †(read from the read-out text; the executor confirms the JSON path or cites the line).

| id | page | sentence the note may make | where the number is | approval |
|---|---|---|---|---|
| C01 | P | Inside this model, leaving the population free widens the error on h by a factor 3.18 (first table). | `results/rank1_r2_20261210/expected_fisher.json` /verdict/R_seed61000 | A-R2 |
| C02 | P | Its Monte Carlo error is about 0.28. | `docs/RANK1_APPROVAL_20261210.md:34–38`; R2 read-out :161–164 | A-R2 |
| C03 | P | The second table gives 3.23. | same JSON /verdict/R_seed62000 | A-R2 |
| C04 | P | The factor over the width of the rate-evolution prior: 1.31, 1.90, 3.18, 5.08, 6.68 at widths 0.125, 0.25, 0.5, 1, 2. | /kappa_curve/seed61000/points/0..4 | A-R2 |
| C05 | P | It crosses 1.30 at a width of 0.122 (0.121 on the second table). | /kappa_curve/seed61000/sigma_kappa_star, /seed62000/… | A-R2 |
| C06 | P | 1.30 is one reviewer's line, not a law. | `docs/RANK1_APPROVAL_20261210.md:38`; `.planning/missions/M192/PREREGISTRATION_RANK1.md:144–145` | A-R2 |
| C07 | P | GLADE+ today: width 0.0389 with the population fixed, 0.1239 with it free, factor 3.18. | /tables/seed61000/GLADE+ today/FULL/{cond,marg,R} | A-R2 |
| C08 | P | LSST+Euclid photometry: 0.0388, 0.1192, 3.08. | /tables/seed61000/LSST+Euclid photometry/FULL/… | A-R2 |
| C09 | P | Pointed spectroscopy (20 hosts): 0.0022, 0.0022, 1.001. | /tables/seed61000/pointed spectroscopy (N=20)/FULL/… | A-R2 |
| C10 | P | These are means over 16 simulated sets of 1,590 events. | /calibration/seed61000/{n_table,K} | A-R2 |
| C11 | P | With 128 sets the factor is 3.08 ± 0.10. | `a2_settle/A2_SETTLE.json` /tables/seed61000/K128/{R_OPG,R_OPG_se} | A-R2 |
| C12 | P | A second way to compute the same matrix should agree within 10 %; at 16 sets it differed by 12.4 % (2.79 against 3.18): the check failed. | A2_SETTLE.json /tables/seed61000/K16/{g,R_H}; R2 read-out :21 | A-R2 |
| C13 | P | The larger re-test (128 sets, gap 7.9 % ± 3.2 %) could not say whether the gap is inside or outside 10 %: "unsettled". | A2_SETTLE.json /tables/seed61000/K128/{g,g_se}, /outcome; R2 read-out :156–157 | A-R2 |
| C14 | P | Fitted to the simulated events themselves, with the population free, this model gives h = 0.376 ± 0.042. | `results/rank1_a4_20261213/A4_READOUT.json` /posterior/{mean_h,sd_h} | A-A4 |
| C15 | P | The simulation was made with h = 0.73. | `results/misfit_r1_20261216/MISFIT_READOUT.md:20` | A-MIS |
| C16 | P | With the population held at its assumed values the same fit gives 0.719 ± 0.038 — and those values were fitted to this same table at h = 0.73. | `results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json` /headline/cond/{mean,sd}; A1 :99–105 | A-R3 |
| C17 | P | On 32 tables drawn from the model itself the free fit returns 0.730 ± 0.061. | `results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md:75` | A-R3 |
| C18 | P | The distributions of the table and of the model differ far more than model-drawn sets differ from the model: source mass 0.309, redshift 0.083, detection 0.134, against 0.037, 0.040, 0.037 for the most extreme of 32 model-drawn sets. | `MISFIT_READOUT.json` /tables/seed61000/predictive/table/{A2_logM,A1_z,A3_pit}; `.md:63–65` | A-MIS |
| C19 | P | Twenty hosts with a spectroscopic redshift on the GLADE+ base: expected width 0.0023, factor 1.002. Calibration word: "undefined", because the registered numerical check of the likelihood failed on the doubled grid as well. | `results/rank3_r1_20261216/GOLDEN_READOUT.json` /fisher/glade/20/K64/{marg,R}, /verdict/{calibration_word,why} | A-RK3 |
| C20 | B | On the table, the full fit's widening factor is 2.48 ± 0.06, just below the range 2.54–4.46 the model gives for its own tables (a different estimator; median 3.03). | A4_READOUT.json /F_A4/{value,mc_err}, /band/{p2_5,p97_5,median} | A-A4 |
| C21 | B | The second table's free fit gave 0.290 in one round and 0.317 in a later one; its three starts did not agree (0.311, 0.317, 0.317) and its mass slope sits at the prior bound. | `MISFIT_READOUT.md:40, :47–48`; `JOINT_LIKELIHOOD_READOUT.md:81` | A-MIS, A-R3 |
| C22 | P | Who approved what: the README's development note, in its own words. | `README.md:19–22` | — (text, not a number) |
| N1 | P | When the simulated distance errors no longer scale with distance, the factor falls from 3.08 to 1.000. We do not know why; the factor rests on that scaling. | `results/rank1_r3_20261210/gap_cause/GAP_CAUSE.md:32–33, :40–46`; `GAP_CAUSE.json` (R_OPG, lines 20 and 27)† | A-R3 |
| N2 | B | The zero-mean check of the scores passed with 16 sets and failed with 128 (rate evolution at −3.2 standard errors); it passes when the tie of N1 is cut. | R2 read-out :22; `GAP_CAUSE.md:21–23` | A-R2, A-R3 |
| N3 | P | Share of the fixed-population information on h that comes from the population and not from hosts: 0.999 (GLADE+), 0.989 (LSST+Euclid), 0.003 (spectroscopy). | R2 read-out :39† | A-R2 |
| N4 | B | In this model's reading of GLADE+, 0.02 % of hosts are catalogued; 72 % for the two deeper catalogues. "GLADE+ adds nothing" rests on that reading. | R2 read-out :43† | A-R2 |
| N5 | P | Scaled to 139 events instead of 1,590, the factor is 1.40. | expected_fisher.json /robustness_seed61000/GLADE+ today/N139_scaled†; R2 read-out :78, :91 | A-R2 |
| N6 | B | The information measured on the tables themselves, not on model draws: no defined factor on the first table (matrix not positive definite), 5.40 on the second. | R2 read-out :114–121 | A-R2 |
| N7 | B | The ratio as first registered (population at its assumed values in the denominator) is 1.09 ± 0.03 from a chain that had not settled, and 1.10 ± 0.03 from the settled one; the curvature gives 2.16. The definition that gives 2.48 was fixed afterwards, with the owner's ruling. | `JOINT_LIKELIHOOD_READOUT.md:5, :15–16`; A4_READOUT.json /beside_registered_R_post, /laplace/R_Lap | A-R3, A-A4 |
| N8 | B | The table's best fit: h = 0.366, mass slope +0.82 against an assumed −0.43 (four prior widths away); the same within 0.365–0.367 over eight noise draws. | `JOINT_LIKELIHOOD_READOUT.md:74–80` | A-R3 |
| N9 | B | The 20 golden events lie at redshift 0.016 to 0.067. Measured on the tables, their width is 0.0037 and 0.0031, wider than the expected 0.0023. The joint fit with them lands at 0.726 ± 0.004 (word: undefined). | `GOLDEN_READOUT.md:36–66, :100` | A-RK3 |
| N10 | B | Putting in the law the simulated hosts were drawn from does not repair the fit: h runs to the edge of its range, 1.23. (Not registered; one factor neglected.) | `MISFIT_READOUT.md:82–93` | A-MIS |
| N11 | B | The detection check: the simulation has fewer very loud events than the fitted horizon allows (ten equal bins hold 168 … 82 events, 159 expected). A lead, not a finding. | `MISFIT_READOUT.md:67–69` | A-MIS |
| N12 | B | All priors halved: 1.90; doubled: 5.08; matter density free: 3.19. | R2 read-out :79–81 | A-R2 |
| N13 | B | Second table at 128 sets: 3.05 ± 0.15, gap 10.8 % ± 3.5 %. | A2_SETTLE.json /tables/seed62000/K128 | A-R2 |
| N14 | B | Prior widths: rate evolution 0.5, mass slope 0.3, relation normalisation 0.5 dex, relation scatter 0.2 dex, with their sources. | `.planning/missions/M192/PREREGISTRATION_RANK1.md:100–106` | A-R2 (inputs) |
| N15 | B | Fitted rate exponent κ₀ = −1.45 (−1.40); horizon and z_max = 3.0. | expected_fisher.json /calibration/seed61000/{kappa0,zmax} | A-R2 |
| N16 | B | Every simulated event has the same small-body mass (10 solar masses, detector frame). | `PREREGISTRATION_RANK1.md:24–25`; `docs/RANK1_NOTE_R2.md:68–69` | A-R2 (inputs) |

**Why the added claims must be told.** N1: it is the largest known sensitivity of the headline and the files call it "worth the owner's eye". N2: quoting the pass without the fail would mislead. N3, N4: they are the answer to "what do the catalogues add", and the GLADE+ row is a modelling choice. N5: 1,590 is this simulation's count; at 139 the factor is near the line. N6, N7: the factor measured on the tables is not 3.18, and the 2.48 came from a definition fixed after 1.09 was seen. N8: it shows the misfit is in the table, not in one noise draw. N9: an outside reader will ask how near these events are and whether the forecast width is reached. N10, N11: the obvious repair was tried and failed. The rest give the reader what is needed to recompute step b4.

### 2.3 Excluded numbers

- Round 1's numbers (`results/rank1_20261110/**`), and everything the erratum withdraws.
- `results/rank1_r2_20261210/POSTHOC_REGULARITY.md` and any sentence taken from it (`docs/RANK1_NOTE_R2.md:25–27`).
- "± 0.025" or "± 0.03" as the error of 3.18. It is about 0.28.
- The misfit round's registered word ("population law in part; the rest: the draw"): it rests on a wrong premise and is never quoted, in any form.
- The golden round's unregistered reading "calibrated on this table".
- "4.8 % catalogued hosts in the mock" and "(1+z)^1.3": no file under the five approvals holds them as results.
- Any value read from a stored chain that is not already in a read-out; any new arithmetic on filed numbers beyond rounding. Percentages of H₀ only where a covered file prints them (`GOLDEN_READOUT.md`, R2 read-out).
- Anything not under one of the five approvals. A number not in § 2.2 enters only by a line in ANSWERS.md with file, pointer and approval id; without all three it stays out.

### 2.4 Wording rules

1. The factor 3.18 is always given with its error (about 0.28), its curve over the prior width (C04), the width where it crosses 1.30 (C05), and the words "inside this model". It is never called the property of a real catalogue. On the first page it also carries N1 and N5.
2. The factor is called "the model's expected Fisher estimate". It is not called a Cramér–Rao bound or "the information in the data" without the sentence that two estimates of it differ (C12, C13).
3. The regularity result is told, not hidden: the first check failed (gap 12.4 % against 10 %), the larger re-test was "unsettled". The round's word is quoted whole or not at all.
4. The misfit sits on the first page, before the discussion, in words like these: "Fitted to the simulated events themselves, this model gives h ≈ 0.38. The simulation was made with 0.73. So the model does not describe these events well, we do not know why, and this is a caution on every number here, including the factor above."
5. The cause of the misfit is open. Detection is a lead, not a finding. No sentence says or implies that the population law, the draw, or the detection model "explains" it.
6. C16 is never given without its second half (the assumed values were fitted to the same table at h = 0.73).
7. C20 is never given without N7 and without saying that the fit it comes from sits at h ≈ 0.38.
8. The second table's free fit: both numbers (0.29 and 0.317) with the reason, or neither.
9. Golden events are quoted with the word "undefined" and its reason (C19), and with "the host is assumed identified with certainty".
10. Every width of h is given for all three catalogues, GLADE+ first.
11. Limits named in the note: two simulated tables; approximate waveforms; a Fisher forecast; no real data; no empty-catalogue control; one small-body mass for every event (N16); detection modelled by a fitted horizon; hosts' catalogue membership modelled, not read from the catalogue.
12. The owner approved methods. The note says what the author approved, that no outside reader has checked it yet, and that the work is AI-assisted, in the README's own words (C22).
13. Owner's rulings: the withdrawn headline "M_z halves the H0 error" and any claim to be the first never appear. Its replacement sentence is "the reference forecasts assume catalogues that may not hold the typical host; we quantify what remains." Zhu et al. 2024 (arXiv:2403.04950) and Laghi et al. 2021 (arXiv:2102.01708) section 6.4 are cited. Title and first paragraph ask what LISA EMRIs teach us, with H₀ as one output.
14. No opinion is stated as a result (for example "any honest prior is wider"): the note gives the registered width 0.5 and its source (N14) and the curve.
15. At most 1,800 words without the appendix. No internal ids, no mission numbers, no card names, no recipient, no mail address. Sections: what we asked; the answer; why to doubt it; the model in one page; the three catalogues; what would change our mind; how to check us; references.
16. One figure with two parts. Left: the factor against the prior width (C04) with the line at 1.30 and the error of C02 at 0.5. Right: where the fits land against 0.73 — C14, C16, C17; C21 as both points or neither; the golden fit of N9 only with the label "undefined"; any fit at the bound 1.23 only labelled as at the bound.
17. Numbers are rounded, never improved: the note prints no more digits than § 2.2.

### 2.5 Attack rules

1. A fresh outsider reads only the note. It then checks at least five first-page numbers of its own choice against the files.
2. Then the judge, in a new call, reads the repaired note against this registration: every number against § 2.2, every exclusion of § 2.3, every rule of § 2.4, every assumption of Part 1.
3. Every finding is graded **fatal**, **serious** or **small**, and gets a line in ANSWERS.md: *changed* (where) or *not changed* (why).
4. A fatal finding is repaired and re-read once by the same reader.
5. Neither reader sees the executor's reasoning.
6. Fatal, without argument: a number that is not at its pointer; an excluded number in the text; the factor without its error or without "inside this model"; the misfit missing from the first page; N1 missing; the excluded word quoted.

### 2.6 The final word (first match wins)

- **NOT READY**: a derivation step behind a first-page claim does not hold; or a claim fails and cannot be dropped without losing the answer; or a finding graded "fatal" is still open after its one re-read.
- **READY**: every finding is answered in the text or in ANSWERS.md.
- No limit on tokens or time ever sets the word: a round stopped early is **NOT FINISHED**, never "NOT READY".

At registration: no step behind a first-page claim reads "does not hold" (Part 1), so the first clause of NOT READY is not met today. What would prove this registration wrong: a first-page number that is not at its pointer; a hash that differs; a derivation step above that a reader shows to fail; or a result in the approved files that bears on the answer and is absent from § 2.2.

### 2.7 Not checked by the judge

- No file hash; no code was run; the hand check of b4 used the rounded matrix of the R2 read-out :41.
- Why the factor falls to 1.000 in N1: no file read explains it.
- `a4_best_fit_width.py`, `golden.py`, `profile_pull.py`, `misfit.py` were not compared line by line with A4–A6; the read-outs' bit-identity lines were taken on trust.
- That the simulation's detection is decided by the noise-free signal (step a3): taken from deriv :31; the simulation code is outside the allowed folders.
- JSON pointers marked †; the top-level nesting of `MISFIT_READOUT.json` and `GAP_CAUSE.json`.
- `paper/references.bib` holds Zhu 2024, Laghi 2021, Gray 2020, Mandel 2019, Babak 2017, Reines 2015, Dálya 2022, Vallisneri 2008. A search found no entry for Baldry 2012, Pozzoli 2023 or Barack & Cutler 2004; other derivation references were not searched.
- The two descriptions of the simulation's rate law (R2 read-out :72 against A6 :48) were not reconciled; neither enters the note as a number.
