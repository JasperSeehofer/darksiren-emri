# PREREGISTRATION — Rank 1, amendment A4 (round 3's headline chain run to the end on the cluster)

Width variant chosen by the owner on card darksiren-a4-cluster-chain-2026-12-11: A — "A new grid width — If we see room for improvement we can go for the new grid width. Otherwise we can also stick to the curvature width"

*Mission M329, written 2026-12-11 **before any number of the run it registers existed** in a file, a
log or a message (C-14). Approved by the owner on card `darksiren-a4-cluster-chain-2026-12-11`:
2026-12-13 21:27 CET, "Approve A4". It amends `PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md` (md5
`7062868143080e5aa99fc1b998f02bdd`), `PREREGISTRATION_RANK1_AMENDMENT_A2_20261210.md` (md5
`e5dc9728fe5c4808d2cc743b95354d79`), `PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md` (md5
`d39098095ebd01544264b78eda6b8680`) and their parent `PREREGISTRATION_RANK1.md` (md5
`90dc4200f95f82c8a64b26f302f739c6`); all four stay byte-identical. This file is never edited after
its commit; a change is a new dated file next to it. Its md5 is recorded in
`.planning/research/THREAD.md`. Drafted by an Opus subagent of the overseer, read-only on the
repository (nothing was run), against commit `a6160929`; committed verbatim as approved, as the
mission's first commit.*

*A4 changes only what §2 lists. Every other rule of the parent, A1, A2 and A3 stands. Where A4 cites
a line of code, the line is at commit `a6160929`. A passage marked "under A" or "under B" applies only
under the width variant the line above names (§4).*

## 1. Authority and standing

- **The owner's answers of 2026-12-11 09:48**, card `darksiren-cluster-run-2026-12-11` ("Dark siren:
  a cluster run today?"):
  - **Q1**, "Run round 3's unfinished chain to the end? Every option first gets a held page with
    amendment A4 for your read. Nothing is submitted before you approve that." — **"A: same chain,
    exact, on the cluster"**. What the chip promised: *"One core, about 4 to 7 h, job limit 12 h.
    Needs your push of the commit, your cluster login and a valid workspace."* The reading is §3.
  - **Q2**, "If a chain runs: its widening factor divides by a 'population held fixed' width. Which
    one, before the factor is read against the band 2.54 to 4.46? All four widths are already on
    file, so this ruling is not blind." — **"Fixed at the table's best fit"**. What the chip
    promised: *"The width sits at h near 0.37, like the band's. A4 redefines the factor. A small
    code change with its own check."* The reading is §4. The answer has two readings, A (§4-A, a
    new grid width at the best fit) and B (§4-B, the curvature width at the best fit); the owner
    chose between them on Q1 of card `darksiren-a4-cluster-chain-2026-12-11` (the width-variant
    line above).
- **The owner's answers on card `darksiren-a4-cluster-chain-2026-12-11`**: the width variant (Q1) —
  the width-variant line above; open ruling (i), what a mismatch with round 3 means (Q2) —
  "Read within a stated tolerance — and only if we can explain why it mismatches."; the approval (Q3) — 2026-12-13 21:27 CET, "Approve A4". Whether settling after the limit counts is not
  asked there: §9 states a default.
- The note on the first card named four things A4 fixes before any job starts: what a mismatch of
  the first 1,000 steps means (§8), the wall limit, 600 minutes (§3), whether settling after the
  limit counts (§9), a fresh results folder (§5); and a cheaper first step (§6).
- **Provisional.** Every number of this run is provisional (C-10). A4 lifts nothing. "Provisional"
  goes only when the owner approves the round-3 method (addendum D3,
  `docs/derivations/rank1_information_budget_ADDENDUM_A3_20261210.md`, end card `m320-r3` Q1) and
  the write-up of the redefined factor (D4, §4).
- **Less blind than round 3.** A3 §1 already said round 3 was not a blind test. This run is less
  blind still: round 3's best fit, its curvature ratio, its first 1,000 steps and all four widths
  are on file, and so is roughly where the redefined factor falls: under A, only a curvature
  stand-in for it (§12); under B, the factor's own kind of denominator, round 3's 0.01669030, so the
  factor is nearly known before the run (§12). With the same seed and a
  bit-identical computation, the run repeats round 3's first 1,000 steps exactly.
