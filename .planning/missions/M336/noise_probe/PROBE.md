# Noise floor of the 1e-3 gate: a probe on made-up pools

Made-up pools, 20 tasks × 100 rows (the recorded size of tasks 0–59), h = 0.73 and 0.67, SNR exactly
rescaled, then multiplied by (1 + eps·N(0,1)). Three pools per eps. The gate script as committed.
Input for a [RULE] in REPORT-R1; not a result about the real pool. Run: `probe.py <empty temp dir>`.

| relative SNR jitter eps | verdicts (3 pools) | max \|Δp_det\| |
|---|---|---|
| 1e-12 | PASS PASS PASS | ≤ 1.2e-12 |
| 1e-8 | PASS PASS PASS | ≤ 1.2e-8 |
| 1e-6 | PASS PASS PASS | ≤ 1.2e-6 |
| 1e-5 | PASS FAIL FAIL | 7.9e-6, 5.5e-3, 7.7e-3 |
| 1e-4 | PASS FAIL FAIL | 7.9e-5, 5.5e-3, 7.7e-3 |
| 1e-3 | FAIL FAIL FAIL | 8.1e-3 to 1.0e-2 |

Reading: about 1,000 of the 2,000 rows are population rows, the only ones the grid uses. One row that
crosses one d_L centre moves the surface by at least 1/1000 = 1e-3, and by 5e-3 to 1e-2 where the
kernel weights are uneven. So the gate passes only when **no** row crosses a centre. That holds when
SNR repeats to about 1e-6 between the two runs, and starts to fail by chance from about 1e-5.
