# Thread state — EMRI → H₀ dark-siren inference

*Layer-2 thread-state contract (vault: `wiki/analyses/research-routine-packs-spec.md`). Read by
the vault's `/cartographer` bridge. Keep current: same-day update after every experiment run
(vault: `wiki/meta/research-operating-manual.md`, "per numerical experiment / run"). Vault mirror
of the hypothesis rows: `wiki/meta/hypothesis-ledger.md`.*

> **Created 2026-09-21 by mission M65** (first research project wired into the manyfold vault).
> Vault entity page: `wiki/entities/master-thesis-code.md` — note the vault slug is
> `master-thesis-code`, deliberately decoupled from this repo's directory name
> (see `wiki/meta/darksiren-emri-rename-plan.md`). Experiment/hypothesis prefix is **MTC**, the
> prefix already in use in the vault ledger — not a new one coined here.
>
> **Continuity warning.** `STATE.md` (repo root, "Last updated: 2026-08-12") is **stale** and must
> not be read as the thread's frontier: `main` HEAD is 2026-08-26, while the live m1 work sits on
> the unmerged branch `fix/p32d-classg-venue-repair` (HEAD `d201d9e4`, 2026-09-04). The whole
> `graph1_20260901/` tree — 77 commits — **does not exist on `main` at all**. STATE.md still says
> T-1 is "still unrun", which remains true, but it predates the entire m1 exercise.
>
> **Update 2026-10-19 (M65 Round 2).** The m1 docket tree this file cites
> (`graph1_20260901/exec/r-sealed-mock/`, the morning docket, the addendum, the m1 ops records)
> now travels with this file by path allowlist, together with the m1 likelihood CSV and the 41
> posterior JSONs; the author ruled (2026-10-19) that `main` is first fast-forwarded to
> `fix/p32d-classg-venue-repair` (tip `387cf33f`) and this branch lands on top.

## Hard core

**RATIFIED 2026-11-10** by the author — card `ask-20261110-w19265079bc`, answer *"Ratify the full
form"*, on PROP-20261110-07 (written here by mission M192, scope item H):

`GR + FLRW + dark-siren likelihood; what LISA EMRIs teach us, with H₀ as one output recoverable from EMRI + catalogue — the catalogue a scenario axis (GLADE+ today · LSST+Euclid photometry · pointed spectroscopy)`

> **Superseded note (2026-11-10).** The text below was the *proposed* hard core from M65. It was
> **never ratified** and is superseded as the hard core on 2026-11-10 by the ratified wording
> above (PROP-20261110-07). Its content stays the live hypothesis **H-MTC-genmarg**, tested by
> T-1 (see Live hypotheses and Active experiment). Kept verbatim below as record.

**[PROPOSED — awaiting author ratification as a [RULE]; not ratified by M65.]**

The closure of the dark-siren H₀ estimator at the injected truth is a consequence of
**generator-consistent normalisation** (n̂_w = W_cat/V_f + D_gen, plus z-resolved survival
S(d_L|z)) — that is, of the physics of the selection function — and **not** of any
truth-referencing constant, anchor, or tuning introduced by the estimator.

*Source of the formulation:* `H-MTC-genmarg` in `wiki/meta/hypothesis-ledger.md`, promoted to
thread level as kill criterion (1). The `project-init` skill deliberately leaves the hard core as
a fill-in stub because it is the author's to set; the statement above is a **mirror of the
author's own already-written ledger row**, offered for ratification, not a new claim invented by
the mission.

## Live hypotheses (mirror of vault hypothesis-ledger)

| id | statement | discriminating experiment | status |
|---|---|---|---|
| H-MTC-genmarg | The deep-venue closure at truth comes from generator-consistent normalisation plus z-resolved survival S(d_L\|z), not from any truth-referencing constant | **T-1** blind alternative-truth mock: seal h_inj, re-run the production stack, check the MAP tracks the sealed truth | **live** (opened 2026-07-26) — T-1 **unrun**, see Active experiment |
| H-MTC-realdata | The precision the δ-kernel host-z numerator buys survives the move from mock to real data once the photo-z kernel replaces point/point pairing | re-derive the photo-z kernel, then re-measure σ_h against the mock-internal baseline on the same venues | **live** (opened 2026-07-28) — unstarted |
| H-MTC-norm | The H₀ rail is a curable normalisation artifact, not information starvation | run the production estimator under `{global, local_ratio, volume_deconv}` | merged 2026-07-02 (named winner superseded by H-MTC-genmarg) |
| H-MTC-massch | The 2-D mass channel tightens H₀ by ~2× (4%→1.8%) | forecast with realistic host-mass scatter | pruned 2026-07-01 — information-starved |
| H-MTC-vtransfer | The ball-venue calibration DEFECT is a venue caricature, not a property of the production estimator | production-matched venue-transfer campaign | **REFUTED** 2026-08-13 by its own decider (TRANSFER-CONFIRMED, author-ratified); vault status change to `pruned` is **proposed, not applied** — a prune is a kill and the human confirms kills |

## Kill criteria

Thread-level, **written 2026-08-11 by the author** (vault: `wiki/meta/hypothesis-ledger.md`,
[[proposal-queue|PROP-20260811-01]]). Quoted, not paraphrased:

1. **Anti-tuning** — if T-1 (blind sealed-h mock) closes anywhere other than the sealed `h_inj`,
   the `generator_marginal` + `--pdet_z_resolved` adoption **reverts** and the closure claim is
   **withdrawn, not patched**.
