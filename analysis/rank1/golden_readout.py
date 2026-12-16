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

NAMES = [
    "reproduce",
    "overlap",
    "bitcheck",
    "gridcheck",
    "probe",
    "probe_doubled",
    "profile",
    "local_grid",
]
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

    res: dict[str, Any] = {n: get(n) for n in NAMES}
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
    cal = {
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
    out["calibration_word"], out["why"] = calibration_word(cal)
    out["other_rules_only"], _ = calibration_word({**cal, "grid_ok": True})
    h, s = mp["theta"][0], lap["laplace"]["sd_marg"]
    out["vs_round3_dark_only_MAP"] = combined_sd(h, s, 0.36592073310268197, 0.036)
    out["vs_M329_chain"] = combined_sd(h, s, 0.3759, 0.04211)
    return out


def _pm(se: dict[str, float] | None, key: str, digits: int) -> str:
    return f" ± {se[key]:.{digits}f}" if se else ""


def _curve(cells: dict[int, Any], key: str) -> list[str]:
    rows = ["| N | σ_h,cond | σ_h,marg | σ_h,marg in % of H₀ | R |", "|---|---|---|---|---|"]
    for n, c in cells.items():
        if c is None:
            rows.append(f"| {n} | not run | | | |")
            continue
        x, se = c[key], c.get("boot_se")
        if not np.isfinite(x["marg"]):
            rows.append(f"| {n} | {x['cond']:.4f} | not defined | | not defined |")
            continue
        rows.append(
            f"| {n} | {x['cond']:.5f}{_pm(se, 'cond', 5)} | {x['marg']:.5f}{_pm(se, 'marg', 5)} "
            f"| {100 * x['marg'] / 0.73:.2f} | {x['R']:.4f}{_pm(se, 'R', 4)} |"
        )
    return rows


def _flags(mp: dict[str, Any]) -> str:
    """Starts' state: h spread against 0.1 sigma_h,cond(20) of the frozen seed61000 table."""
    out = "agree" if mp["agree"] else f"disagree (h spread {mp['h_spread']:.1e})"
    return out + (", one or more at a prior bound" if mp["any_at_bound"] else "")


def _fit_row(name: str, c: dict[str, Any] | None) -> str:
    if c is None:
        return f"| {name} | not run | | | | | | | |"
    t, x = c["map"]["theta"], c["laplace"]
    return (
        f"| {name} | {t[0]:.4f} | {x['sd_marg']:.4f} | {x['sd_cond']:.4f} | {x['R_Lap']:.4f} "
        f"| {x['pull']:+.2f} | {t[1]:+.2f} | {t[2]:+.2f} | {_flags(c['map'])} |"
    )


def render(r: dict[str, Any], v: dict[str, Any]) -> str:
    """GOLDEN_READOUT.md, every number taken from the chunk files."""
    f20, rep = r["fisher"]["glade"][20]["K64"], r["reproduce"]
    r2 = r["fisher"]["lsst"][20]
    out = [
        "# Golden events — read-out (Rank 3, round 1, M342)",
        "",
        f"**Precision word: {v['precision_word']}. Calibration word: {v['calibration_word']}.** "
        f"σ_h,marg(20) = {f20['marg']:.5f} ({100 * f20['marg'] / 0.73:.2f} % of H₀), "
        f"R(20) = {f20['R']:.4f}, from the expected Fisher on the GLADE+-today base. Every number is "
        "provisional until the owner approves D5, and mock-internal.",
        "",
    ]
    if v["why"]:
        out += [f"Why UNDEFINED, by the registered rule: {'; '.join(v['why'])}.", ""]
    out += [
        "## Reproduction check (item 1)",
        "",
        f"- Round 1, frozen table, N = 20, LSST base: {rep['got']['cond']:.7f} against the stored "
        f"{rep['stored']['cond']:.7f}; ratio {rep['ratio_cond']:.6f}.",
        f"- Round 2, expected Fisher, K = 16: {r2['K16']['cond']:.7f} against the stored "
        f"{r2['stored_round2']['cond']:.7f}; ratio {r2['ratio_cond_K16']:.6f}.",
        "",
        "## Expected Fisher, 64 model-drawn sets (± bootstrap s.e.); N = 20 decides",
    ]
    for base, name in (("glade", "GLADE+ today"), ("lsst", "LSST+Euclid photometry")):
        out += ["", f"Base {name}:", "", *_curve(r["fisher"][base], "K64")]
    out += ["", "## Frozen tables, observed information, mean over 8 noise seeds (beside)"]
    for k, cells in r["frozen"].items():
        out += ["", f"{k.replace('_', ', base ')}:", "", *_curve(cells, "sigmas")]
    ov = r["overlap"]
    z = ov["seed61000"]["z"]
    out += [
        "",
        f"The 20 golden events of seed61000 lie at z {min(z):.3f} to {max(z):.3f}. Ranked from "
        f"observed quantities only, {ov['seed61000']['n_common_with_observed_rank']} of 20 are the "
        f"same (seed62000: {ov['seed62000']['n_common_with_observed_rank']} of 20).",
        "",
        "## Grid check (registered; fiducial population, seed61000)",
        "",
        "| h | Δ ln L, standard to doubled | Δ ln L, doubled to fourfold "
        "| golden events at the 1e-300 floor (1×/2×/4×) |",
        "|---|---|---|---|",
    ]
    for g_ in r["gridcheck"]["rows"]:
        fl = "/".join(str(g_[f"golden_at_floor_{f}"]) for f in (1, 2, 4))
        out.append(f"| {g_['h']} | {g_['d_std']:.2g} | {g_['d_doubled']:.2g} | {fl} |")
    if r["local_grid"]:
        out += [
            "",
            "Not registered, never decides: the same comparison at the MAP's population, "
            "h = h_MAP + j Laplace s.d.",
            "",
            "| j | h | standard to doubled | doubled to fourfold | at the floor (1×/2×/4×) |",
            "|---|---|---|---|---|",
        ]
        for g_ in r["local_grid"]["rows"]:
            fl = "/".join(str(g_[f"at_floor_{f}"]) for f in (1, 2, 4))
            out.append(
                f"| {g_['j_sigma']:+d} | {g_['h']:.3f} | {g_['d_std']:.2g} "
                f"| {g_['d_doubled']:.2g} | {fl} |"
            )
    out += [
        "",
        "## Joint fit, GLADE+ today + 20 golden hosts, doubled grid, exact C",
        "",
        "| data | h_MAP | s.d. marg | s.d. cond | R_Lap | P | κ | s | starts |",
        "|---|---|---|---|---|---|---|---|---|",
        _fit_row("seed61000", r["laplace_seed61000"]),
        _fit_row("seed61000, golden events alone", r["laplace_golden_only"]),
        _fit_row("seed62000", r["laplace_seed62000"]),
    ]
    if "band" in v:
        bd, pr = v["band"], r["profile"]
        rb, pb = bd["R_band"], bd["P_band"]
        out += [
            "",
            f"Profile pull on seed61000: P_LR = {pr['P_LR']:+.3f} (converged: {pr['success']}). "
            "P and P_LR are measured from the truth 0.73, in Laplace marginal s.d. (C-21).",
            "",
            f"Band, {bd['n']} model-drawn sets: R_Lap {rb[0]:.4f} to {rb[2]:.4f} (2.5–97.5 %, "
            f"median {rb[1]:.4f}); P {pb[0]:+.2f} to {pb[2]:+.2f} (median {pb[1]:+.2f}, mean "
            f"{bd['P_mean']:+.2f}, s.d. {bd['P_sd']:.2f}, extremes {bd['P_min']:+.2f} and "
            f"{bd['P_max']:+.2f}); h_MAP {bd['h_map_mean']:.4f} ± {bd['h_map_sd']:.4f}; share with "
            f"|P| > 3: {bd['share_P_gt_3']:.3f}; starts disagree in {bd['n_starts_disagree']} sets, "
            f"Powell not converged in {bd['n_success_false']}.",
            "",
            f"Beside: h_MAP minus round 3's dark-only MAP (0.366) is "
            f"{v['vs_round3_dark_only_MAP']:+.1f} combined s.d.; minus M329's settled posterior "
            f"(0.376 ± 0.042), {v['vs_M329_chain']:+.1f}.",
            "",
            f"Read without the grid rule, the other registered rules give: {v['other_rules_only']}. "
            "This is not the registered word.",
        ]
    return "\n".join(out) + "\n"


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
    (args.dir / "GOLDEN_READOUT.md").write_text(render(r, v))
    print(json.dumps(v, indent=2, default=float))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
