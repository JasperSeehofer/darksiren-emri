"""Rank-1 amendment A4, width variant A: the conditional s.d. of h at the table's best fit (M329).

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md` §4-A.
Derivation: `docs/derivations/rank1_information_budget_ADDENDUM_A4_20261213.md` (D4; C-10:
presented / PENDING-AUTHOR; every number is provisional).

``cond_sd_at`` is the landed ``joint_likelihood.cond_sd`` (A3 §6 "Conditional s.d.") with the
fixed point of the four nuisances as an argument instead of the fiducials: 401 nodes uniform over
[0.23, 1.23], trapezoid-normalised; then 401 nodes over mean +- 8 s.d. clipped to the support,
whose s.d. is the value used; the first grid's mass within 0.02 of either edge is reported. With
the fixed point at the fiducials it is the landed function, bit for bit (D4 § 3 (a)).

Imports joint_likelihood.py, budget.py and expected_fisher.py unchanged; nothing under
darksiren_emri/ changes (R24, C-26).

usage (from the repo root, brain host, under the host rules; one process):
  python -m analysis.rank1.a4_best_fit_width --pre_chain <A4 folder>/joint/headline_seed61000/pre_chain.json --out <A4 folder>/factor
"""

import argparse
import json
import time
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import joint_likelihood as jl

Arr = npt.NDArray[np.float64]

A4_FILE = ".planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md"
D4_FILE = "docs/derivations/rank1_information_budget_ADDENDUM_A4_20261213.md"
# Round 3's registered conditional s.d. (nuisances at the fiducials), headline.json cond.sd,
# md5 55a6337d34544e1e39e2574af13aecd3 (A4 §4-A "Its own check").
R3_COND_SD = 0.03838280800741192


def cond_sd_at(D: Any, theta_fix: Arr, n: int = jl.N_COND) -> dict[str, Any]:
    """Conditional s.d. of h with (kappa, s, a, sig_rel) held at theta_fix[1:], flat prior in h on
    [0.23, 1.23]. Same arithmetic as ``joint_likelihood.cond_sd``; theta_fix[0] is not used."""
    f0 = np.asarray(theta_fix, dtype=float)

    def grid_sd(hg: Arr) -> tuple[float, float, Arr]:
        ll = np.array([jl.lnlike(np.concatenate([[h], f0[1:]]), D) for h in hg])
        p = np.exp(ll - ll.max())
        p /= np.trapezoid(p, hg)
        mu = float(np.trapezoid(hg * p, hg))
        sd = float(np.sqrt(np.trapezoid((hg - mu) ** 2 * p, hg)))
        return mu, sd, p

    hg = np.linspace(jl.H_LO, jl.H_HI, n)
    mu, sd, p = grid_sd(hg)
    edge_mass = float(
        np.trapezoid(np.where((hg < jl.H_LO + jl.EDGE) | (hg > jl.H_HI - jl.EDGE), p, 0.0), hg)
    )
    out: dict[str, Any] = {"mean": mu, "sd": sd, "edge_mass": edge_mass, "refined": False}
    hg2 = np.linspace(max(jl.H_LO, mu - 8 * sd), min(jl.H_HI, mu + 8 * sd), n)
    mu2, sd2, _ = grid_sd(hg2)
    out.update({"mean_coarse": mu, "sd_coarse": sd, "mean": mu2, "sd": sd2, "refined": True})
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pre_chain", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--repo", type=Path, default=Path("."))
    args = ap.parse_args(argv)
    ef.assert_clean(args.repo)
    if args.out.exists() and any(args.out.iterdir()):
        raise SystemExit(f"STOP: {args.out} exists and is not empty (A4 §5: a fresh folder only)")
    args.out.mkdir(parents=True, exist_ok=True)
    pre = json.loads(args.pre_chain.read_text())
    theta_hat = np.array(pre["map"]["theta"], dtype=float)
    meta = ef.write_meta(
        args.out,
        args.repo,
        {
            "registration_A4": A4_FILE,
            "derivation_D4": D4_FILE,
            "pre_chain": str(args.pre_chain),
            "pre_chain_md5": b.md5(args.pre_chain),
            "theta_hat": theta_hat.tolist(),
            "table": "seed61000",
            "noise_seed": jl.SEED_NOISE,
            "exact_C": True,
        },
    )
    t0 = time.time()
    D = jl.table_data(args.repo, "seed61000", jl.SEED_NOISE)
    D.exact_C = True
    res: dict[str, Any] = {"theta_hat": theta_hat.tolist()}
    # the check first (A4 §4-A): fixed point at the fiducials reproduces round 3's value
    chk = cond_sd_at(D, jl.fid_vec())
    res["check_fiducials"] = {
        **chk,
        "registered": R3_COND_SD,
        "bit_identical": bool(chk["sd"] == R3_COND_SD),
        "wall_s": time.time() - t0,
    }
    print(f"check at the fiducials: sd {chk['sd']!r} vs {R3_COND_SD!r}", flush=True)
    t1 = time.time()
    res["best_fit"] = {**cond_sd_at(D, theta_hat), "wall_s": time.time() - t1}
    res["n_eval"] = D.n_eval
    meta["ru_maxrss_kb"] = ef.mem_guard("end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    (args.out / "best_fit_width.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"sigma_A4 {res['best_fit']['sd']!r} at theta_hat {theta_hat.tolist()}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
