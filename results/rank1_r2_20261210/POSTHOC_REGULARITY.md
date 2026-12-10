# Post-hoc (not registered, never decisive): is the regularity gap Monte Carlo noise?

The registered regularity check (A1 item 3) failed on seed61000: R_H = 2.788 vs R_OPG = 3.182,
relative difference −0.124 against the 10 % tolerance, so the verdict word carries "non-regular".
That flag stands as registered. This note only sizes the gap against the Monte Carlo error of the
two estimators, by a paired bootstrap over the K = 16 sets (1,000 resamples, seed 192400), GLADE+
today, FULL information channel, σ_κ = 0.5:

| table | R_OPG | R_H | R_H/R_OPG − 1 | bootstrap s.e. of that ratio | corr(h, κ) in F_H |
|---|---|---|---|---|---|
| seed61000 | 3.182 | 2.788 | −0.124 | 0.062 | −0.975 (F_exp: −0.992) |
| seed62000 | 3.229 | 3.368 | +0.043 | 0.138 | −0.996 (F_exp: −0.992) |

Reading: the gap is about 2.0 s.e. on seed61000 and 0.3 s.e. on seed62000, with opposite signs.
The negative-Hessian mean is a much noisier estimator of R than the OPG at K = 16, because R is
set by 1 − ρ² with ρ(h, κ) ≈ −0.99. A ≈ 2 % change in ρ moves R by ≈ 12 %. The registered
check cannot tell this noise from a real failure of the information equality. More sets (K ≥ 64)
for F_H would settle it; that is a next-round item.

Command (run from the worktree root, fallback interpreter, nice -n 19, one thread):
`python -c` over `results/rank1_r2_20261210/run_seed6{1,2}000/sets.npz` with
`analysis.rank1.expected_fisher_readout.Run/sig`; resample indices `rng.integers(0, 16, 16)`, rng
`default_rng(192400)`.