- **Standing.** R24 / C-26: nothing under `darksiren_emri/` changes (tree
  `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`); no landed file is edited. T-1 and kill criterion 3
  are untouched; Rank 1 does not answer criterion 3. The A1 verdict is not re-read (C-32).

## 2. What A4 changes, and what stays

**Changes, and nothing else:**
1. The wall limit of the seed61000 headline chain: 120 minutes → **600 minutes** (§3).
2. The venue and the code: the cluster, one core, the code at commit `a6160929` (§3).
3. The widening factor's denominator: the population held fixed **at the table's best fit**
   instead of at the fiducials (§4). Under A, a new grid width (§4-A); under B, the curvature width
   the landed code already computes (§4-B). The registered R_post is still computed and printed
   beside it, never deciding.
4. A fresh results folder (§5).
5. A short first job, optional (§6), and the long job (§7).
6. What a mismatch with round 3 means (§8, open ruling (i)) and whether settling after the limit
   counts (§9, a stated default).
7. The word on record for each outcome (§10).

**Stays exactly as A3 §4 and §6 register it:** the data (the seed61000 table, md5
`9a1f2a14384a9281c97ca3be312ddaab`, through round 1's realisation with noise seed 192000); the
likelihood, the priors, the bounds and the **exact** catalogue contrast C (A3 §6's fallback, which
round 3 adopted after the interpolation check failed); the MAP procedure with its two registered
restarts; 16 walkers drawn from the Laplace Gaussian by `default_rng(192800)`, emcee's random state
from `RandomState(192800)`; blocks of 250 steps; the settling rule (chain length ≥ 30 τ_max and
τ_max moved < 5 % between the last two blocks); burn-in 2 τ_max; the Monte Carlo error by batch
means (20 batches); the 99 % support rule; the flags; the κ curve (C-33, never deciding).

**The model band is round 3's, read and never recomputed:** 32 sets,
`results/rank1_r3_20261210/joint/band/band_sets.jsonl` (md5 `9820870548b532bc4300bcffba34a82d`);
p2.5 = 2.541154091704266, p97.5 = 4.462963844569878, median 3.0309
(`results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json`, md5
`6be07d9c70fba165fd205fbf89924be1`). "Inside the band" uses these two values at full precision.

**Not in A4** (the card's options B and C were not chosen): the interpolated contrast C; the
seed62000 chain (it stays cut, its R_Lap row stands); band sets 33–64; lifting the probe cut. Each
needs a new amendment.

## 3. Ruling Q1, "A: same chain, exact, on the cluster" — the run

- **"Same chain"** = A3 §4's headline chain on the seed61000 table, with every setting of §2
  unchanged. It starts again from step 0. Round 3 wrote its τ history after each block
  (`analysis/rank1/joint_likelihood.py:494–495`) and its samples only after the chain stopped,
  post-burn-in (`:505`, `:774`); the sampler's state was never saved, so round 3's chain cannot be
  continued. A bit-identical re-run repeats round 3's steps 0–999 and then goes on.
- **"Exact"** = the exact catalogue contrast, `--exact_C`, as round 3.
- **"On the cluster"** = bwUniCluster 3.0, one job, one core, one process, one thread
  (`OMP_NUM_THREADS = MKL_NUM_THREADS = OPENBLAS_NUM_THREADS = 1`), on a CPU partition whose limit
  admits the job limit (not a `dev_*` partition); Step S and Step L on the same partition, named in the pre-flight record before Step S is submitted.
- **Wall limit: 600 minutes of chain time**, measured as the code measures it: from the start of
  the first block (`joint_likelihood.py:474`) to the end of the block after which the code checks
  (`:500`). It is set by the module's own option `--wall_min 600` (`:942`, used at `:771`); 120 is
  only the default (`:55`, and `--wall_min 0` falls back to it). **No code change is needed.** The
  MAP and Hessian before the chain (round 3: 608 s) and the steps after it (round 3: about 6 min)
  do not count.
- **Job limit (SLURM `--time`): 12:00:00** for the long job, 01:30:00 for the short job (§6).
  Memory request 2,000 MB (round 3 peaked at 187 MB; the code stops itself above 1.4 GB).
- **The code: commit `a6160929`**, M320's last commit, which M320's landing brings to the remote.
  Its trees: `analysis/rank1` = `62866ada6e90619eaa171eef962ed51f80ed0135`, `darksiren_emri` =
  `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`. The job runs from a checkout with exactly these two
  trees and a clean `analysis/` and `darksiren_emri_test/` (the module checks the latter itself,
  `expected_fisher.py:320–329`); its `run_metadata.json` records the HEAD. A run from a checkout
  whose two trees differ is not this run.
- **Said plainly: round 3 ran on older code and on another processor.** Round 3's headline chain
  ran at commit `270efc20` (its `run_metadata.json`), on the brain host: AMD EPYC (Genoa), 4 shared
  cores at load 8–13; Python 3.13, numpy 2.4.3, scipy 1.17.1, emcee 3.1.6, OpenBLAS 0.3.31.dev.
  Since `270efc20`, the chain's module changed in one commit, `5686c2d0` ("cache C by h"; 17 lines
  added, 1 changed: the contrast C is kept per value of h and reused). The round-3 executor called
  it bit-identical; its unit test `test_contrast_cache_is_bit_identical` asserts that on a small synthetic case (run 2026-12-10), but the headline computation itself has not been re-run at the new commit. The other later commit, `42441d5c`,
  touched only the read-out (`joint_readout.py`), not the chain. The cluster's processor, its
  library versions, and whether this computation matches bit for bit across processors were **not
  checked**. The job writes its node, processor model, Python, numpy, scipy and emcee versions and
  numpy's BLAS into its own folder.
- **The command**, from the checkout root, after `source cluster/modules.sh`, with the cluster
  venv's Python:
  `python -m analysis.rank1.joint_likelihood headline --table seed61000 --exact_C --wall_min 600 --out <A4 folder>/joint/headline_seed61000`
  Round 3's command was the same without `--wall_min` and with round 3's folder.
- **Inputs it reads:** the two frozen tables (md5-pinned in the code, which stops on a mismatch,
  C-15); round 2's `results/rank1_r2_20261210/expected_fisher.json` (σ_h,cond for the MAP
  agreement tolerance; F_exp as the start fallback); the digitised completeness table under
  `darksiren_emri/`. No galaxy-catalogue file and no workspace data.

