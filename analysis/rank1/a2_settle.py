"""Rank-1 round 2, amendment A2: the regularity settle run (mission M316).

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A2_20261210.md`: K = 128
model-drawn sets per table with A1's generator and seed sequence (sets 1-16 are A1's), GLADE+ today,
FULL information channel, sigma_kappa = 0.5; g = (R_H - R_OPG)/R_OPG with a paired bootstrap s.e.
(1,000 resamples, seed 192400); the reading on seed61000. Every number is provisional (C-10).

Imports round 1's budget.py and round 2's expected_fisher.py unchanged; nothing under
darksiren_emri/ changes (R24, C-26).

usage:
  python -m analysis.rank1.a2_settle run --table seed61000 --out results/rank1_r2_20261210/a2_settle/run_seed61000
  python -m analysis.rank1.a2_settle report --dir results/rank1_r2_20261210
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
from analysis.rank1.expected_fisher_readout import sig

Arr = npt.NDArray[np.float64]

K_A2 = 128
K_A1 = 16
TOL = 0.10
N_BOOT = 1000
CHANNEL = "GLADE+ today"


def opg_sets(scores: Arr) -> Arr:
    """(K, N, 6) per-event scores -> (K, 5, 5) per-set OPG (budget.fisher_opg), P5 block."""
    return np.stack([b.fisher_opg(s, np.zeros(s.shape[1]))[:5, :5] for s in scores])


def corr_hk(F: Arr) -> float:
    return float(F[0, 1] / np.sqrt(F[0, 0] * F[1, 1]))


def gap(Fo: Arr, Fh: Arr) -> tuple[float, float, float]:
    """(R_OPG, R_H, g) from mean matrices, sigma_kappa = 0.5 (A1 priors)."""
    ro = sig(Fo)["R"]
    rh = sig(Fh)["R"]
    return ro, rh, (rh - ro) / ro


def boot_se_g(Fo_k: Arr, Fh_k: Arr, seed: int = ef.SEED_BOOT, n_boot: int = N_BOOT) -> float:
    """Paired bootstrap over sets (A2 item 3): s.e. of g, both R on the same resample."""
    rng = np.random.default_rng(seed)
    K = len(Fo_k)
    vals = []
    for _ in range(n_boot):
        i = rng.integers(0, K, K)
        vals.append(gap(Fo_k[i].mean(axis=0), Fh_k[i].mean(axis=0))[2])
    return float(np.nanstd(vals))


def boot_se_R(Fo_k: Arr, seed: int = ef.SEED_BOOT, n_boot: int = N_BOOT) -> float:
    """Bootstrap over sets (one generator, seed 192400): s.e. of R_OPG (consistency row only)."""
    rng = np.random.default_rng(seed)
    K = len(Fo_k)
    return float(
        np.nanstd([sig(Fo_k[rng.integers(0, K, K)].mean(axis=0))["R"] for _ in range(n_boot)])
    )


def outcome(g: float, se: float) -> str:
    """A2 item 4: the three registered outcomes."""
    if abs(g) + 2 * se <= TOL:
        return "regular at K = 128"
    if abs(g) - 2 * se > TOL:
        return "non-regular, confirmed at K = 128"
    return "unsettled at K = 128"


def row(Fo_k: Arr, Fh_k: Arr) -> dict[str, Any]:
    Fo, Fh = Fo_k.mean(axis=0), Fh_k.mean(axis=0)
    ro, rh, g = gap(Fo, Fh)
    return {
        "K": int(len(Fo_k)),
        "R_OPG": ro,
        "R_H": rh,
        "g": g,
        "g_se": boot_se_g(Fo_k, Fh_k),
        "corr_hk_OPG": corr_hk(Fo),
        "corr_hk_H": corr_hk(Fh),
        "R_OPG_se": boot_se_R(Fo_k),
    }


# --------------------------------------------------------------------------- commands
def cmd_run(args: argparse.Namespace) -> int:
    ef.assert_clean(args.repo)
    args.out.mkdir(parents=True, exist_ok=True)
    cal = ef.calibrate(args.repo, args.table)
    seeds = [ef.SEED_BLOCK[args.table] + k for k in range(K_A2)]
    meta = ef.write_meta(
        args.out,
        args.repo,
        {
            "registration_A2": ".planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A2_20261210.md",
            "module_files_a2": __file__,
            "table": args.table,
            "seeds": seeds,
            "K": K_A2,
            "channels": [CHANNEL],
            **ef.calib_dict(cal),
        },
    )
    sets = []
    t0 = time.time()
    for k, sd in enumerate(seeds):
        sets.append(ef.run_set(cal, sd, cal.n_table, [CHANNEL]))
        if (k + 1) % 16 == 0:
            print(f"[a2 {args.table}] {k + 1}/{K_A2} sets, {time.time() - t0:.0f} s", flush=True)
    ef.save_sets(args.out / "sets.npz", sets, [CHANNEL])
    meta["wall_s"] = time.time() - t0
    meta["ru_maxrss_kb"] = ef.mem_guard("a2 run end")
    (args.out / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=float))
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    d: Path = args.dir
    res: dict[str, Any] = {"tables": {}}
    for t in ("seed61000", "seed62000"):
        a2 = np.load(d / "a2_settle" / f"run_{t}" / "sets.npz")
        a1 = np.load(d / f"run_{t}" / "sets.npz")
        a1_ch = json.loads((d / f"run_{t}" / "run_metadata.json").read_text())["channels"]
        j = a1_ch.index(CHANNEL)
        same = bool(
            np.array_equal(a2["scores_0"][:K_A1], a1[f"scores_{j}"])
            and np.array_equal(a2["FH_0"][:K_A1], a1[f"FH_{j}"])
        )
        Fo_k = opg_sets(a2["scores_0"])
        Fh_k = a2["FH_0"]
        res["tables"][t] = {
            "sets_1_16_identical_to_A1": same,
            "K16": row(Fo_k[:K_A1], Fh_k[:K_A1]),
            "K128": row(Fo_k, Fh_k),
        }
    r = res["tables"]["seed61000"]["K128"]
    res["outcome"] = outcome(r["g"], r["g_se"])
    res["defect"] = not all(v["sets_1_16_identical_to_A1"] for v in res["tables"].values())
    out = d / "a2_settle"
    (out / "A2_SETTLE.json").write_text(json.dumps(res, indent=2, default=float))
    lines = [
        f"Outcome (A2, decided on seed61000 at K = 128): **{res['outcome']}**"
        + (" — DEFECT: sets 1–16 do not reproduce A1" if res["defect"] else "")
        + ".\n",
        "| table | K | R_OPG | R_H | g | s.e.(g) | corr(h,κ) OPG | corr(h,κ) H | sets 1–16 = A1 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for t, v in res["tables"].items():
        for k in ("K16", "K128"):
            x = v[k]
            lines.append(
                f"| {t} | {x['K']} | {x['R_OPG']:.3f} | {x['R_H']:.3f} | {x['g']:+.4f} | "
                f"{x['g_se']:.4f} | {x['corr_hk_OPG']:+.4f} | {x['corr_hk_H']:+.4f} | "
                f"{v['sets_1_16_identical_to_A1']} |"
            )
    (out / "A2_SETTLE.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("--table", choices=list(ef.SEED_BLOCK), required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--repo", type=Path, default=Path("."))
    q = sub.add_parser("report")
    q.add_argument("--dir", type=Path, required=True)
    args = ap.parse_args(argv)
    return cmd_run(args) if args.cmd == "run" else cmd_report(args)


if __name__ == "__main__":
    raise SystemExit(main())
