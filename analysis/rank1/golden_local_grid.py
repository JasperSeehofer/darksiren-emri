"""Rank 3, round 1: where the grid check fails (mission M342). NOT registered, never decides.

Written after the registered grid check failed at h = 0.5 and 1.0. It repeats the comparison of the
three grids on the seed61000 table at the MAP's nuisances and h = h_MAP + j sigma_h, and counts the
golden events at the 1e-300 floor of ``budget.per_event_lnnum``.

usage: python -m analysis.rank1.golden_local_grid --laplace DIR --out DIR
"""

import argparse
import time
from pathlib import Path

import numpy as np

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import golden as g
from analysis.rank1 import joint_likelihood as jl

J = [-60, -40, -20, -10, -5, -3, -1, 0, 1, 3, 5, 10, 20, 40, 60]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--repo", type=Path, default=Path("."))
    ap.add_argument("--laplace", type=Path, required=True)
    args = ap.parse_args(argv)
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    src = g.load(args.laplace)
    th0, sd = np.array(src["map"]["theta"]), src["laplace"]["sd_marg"]
    D = g.table_data(args.repo, "seed61000", g.N_GOLDEN)
    assert D.fld is not None
    rows = []
    for j in J:
        th = th0.copy()
        th[0] += j * sd
        row = {"j_sigma": j, "h": float(th[0])}
        for f in (1, 2, 4):
            g.set_grid(D, f)
            zg = jl.data_grid(D.dhat, D.ev.sig_dL, float(th[0]), D.cal.zmax, D.nz, D.width)
            C = D.contrast(zg, float(th[0]))
            lnn = b.per_event_lnnum(jl.par_of(th), D.model(), zg, C, D.fld.spec, D.dhat)
            row[f"lnL_{f}"] = jl.lnlike(th, D)
            row[f"at_floor_{f}"] = int(np.sum(lnn[D.fld.spec] <= np.log(1e-300) + 1e-9))
        row["d_std"] = row["lnL_2"] - row["lnL_1"]
        row["d_doubled"] = row["lnL_4"] - row["lnL_2"]
        rows.append(row)
        print(row, flush=True)
    g.finish(args, {"rows": rows, "registered": False}, t0, {"args": str(vars(args))})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