## 4. Ruling Q2, "Fixed at the table's best fit" — the widening factor

The question frames the choice: the factor "divides by a 'population held fixed' width", and the
other option was "As registered: fixed at the fiducials". So the ruling moves **where** the
population is held fixed, from the fiducials to the table's best fit. A3 §2 defines R_post as
"posterior s.d. of h with the four nuisances free ÷ posterior s.d. with them fixed at the
fiducials".

**Two readings; the owner chooses.** A width with the population held fixed at the best fit can be
taken in two ways, and A4 drafts both. **Variant A** (§4-A) keeps the registered **how** of R_post's
denominator, A3 §6's conditional s.d. on a grid in h, and moves its fixed point to the best fit: A3 §2's
sentence with "at the fiducials" replaced by "at the table's best fit". **Variant B** (§4-B) takes the
curvature width 1/√H_hh at the best fit, the width the landed code already computes there and R_Lap's
denominator, so the band's. The owner chose on Q1 of card `darksiren-a4-cluster-chain-2026-12-11` (the
width-variant line at the top). A4 does not argue for either.

**Under both variants:**

- **The table's best fit** θ̂ = the MAP of the full posterior on the seed61000 table from **this
  run's own** MAP step (A3's procedure), as written to this run's `pre_chain.json`. Round 3's was
  (h, κ, s, a, σ_rel) = (0.36592, −1.1012, 0.8193, 7.4833, 0.5390).
- **Numerator, unchanged:** the posterior s.d. of h with κ, s, a and σ_rel free: the standard
  deviation of h over the post-burn-in chain, all walkers pooled (`joint_likelihood.py:455`, `:782`).
