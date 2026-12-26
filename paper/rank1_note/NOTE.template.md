# What can extreme mass-ratio inspirals teach us, and how much of it is really about the Hubble constant?

*The author approved the methods; no outside reader has checked them yet. From the [README](../../README.md): “This code is AI-assisted and human-verified. The author owns all scientific decisions”.*

## What we asked

LISA will see small compact objects spiralling into massive black holes. Such a signal gives a distance and a redshifted mass, but no redshift. That must come from a galaxy catalogue that may hold the host, or from what we assume about the population of sources. So what do these events teach us? The Hubble constant, H₀ = 100 h km/s/Mpc, is one output, and it is tied to the others. The reference forecasts assume catalogues that may not hold the typical host (for example Laghi et al. 2021); we quantify what remains.

Our question: **how much of the information on h is an assumption about the population?** Inside one simple model, we compare the error on h with the population held fixed and with it free. A large ratio means the small error was bought by assuming the population.

## The answer

**First, a warning.** Fitted to the simulated events themselves, with the population free, this model gives h = {{fit-free-h}} ± {{fit-free-sd}} (posterior). The simulation was made with {{truth-h}}. **So the model does not describe these events well**, we do not know why, and this is a caution on every number here, including the factor below.

Inside this model, freeing the population widens the error on h by a factor **{{factor}}, with a Monte Carlo error of about {{factor-error}}**, for our reading of today's GLADE+ galaxy catalogue. This is the model's expected Fisher estimate, the mean over {{sets-few}} model-drawn sets of {{events}} events, as many as our first simulated table holds. (Its error is scaled back from a larger run; the result file prints one that is too small.) A second table gives {{factor-second}}. With {{sets-many}} sets the two tables give {{factor-many}} ± {{factor-many-error}} and {{factor-many-second}} ± {{factor-many-second-error}}.

In the Fisher matrix this shows as a near-degeneracy: h and the evolution of the event rate with redshift are correlated at {{corr}}. The events fix one combination of the two; the prior on the rate does the rest.

| catalogue | error on h, population fixed | error on h, population free | factor | share of the fixed-population information that needs no host |
|---|---|---|---|---|
| GLADE+ today | {{glade-fixed}} | {{glade-free}} | {{factor}} | {{glade-share}} |
| LSST+Euclid photometry | {{lsst-fixed}} | {{lsst-free}} | {{lsst-factor}} | {{lsst-share}} |
| pointed spectroscopy of twenty hosts, assumed identified (“{{golden-word}}”) | {{spec-fixed}} | {{spec-free}} | {{spec-factor}} | {{spec-share}} |

On GLADE+ twenty such hosts give an expected error of {{golden-free}} and a factor of {{golden-factor}}. The calibration word, also for the last row, is “{{golden-word}}”: the numerical check of the likelihood failed, on a finer grid as well.

- **The factor depends on the prior on the rate evolution.** For prior widths of {{width-a}}, {{width-b}}, {{width-c}}, {{width-d}} and {{width-e}} it is {{curve-a}}, {{curve-b}}, {{curve-c}}, {{curve-d}} and {{curve-e}}. We fixed {{width-c}} beforehand. It is a choice, so read the result as a curve. It crosses {{line}} at a width of {{cross}} ({{cross-second}} on the second table). That line is one reviewer's judgement, not a law.
- **It depends on the number of events.** Scaled to {{sparse-events}} events, a published four-year count (Pozzoli et al. 2023), the factor is {{sparse}}.
- **It depends on how distance errors grow with distance.** In our draws a more distant source has a larger error. With the error of a randomly chosen event instead, the factor falls from {{uncut}} to {{cut}}. We do not know why, and no file holds the two errors behind that ratio. The answer rests on this scaling.

## Why to doubt it

**The misfit.**

- On {{band-sets}} tables drawn from the model itself, the best fits scatter as {{fit-model-h}} ± {{fit-model-sd}}. This scatter is not a posterior width: it is narrower than the forecast error, as expected when the truth sits at the centre of the priors.
- With the population held at its assumed values, the simulated table gives {{fit-held-h}} ± {{fit-held-sd}}. This is partly circular: those values were fitted to the same table with h set to the truth.
- The largest gap between cumulative distributions of table and model is {{off-mass}} in source mass, {{off-redshift}} in redshift and {{off-loud}} in loudness at a given mass. The most extreme model-drawn sets reach {{ref-mass}}, {{ref-redshift}} and {{ref-loud}}.

