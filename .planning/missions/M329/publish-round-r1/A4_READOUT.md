# A4 read-out — Rank 1, round 3's headline chain on the cluster (M329)

**Word on record: DIFFERS (A4), below: R_Lap(table) outside on the same side: round 1's misfit is a candidate, not a finding; provisional (C-10).** Round 3's UNDEFINED stays on record unchanged beside it.

F_A4 = 2.4832 ± 0.0571 (one table, provisional), beside the model band 2.5412–4.4630 (round 3's 32 sets, median 3.0309).

Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md`, width variant A (a new grid width at the table's best fit).
A4 §10 row: 7.

## Settling (A4 §9 default: test met at a block ending by 36,000 s)

- steps 1750, last tau_max 53.11028301494223; test met: True (at 1750 steps, wall 14906.067650556564 s); settled by the limit: True; late settling: False; the code's own flag: True

| steps | tau_max | moved | wall_s |
|---|---|---|---|
| 250 | 21.48 | inf | 2091 |
| 500 | 30.07 | 0.2857 | 4249 |
| 750 | 38.64 | 0.2219 | 6376 |
| 1000 | 43.76 | 0.1170 | 8511 |
| 1250 | 50.12 | 0.1269 | 10653 |
| 1500 | 51.68 | 0.0302 | 12824 |
| 1750 | 53.11 | 0.0270 | 14906 |

## The factor's check (A4 §4-A)

- fixed point at the fiducials: 0.03838280800741192 vs registered 0.03838280800741192; bit-identical: True; θ̂ matches pre_chain.json: True; ok: True

## Beside, never deciding

- curvature width at θ̂ (1/√H_hh = 0.01669029770983549): ratio 2.5230 ± 0.0580
- registered R_post (fiducial denominator 0.03838280800741192, headline.json): 1.0971 ± 0.0252
- R_Lap(table) 2.1562; MAP θ̂ [0.36592073310268197, -1.1011619589573376, 0.8193150039783734, 7.483341051671075, 0.5389855829673391]
- non-Gaussian flag (|F_A4/R_Lap − 1| > 0.10): True
- posterior h: mean 0.3759, s.d. 0.04211; 99 % [0.2877, 0.5004]; touches support: False

Every number here is provisional (C-10); D3 and D4 await the owner.