- **The factor** F_A4 = numerator ÷ denominator, the denominator of §4-A under A and of §4-B under
  B. Its Monte Carlo error by A3's batch means: the post-burn-in chain split into 20 consecutive
  batches, each batch's s.d. of h divided by the same denominator, error = s.d. of the 20 values ÷
  √20: exactly the landed `batch_R(hs, sd)` (`joint_likelihood.py:453`, batches of ⌊n/20⌋ steps,
  remainder dropped, s.d. with ddof 1) with this denominator as `sd`.

### 4-A. Under A: a new grid width at the best fit

- **Denominator, new:** the posterior s.d. of h with κ, s, a and σ_rel held at θ̂'s values, h flat
  on [0.23, 1.23]. It is computed exactly as A3 §6 "Conditional s.d.", with the fixed point θ̂
  instead of the fiducials: 401 nodes uniform over [0.23, 1.23], normalised by the trapezoid rule;
  then 401 nodes over its mean ± 8 s.d., clipped to the support, whose s.d. is the value used; the
  first grid's mass within 0.02 of either edge is reported. With the nuisances fixed their prior is
  a constant, so this is the normalised likelihood in h at θ̂'s nuisances. It peaks at θ̂'s h.
- **Which widths on file this corresponds to.** The numerator corresponds to "population free
  (chain), h 0.377, 0.0419" of the run request, which came from round 3's unconverged chain; this
  run replaces it. **No width on file is this denominator.** Its curvature version is on file:
  1/√H_hh at the MAP, round 3's 0.01669 (`headline.json`, `laplace.sd_cond`), "population fixed
  (curvature at the best fit), h 0.366, 0.0167" in the run request. That curvature width is also
  R_Lap's denominator, and so the band's: the band is R_Lap over model-drawn tables, each at its own
  MAP. This is what the card's "like the band's" and "not blind" refer to. The curvature version is
  printed beside F_A4 and never decides.
- **What must be computed new:** the denominator only, 802 likelihood evaluations at θ̂ (about
  6 minutes at round 3's 0.41 s per evaluation; its check below takes as long again). The landed `cond_sd` holds the population at the
  fiducials (`joint_likelihood.py:430–450`), so this needs a new function in a **new** module under
  `analysis/rank1/`; no landed file is edited. It needs only the table, noise seed 192000, θ̂ and the chain's own likelihood settings (exact C, the 161-node per-event grid, not doubled),
  so it runs on the brain host after the cluster job, under the host rules round 3 ran under (M320 § Host rules), and the new code never
  has to reach the cluster.
- **Its own check, before any F_A4 is read.** On the brain host, the new function with its fixed
  point set to the fiducials reproduces round 3's registered conditional s.d. bit for bit:
  0.03838280800741192 (`results/rank1_r3_20261210/joint/headline_seed61000/headline.json`, md5
  `55a6337d34544e1e39e2574af13aecd3`). If it does not, F_A4 is not read (§10, row 4). Printed
  beside, never deciding: this run's own fiducial conditional s.d. from the cluster against round
  3's.

### 4-B. Under B: the curvature width at this run's best fit

- **Denominator:** 1/√H_hh at this run's own MAP θ̂, with H the negative Hessian of ln L (likelihood
  only; the prior adds nothing in h, `prior_matrix`, `joint_likelihood.py:84–87`): the `sd_cond` of
  the landed `laplace` (`joint_likelihood.py:404–427`; the value is computed at `:418`). The landed
  headline command computes it before the chain starts: `cmd_headline` (`:727`) calls
  `neg_hessian(D, th, _apply_steps(args.half_steps))` at `:755` (A1's steps, `:608`; §3's command
  sets no `--half_steps`, as round 3's did not) and `laplace(H, th[0])` at `:756`, and writes H and
  `laplace` (`sd_cond`, `sd_marg`, `R_Lap`) to this run's `pre_chain.json` (`:757–761`). The
  denominator is `laplace.sd_cond` in the long job's `pre_chain.json` (§7).
- **No new code and no new file for the width.** It is a number the landed code writes inside the
  cluster job itself; nothing is computed for it after the job. A4's read-out (§5, new under both
  variants) reads it.