**Two estimates of the same matrix disagree.** The factor uses the outer product of the scores; the curvature should agree within a fraction of {{gap-limit}}. With {{sets-few}} sets it gave {{other-way}}, a gap of {{gap-few}} %: the check failed. With {{sets-many}} sets the gap was {{gap-many}} ± {{gap-many-error}} % ({{gap-many-second}} ± {{gap-many-second-error}} % on the second table), and the outcome was “{{gap-word}}”.

![Left: the widening factor against the prior width. Right: where the fits land against the simulated truth.](figure.svg)

**More on the misfit.** Its cause is open.

- The best-fit slope of the black-hole mass function is +{{best-slope}}; we assumed {{slope-centre}}.
- The second table's free fit gave {{second-early}} with the full likelihood and {{second-late}} without the catalogue. Its starting points disagree, and in the later fit the mass slope sits at a bound.
- Putting in the law from which the simulated hosts were drawn does not help: h runs to {{repair-h}}, the edge of its range. (This test was not registered beforehand and neglects one factor.)

The simulation holds fewer very loud events than our detection model allows: a lead, no finding.

The mean score, which should be zero, passed with {{sets-few}} sets and failed with {{sets-many}}: the rate evolution stands at {{score-many}} standard errors, and on the second table h itself at +{{score-second-h}}, the rate at {{score-second-rate}}. One suspect: our draws tie the distance error to the distance, and the likelihood leaves that out. With the tie cut both checks pass, but the factor is then {{cut}}, so it is another test; the registered outcome was “unresolved”.

**On the tables themselves the factor is another number.** The information measured on the first table is not positive definite and defines no factor; on the second it gives {{observed-second}}. In the full fit of the first table, the ratio as first registered (population held at its assumed values) is {{early-ratio}} ± {{early-ratio-error}}, or {{first-ratio}} ± {{first-ratio-error}} once the sampler had settled: below the line. Only after seeing this did we divide by the width at the best-fit population, {{fixed-at-best}}: this gives {{full-factor}} ± {{full-factor-error}}, at the wrong h, at the lower edge of the range {{band-low}} to {{band-high}} of a related but different estimator on model-drawn tables. The curvature, the like-for-like number, gives {{curvature-ratio}}, outside it.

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
| rate evolution κ | 0, about a fitted κ₀ | {{prior-rate}} | our choice; no published source |
| mass-function slope s | {{slope-centre}} | {{prior-slope}} | spread of published slopes (Babak et al. 2017) |
| relation, normalisation | {{norm-centre}} | {{prior-norm}} | centre from Reines & Volonteri 2015; our width |
| relation, scatter | {{scatter-centre}} dex | {{prior-scatter}} | the same |

**What must hold for this to be right.** The distance error carries no information of its own (see the suspect above). Wrong galaxies do not cluster and weigh the same. The catalogue's depth is computed at the true h. The likelihood is close to Gaussian near the assumed values. The centre κ₀ ({{kappa0}}; {{kappa0-second}} on the second table) and the detection horizon are fitted to the simulated table at the true h. The simulated hosts were drawn from a rate that does not fall like this. The matter density is fixed; freeing it moves the GLADE+ factor only to {{matter}}, but the spectroscopy factor to {{spec-matter}} and its error to {{spec-matter-free}}. Detection needs a signal-to-noise ratio of {{threshold}}. Integrals run to redshift {{zmax}}.

## The three catalogues

**GLADE+ today.** We turn the published completeness (Dálya et al. 2022) into a stellar-mass limit at each distance. In that reading {{glade-hosts}} % of the hosts are catalogued; the simulation drew a larger share from the catalogue. That the catalogue adds almost nothing rests on our reading.

**LSST+Euclid photometry.** Deeper: {{lsst-hosts}} % of the hosts are catalogued.

**Pointed spectroscopy.** The deep catalogue again, but the twenty events with the fewest candidate hosts get a spectroscopic redshift, their host assumed identified with certainty. The redshift error is {{spec-error}} (1+z), to allow for peculiar velocities.

Those on GLADE+ are close (redshift {{golden-near}} to {{golden-far}}). Measured on the tables, the error is larger: {{golden-on-table}} and {{golden-on-table-second}}.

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
