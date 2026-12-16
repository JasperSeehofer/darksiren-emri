"""Rank 3, round 1: the read-out and the two words (mission M342). Reads chunk files only.

Rules: `.planning/missions/M342/PREREGISTRATION_RANK3_20261216.md` section 1 (precision word,
calibration word, first match wins). Every number is provisional until the owner approves D5.

usage: python -m analysis.rank1.golden_readout --dir results/rank3_r1_20261216
"""

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np

from analysis.rank1 import golden as g

MARG_LINE, R_LINE, PULL_LINE, BAND_SHARE = 0.022, 1.30, 3.0, 0.05


def precision_word(reproduced: bool, marg: float, R: float) -> str:
    if not reproduced:
        return "UNDEFINED"
    return "DOES NOT BUY" if marg > MARG_LINE or R >= R_LINE else "BUYS PRECISION"


def calibration_word(c: dict[str, Any]) -> tuple[str, list[str]]:
    """The word and the registered reasons that made it UNDEFINED."""
    if not c.get("laplace_present", True):
        return "UNDEFINED", ["a stop line fired before the seed61000 Laplace"]
    P, L = abs(c["P"]), abs(c["P_LR"])
    why = [
        text
        for hit, text in (
            (not c["grid_ok"], "the grid check fails on the doubled grid too"),
            (not c["bit_ok"], "the golden C bit-check misses"),
            (not c["map_success"], "a MAP start ended with success false"),
            (c["map_at_bound"], "a MAP start ended at a bound"),
            (not c["map_agree"], "the three starts disagree in h"),
            (not c["posdef"], "the Laplace matrix is not positive definite"),
            ((P > PULL_LINE) != (L > PULL_LINE), "|P| and |P_LR| fall on different sides of 3"),
            (c["band_share"] > BAND_SHARE, "more than 5 % of the band sets have |P| > 3"),
        )
        if hit
    ]
    if why:
        return "UNDEFINED", why
    if P > PULL_LINE and L > PULL_LINE:
        return "NOT CALIBRATED ON THIS TABLE", []
    return "CALIBRATED ON THIS TABLE", []


def band_stats(sets: list[dict[str, Any]]) -> dict[str, Any]:
    """Band of R_Lap and P; a set without a positive definite Laplace matrix counts as |P| > 3."""
    P = np.array([s["laplace"]["pull"] for s in sets], dtype=float)
    R = np.array([s["laplace"]["R_Lap"] for s in sets], dtype=float)
    h = np.array([s["map"]["theta"][0] for s in sets])
    ok = np.isfinite(P)
    out = {
        "n": len(sets),
        "share_P_gt_3": float(np.mean(~ok | (np.abs(np.where(ok, P, 0.0)) > PULL_LINE))),
        "n_not_posdef": int(np.sum(~ok)),
        "n_starts_disagree": int(sum(not s["map"]["agree"] for s in sets)),
        "n_success_false": int(sum(not s["map"]["all_success"] for s in sets)),
        "h_map_mean": float(h.mean()),
        "h_map_sd": float(h.std(ddof=1)),
        "P_mean": float(P[ok].mean()),
        "P_sd": float(P[ok].std(ddof=1)),
        "P_min": float(P[ok].min()),
        "P_max": float(P[ok].max()),
    }
    out["P_band"] = np.percentile(P[ok], [2.5, 50, 97.5]).tolist()
    out["R_band"] = np.percentile(R[np.isfinite(R)], [2.5, 50, 97.5]).tolist()
    return out


def combined_sd(h1: float, s1: float, h2: float, s2: float) -> float:
    return float((h1 - h2) / np.hypot(s1, s2))


def collect(d: Path) -> dict[str, Any]:
    def get(name: str) -> dict[str, Any] | None:
        return g.load(d / name) if (d / name / "result.json").exists() else None

    res: dict[str, Any] = {
        n: get(n) for n in ("reproduce", "overlap", "bitcheck", "gridcheck", "probe", "profile")
    }
    res["fisher"] = {
        base: {n: get(f"fisher_{base}_N{n}") for n in g.N_CURVE} for base in ("glade", "lsst")
    }
    res["frozen"] = {
        k: {n: get(f"frozen_{k}_N{n}") for n in g.N_CURVE}
        for k in ("seed61000_glade", "seed61000_lsst", "seed62000_glade")
    }
    for k in ("seed61000", "seed62000", "golden_only"):
        res[f"laplace_{k}"] = get(f"laplace_{k}")
    res["band_sets"] = [s for s in (get(f"band_{k:02d}") for k in range(32)) if s]
    return res


def judge(r: dict[str, Any]) -> dict[str, Any]:
    head = r["fisher"]["glade"][20]["K64"]
    rep = bool(r["reproduce"]["ok"] and r["fisher"]["lsst"][20]["ok"])
    out: dict[str, Any] = {"precision_word": precision_word(rep, head["marg"], head["R"])}
    lap = r["laplace_seed61000"]
    if lap is None or r["profile"] is None:
        out["calibration_word"], out["why"] = calibration_word({"laplace_present": False})
        return out
    out["band"] = band_stats(r["band_sets"])
    mp = lap["map"]
    out["calibration_word"], out["why"] = calibration_word(
        {
            "grid_ok": r["gridcheck"]["std_ok"] or r["gridcheck"]["doubled_ok"],
            "bit_ok": r["bitcheck"]["ok"],
            "map_success": mp["all_success"],
            "map_at_bound": mp["any_at_bound"],
            "map_agree": mp["agree"],
            "posdef": lap["laplace"]["min_eig"] > 0 and np.isfinite(lap["laplace"]["R_Lap"]),
            "P": lap["laplace"]["pull"],
            "P_LR": r["profile"]["P_LR"],
            "band_share": out["band"]["share_P_gt_3"],
        }
    )
    h, s = mp["theta"][0], lap["laplace"]["sd_marg"]
    out["vs_round3_dark_only_MAP"] = combined_sd(h, s, 0.36592073310268197, 0.036)
    out["vs_M329_chain"] = combined_sd(h, s, 0.3759, 0.04211)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    args = ap.parse_args(argv)
    r = collect(args.dir)
    v = judge(r)
    slim = {k: x for k, x in r.items() if k != "band_sets"}
    for cells in slim["fisher"].values():
        for c in cells.values():
            if c:
                c.pop("F_sets", None)
    out = args.dir / "GOLDEN_READOUT.json"
    out.write_text(json.dumps({"verdict": v, **slim}, indent=2, default=float))
    print(json.dumps(v, indent=2, default=float))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