- **It is R_Lap's denominator.** R_Lap = sd_marg ÷ sd_cond (`:420`), and the band is R_Lap over
  model-drawn tables, each at its own MAP (§2). Under B, F_A4 and R_Lap(table) share this
  denominator.
- **Round 3's value is the reference it is compared with, not the divisor:** 0.01669029770983549
  (`laplace.sd_cond` in round 3's `pre_chain.json`, md5 `604cc8c97d4e9f004357e3cb671c9077`; H_hh =
  3589.8130599889555), "population fixed (curvature at the best fit), h 0.366, 0.0167" in the run
  request. Printed beside this run's value, never deciding: equal bit for bit, or the difference. If
  the long job's `pre_chain.json` is byte-identical to round 3's, its value is round 3's to the last
  bit.
- **Its own check, before any F_A4 is read.** The read-out recomputes 1/√H_hh from the H stored in
  the same `pre_chain.json`, as `:418` computes it, and gets the stored `sd_cond` bit for bit; and the
  value is finite (the landed `laplace` gives NaN for it when H + P is not positive definite or H_hh
  ≤ 0, `:408–416`). If either fails, F_A4 is not read (§10, row 4).
- **Compute:** none beyond the cluster job (round 3: 608 s for the MAP and Hessian, inside the job).
  No grid width at the best fit is computed under B. Printed beside, never deciding: this run's own
  fiducial conditional s.d. from the cluster (the registered R_post's denominator) against round 3's
  0.03838280800741192.

**Under both variants:**

- **C-10.** The redefined denominator changes the estimator that D3 presents, under either variant.
  It is written up in a short note, `docs/derivations/rank1_information_budget_ADDENDUM_A4_<YYYYMMDD>.md`
  (D4), with a ledger row `presented | PENDING-AUTHOR`, both before its code (under A, §4-A's new
  module; under B, the read-out's factor). Its numbers are provisional.
- **Where F_A4 takes R_post's place:** the word of A3 §4 (§10 here), the "non-Gaussian" flag
  (|F_A4 / R_Lap(table) − 1| > 0.10) and the headline. The registered R_post (fiducial denominator,
  as the code computes it) is printed beside, never deciding. The κ curve (C-33) is printed with
  both denominators, never deciding.
  - Under A, the flag compares a grid width (F_A4's denominator) with a curvature width (R_Lap's),
    two different kinds; it keeps the role this section gives it.
  - Under B, the two widths are the same kind: F_A4 and R_Lap(table) share the denominator, so the
    flag compares the chain's s.d. of h with the curvature s.d. with the population free
    (`laplace.sd_marg`).

## 5. The fresh results folder

- **`results/rank1_a4_<YYYYMMDD>/`**, where `<YYYYMMDD>` is the UTC date on which this amendment's
  first job is submitted. That date is recorded at submission and never changed, so both jobs share
  one folder. Inside: `first_block/headline_seed61000/` (§6), `joint/headline_seed61000/` (§7),
  `factor/` (under A, §4-A's denominator and its check; under B, §4-B's check), `A4_READOUT.md`
  and `A4_READOUT.json`. On the
  cluster the jobs write the same layout under the workspace (`$WORKSPACE/rank1_a4_<YYYYMMDD>/`);
  the files are fetched into the repo folder unchanged, with md5s recorded at both ends.
- **Round 3's folder `results/rank1_r3_20261210/` is never written.** It is never an `--out` and
  never a copy target; it is read in place. Pins: `pre_chain.json` `604cc8c97d4e9f004357e3cb671c9077`,
  `chain_log.jsonl` `5d5916aef407854ddbb669d3df652110`, `chain.npz`
  `709fd682ecd01232ad9dde66f28dddcf`, `headline.json` `55a6337d34544e1e39e2574af13aecd3` (all under
  `joint/headline_seed61000/`), and the band file of §2.
- **Why the rule is needed.** The code does not refuse a folder that exists. It creates it with
  `exist_ok=True` (`joint_likelihood.py:730`), **appends** to `chain_log.jsonl` (`:494`), and
  overwrites `run_metadata.json`, `pre_chain.json`, `chain.npz` and `headline.json` (`:604–605`,
  `:761`, `:774`). So a job is submitted only if its `--out` folder does not exist yet; the job
  itself also refuses to start if it exists (`test ! -e`).
- **The read-out.** The landed read-out (`joint_readout.py`) is not used for A4's word. It expects
  all of round 3's parts under one folder (`:106–109`) and reads the registered R_post only. A4's
  read-out is a new module that reads this run's files from the A4 folder and the band from round
  3's folder in place.
- `run_metadata.json` is git-ignored (`.gitignore:37`); it is force-added, as rounds 1–3 did.

## 6. Step S — the short first job (optional; the mission plans it)

**Purpose:** the best fit and the first block, compared with round 3 before the long job is spent.

- **Command:** §3's, with `--wall_min 1` and `--out <A4 folder>/first_block/headline_seed61000`.
  With a one-minute limit the code stops after its first 250-step block (the limit is checked after
  each block, `:497–501`). It still writes `pre_chain.json`, the chain-log line at 250 steps,
  `chain.npz` (post-burn-in) and `headline.json`. Job limit 01:30:00. Round 3 took 608 s for the
  MAP and Hessian, 2,513 s for its first block under load, and about 6 min after the chain:
  about 60 minutes in all.
- **Compared with round 3, in this order:**
  - (a) `pre_chain.json` byte-identical to round 3's (md5 `604cc8c97d4e9f004357e3cb671c9077`): the
    MAP θ and log-posterior, the three starts and their evaluation counts, H and R_Lap(table);
  - (b) the chain-log line at 250 steps: `steps`, the five τ values, `tau_max` and `moved` equal
    round 3's first line (`wall_s` excluded);
  - (c) the stored samples for steps 88–249 equal round 3's stored samples for the same steps
    (`numpy.array_equal`; round 3 stored steps 88–999, burn-in 88; this job stores from its own
    burn-in, 2 τ_max at 250 steps).
- **Never read:** the job's R_post from 250 steps, its posterior and its κ curve. They are not
  quoted or reported. Only (a)–(c) and the job's record of node, processor and versions are.
- **Stop condition.** The long job is submitted only if (a)–(c) pass under open ruling (i) (§8).
  Otherwise the word on record is MISMATCH (§10) and nothing more runs. If Step S ends without the
  files (a)–(c) need, it is submitted once more, unchanged, into
  `first_block/headline_seed61000_2/`; a second loss is NO RESULT.
- **If Step S is not run,** the same comparison runs on the long job's output at 1,000 steps (§7).
  A mismatch then is found only after the long job has used its cluster time.

## 7. Step L — the long job

- **Command:** §3's, into `joint/headline_seed61000/`. Job limit 12:00:00. That covers 600 minutes
  of chain time, the block running when the limit passes (round 3: 28–42 minutes per block), the
  MAP and Hessian (about 10 minutes) and the steps after the chain (about 6 minutes). Cluster
  speeds are unknown; that margin is not checked.
- **Compared with round 3 at 1,000 steps:** the chain-log lines at 250, 500, 750 and 1,000 steps
  (`steps`, τ, `tau_max`, `moved`) equal round 3's, and the stored samples equal round 3's on the
  steps both stored (from the later of the two burn-ins to step 999; if that range is empty, the samples are reported as "no overlap" and the τ lines and §6 (a) decide); if Step S was not run, also
  §6 (a) on this job's `pre_chain.json`. A difference goes to §8.
- **Settled:** the code's own test (`:497`), read under §9.
- **What is read:** `pre_chain.json` (θ̂, H, R_Lap(table); under B, also `laplace.sd_cond`, the
  denominator of §4-B), `chain_log.jsonl` (the τ history and the
  settling test), `chain.npz` (the post-burn-in samples). `headline.json` is printed beside: the
  registered R_post, the fiducial conditional s.d. and the κ curve. If the job ends after
  `chain.npz` is written but before `headline.json`, the read-out runs from the three files.
- **A lost job:** if `chain.npz` is never written (job limit, node failure, workspace lost before
  the fetch), the job is submitted once more, unchanged, into `joint/headline_seed61000_2/`. Nothing
  of the lost job is read except the record of what failed. A second loss is NO RESULT.

## 8. OPEN RULING (i) — what a mismatch with round 3 means

**Why it is open.** Round 3 ran on older code (one cached-C commit since) and another processor. A
bit-for-bit match across processors and library builds is not guaranteed and was not checked. A
chain amplifies any last-bit difference: once one walker's accept-or-reject step differs, every
later step differs.

**Mismatch** = any difference in §6 (a)–(c) or in §7's comparison at 1,000 steps.

| option | what it means | consequences |
|---|---|---|
| **(i-a) Stop** | Any difference, however small, ends the run. The word on record is MISMATCH. No number of the new chain is read as a result. | The run keeps its meaning, "round 3's chain, finished". A difference that comes only from the processor or a library also ends it. Finishing the chain exactly would then need another venue (for example the brain host, where round 3 ran) and a new amendment. Round 3's UNDEFINED stays as it is. |
| **(i-b) Read within a stated tolerance** | The check passes if the MAP's h agrees with round 3's 0.36592073310268197 (its `pre_chain.json`) within 0.0039 (A3 §6's own restart-agreement tolerance, 0.1 σ_h,cond) and R_Lap(table) agrees with round 3's 2.1562451190337844 within 1 % (relative) (round 3's independent check reproduced it to about 0.01 %). Chain samples and τ are compared and reported, never decisive. The chain is then read as a new chain with the same seed, not as round 3's chain finished. | The row can close even when the processor changes the last bits. The record says "not bit-identical to round 3". A real code difference smaller than the tolerance would pass unseen: the comparison then tests the best fit, not the code. |
| **(i-c) Something else** | The owner's words. | A4 is redrafted with them and shown to him again before any job. |

**The owner's ruling:** "Read within a stated tolerance — and only if we can explain why it mismatches."

## 9. Settling after the limit — A4's stated default

**The facts.** The code tests settling at the end of each 250-step block and checks the limit only
after that test (`joint_likelihood.py:497–501`). So a chain whose test first passes at the block
that crosses 600 minutes is recorded `converged = true`, and the landed read-out's word uses that
flag (`joint_readout.py:75`). Round 3's report read the rule the other way: *"'Converged within its
limit' is read as converged at a block that ends by 120 min"* (`REPORT-R3.md:28–30`; moot there,
since round 3 did not settle). A3 §4 says only: UNDEFINED "if the chain does not converge in its
limit".

**A4's default.** The chain counts as settled only if the settling test was met at a check made by
600 minutes of wall time, as round 3's report read it: at a block whose end (`wall_s` in the chain
log) is at most 36,000 s. A later check does not count. A4's read-out overrides the code's flag when
the settling block ended later, and prints both. A chain that settles only in the block that crosses
600 minutes reads "not settled at the 600-minute limit", with the late settling recorded beside it.

**Not taken:** the code's flag as it stands, which counts the block that crosses 600 minutes (the
real limit would then be 600 minutes plus one block, 28–42 minutes at round 3's speed, unknown on the
cluster). The owner changes this default only through "Approve with changes" on card
`darksiren-a4-cluster-chain-2026-12-11`; A4 is then redrafted and shown to him again before any job.

## 10. The word on record for each outcome, fixed now

First match wins. Every word carries "provisional (C-10)". Round 3's UNDEFINED stays on record
unchanged beside it. The registered R_post is printed beside it, never deciding.

| # | outcome | when | word on record | what is read |
|---|---|---|---|---|
| 1 | no result | Step S or Step L lost twice (§6, §7) | **NO RESULT (A4)** | the record of what failed |
| 2 | mismatch | a difference that fails under ruling (i) | **MISMATCH (A4)** | the comparison and the record of node, processor and versions |
| 3 | not settled at the new limit | the settling test not met under §9's default | **UNDEFINED (A4: not settled at the 600-minute limit)** | the τ history and the step count; F_A4 ± its error printed as "not settled: decides nothing" |
| 4 | factor not readable | under A, §4-A's check fails; under B, §4-B's check fails | **UNDEFINED (A4: factor check failed)** | the chain's settled status; the defect |
| 5 | settled, at the support | the 99 % interval of h touches the support (A3 §6) | **UNDEFINED (A4: 99 % interval at the h support)** | F_A4 ± its error, flags |
| 6 | settled, inside | 2.541154091704266 ≤ F_A4 ≤ 4.462963844569878 | **AGREES (A4)** | F_A4 ± its error, flags, both denominators |
| 7 | settled, outside | otherwise | **DIFFERS (A4), below or above**, with A3's reading: R_Lap(table) 2.1562 lies below the band, so "below" reads "R_Lap(table) outside on the same side: round 1's misfit is a candidate, not a finding", and "above" reads "R_Lap(table) outside on the other side" | F_A4 ± its error, flags, both denominators |

Under ruling (i-b), a run that passes the tolerance without being bit-identical carries "not
bit-identical to round 3 (read as a new chain)" on rows 3–7. A longer limit, a second seed, another
venue or the seed62000 chain needs a new amendment. No rule here is re-read after any number is
seen.

## 11. What this run can show, and what it cannot

**It can show:** whether round 3's chain, with the same seed, data and settings, settles within
600 minutes; if it does, the posterior s.d. of h with the population free on this table, with an
honest Monte Carlo error; F_A4, with both widths taken at the table's best fit (the denominator a
grid width under A, a curvature width under B), read against the model band; and, as a by-product, whether the new venue reproduces round 3 bit for bit.

