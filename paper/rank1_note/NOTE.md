# What can extreme mass-ratio inspirals teach us, and how much of it is really about the Hubble constant?

*The author approved the methods; no outside reader has checked them yet. From the [README](../../README.md): “This code is AI-assisted and human-verified. The author owns all scientific decisions”.*

## What we asked

LISA will see small compact objects spiralling into massive black holes. Such a signal gives a distance and a redshifted mass, but no redshift. That must come from a galaxy catalogue that may hold the host, or from what we assume about the population of sources. So what do these events teach us? The Hubble constant, H₀ = 100 h km/s/Mpc, is one output, and it is tied to the others. The reference forecasts assume catalogues that may not hold the typical host (for example Laghi et al. 2021); we quantify what remains.

Our question: **how much of the information on h is an assumption about the population?** Inside one simple model, we compare the error on h with the population held fixed and with it free. A large ratio means the small error was bought by assuming the population.

## The answer

**First, a warning.** Fitted to the simulated events themselves, with the population free, this model gives h = 0.376 ± 0.042 (posterior). The simulation was made with 0.73. **So the model does not describe these events well**, we do not know why, and this is a caution on every number here, including the factor below.

Inside this model, freeing the population widens the error on h by a factor **3.18, with a Monte Carlo error of about 0.28**, for our reading of today's GLADE+ galaxy catalogue. This is the model's expected Fisher estimate, the mean over 16 model-drawn sets of 1590 events, as many as our first simulated table holds. (Its error is scaled back from a larger run; the result file prints one that is too small.) A second table gives 3.23. With 128 sets the two tables give 3.08 ± 0.10 and 3.05 ± 0.15.

In the Fisher matrix this shows as a near-degeneracy: h and the evolution of the event rate with redshift are correlated at −0.992. The events fix one combination of the two; the prior on the rate does the rest.

| catalogue | error on h, population fixed | error on h, population free | factor | share of the fixed-population information that needs no host |
|---|---|---|---|---|
| GLADE+ today | 0.0389 | 0.1239 | 3.18 | 0.999 |
| LSST+Euclid photometry | 0.0388 | 0.1192 | 3.08 | 0.989 |
| pointed spectroscopy of twenty hosts, assumed identified (“undefined”) | 0.0022 | 0.0022 | 1.001 | 0.003 |

On GLADE+ twenty such hosts give an expected error of 0.0023 and a factor of 1.002. The calibration word, also for the last row, is “undefined”: the numerical check of the likelihood failed, on a finer grid as well.

- **The factor depends on the prior on the rate evolution.** For prior widths of 0.125, 0.25, 0.5, 1 and 2 it is 1.31, 1.90, 3.18, 5.08 and 6.68. We fixed 0.5 beforehand. It is a choice, so read the result as a curve. It crosses 1.30 at a width of 0.122 (0.121 on the second table). That line is one reviewer's judgement, not a law.
- **It depends on the number of events.** Scaled to 139 events, a published four-year count (Pozzoli et al. 2023), the factor is 1.40.
- **It depends on how distance errors grow with distance.** In our draws a more distant source has a larger error. With the error of a randomly chosen event instead, the factor falls from 3.08 to 1.000. We do not know why, and no file holds the two errors behind that ratio. The answer rests on this scaling.

## Why to doubt it

**The misfit.**

- On 32 tables drawn from the model itself, the best fits scatter as 0.730 ± 0.061. This scatter is not a posterior width: it is narrower than the forecast error, as expected when the truth sits at the centre of the priors.
- With the population held at its assumed values, the simulated table gives 0.719 ± 0.038. This is partly circular: those values were fitted to the same table with h set to the truth.
- The largest gap between cumulative distributions of table and model is 0.309 in source mass, 0.083 in redshift and 0.134 in loudness at a given mass. The most extreme model-drawn sets reach 0.037, 0.040 and 0.037.

**Two estimates of the same matrix disagree.** The factor uses the outer product of the scores; the curvature should agree within a fraction of 0.10. With 16 sets it gave 2.79, a gap of 12.4 %: the check failed. With 128 sets the gap was 7.8 ± 3.2 % (10.8 ± 3.5 % on the second table), and the outcome was “unsettled”.

![Left: the widening factor against the prior width. Right: where the fits land against the simulated truth.](figure.svg)

**More on the misfit.** Its cause is open.