2. **Precision** — if the real-data photo-z kernel degrades σ_h to the host-known limit (×3.3–×6.8)
   or worse, every precision claim is **restated as mock-internal** and the manuscript's headline σ
   is withdrawn.
3. **Time-bound** — if no blind-mock verdict exists by **2026-12-15**, the thread ships as a
   **methods** paper with the closure reported as *unblinded*, rather than as an H₀ measurement.
   *(Date borrowed from the workspace copy-off deadline already on the books, not derived from the
   physics — amendable.)*
   *(Date history: written 2026-08-11 as **2026-09-23**; extended 2026-09-21; re-dated to
   **2026-12-15** by author ruling 2026-10-19 — see Status of (3). The rest of the text is the
   author's, unchanged.)*

**Status of (3) as of 2026-09-21:** extended by author ruling on card `overnight-report-2026-09-21`
(*"Explicit extension: run T-1 + adjudicate m1 firs[t]"*), conditioned on running T-1 **and**
adjudicating the m1 docket first. M65 has adjudicated m1 (see Current claims); **T-1 could not be
run** (see Active experiment), so the extension's stated precondition cannot be met as written.
Returned to the author as a `go-kill` review card by M65.

**Status of (3) as of 2026-10-19 — dated rulings (author, via Answer Wire):**

- **2026-10-18** (`ask-20261018-w174804a1ed` Q2): **Continue.** The retrospective recommended a
  formal pause; the author chose to continue. The open kill-gate card `m65-r1-darksiren-manyfold`
  is superseded by this ruling.
- **2026-10-19** (`ask-20261018-w223027afac`):
  **R1** pipeline-first — `M38-cluster-session-unlock` builds first, then agents run T-1 on the
  cluster; **R2** the T-1 deadline is extended to **2026-12-15** (second extension; no third
  without a new ruling); **R3** this thread's branch may land on `main` by the author's tap;
  **R4** `/cartographer`, `/commission` and `/project-init` stay live.
- **2026-10-19** (`ask-20261018-w224256df6b`): **R25** — m1 banked **INTERMEDIATE** (parent
  wording); **R27** — draft the (m2) erratum with the rail clause winning a both-fire, ratified
  before any draw; pool option P2 first, P1 fallback.
- **2026-10-19** (`ask-20261018-w231446a3b9`): **R28 ratified** as a registration erratum — the
  pool is the 707-file `injection_pool_mix200k_20260728`, list-md5
  `75f4030d5d3b0405fd948049bef5767e` (= md5 of the tracked
  `graph1_20260901/exec/r-timeout-selection/POOL_MANIFEST.md5`; also pinned in
  `cluster/datasets.yaml`), contents identical to the 0.73 baseline pool. **R24 — no code change
  before T-1**: the freeze pins the `darksiren_emri/` tree `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`
  (identical at the freeze `081b1f28`, at m1 and at `387cf33f`); R24 (the B_num term) is a
  disclosed limitation, taken up after the blind result. Hazard: `main` before the fast-forward
  holds an older tree (`91446066…`), so (m2) must never be cut from pre-fast-forward `main`.

**The 2026-12-15 gate fires as written unless the author rules otherwise.** If no blind-mock
verdict exists by then, (3) applies: methods paper, closure reported as unblinded.

## Current claims

| claim | status | evidence |
|---|---|---|
| The m1 sealed-mock's registered cell disposition | **UNRESOLVED-AS-REGISTERED** — the pre-registration does not cover a posterior on which TUNED and NOT-TUNED-AT-RAIL both hold; no tie-break invented | M65 adjudication, `.planning/missions/M65-darksiren-emri-into-manyfold/REPORT-R1.md`; raw record `results/campaign51_20260728/realistic_20260729/graph1_20260901/exec/r-sealed-mock/READ_RECORD_m1.md` (branch `fix/p32d-classg-venue-repair`) |
| m1 posterior is centred at 0.628–0.631, i.e. 0.0423 (2D) / 0.0389 (1D) **below** the 0.67 truth, with 71 %/62 % of mass at or below 0.63 | verified twice (chair + M65 independent verifier); cell-free, stands regardless of the R25 ruling | `READ_RECORD_m1.md` §4; M65 `VERIFY-R1.md` §1 |
| m1 makes **no anti-tuning claim** and does not discharge T-1 | registered, explicit | `D_SEALED_REGISTER_DOSSIER.md` §2 (*"the truth is public (no anti-tuning claim can bank from (m1))"*), §1.1 (*"explicitly NOT the T-1 verdict"*) |
| Anti-tuning (kill criterion 1) | **untested** — T-1 unrun | — |
| Precision on real data (kill criterion 2) | **untested** — photo-z re-derivation unstarted | — |
| Every decisive m1 number is prose-only | **defect** — the underlying posteriors and the scorer are not in version control | M65 `VERIFY-R1.md` §3 T1 |

## Active experiment

**T-1 (blind sealed-h mock) — BLOCKED BY TWO INDEPENDENT GATES.** Not running, not scheduled, and
*not* substituted for.

In this campaign's framing T-1 is the **sealed (m2) run**. It has never been launched: the only
sealed-mock exec directory on the branch is `r-sealed-mock` (m1); no `(m2)` directory exists.

**Gate 1 — no cluster credential (infrastructure). As of 2026-10-19 this gate is
`M38-cluster-session-unlock`, ruled first in the arc (R1 pipeline-first) and due about
2026-11-20**; T-1 runs on the cluster after it lands. *(R1 text, 2026-09-21:)* T-1 requires a fresh GPU EMRI simulation
campaign at a newly sealed `h_inj` on bwUniCluster 3.0 (SLURM, `gres=gpu:1`, CUDA 12 —
`cluster/simulate.sbatch`), then a CPU eval array
(`results/redteam_20260726/PHYSICS_METHODOLOGY_REVIEW.md` §4: *"Cost: one simulation campaign +
one eval array"*). The brain host holds no SSH key and no university VPN; the mission built to
solve that, `M38-cluster-session-unlock`, is itself `stage: idea` and unbuilt. The redteam review
rules the CPU-only "cheap partial" (rescaling an existing CSV's d_L) **"NOT a substitute"** — it
*"confirms the §1 mechanism; it does not test the selection model."*

**Gate 2 — the author's own launch bar (governance).** Docket **R27** states: *"no (m2) launch
until ratified"*, pending an erratum that adds a both-fire precedence rule and a stated treatment
for σ_measured < σ_anchor. **This gate is independent of the credential**: even with cluster access
tonight, T-1 could not legitimately launch. Ratifying R27 is an author action that unblocks T-1's
governance side regardless of when the credential lands.
*(2026-10-19: unchanged and still the author's. The direction of R27 is ruled — rail clause wins
— but the erratum is not yet drafted or ratified; the governance package is mission M162.)*
*(2026-10-20: the M162 erratum is ratified on card `m162-r1-t1-governance` — this gate is cleared;
see § T-1 package hashes. Gate 1, M38, remains.)*

**Do not book m1 as T-1.** m1 is a sealed *mock* at an alternative truth, sharing T-1's design but
not its blinding: its truth (h = 0.67) is public and legible in the run directory name
(`run_20260729_seed64000_h0p67`). The register says so in its own words, repeatedly.

*No `EXP-MTC-*` row is pre-registered in `wiki/meta/agentic-experiments-research.md` yet; the next
experiment to pre-register is T-1 itself, once the credential lands.*

## Active experiment: Rank 1 (M192, round 1, 2026-11-10)

Beside T-1 (which this does not touch). Prereg `.planning/missions/M192/PREREGISTRATION_RANK1.md`
(md5 `90dc4200f95f82c8a64b26f302f739c6`). Note `docs/RANK1_NOTE.md`. Hypothesis **H-MTC-popdom**
(population dominance; kill: R_GLADE < 1.30). Every number is **provisional** until the C-10
approval of `docs/derivations/rank1_information_budget.md` (card `m192-r1-rank1`).

| claim | value | status |
|---|---|---|
| R_GLADE (registered kill number) | undefined: F+P not positive definite along (h, κ) on seed61000 and seed62000 | **INCONCLUSIVE** (registered rule), provisional |
| R_GLADE, outer-product-of-scores diagnostic (post hoc, not registered) | 2.73 (seed61000), 2.77 (seed62000); N = 139 registered row 6.4 | indicates population dominance; not a verdict |
| σ_h,cond GLADE+ today, full information channel | 0.050 (6.9 %); population-only identical; association increment negligible | provisional, mock-internal |
| σ_h, pointed spectroscopy of 20 events | 0.0037 (0.51 %), R = 1.006 | provisional, mock-internal |
| Toy: population-level α against a realised-catalogue numerator | −0.129 in h (median pull ≈ −2.7) at 4.8× and 9.6× pools; CORRECT closes | toy mechanism, not shown to be the repo's |
| μ frame in the mock | detector-frame μ_z = 10 M☉ for every event (C-31) | confirmed by reading |

Round 2: empty-catalogue control (named, first); expected Fisher on model-drawn data; a read of
the repo's α construction against the toy mechanism.

## Claim history

`CLAIMS.jsonl` (commission-compatible) is created by the first `/commission --research` run on
this thread; until then the table above is the claim record. Note the repo also maintains a
long-running append-only record at
`results/campaign51_20260728/realistic_20260729/gate_b_20260730/BIAS_HISTORY_LEDGER.md`
(row #387 is the m1 read), which predates this file and is not superseded by it.

## Last verification

**2026-09-21 — M65 independent verification pass (`VERIFY-R1.md`).** Fresh-context adversarial
verifier, dispatched before any adjudication draft existed. Verdict: the four m1 numbers
(2.73σ / 2.58σ / 4.39 % / 2.59 %) **all reproduce exactly** against the record; the
seal-before-result ordering is **evidenced by git** (threshold block byte-identical across all
four dossier commits, hash `c908790d…`, frozen ~11 h before the first array task); but the
"both cells fire" reading is **CONTESTED, not a fact**, and the underlying posterior data is
**absent from version control**.

## T-1 package hashes (mission M162, 2026-10-19; RATIFIED on card `m162-r1-t1-governance`, relayed 2026-10-20)

The T-1 governance package lives under
`results/campaign51_20260728/realistic_20260729/graph1_20260901/exec/r-sealed-mock/` and
`scripts/sealed_mock/` on branch `mission/M162-t1-governance-package`. It was cut from the work
branch at `387cf33f`.
- Status: **ratified** by the author on review card `m162-r1-t1-governance` (all six questions;
  rulings verbatim in `.planning/missions/M162-t1-governance-package/publish-round-r1/RATIFICATION.md`).
  The rule blocks below are now append-only: a change is a new dated erratum, never an edit.
- **No draw, no pool, no simulation and no cluster command has happened.**
- How to recompute: run `python scripts/sealed_mock/rule_block_hashes.py <file>`. Each value is
  the sha256 of the exact text between the block markers. After ratification, any edit inside a
  block makes its hash stop matching, and the draw script refuses a params block whose hash
  differs from the value below.

**Rule blocks of `ERRATUM_m2_R27_R28.md`:**

| block | binds | sha256 |
|---|---|---|
| E1-pool-identity | R28: pool of record mix200k_20260728, 707 files, list-md5 `75f4030d…` | `120dc00242710bacc651018df05195356e3826c3af113b82d228e60089241f68` |
| E2-precedence | R27(i): gates ⇒ rail wins (banked bound) ⇒ single band cell, else INTERMEDIATE | `5f6688ed0046d6c87bb7358cbfdef05a96c31600d967a981dfd5790adb04cdc9` |
| E3-sigma-treatment | R27(ii): ρ = σ_h/σ_exp; outside [0.8, 1.25] re-assign at σ_exp; a change ⇒ INTERMEDIATE (σ-sensitive) | `fe8822b9341fffc3611ce9504fab139712fb3301f0f8380f10bb1769ada28f6c` |
| E4-code-freeze | R24: tree `71acb98b0fd8a0f9d3aad9595eb9fc084cae0b6d`, HEAD == H_code strictly, dirty count 0 | `a974f3352abe956239f34f819bf0039b258b56331d50d6edc27e99607722b4c9` |
| E5-pool-option | P2 first (paired, P2-0 ≥ 95 %, 1e-3 gate), P1 fallback ≤ 250 GPU-h | `5b65b897eb0afd2544396756de558ccdf498202df0c8fd39986eec99367dcbd3` |
| E6-read-rule-gates | 55-node grid; whitelist; squeue/sacct only; two gate layers | `20d2f4b91814be242dc297e7c0c454a042ffc591426eca2ba95e630736169813` |
| E7-dated-default | 2026-12-15, Europe/Berlin; what counts as a verdict; no third extension | `75c8e307e64e8ba0e01cc2a3617346cac6d50d60e5332e0c130d7f78a944faf1` |
| E8-disposition | (m2) consequence rows, each a fresh RULE | `944a8ec2a0296598aedaaaf69c76bc2640c7e7503b49d822d23b12fc46c69283` |
| T1-SEAL-PARAMS | the block `draw_sealed_h.py` reads (`--params-sha256`) | `0df280258bc1523f1c5c91cb1fd11745e595843e438dd3175293908c23200715` |

**Companion files** (file sha256 and git blob at authoring; authoritative once committed):

| file | sha256 | git blob |
|---|---|---|
| `ERRATUM_m2_R27_R28.md` | `46ef3846086b7b0ca9c0b3ac761aa73ab8d9e057f88aa2b293768e2da87edb1b` | — |
| `POOL_OPTION_MEMO_m2.md` | `85e34bb1597dcbee354d02d3f5927fa2a1120f8fbdfc230450e959d8877887ca` | `78b97ecc` |
| `UNSEAL_CEREMONY_m2.md` | `012f13adb38af67df72f8b1f87ccb9a82cf88e948a3727eb917ec8a4a825e579` | `6b455a1e` |
| `PREREG_EXP-MTC-T1.md` | `e4458bb55ef5a377f9eaabdd62ed521d2d708216640dc9be7e84856c9fc3fbfe` | `9d26a44a` |
| `scripts/sealed_mock/draw_sealed_h.py` | `23729a186340678ccc31485656505be48493fbe78a95d585e919197c9c5eba50` | `bd74dd54` |
| `scripts/sealed_mock/rule_block_hashes.py` | `83fe78fea77690872145a3167769e1d1948419ef8241ce33173ad4575d6c0b32` | `55469936` |

**Unchanged pins that the package relies on:**
- the m1 dossier threshold block md5 `c908790d…` (M65 `VERIFY-R1.md` §4). M162 appended a pointer
  at the end of the dossier; the threshold block is untouched.
- `darksiren_emri/` tree `71acb98b…`, with dirty count 0 on this branch.

**Effect on "Active experiment" above:** Gate 2 (the R27 launch bar) is **cleared** by the
ratification of card `m162-r1-t1-governance`. Gate 1 (the cluster credential, M38) is unchanged. T-1 is due **2026-12-15**; that is
the dated default, and there is no third extension without a new ruling (the 2026-09-23 date in
kill criterion 3 is superseded by `ask-20261018-w223027afac` R2). m1 is banked **INTERMEDIATE**
(R25, `ask-20261018-w224256df6b`), which supersedes the "UNRESOLVED-AS-REGISTERED" claim row above.

**Ruling on kill criterion 1 (card `m162-r1-t1-governance` Q4):** a (m2) TRANSFER result, a
posterior closing at h_inj − 0.064, **passes** anti-tuning and **does not trigger** kill criterion 1.
The criterion's text above is the author's and is unchanged; this ruling fixes how the erratum's
E-8 TRANSFER row maps onto it. **Q5:** the read-only cluster reads R-1/R-2/R-3
(`POOL_OPTION_MEMO_m2.md` §5) are approved inside an M38 window; they are not yet run.
*Correction 2026-10-22 (R1c):* Q5's answer "Approve (M38 window)" also covers R-3 (the P2 pairing
seeds), because the question text named "R-1 … R-2 … R-3"; an earlier version of this line said R-3 was not named.

## Rank 1 pre-registration (mission M192, 2026-11-10)

`.planning/missions/M192/PREREGISTRATION_RANK1.md` — md5 `90dc4200f95f82c8a64b26f302f739c6` — committed before any number of
the information budget (item 2) or the line-of-sight toy (item 4) was computed (C-14). Never
edited after its commit; an amendment is a new dated file. Kill criterion (H-MTC-popdom): R_GLADE =
σ_h,marg / σ_h,cond in the GLADE+-today scenario at the registered priors; R_GLADE < 1.30 refutes.

## Rank 1 amendment A1 (mission M316, 2026-12-10)

`.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md` — md5 `d39098095ebd01544264b78eda6b8680` — committed before any number of the round-2 expected Fisher existed (C-14).
Amends the Rank-1 pre-registration (parent md5 `90dc4200f95f82c8a64b26f302f739c6`, unchanged):
R_GLADE is read from the expected Fisher F_exp (mean over K model-drawn sets of the outer product
of per-event scores), with the population and α integrated to z_max = 3.0, the comb divided by its
exact expectation, a registered κ-prior curve beside the headline (σ_κ = 0.5), and four verdict
words (ABOVE, BELOW, STRADDLES, UNDEFINED). Authority: the owner's answers of 2026-12-09 on card
`m192-rank1-read-2026-12-09` ("Approve with changes"; "Expected Fisher + joint likelihood"), read as
authorising the re-run, not approving the derivation. Every round-2 number is provisional (C-10).

**Rank-1 erratum (M316, 2026-12-10):** `docs/RANK1_ERRATUM_20261210.md` — md5 `f96d4101d044593eee6fdacceaa2163d` — E-1 § 1.5 identity corrected (holds with
the kink: F_hs + F_hκ = N ∂_h(∂_s + ∂_κ) ln α); E-2 comb normaliser text corrected to the code's
exact expectation; E-3 the N = 139 "positive definite, R = 6.4" claim withdrawn; E-4 the bin-misfit
inference withdrawn (misfit as a second cause of the round-1 verdict stays). No landed file edited.

## Active experiment: Rank 1, round 2 (mission M316, 2026-12-10)

**Registered under amendment A1** (md5 `d39098095ebd01544264b78eda6b8680`, above). **Result, provisional
(C-10): ABOVE — non-regular.** R_GLADE (GLADE+ today, FULL information channel, σ_κ = 0.5, expected
Fisher over 16 model-drawn sets, z_max = 3.0) = 3.18 ± 0.03 (seed61000), 3.23 ± 0.01 (seed62000);
σ_h,cond 0.039, σ_h,marg 0.124. Population dominance stands by the registered rule. The registered
regularity flag tripped (negative-Hessian R_H 2.79 vs R_OPG 3.18, gap 12.4 % > 10 %; post-hoc ≈ 2
bootstrap s.e., opposite sign on seed62000). The zero-mean-score check passes; the grid has
converged (6 × 10⁻⁸). κ curve: R 1.31 / 1.90 / 3.18 / 5.08 / 6.68 at σ_κ 0.125 / 0.25 / 0.5 / 1 / 2;
σ_κ* = 0.122. Pointed spectroscopy (20 hosts) σ_h 0.0022, R 1.001. Readout
`results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md`; note `docs/RANK1_NOTE_R2.md`; derivation
addendum presented / PENDING-AUTHOR (end card `m316-r2` Q1). Next: the joint-likelihood round, after
the owner names the likelihood; the empty-catalogue control (input source unruled).

**Rank 1 amendment A2 (M316, 2026-12-10):** `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A2_20261210.md` — md5 `e5dc9728fe5c4808d2cc743b95354d79` — committed before any number of the
regularity settle run. K = 128 sets per table (A1's seed sequence; sets 1–16 are A1's), GLADE+ FULL,
σ_κ = 0.5; g = (R_H − R_OPG)/R_OPG with a registered paired bootstrap s.e.; reading on seed61000:
regular / non-regular, confirmed / unsettled at K = 128. The A1 verdict rule and headline are untouched.

**A2 settle run (M316, 2026-12-10), provisional:** unsettled at K = 128. seed61000 g = (R_H −
R_OPG)/R_OPG = −0.079 ± 0.032; seed62000 −0.108 ± 0.035, which does not decide. The verdict reads
"ABOVE (provisional); regularity tripped at K = 16 (A1), unsettled at K = 128 (A2)". The headline is
unchanged (3.18 / 3.23). The K = 128 R_OPG is 3.08 ± 0.10 / 3.05 ± 0.15 (the K = 16 s.e. understated
the Monte Carlo error). Readout section "A2 settle run" in
`results/rank1_r2_20261210/EXPECTED_FISHER_READOUT.md`.

**Rank-1 approval booked (M320 item 0, 2026-12-10):** `docs/RANK1_APPROVAL_20261210.md` — md5 `6ba97581ae84e03f914ce380d1fdee24` — the owner's answer on card `m316-r2` Q1 (09:51, "Approve the amended derivation") approves the Rank-1 derivation as amended by A1 and erratum E-1…E-4; it lifts "provisional" from that derivation and the round-2 numbers as filed (A1 readout, A2 settle run; headline 3.18, Monte Carlo error about 0.28 at K = 16), not from round 1's numbers, the post-hoc file, any round-3 number or any vault row. Ledger row APPROVED of 2026-12-10 supersedes the two PENDING-AUTHOR rows.

**Rank 1 amendment A3 (M320, 2026-12-10):** `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md` — md5 `7062868143080e5aa99fc1b998f02bdd` — committed before any number of round 3's items 1 or 2. Item 1 (the gap's cause, one 90-min box): T0 zero-mean score at K = 128 (never decisive), T1 the σ_dL link (A2's 128 sets with distance-independent σ_dL; link / not the link / unresolved), T2 the numerics (steps halved on sets 1–32; stop / numerics / not the numerics); outcome letters P / L / N / S decide how item 2 runs. Item 2 (the Rank-1 model's own joint likelihood on the frozen table): headline R_post on seed61000 against a model band of single-table R_Lap; AGREES / DIFFERS / UNDEFINED. Parent, A1 and A2 unchanged. Every round-3 number provisional (C-10).

## Active experiment: Rank 1, round 3 (mission M320, 2026-12-10)

**Registered under amendment A3** (md5 `7062868143080e5aa99fc1b998f02bdd`, above); derivation addendum
A3 presented / PENDING-AUTHOR (end card `m320-r3` Q1). Every number provisional (C-10). Round 2's
derivation and numbers approved and booked (item 0, `docs/RANK1_APPROVAL_20261210.md`).
**Item 1, the gap's cause — outcome P.** T2 (steps halved) moves R_H by −0.1 %: not the numerics.
T1 (σ_dL drawn independently of distance) reads "unresolved" by the registered rule: the gap
vanishes (g −0.0002), but R itself falls from 3.1 to 1.00 (σ_h,cond 0.0008): the alteration changes
the information regime, so round 2's R ≈ 3 hinges on how σ_dL scales with d_L in the draws. T0
(zero mean score, never decisive) fails on A2's stored sets and passes on T1's.
**Item 2, the Rank-1 model's own joint likelihood on the seed61000 table — UNDEFINED.** The chain
did not converge within its 120-min limit (1,000 steps, τ_max 44; host load ≈ 10 on 4 cores; exact
C adopted after the interpolation check failed its threshold). From it: R_post 1.09 ± 0.03,
posterior h 0.377 ± 0.042; conditional h (population at the fiducials) 0.719 ± 0.038; MAP h 0.366,
s +0.82 (fiducial −0.43); R_Lap(table) 2.16 (non-Gaussian flag), below the model band
2.54–4.46 (2.5–97.5 % of R_Lap over 32 model-drawn sets; median 3.03; coverage 0.97; h_MAP 0.730 ± 0.061, s_MAP −0.42 ±
0.05 on the model's own sets). seed62000: R_Lap 2.28, MAP h 0.29. Noise seeds 192000–192007: R_Lap 2.03–2.33, h_MAP 0.365–0.367; population-only R_Lap 2.15. The table does not look like a
draw from the Rank-1 model (round 1's misfit, now as a candidate in the joint fit). Readout
`results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.md`; item 1 `results/rank1_r3_20261210/gap_cause/GAP_CAUSE.md`;
gate note `docs/RANK1_GATE_NOTE_20261215.md`. Next: the full-stack fit after T-1 (held page).

**Rank 1 amendment A4 (M329, registered 2026-12-13):** `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md` — md5 `1d84224a5a52ad8393bfedacce247e5d` — committed verbatim as approved on card `darksiren-a4-cluster-chain-2026-12-11` (2026-12-13 21:27 CET, "Approve A4"), before any job of the run it registers was submitted. Width variant A (a new grid width at the table's best fit, §4-A); open ruling (i): "Read within a stated tolerance — and only if we can explain why it mismatches."; §9 default (settled only at a check made by 600 minutes). Round 3's seed61000 headline chain, same seed, exact C, on bwUniCluster, `--wall_min 600`, fresh folder `results/rank1_a4_<YYYYMMDD>/`. Parent, A1, A2, A3 unchanged. Every number provisional (C-10).

## T-1, erratum 2 (mission M336, PENDING-AUTHOR), 2026-12-15

`results/campaign51_20260728/realistic_20260729/graph1_20260901/exec/r-sealed-mock/ERRATUM_m2_20261215.md` — file sha256
`6f0386d9a4bf376db61c1ebac7c0abf756cdd83793bee5d2e53a8edf83bbb79e`.
**PRESENTED — PENDING-AUTHOR:** it binds nothing until the author ratifies it on card `m336-r1`. It adds to
the ratified package of M162 above and edits none of it (the nine hashes there still recompute).
Recompute with `python scripts/sealed_mock/rule_block_hashes.py <file>`.

| block | proposes or records | sha256 |
|---|---|---|
| X1-criterion-3 | the author's words of 2026-12-15, quoted; with no date in X2, whether criterion 3 fired goes back to him | `bba4efbab5aa02219f1d721fd2ad83f34c844537297ca4c55e239234589ac024` |
| X2-deadline | verdict by 2027-01-31, launch by 2027-01-15: his answer "Verdict by 31 January" | `29a4db6cd742971487f5ad56c39bddd249655a5910b99364e4977684280e9989` |
| X3-cluster-route | cluster steps through a session the author opens on his laptop, beside the M38 window; draw and unseal stay his own | `a511d78a956559e650e023e144a47eaa85e6bcd402b738289a7d87181be32b41` |
| X4-workspace | `emri2` ends 2027-02-11 21:03:35, 2 extensions left; extend before about 2027-01-28 | `619eb0792962b70814e1da5da2673396f131da656e6ce16ec938465fd6e2fc26` |
| X5-instrument-table | the instrument check reads `run_20260902_graph1_headrebaseline_iiib` (md5 `8e6a2c18…`), not `run_20260827_headreadout_iiib` | `8e94c258b07a9d7305d8b11ce16c91339f34b8d94a1f07a1fa7f5376852ac9f1` |
| X6-launch-row-order | a pre-draw row and a post-draw row | `73d8842853a502fcedd9b27c29cc832bb29e2595e8d41786480e5113a26000d4` |
| X7-p2-pilot-and-place | P2 task 0 first as a pilot; P2 runs at the landed main commit with a READY pre-flight, then the checkout is restored | `5b64aec4cdb8bca1f69ad85221b9e7331133a1f61cf2ff5c36c882b7d971260b` |

**Kill criterion 3:** its dated default falls at the end of 2026-12-15; the author wrote that day that the research goes on (X1); he chose "Verdict by 31 January" (X2: 2027-01-31, launch by 2027-01-15); whether the criterion fired is his to say, by ratifying or rejecting X1.

Gate 1 (route): pending the author's ratification of X3.

## T-1, erratum 2 RATIFIED (mission M336), 2026-12-15

The author ratified `ERRATUM_m2_20261215.md` on card `m336-r1`, 2026-12-15 15:37 CET, with the answer
"Ratify the note". Question and answer verbatim: `.planning/missions/M336/RATIFICATION.md`. From then on the
file is append-only: a change is a new dated erratum, never an edit. This block supersedes the state
"PENDING-AUTHOR" of the block presented on 2026-12-15; that block is left as it was written.

File sha256 `6f0386d9a4bf376db61c1ebac7c0abf756cdd83793bee5d2e53a8edf83bbb79e`, unchanged since it was presented.

| block | sha256 |
|---|---|
| X1-criterion-3 | `bba4efbab5aa02219f1d721fd2ad83f34c844537297ca4c55e239234589ac024` |
| X2-deadline | `29a4db6cd742971487f5ad56c39bddd249655a5910b99364e4977684280e9989` |
| X3-cluster-route | `a511d78a956559e650e023e144a47eaa85e6bcd402b738289a7d87181be32b41` |
| X4-workspace | `619eb0792962b70814e1da5da2673396f131da656e6ce16ec938465fd6e2fc26` |
| X5-instrument-table | `8e94c258b07a9d7305d8b11ce16c91339f34b8d94a1f07a1fa7f5376852ac9f1` |
| X6-launch-row-order | `73d8842853a502fcedd9b27c29cc832bb29e2595e8d41786480e5113a26000d4` |
| X7-p2-pilot-and-place | `5b64aec4cdb8bca1f69ad85221b9e7331133a1f61cf2ff5c36c882b7d971260b` |

**Kill criterion 3:** X1, "these words together with that answer are the new author ruling that E-7 asks for a third extension, and criterion 3's date becomes X2's"; X2, "Verdict deadline: 2027-01-31, end of day Europe/Berlin", "Launch by: 2027-01-15".

Gate 1 (route): X3 ratified on card `m336-r1`, 2026-12-15 15:37 CET.

## T-1, pairing note (mission M337), 2026-12-15

`results/campaign51_20260728/realistic_20260729/graph1_20260901/exec/r-sealed-mock/ERRATUM_m2_20261215_pairing.md` — file sha256
`8238a874f8e361da012da503b085ca15608631aa80785a0e422c08b5d1e4bb2d`.
**RULED** by the author on card `darksiren-pairing-check-rule-2026-12-15`, 2026-12-15 19:42 CET, with the answer
"Compare the shared columns". It replaces only the column list of E-5's gate P2-0 and edits no file; E-5's
hash above and the seven hashes of erratum 2 still recompute. Recompute with
`python scripts/sealed_mock/rule_block_hashes.py <file>`.

| block | records | sha256 |
|---|---|---|
| X8-p2-pairing-columns | his question and answer; P2-0 compares every column both files of a task have, except `h_inj`, `luminosity_distance`, `SNR` and `code_rev`; a column on one side only is listed, not compared | `beb55211847bb9809152aac273e0e25243d6125f44bc93fb003c699b8a155b4c` |

The note's section "Implementation notes" (outside the block, not hashed) is ORCHESTRATOR-DERIVED, not rule text. The gate `scripts/sealed_mock/p2_pairing_gate.py` applies the block from this mission's next commit.

**Rank 3, round 1 (M342, registered 2026-12-16):** `.planning/missions/M342/PREREGISTRATION_RANK3_20261216.md` — md5 `e27fe6e19fa898806fbc3ca052d141a7` — commit `3d8a4b7c`, before any number of the round. Golden events: what 20 well-placed hosts buy in H₀ precision with the population free (expected Fisher), and whether they bring the seed61000 table's h back to 0.73 (the joint fit of D3). It cites the Rank-1 parent and A1–A4, all unchanged. Every number provisional until the derivation addendum D5 is approved (C-10).

## Active experiment: Rank 3, round 1 — golden events (mission M342, 2026-12-16)

Every number is provisional until the owner approves D5 (`docs/derivations/rank1_information_budget_ADDENDUM_A5_20261216.md`, card `m342-r1`) and mock-internal. Registration: `.planning/missions/M342/PREREGISTRATION_RANK3_20261216.md`. Read-out: `results/rank3_r1_20261216/GOLDEN_READOUT.md`.

- **Precision word: BUYS PRECISION.** 20 golden hosts on GLADE+ today: σ_h,cond 0.00231, σ_h,marg 0.00231 (0.32 % of H₀), R 1.0016 (expected Fisher, 64 sets). Frozen seed61000 table: σ_h,marg 0.0037 (0.51 %). Five hosts already give R 1.01.
- **Calibration word: UNDEFINED**, by one registered rule: the grid check fails on the doubled grid too, at h = 0.5 and 1.0, where 12–16 of the 20 golden events sit at `per_event_lnnum`'s 1e-300 floor. At h = 0.73 the grids agree to 5e-6 nat.
- **What the fit gave on seed61000, beside the word:** h_MAP 0.7264 ± 0.0037 (Laplace marginal s.d.), P −0.97 and P_LR −0.97 from the truth 0.73. Dark events alone gave 0.366 (round 3) and 0.376 ± 0.042 (M329). Band over 32 model sets: P −1.07 to +2.03, none beyond 3.
- **The population misfit stays:** s is +0.77 on seed61000 (fiducial −0.43) and sits on its prior bound, +1.07, on seed62000. The golden hosts fix h; they do not make the table look like the model.
- **Open:** whether the grid check should be asked where the posterior has weight (a [RULE] for the owner).

**Rank 3, amendment A1 (written by M344, 2026-12-16):** `.planning/missions/M342/PREREGISTRATION_RANK3_AMENDMENT_A1_20261216.md` — md5 `270524de9baa33cc6ec753e86a7fa51c`. The owner's answer of 2026-12-16 15:25:40, "Within ± 10 s.d. of the fit": with golden hosts, the registered grid check is asked around the fit. M342's calibration word stays "undefined"; later rounds with golden hosts get a defined word. Parent unchanged (md5 `e27fe6e19fa898806fbc3ca052d141a7`).

**Misfit diagnosis, round 1 (M344, registered 2026-12-16):** `.planning/missions/M344/PREREGISTRATION_MISFIT_20261216.md` — md5 `8014d37f02bc98e2e2088800a49d9697` — commit `ded4ea44`, before any number of the round. Four candidate causes of the dark-event misfit (mass law, redshift law, detection model, the simulation's draw), one separating computation each. Every number provisional until the derivation addendum D6 is approved (C-10).

## Active experiment: misfit diagnosis, round 1 (mission M344, 2026-12-16)

Every number is provisional until the owner approves D6 (`docs/derivations/rank1_information_budget_ADDENDUM_A6_20261216.md`, card `m344-r1`) and mock-internal. Registration: `.planning/missions/M344/PREREGISTRATION_MISFIT_20261216.md`. Read-out: `results/misfit_r1_20261216/MISFIT_READOUT.md`.

- **Registered word: POPULATION LAW IN PART; the rest: THE DRAW — on both tables. Do not read it as the cause.** The round tested `Model1CrossCheck.emri_distribution`; the frozen tables were drawn by `dark_siren_injection.draw_mixture_hosts` (commit `03cfe80`). This was found in the start checks and written into the registration before any number.
- **Reproduction:** the dark fit on seed61000 gives h 0.3658 ± 0.0358 again; the control holds.
- **Variants:** with the whole tabulated law, its mass law or its redshift law, h runs past the truth to the prior bound 1.23 on both tables.
- **Predictive checks:** redshift, source mass and the detection model are each outside all 32 model-drawn sets. Source mass is the worst (KS 0.31 against 0.037).
- **Candidate, not registered:** with the law the tables were drawn from in the likelihood, h still runs to the bound, and the fitted detection predicts sources lighter than the table holds. That points to the detection model.
- **Open:** a round that uses the production detection probability (C-25 pool) and the `draw_mixture_hosts` law (a [RULE] for the owner).

## The note for an outside reader (mission M409, 2026-12-22)

`paper/rank1_note/NOTE.md`, built from `claims.json` by `build.py`; the test `darksiren_emri_test/rank1_note/` turns red when a number, a result file or an approval line moves. No new number was computed. Registration of what may be said: `.planning/missions/M409/REGISTRATION_RANK1_NOTE_20261222.md`; both attacks and their answers beside it.

- **What it says:** inside the Rank-1 model, freeing the population widens the error on h by 3.18 (Monte Carlo error about 0.28), a curve in the rate-evolution prior; on the first page, that the model fitted to the simulated events gives h = 0.376 ± 0.042 where the truth is 0.73.
- **What the derivation read added:** the statement in addendum A1 that the tie between distance error and distance is "second-order" is asserted, not derived; cutting the tie takes the factor from 3.08 to 1.000 (`results/rank1_r3_20261210/gap_cause/GAP_CAUSE.md`). Reported to the owner, not repaired.
- **Open:** who reads it first; the cause of the misfit; how the factor depends on the scaling of distance errors.