**It cannot show:**
- why the fit sits at h ≈ 0.37 with the mass-function slope at s ≈ +0.82 (fiducial −0.43). The best
  fit comes from the optimiser before the chain starts and does not depend on the chain settling.
  A finished chain closes the row; it does not explain where the fit sits. Round 3 named round 1's
  misfit as a candidate, not a finding;
- anything blind (§1, §12);
- an answer to kill criterion 3;
- anything about the seed62000 chain or band sets 33–64;
- numbers free of "provisional".

## 12. Known before the run (not blind)

Round 3, from its unconverged chain of 1,000 steps (`REPORT-R3.md`, `VERIFY-R3.md`, the headline
files of §5):
- best fit (h, κ, s, a, σ_rel) = (0.36592, −1.1012, 0.8193, 7.4833, 0.5390); R_Lap(table) 2.1562,
  outside the band, below;
- τ_max 21.5 → 30.1 → 38.6 → 43.8 at 250 → 1,000 steps, last change 11.7 %; 30 τ_max at 43.8 needs
  1,313 steps;
- s.d. of h with the population free: 0.04188 from the chain (round 3's independent check, by its
  own sampler: 0.04305); with the population fixed at the fiducials, 0.03838 (at h 0.719); the
  curvature widths at the best fit, 0.03599 free and 0.01669 fixed.

