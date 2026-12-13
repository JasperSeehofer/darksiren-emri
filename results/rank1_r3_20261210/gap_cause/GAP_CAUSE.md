# Rank 1, round 3, item 1 — the cause of the regularity gap (mission M320)

**Outcome letter: P (proceed as is). Provisional (C-10).** T1 (the σ_dL link) reads **unresolved**;
T2 (the numerics) reads **not the numerics**; T0 (registered, never decisive) fails on A2's stored
scores and passes on T1's sets. Gate-note wording: "cause not found among the registered
candidates". Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md`
§3 (commit `210493d8`, before any number). seed61000, GLADE+ today, FULL information channel,
σ_κ = 0.5. Box: A3 commit 16:08:04 → this readout ≈ 16:40 (pauses in CLOCK.txt); the overseer's
"close item 1" arrived at 16:37 after both tests had finished. Output `GAP_CAUSE.json`; runs `t1/`,
`t2/` with run_metadata.json.

## Regeneration checks (before any reading)

- T1: the true z of all 128 sets equals A2's stored z bit for bit: **True**.
- T2: sets 1–16 regenerated at the standard steps equal A1's stored scores and F_H bit for bit: **True**.

## T0 — zero mean score at K = 128 (mean / s.e., |z| ≤ 3 passes; never decisive)

| sets | h | κ | s | a | σ_rel | |
|---|---|---|---|---|---|---|
| (i) A2 stored, seed61000 (decides the flag) | +2.61 | **−3.19** | +2.75 | −0.51 | −0.26 | fail |
| (i) A2 stored, seed62000 (reported) | **+4.45** | **−4.79** | +2.05 | +1.14 | −1.20 | fail |
| (ii) T1's 128 altered sets | −0.35 | −0.65 | +1.87 | +0.76 | −0.55 | pass |

The mean-score failure goes away when the distance error no longer depends on distance (consistent
with the link; not a T1 reading).

## T1 — the σ_dL link (A2's 128 sets, σ_dL drawn from a uniformly chosen table row, seeds 192600 + k)

| | R_OPG | R_H | g | s.e. |
|---|---|---|---|---|
| A2 (same 128 seeds) | 3.080 | 2.838 | −0.0785 | 0.0321 |
| T1 (σ_dL unlinked) | 1.0003 | 1.0001 | −0.00024 | 0.00009 |

Δg = g_cut − g = **+0.0783 ± 0.0321** (paired bootstrap, `default_rng(192400)`, 1,000 resamples).
Reading, first match wins: "link" needs Δg > 2 s.e.(Δg) (0.078 > 0.064: yes) **and** |g_cut| ≤ 2
s.e.(g_cut) (0.00024 ≤ 0.00017: **no**); "not the link" needs Δg + 2 s.e.(Δg) < 0.04 (0.143: no) →
**unresolved**. Share of events with σ_dL > d_L: 0.10 % (A3 expected ≈ 0.3 %).

**Observation, not a reading (least-confident, REPORT-R3):** the alteration did far more than remove
the gap. With the distance error independent of distance, R itself falls from about 3.1 to **1.000**
in both estimators: the population no longer widens the H₀ error at all. So T1 did not test "the
same information with a cleaner likelihood"; it moved the model into a different information
regime, where g is ~0 with an s.e. of 10⁻⁴, which is why the registered "link" branch fails on its
second condition by a hair. What this says about round 2's R ≈ 3 (that it hinges on how σ_dL scales
with distance in the draws) is a question for the owner, not a finding of this round.

## T2 — the numerics (A2's sets 1–32, every finite-difference step halved)

| | R_OPG | R_H |
|---|---|---|
| standard steps (A2's stored matrices, sets 1–32) | 3.1935 | 2.9088 |
| halved steps | 3.1934 | 2.9056 |

Δ_O = −0.00002, Δ_H = −0.0011. Reading: |Δ_O| < 0.02 and |Δ_H| < 0.04 → **not the numerics**.

## Outcome (A3 §3 table)

Letters: no S (no stop, no defect); T1 not "link" → no L; T2 not "numerics" → no N → **P**. Item 2
runs as registered. The candidates (iii) finite-difference numerics is ruled out; (i) the σ_dL link
stays open (unresolved); (ii) Monte Carlo noise and (iv) the catalogue terms stay set aside as the
contract records.
