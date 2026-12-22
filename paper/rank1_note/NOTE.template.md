# What can extreme mass-ratio inspirals teach us, and how much of it is really about the Hubble constant?

*A short note for a colleague to check. The author approved the methods behind it. No outside reader has checked it yet. The work is AI-assisted. In the words of the [README](../../README.md): “This code is AI-assisted and human-verified. The author owns all scientific decisions; every change to physics is gated by a documented verification protocol (dimensional analysis, limiting-case checks, literature references, regression tests).”*

## What we asked

LISA will see extreme mass-ratio inspirals: a small compact object spiralling into a massive black hole. Such a signal gives a distance and a redshifted mass, but no redshift. The redshift must come from a galaxy catalogue that may hold the host, or from what we assume about the population of sources. So what do these events teach us? The Hubble constant, H₀ = 100 h km/s/Mpc, is one output, and it is tied to the others. The reference forecasts assume catalogues that may not hold the typical host; we quantify what remains.

Our question: **how much of the information on h is an assumption about the population?** We compare the error on h with the population held fixed and with it free, inside one simple model.

## The answer

*Read this with the first doubt below: the model does not describe our own simulation well.*

Inside this model, freeing the population widens the error on h by a factor **{{factor}}, with a Monte Carlo error of about {{factor-error}}**, for the GLADE+ galaxy catalogue as it is today. This is the model's expected Fisher estimate, the mean over {{sets-few}} model-drawn sets of {{events}} events. A second simulated table gives {{factor-second}}. With {{sets-many}} sets the first table gives {{factor-many}} ± {{factor-many-error}}.

| catalogue | error on h, population fixed | error on h, population free | factor | share of the fixed-population information that needs no host |
|---|---|---|---|---|
| GLADE+ today | {{glade-fixed}} | {{glade-free}} | {{factor}} | {{glade-share}} |
| LSST+Euclid photometry | {{lsst-fixed}} | {{lsst-free}} | {{lsst-factor}} | {{lsst-share}} |
| pointed spectroscopy of twenty hosts | {{spec-fixed}} | {{spec-free}} | {{spec-factor}} | {{spec-share}} |

Three things move it:

- **The prior on the rate evolution.** For prior widths of {{width-a}}, {{width-b}}, {{width-c}}, {{width-d}} and {{width-e}} it is {{curve-a}}, {{curve-b}}, {{curve-c}}, {{curve-d}} and {{curve-e}}. We chose {{width-c}} beforehand. The factor crosses {{line}} at a width of {{cross}} ({{cross-second}} on the second table). That line is one reviewer's judgement of what would matter, not a law.
- **The number of events.** Scaled to 139 events, the factor is {{sparse}}.
- **How distance errors grow with distance.** In our draws a more distant source has a larger error. When we cut that tie, the factor falls from {{uncut}} to {{cut}}. We do not know why. The answer rests on that scaling.

![Left: the widening factor against the prior width. Right: where the fits land against the simulated truth.](figure.svg)

## Why to doubt it

**The model does not describe our own simulation.** Fitted to the simulated events themselves, with the population free, this model gives h = {{fit-free-h}} ± {{fit-free-sd}}. The simulation was made with {{truth-h}}. So the model does not describe these events well, we do not know why, and this is a caution on every number here, including the factor above.

- On {{band-sets}} tables drawn from the model itself, the same kind of fit returns {{fit-model-h}} ± {{fit-model-sd}}.
- With the population held at its assumed values, the simulated table gives {{fit-held-h}} ± {{fit-held-sd}}. This is partly circular: those values were fitted to the same table with h set to the truth.
- The table differs from the model far more than model-drawn sets do. The largest gap between the cumulative distributions is {{off-mass}} in source mass, {{off-redshift}} in redshift and {{off-loud}} in the detection check. The most extreme model-drawn sets reach {{ref-mass}}, {{ref-redshift}} and {{ref-loud}}.
- The best fit moves the slope of the black-hole mass function to +{{best-slope}}, from an assumed {{slope-centre}}. Its h stays between {{best-h-low}} and {{best-h-high}} over eight draws of the noise: it is not one unlucky draw.
- The second table's free fit gave {{second-early}} in one round and {{second-late}} in a later one, because its starting points do not agree.
- We tried the obvious repair: the law from which the simulated hosts were drawn (this test was not registered beforehand, and it neglects one factor). Then h runs to {{repair-h}}, the edge of its allowed range.

The cause is open. The simulation holds fewer very loud events than our fitted detection model allows. That is a lead, not a finding.

**Two estimates of the same matrix disagree.** The factor uses the outer product of the scores. The curvature of the likelihood should give the same matrix, with the factors within {{gap-limit}} of each other as a fraction. With {{sets-few}} sets the curvature gave {{other-way}}, a gap of {{gap-few}} %: the check failed. With {{sets-many}} sets the gap was {{gap-many}} ± {{gap-many-error}} % ({{gap-many-second}} ± {{gap-many-second-error}} % on the second table), and the outcome was “{{gap-word}}”. The mean score, which should be zero, passed with {{sets-few}} sets and failed with {{sets-many}} (rate evolution at {{score-many}} standard errors). It passes when the tie between distance and its error is cut.

**On the tables themselves the factor is not the same number.** Measured on the first table, the information matrix is not positive definite and defines no factor; on the second it gives {{observed-second}}. The full fit of the first table gives {{full-factor}} ± {{full-factor-error}}, just below the range {{band-low}} to {{band-high}} that a related but different estimator gives on model-drawn tables. That fit sits at the wrong h. Its definition was fixed only after we had seen the ratio as first registered: {{early-ratio}} ± {{early-ratio-error}}, then {{first-ratio}} ± {{first-ratio-error}} once the sampler had settled. The curvature at the best fit gives {{curvature-ratio}}.