**What that implies, by arithmetic only.**
- **Under A.** F_A4's denominator, the grid width at the best fit, is not on file, so F_A4 is not
  known. With the curvature width standing in for the new denominator: 0.04188 / 0.01669 = 2.51, and
  0.04305 / 0.01669 = 2.58. Round 3's Monte Carlo error, rescaled to that denominator, is about 0.07.
  The band's lower edge is 2.5412. So this stand-in factor (F_A4 itself is not on file) sits within
  about one Monte Carlo error of the band's lower edge.
- **Under B.** The curvature width is F_A4's denominator itself, so the same arithmetic is F_A4 on
  round 3's numbers: 0.04188 / 0.01669 = 2.51 (0.0418848 ÷ 0.01669030 = 2.5095), and 0.04305 /
  0.01669 = 2.58, against the band's lower edge 2.5412; round 3's Monte Carlo error, rescaled, is
  about 0.07. If the long job's `pre_chain.json` is byte-identical to round 3's, the denominator is
  round 3's 0.01669029770983549 exactly and the word turns on the chain's s.d. of h alone: inside the
  band for an s.d. from 0.042413 to 0.074488 (2.541154091704266 and 4.462963844569878 times that
  width); round 3's chain gave 0.04188, its independent check 0.04305. The "non-Gaussian" flag on
  round 3's numbers: 0.0418848 ÷ 0.03598837 − 1 = 0.16, above 0.10.

Under either variant, A3's rule reads the point value, so AGREES or DIFFERS (below) may be decided by
the longer chain's Monte Carlo noise. A4 does not change that rule. A4 registers no new prediction;
A3 §7 stands as written, for the registered factor.
