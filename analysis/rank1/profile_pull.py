"""Rank 3, round 1: the profile pull P_LR at h = 0.73 (mission M342, addendum D5 section 2).

P_LR = sign(h_MAP - 0.73) sqrt(2 Delta), Delta the drop of the landed ``joint_likelihood.lnpost``
from the MAP to its maximum over (kappa, s, a, sig_rel) with h held at 0.73 (one 4-D Powell from the
MAP). Provisional until the owner approves D5. Nothing under darksiren_emri/ changes (C-26).

usage: python -m analysis.rank1.profile_pull --table seed61000 --laplace DIR --out DIR
"""

import argparse
import time
from pathlib import Path
from typing import Any

import numpy as np
from scipy.optimize import minimize

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import golden as g
from analysis.rank1 import joint_likelihood as jl


def p_lr(h_map: float, lnpost_map: float, lnpost_prof: float, h0: float = b.FID["h"]) -> float:
    """Signed root of twice the drop; a negative drop (profile above the MAP) reads as 0."""
    return float(np.sign(h_map - h0) * np.sqrt(2 * max(lnpost_map - lnpost_prof, 0.0)))


def profile_fit(D: jl.Data, theta_map: g.Arr, h0: float = b.FID["h"]) -> dict[str, Any]:
    """Maximum of lnpost over the four nuisances with h held at h0, from the MAP's nuisances."""
    f0, w = jl.fid_vec(), jl.W

    def theta(x: g.Arr) -> g.Arr:
        return np.concatenate([[h0], f0[1:] + w[1:] * x])

    def obj(x: g.Arr) -> float:
        v = jl.lnpost(theta(x), D)
        return -v if np.isfinite(v) else 1e30

    n0 = D.n_eval
    r = minimize(
        obj,
        (theta_map[1:] - f0[1:]) / w[1:],
        method="Powell",
        bounds=g.scaled_bounds()[1:],
        options={"xtol": jl.XTOL, "ftol": jl.FTOL, "maxfev": jl.MAXFEV},
    )
    th = theta(r.x)
    return {
        "theta": th.tolist(),
        "lnpost": float(-r.fun),
        "success": bool(r.success),
        "at_bound": g.at_bound(th),
        "n_eval": D.n_eval - n0,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--repo", type=Path, default=Path("."))
    ap.add_argument("--table", choices=list(b.TABLES), default="seed61000")
    ap.add_argument("--laplace", type=Path, required=True, help="the chunk holding the MAP")
    ap.add_argument("--grid", type=int, choices=[1, 2], default=1)
    args = ap.parse_args(argv)
    if (args.out / "result.json").exists():
        print(f"skip: {args.out}/result.json present")
        return 0
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    mp = g.load(args.laplace)["map"]
    D = g.table_data(args.repo, args.table, g.N_GOLDEN)
    g.set_grid(D, args.grid)
    res = profile_fit(D, np.array(mp["theta"]))
    res["h_map"], res["lnpost_map"] = mp["theta"][0], mp["lnpost"]
    res["P_LR"] = p_lr(mp["theta"][0], mp["lnpost"], res["lnpost"])
    res["profile_above_map"] = res["lnpost"] > mp["lnpost"]
    g.finish(args, res, t0, {"args": {k: str(v) for k, v in vars(args).items()}})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