- The best-fit slope of the black-hole mass function is +0.82; we assumed −0.43.
- The second table's free fit gave 0.290 with the full likelihood and 0.317 without the catalogue. Its starting points disagree, and in the later fit the mass slope sits at a bound.
- Putting in the law from which the simulated hosts were drawn does not help: h runs to 1.23, the edge of its range. (This test was not registered beforehand and neglects one factor.)

The simulation holds fewer very loud events than our detection model allows: a lead, no finding.

The mean score, which should be zero, passed with 16 sets and failed with 128: the rate evolution stands at −3.2 standard errors, and on the second table h itself at +4.5, the rate at −4.8. One suspect: our draws tie the distance error to the distance, and the likelihood leaves that out. With the tie cut both checks pass, but the factor is then 1.000, so it is another test; the registered outcome was “unresolved”.

**On the tables themselves the factor is another number.** The information measured on the first table is not positive definite and defines no factor; on the second it gives 5.40. In the full fit of the first table, the ratio as first registered (population held at its assumed values) is 1.09 ± 0.03, or 1.10 ± 0.03 once the sampler had settled: below the line. Only after seeing this did we divide by the width at the best-fit population, 0.017: this gives 2.48 ± 0.06, at the wrong h, at the lower edge of the range 2.54 to 4.46 of a related but different estimator on model-drawn tables. The curvature, the like-for-like number, gives 2.16, outside it.

**Limits.** A Fisher forecast, two simulated tables, approximate waveforms, no real data, no control run with an empty catalogue. Every small body has the same mass. Detection is a fitted horizon. Catalogue membership is modelled, not looked up.

## The model in one page

An event is a measured distance d̂ with error σ, a sky area and a detector-frame mass M̂, taken as exact.

```
rate         p(z) φ(M),   p(z) = (dV/dz) (1+z)^(κ₀+κ−1),   φ ∝ 10^(s (log₁₀M − 5)) per dex
event        L_i = (1/α) ∫ dz p(z) φ(M̂_i/(1+z)) [f C_i(z) + 1 − f] N(d̂_i; d_L(z,h), σ_i) P(d_L, M̂_i)
normaliser   α = ∫ dz p(z) ∫ dlog₁₀M φ(M) P(d_L(z,h), M(1+z))
detection    P(d_L, M_z) = Φ([μ(ln M_z) − ln d_L] / σ_hor)
```

Φ is the normal distribution function, μ the fitted log-distance out to which a mass is detected, σ_hor its scatter. f, a function of z and M, is the probability that the host is catalogued, given a relation between black hole and galaxy. C is the catalogue's density along the line of sight over its expectation. Below 10⁵ solar masses the slope of φ is s + 0.5. The true source decides detection, not the noisy distance, so P stands in the numerator and in α (Mandel, Farr & Gair 2019). The mixture follows Gray et al. (2020).

The Fisher matrix is F = ⟨Σ g gᵀ⟩, with g the gradient of ln L_i, averaged over model-drawn sets. The factor is “free” over “fixed”:

```
population fixed   (F_hh)^(−1/2)
population free    ([(F + Q)⁻¹]_hh)^(1/2),   Q = 1/(prior width)² on each free parameter, none on h
```

| free parameter | centre | prior width | why |
|---|---|---|---|
| rate evolution κ | 0, about a fitted κ₀ | 0.5 | our choice; no published source |
| mass-function slope s | −0.43 | 0.3 | spread of published slopes (Babak et al. 2017) |
| relation, normalisation | 7.45 | 0.5 dex | centre from Reines & Volonteri 2015; our width |
| relation, scatter | 0.55 dex | 0.2 dex | the same |

**What must hold for this to be right.** The distance error carries no information of its own (see the suspect above). Wrong galaxies do not cluster and weigh the same. The catalogue's depth is computed at the true h. The likelihood is close to Gaussian near the assumed values. The centre κ₀ (−1.45; −1.40 on the second table) and the detection horizon are fitted to the simulated table at the true h. The simulated hosts were drawn from a rate that does not fall like this. The matter density is fixed; freeing it moves the GLADE+ factor only to 3.19, but the spectroscopy factor to 1.17 and its error to 0.0026. Detection needs a signal-to-noise ratio of 20. Integrals run to redshift 3.0.

## The three catalogues

**GLADE+ today.** We turn the published completeness (Dálya et al. 2022) into a stellar-mass limit at each distance. In that reading 0.02 % of the hosts are catalogued; the simulation drew a larger share from the catalogue. That the catalogue adds almost nothing rests on our reading.