**What this is not.** It is a Fisher forecast on two simulated tables with approximate waveforms. There is no real data and no control run with an empty catalogue. Every small body has the same mass. Detection is a fitted horizon, not the full detector. Whether a host is in a catalogue is modelled, not looked up.

## The model in one page

An event is a measured distance d̂ with error σ, a sky area and a detector-frame mass M̂, taken as exact. Sources follow

```
rate         p(z) φ(M),   p(z) = (dV/dz) (1+z)^(κ₀+κ−1),   φ ∝ 10^(s (log₁₀M − 5)) per dex
event        L_i = (1/α) ∫ dz p(z) φ(M̂_i/(1+z)) [f C_i(z) + 1 − f] N(d̂_i; d_L(z,h), σ_i) P(d_L, M̂_i)
normaliser   α = ∫ dz p(z) ∫ dlog₁₀M φ(M) P(d_L(z,h), M(1+z))
detection    P(d_L, M_z) = Φ([μ(ln M_z) − ln d_L] / σ_hor)
```

Here f is the probability that the host is catalogued, given its black-hole mass and a relation between black hole and galaxy. C is the catalogue's density along the line of sight, divided by its expectation, so a field of wrong galaxies carries no information. Below 10⁵ solar masses the slope of φ is s + 0.5. Detection stands in the numerator and in α because in the simulation the true source decides it, not the noisy distance (Mandel, Farr & Gair 2019; the mixture follows Gray et al. 2020).

The Fisher matrix is F = ⟨Σ s sᵀ⟩, where s is the gradient of ln L_i, averaged over sets drawn from the model. The two errors on h are

```
population fixed   (F_hh)^(−1/2)
population free    ([(F + P)⁻¹]_hh)^(1/2),   P = 1/(prior width)² on each free parameter, none on h
```

and the factor is their ratio.

| free parameter | centre | prior width | why |
|---|---|---|---|
| rate evolution κ | 0, about a fitted κ₀ | {{prior-rate}} | uncertain at order one |
| mass-function slope s | {{slope-centre}} | {{prior-slope}} | spread of published slopes (Babak et al. 2017) |
| relation, normalisation | 7.45 | {{prior-norm}} | published relations disagree (Reines & Volonteri 2015) |
| relation, scatter | 0.55 dex | {{prior-scatter}} | the same |

**What must hold for this to be right.** The distance error carries no information of its own, although our draws tie it to the distance. Wrong galaxies are scattered at random, without clustering, and weigh the same. The likelihood is close to Gaussian near the assumed values. The centre κ₀ ({{kappa0}}; {{kappa0-second}} on the second table) and the detection horizon are fitted to the simulated table at the true h. A source counts as detected above a signal-to-noise ratio of 20. Integrals run to redshift {{zmax}}.

## The three catalogues

**GLADE+ today.** We turn the published completeness (Dálya et al. 2022) into a stellar-mass limit at each distance. In that reading {{glade-hosts}} % of the hosts are catalogued. That the catalogue adds almost nothing rests on this reading.

**LSST+Euclid photometry.** Deeper, with photometric redshifts: {{lsst-hosts}} % of the hosts are catalogued. The factor barely moves.

**Pointed spectroscopy.** The same deep catalogue, plus twenty events with the fewest candidate hosts, whose host is assumed identified with certainty and has a spectroscopic redshift. Those twenty then carry nearly all the information on h, and the population hardly matters.

Twenty such hosts on today's GLADE+ give an expected error of {{golden-free}} and a factor of {{golden-factor}}. The registered calibration word for that test is “{{golden-word}}”: the numerical check of the likelihood failed, on a finer grid as well. The hosts are close, at redshift {{golden-near}} to {{golden-far}} on the first table. Measured on the tables, the error is {{golden-on-table}} and {{golden-on-table-second}}, larger than expected. The fit with them gives h = {{golden-fit}} ± {{golden-fit-sd}} (word: {{golden-word}}).

Weighting hosts by such a relation is not our idea. Laghi et al. (2021, section 6.4) propose it as future work, and Zhu et al. (2024) use a mass comparison in their framework.

## What would change our mind

- A fit that puts the simulation's own detection probability into the likelihood. If h then lands at the truth on both tables, the misfit has a cause and the factor can be computed again. If not, the model is wrong somewhere else.
- A derivation of how the factor depends on the scaling of distance errors.
- Outside knowledge of the rate evolution better than a width of {{cross}}. Then the factor drops below the line.
- A control run with an empty catalogue that disagrees with the shares in the first table.

## How to check us

Everything is in the public repository [darksiren-emri](https://github.com/JasperSeehofer/darksiren-emri). The results are as of commit `c8d70d9f`. The appendix gives the file, the place in it and the approval for every result.

```
python paper/rank1_note/build.py --check
python -m pytest darksiren_emri_test/rank1_note darksiren_emri_test/rank1
```

The first command compares this text with the result files and fails if a number, a file or an approval line has changed. It does not repeat the physics, and it does not notice an approval withdrawn by a later line. The second also runs the tests of the model code in `analysis/rank1`. The derivation is in [rank1_information_budget.md](../../docs/derivations/rank1_information_budget.md); read it with its [erratum](../../docs/RANK1_ERRATUM_20261210.md) and the addenda beside it.

## References

- Babak et al. 2017, arXiv:1703.09722.
- Dálya et al. 2022, arXiv:2110.06184.
- Gray et al. 2020, arXiv:1908.06050.
- Laghi et al. 2021, arXiv:2102.01708.
- Mandel, Farr & Gair 2019, arXiv:1809.02063.
- Reines & Volonteri 2015, arXiv:1508.06274.
- Zhu et al. 2024, arXiv:2403.04950.