**LSST+Euclid photometry.** Deeper: 72 % of the hosts are catalogued.

**Pointed spectroscopy.** The deep catalogue again, but the twenty events with the fewest candidate hosts get a spectroscopic redshift, their host assumed identified with certainty. The redshift error is 0.001 (1+z), to allow for peculiar velocities.

Those on GLADE+ are close (redshift 0.016 to 0.067). Measured on the tables, the error is larger: 0.0037 and 0.0031.

Weighting hosts by mass is not our idea: Laghi et al. (2021, section 6.4) propose it, and Zhu et al. (2024) compare masses in their framework.

## What would change our mind

- A fit with the simulation's own detection probability. If h then lands at the truth on both tables, we recompute the factor. If not, the model is wrong elsewhere.
- A derivation of how the factor depends on the scaling of distance errors.

## How to check us

Repository: [darksiren-emri](https://github.com/JasperSeehofer/darksiren-emri), branch `main`, which holds the note and its check. The result files are as of commit `c8d70d9f`.

```
python paper/rank1_note/build.py --check
python -m pytest darksiren_emri_test/rank1_note darksiren_emri_test/rank1
```

The first command fails if a number, a result file or an approval line changed. It does not repeat the physics, nor notice an approval withdrawn by a later line. The second also tests the model code and needs the packages installed. Read the [derivation](../../docs/derivations/rank1_information_budget.md) with its [erratum](../../docs/RANK1_ERRATUM_20261210.md) and addenda.

## References

- Babak et al. 2017, arXiv:1703.09722.
- Dálya et al. 2022, arXiv:2110.06184.
- Gray et al. 2020, arXiv:1908.06050.
- Laghi et al. 2021, arXiv:2102.01708.
- Mandel, Farr & Gair 2019, arXiv:1809.02063.
- Pozzoli et al. 2023, arXiv:2302.07043.
- Reines & Volonteri 2015, arXiv:1508.06274.
- Zhu et al. 2024, arXiv:2403.04950.

## Appendix: every number and its file

The author's approvals, each a line of [the ledger](../../docs/gates/PHYSICS-GATE-LEDGER.md):

- **a** (2026-12-10): “Approve the amended derivation”. The model, its corrections and the forecast numbers.
- **b** (2026-12-13): “Approve the method”. The joint fit of h and the population.
- **c** (2026-12-15): “Approve the definition”. The widening factor of the full fit, and its settled chain.
- **d** (2026-12-16): “Approve the method”. Hosts with a spectroscopic redshift. The calibration word stays undefined.
- **e** (2026-12-16): “Approve the method”. The diagnosis of the misfit. Its cause stays open.

| number | what it is | file and place | approval | caution |
|---|---|---|---|---|
| 3.18 | widening factor, GLADE+ today, first table | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/verdict/R_seed61000` | a | model forecast, not data |
| 0.28 | Monte Carlo error of that factor | [RANK1_APPROVAL_20261210.md](../../docs/RANK1_APPROVAL_20261210.md) `headline **R_GLADE = 3.18 (seed61000) carries a Monte Carlo error of about 0.28  …` | a |  |
| 3.23 | the same factor, second table | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/verdict/R_seed62000` | a | model forecast, not data |
| 16 | model-drawn sets behind the factor | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/calibration/seed61000/K` | a |  |
| 1590 | events in each set (first table) | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/calibration/seed61000/n_table` | a |  |
| 0.125 | prior width on the rate evolution | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/0/sigma_kappa` | a | an assumption, scanned |
| 1.31 | widening factor at that prior width | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/0/R` | a | model forecast, not data |
| 0.25 | prior width on the rate evolution | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/1/sigma_kappa` | a | an assumption, scanned |
| 1.90 | widening factor at that prior width | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/1/R` | a | model forecast, not data |
| 0.5 | prior width on the rate evolution | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/2/sigma_kappa` | a | an assumption, scanned |
| 3.18 | widening factor at that prior width | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/2/R` | a | model forecast, not data |
| 1 | prior width on the rate evolution | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/3/sigma_kappa` | a | an assumption, scanned |
| 5.08 | widening factor at that prior width | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/3/R` | a | model forecast, not data |
| 2 | prior width on the rate evolution | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/4/sigma_kappa` | a | an assumption, scanned |
| 6.68 | widening factor at that prior width | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/points/4/R` | a | model forecast, not data |
| 0.122 | prior width where the factor crosses the line, first table | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed61000/sigma_kappa_star` | a |  |
| 0.121 | the same, second table | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/kappa_curve/seed62000/sigma_kappa_star` | a |  |
| 1.30 | the line the factor is held against | [RANK1_APPROVAL_20261210.md](../../docs/RANK1_APPROVAL_20261210.md) `(3.18 − 2 × 0.28 ≈ 2.6 > 1.30).` | a | one reviewer's judgement, not a law |
| 0.0389 | error on h, population fixed, GLADE+ today | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/GLADE+ today/FULL/cond` | a | model forecast, not data |
| 0.1239 | error on h, population free, GLADE+ today | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/GLADE+ today/FULL/marg` | a | model forecast, not data |
| 0.999 | share of the information on h, population fixed, that is there without any host, GLADE+ today | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/GLADE+ today/pop_share_cond_info` | a |  |
| 0.02 | hosts that are in the catalogue, GLADE+ today | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/census_mean/GLADE+ today/host_catalogued_share`, times 100 | a | the model reading of the catalogue |
| 0.0388 | error on h, population fixed, LSST+Euclid photometry | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/LSST+Euclid photometry/FULL/cond` | a | model forecast, not data |
| 0.1192 | error on h, population free, LSST+Euclid photometry | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/LSST+Euclid photometry/FULL/marg` | a | model forecast, not data |
| 3.08 | widening factor, LSST+Euclid photometry | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/LSST+Euclid photometry/FULL/R` | a | model forecast, not data |
| 0.989 | share of the information on h, population fixed, that is there without any host, LSST+Euclid photometry | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/LSST+Euclid photometry/pop_share_cond_info` | a |  |
| 72 | hosts that are in the catalogue, LSST+Euclid photometry | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/census_mean/LSST+Euclid photometry/host_catalogued_share`, times 100 | a | the model reading of the catalogue |
| 0.0022 | error on h, population fixed, pointed spectroscopy (N=20) | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/pointed spectroscopy (N=20)/FULL/cond` | a | model forecast, not data |
| 0.0022 | error on h, population free, pointed spectroscopy (N=20) | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/pointed spectroscopy (N=20)/FULL/marg` | a | model forecast, not data |
| 1.001 | widening factor, pointed spectroscopy (N=20) | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/pointed spectroscopy (N=20)/FULL/R` | a | model forecast, not data |
| 0.003 | share of the information on h, population fixed, that is there without any host, pointed spectroscopy (N=20) | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/tables/seed61000/pointed spectroscopy (N=20)/pop_share_cond_info` | a |  |
| 1.40 | widening factor when the matrix is scaled to a smaller number of events | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/robustness_seed61000/GLADE+ today/N139_scaled/R` | a | scaled, not simulated |
| 5.40 | factor from the information measured on the second table itself | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/diagnostic/seed62000/GLADE+ today/R` | a | not defined on the first table |
| −1.45 | fitted centre of the rate exponent, first table | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/calibration/seed61000/kappa0` | a |  |
| −1.40 | the same, second table | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/calibration/seed62000/kappa0` | a |  |
| 3.0 | upper end of the redshift integrals | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/calibration/seed61000/zmax` | a |  |
| 128 | model-drawn sets in the re-test | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K128/K` | a |  |
| 3.08 | widening factor from the re-test | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K128/R_OPG` | a | model forecast, not data |
| 0.10 | its Monte Carlo error | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K128/R_OPG_se` | a |  |
| 2.79 | widening factor from the curvature | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K16/R_H` | a |  |
| 12.4 | gap between the two estimates, first check | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K16/g`, times 100, without its sign | a | check failed |
| 0.10 | largest gap the check allows, as a fraction | [EXPECTED_FISHER_READOUT.md](../../results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md) `**Outcome (decided on seed61000 at K = 128): unsettled at K = 128.** \|g\| + 2 s.e …` | a |  |
| 7.8 | gap in the re-test | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K128/g`, times 100, without its sign | a |  |
| 3.2 | its error | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K128/g_se`, times 100 | a |  |
| 10.8 | gap in the re-test, second table | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed62000/K128/g`, times 100, without its sign | a |  |
| 3.5 | its error | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed62000/K128/g_se`, times 100 | a |  |
| unsettled | outcome of the re-test | [EXPECTED_FISHER_READOUT.md](../../results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md) `**Outcome (decided on seed61000 at K = 128): unsettled at K = 128.** \|g\| + 2 s.e …` | a |  |
| 0.376 | h fitted to the first simulated table, population free | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/posterior/mean_h` | c | the simulation was made with another value |
| 0.042 | its spread | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/posterior/sd_h` | c |  |
| 0.73 | h the simulation was made with | [MISFIT_READOUT.md](../../results/misfit_r1_20261216/MISFIT_READOUT.md) `seed 192000. P and P_LR are measured from the truth 0.73, P in Laplace marginal  …` | e |  |
| 0.719 | the same fit with the population held at its assumed values | [JOINT_LIKELIHOOD_READOUT.json](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json) `/headline/cond/mean` | b | those values were fitted to the same table at the true h |
| 0.038 | its spread | [JOINT_LIKELIHOOD_READOUT.json](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json) `/headline/cond/sd` | b |  |
| 0.730 | best-fit h on tables drawn from the model, mean | [JOINT_LIKELIHOOD_READOUT.md](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md) `\| 32 model-drawn sets, MAP mean ± s.d. \| 0.730 ± 0.061 \| \| −0.42 ± 0.05 \| \| \|` | b |  |
| 0.061 | their spread | [JOINT_LIKELIHOOD_READOUT.md](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md) `\| 32 model-drawn sets, MAP mean ± s.d. \| 0.730 ± 0.061 \| \| −0.42 ± 0.05 \| \| \|` | b |  |
| 32 | number of those tables | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/band/n_sets` | c |  |
| 0.309 | distance (KS) between table and model: mass | [MISFIT_READOUT.json](../../results/misfit_r1_20261216/MISFIT_READOUT.json) `/tables/seed61000/predictive/table/A2_logM` | e |  |
| 0.037 | largest such distance among the model-drawn sets: mass | [MISFIT_READOUT.md](../../results/misfit_r1_20261216/MISFIT_READOUT.md) `\| A2 source mass \| 0.309 \| 0.463 \| 0.037 / 0.036 \| both tables \|` | e |  |
| 0.083 | distance (KS) between table and model: redshift | [MISFIT_READOUT.json](../../results/misfit_r1_20261216/MISFIT_READOUT.json) `/tables/seed61000/predictive/table/A1_z` | e |  |
| 0.040 | largest such distance among the model-drawn sets: redshift | [MISFIT_READOUT.md](../../results/misfit_r1_20261216/MISFIT_READOUT.md) `\| A1 redshift \| 0.083 \| 0.100 \| 0.040 / 0.041 \| both tables \|` | e |  |
| 0.134 | distance (KS) between table and model: loud | [MISFIT_READOUT.json](../../results/misfit_r1_20261216/MISFIT_READOUT.json) `/tables/seed61000/predictive/table/A3_pit` | e |  |
| 0.037 | largest such distance among the model-drawn sets: loud | [MISFIT_READOUT.md](../../results/misfit_r1_20261216/MISFIT_READOUT.md) `\| A3 detection, loudness at given mass \| 0.134 \| 0.100 \| 0.037 / 0.034 \| both tables \|` | e |  |
| 3.08 | widening factor, distance errors tied to distance | [GAP_CAUSE.json](../../results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json) `/A2/R_OPG` | b | model forecast, not data |
| 1.000 | widening factor, distance errors not tied to distance | [GAP_CAUSE.json](../../results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json) `/T1/R_OPG` | b | not understood |
| −3.2 | mean score of the rate evolution in the re-test | [GAP_CAUSE.json](../../results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json) `/T0_A2/seed61000/1` | b | check failed |
| 2.48 | widening factor of the full fit on the table | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/F_A4/value` | c | definition fixed after the first ratio was seen |
| 0.06 | its Monte Carlo error | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/F_A4/mc_err` | c |  |
| 2.54 | low end of the range on model-drawn tables | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/band/p2_5` | c | a different estimator |
| 4.46 | high end of that range | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/band/p97_5` | c | a different estimator |
| 1.09 | the ratio as first registered, unsettled sampler | [JOINT_LIKELIHOOD_READOUT.json](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json) `/headline/posterior/R_post` | b | the sampler had not settled |
| 0.03 | its Monte Carlo error | [JOINT_LIKELIHOOD_READOUT.json](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json) `/headline/posterior/R_post_mc_err` | b |  |
| 1.10 | the ratio as first registered, settled sampler | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/beside_registered_R_post/value` | c |  |
| 0.03 | its Monte Carlo error | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/beside_registered_R_post/mc_err` | c |  |
| 2.16 | the ratio from the curvature at the best fit | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/laplace/R_Lap` | c |  |
| 0.82 | best-fit mass slope on the first table | [JOINT_LIKELIHOOD_READOUT.json](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json) `/headline/map/theta/2` | b |  |
| −0.43 | assumed mass slope | [JOINT_LIKELIHOOD_READOUT.md](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md) `\| fiducial (prior centre) \| 0.73 \| 0 \| −0.43 \| 7.45 \| 0.55 \|` | b |  |
| 0.290 | free fit of the second table, earlier round | [MISFIT_READOUT.md](../../results/misfit_r1_20261216/MISFIT_READOUT.md) `round 3's FULL fit gave 0.290 there.` | e | its starts do not agree |
| 0.317 | free fit of the second table, later round | [MISFIT_READOUT.md](../../results/misfit_r1_20261216/MISFIT_READOUT.md) `- The three starts agree in every variant fit. On seed62000's dark model they do …` | e | its starts do not agree |
| 1.23 | h when the law the hosts were drawn from is put in | [MISFIT_READOUT.md](../../results/misfit_r1_20261216/MISFIT_READOUT.md) `\| T, landed detection \| 1.23 (bound), +15.1 \| 1.23 (bound), +16.2 \|` | e | at the edge of the allowed range; not registered; one factor neglected |
| 0.0023 | expected error on h, twenty identified hosts on the GLADE+ base | [GOLDEN_READOUT.json](../../results/rank3_r1_20261216/GOLDEN_READOUT.json) `/fisher/glade/20/K64/marg` | d | model forecast, not data |
| 1.002 | its widening factor | [GOLDEN_READOUT.json](../../results/rank3_r1_20261216/GOLDEN_READOUT.json) `/fisher/glade/20/K64/R` | d | model forecast, not data |
| undefined | calibration word of that test | [GOLDEN_READOUT.json](../../results/rank3_r1_20261216/GOLDEN_READOUT.json) `/verdict/calibration_word` | d |  |
| 0.0037 | the same error measured on the first table | [GOLDEN_READOUT.json](../../results/rank3_r1_20261216/GOLDEN_READOUT.json) `/frozen/seed61000_glade/20/sigmas/marg` | d |  |
| 0.0031 | the same, second table | [GOLDEN_READOUT.json](../../results/rank3_r1_20261216/GOLDEN_READOUT.json) `/frozen/seed62000_glade/20/sigmas/marg` | d |  |
| 0.016 | nearest of the twenty hosts | [GOLDEN_READOUT.md](../../results/rank3_r1_20261216/GOLDEN_READOUT.md) `The 20 golden events of seed61000 lie at z 0.016 to 0.067. Ranked from observed  …` | d |  |
| 0.067 | farthest of the twenty hosts | [GOLDEN_READOUT.md](../../results/rank3_r1_20261216/GOLDEN_READOUT.md) `The 20 golden events of seed61000 lie at z 0.016 to 0.067. Ranked from observed  …` | d |  |
| 0.5 | prior width, rate evolution | [rank1_information_budget_ADDENDUM_A3_20261210.md](../../docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md) `Gaussian about the fiducials with widths 0.5, 0.3, 0.5 dex, 0.2 dex (round 1 § 3 …` | b | an assumption |
| 0.3 | prior width, mass slope | [rank1_information_budget_ADDENDUM_A3_20261210.md](../../docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md) `Gaussian about the fiducials with widths 0.5, 0.3, 0.5 dex, 0.2 dex (round 1 § 3 …` | b | an assumption |
| 0.5 dex | prior width, normalisation of the galaxy relation | [rank1_information_budget_ADDENDUM_A3_20261210.md](../../docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md) `Gaussian about the fiducials with widths 0.5, 0.3, 0.5 dex, 0.2 dex (round 1 § 3 …` | b | an assumption |
| 0.2 dex | prior width, scatter of that relation | [rank1_information_budget_ADDENDUM_A3_20261210.md](../../docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md) `Gaussian about the fiducials with widths 0.5, 0.3, 0.5 dex, 0.2 dex (round 1 § 3 …` | b | an assumption |
| −0.992 | normalised off-diagonal element of the Fisher matrix for h and the rate evolution (not the correlation of the two errors) | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed61000/K16/corr_hk_OPG` | a | model forecast, not data |
| 3.05 | the re-test, second table | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed62000/K128/R_OPG` | a | model forecast, not data |
| 0.15 | its Monte Carlo error | [A2_SETTLE.json](../../results/rank1_r2_20261210/a2_settle/A2_SETTLE.json) `/tables/seed62000/K128/R_OPG_se` | a |  |
| 4.5 | mean score of h in the re-test, second table | [GAP_CAUSE.json](../../results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json) `/T0_A2/seed62000/0` | b | check failed |
| −4.8 | mean score of the rate evolution, second table | [GAP_CAUSE.json](../../results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json) `/T0_A2/seed62000/1` | b | check failed |
| 0.017 | width of h with the population at the best fit | [A4_READOUT.json](../../results/rank1_a4_20261213/A4_READOUT.json) `/F_A4/sigma_A4` | c | at the wrong h |
| 3.19 | widening factor, matter density free as well, GLADE+ today | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/robustness_seed61000/GLADE+ today/Om_free/R` | a | model forecast, not data |
| 1.17 | the same, pointed spectroscopy | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/robustness_seed61000/pointed spectroscopy (N=20)/Om_free/R` | a | model forecast, not data |
| 0.0026 | its error on h, everything free | [expected_fisher.json](../../results/rank1_r2_20261210/expected_fisher.json) `/robustness_seed61000/pointed spectroscopy (N=20)/Om_free/marg` | a | model forecast, not data |
| 139 | the smaller number of events | [EXPECTED_FISHER_READOUT.md](../../results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md) `N139_scaled = F_exp × 139/N_T + P (never subset medians; erratum E-3).` | a | a published count, an input |
| 20 | signal-to-noise ratio needed for detection | [rank1_information_budget_ADDENDUM_A1_20261210.md](../../docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md) `d_L(z, 0.73) < d_hor; SNR = 20 d_hor/d_L; σ_dL = d_L · c/SNR with c drawn from t …` | a | an input |
| 0.001 | error of a spectroscopic redshift, before the factor of one plus z | [rank1_information_budget_ADDENDUM_A5_20261216.md](../../docs/derivations/rank1_information_budget_ADDENDUM_A5_20261216.md) `C_i(z) = N(z; z_h, σ_s) / n̄_i(z), σ_s = 0.001(1 + z_i), z_h = z_i + σ_s ε, f_cat = 1,` | d | an input |
| 7.45 | assumed normalisation of the galaxy relation | [JOINT_LIKELIHOOD_READOUT.md](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md) `\| fiducial (prior centre) \| 0.73 \| 0 \| −0.43 \| 7.45 \| 0.55 \|` | b | an input |
| 0.55 | assumed scatter of that relation | [JOINT_LIKELIHOOD_READOUT.md](../../results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md) `\| fiducial (prior centre) \| 0.73 \| 0 \| −0.43 \| 7.45 \| 0.55 \|` | b | an input |

The files, with the start of their sha256:

- `docs/RANK1_APPROVAL_20261210.md` 87c6d6322fac9ae4
- `docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md` db1cec3dc69a99f2
- `docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md` 389b1294a11b7de9
- `docs/derivations/rank1_information_budget_ADDENDUM_A5_20261216.md` 50af3f5a1f0afa33
- `results/misfit_r1_20261216/MISFIT_READOUT.json` 858d0c666c28ef7a
- `results/misfit_r1_20261216/MISFIT_READOUT.md` 46affe90e10df68f
- `results/rank1_a4_20261213/A4_READOUT.json` 91cc2f99419c6aa8
- `results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md` a9d5fc9223ffb62e
- `results/rank1_r2_20261210/a2_settle/A2_SETTLE.json` a99a2a752cb665fc
- `results/rank1_r2_20261210/expected_fisher.json` 2dfc7bab54d92121
- `results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json` ea770e424816c589
- `results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md` 3f35435b33cdf46f
- `results/rank1_r3_20261210/gap_cause/GAP_CAUSE.json` c5ffd67f2a418409
- `results/rank3_r1_20261216/GOLDEN_READOUT.json` 1141ae9db2f4024f
- `results/rank3_r1_20261216/GOLDEN_READOUT.md` 54701d2860c1e479
