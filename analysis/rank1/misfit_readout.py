"""Read-out of the misfit diagnosis, round 1 (mission M344): the registered word and the tables.

usage: python -m analysis.rank1.misfit_readout --out results/misfit_r1_20261216
"""

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np

H_TRUE = 0.73
R3_H = 0.3658


def reading(h: float, h0: float, p: float, ok: bool) -> tuple[str, float]:
    """Registered per-variant reading: (REMOVES | PART | NONE | NOT READ, recovered share f)."""
    f = (h - h0) / (H_TRUE - h0)
    if not ok:
        return "NOT READ", f
    if f < 0.3:
        return "NONE", f
    return ("REMOVES" if abs(p) <= 3 and f >= 0.8 else "PART"), f


def word(
    defect: bool, r: dict[str, str], draw: bool | None, pit: bool
) -> str:  # draw None: the H4 test did not run
    """The registered finding word, first match wins."""
    if defect:
        return "UNDEFINED"
    if r["B1"] == "NOT READ":
        return "NOT SEPARATED"
    if r["B1"] == "REMOVES":
        if "NOT READ" in (r["B2"], r["B3"]):
            return "POPULATION LAW, NOT SEPARABLE"
        b2, b3 = r["B2"] == "REMOVES", r["B3"] == "REMOVES"
        return {
            (True, False): "MASS LAW",
            (False, True): "REDSHIFT LAW",
            (True, True): "POPULATION LAW, EITHER MARGINAL",
            (False, False): "POPULATION LAW, NOT SEPARABLE",
        }[(b2, b3)]
    w = "THE DRAW" if draw else ("DETECTION MODEL" if pit else "NOT SEPARATED")
    if draw is None:
        w += ", the draw not tested"
    return ("POPULATION LAW IN PART; the rest: " if r["B1"] == "PART" else "") + w


def load(p: Path) -> dict[str, Any]:
    d: dict[str, Any] = json.loads(p.read_text())
    return d


def fit_row(d: Path, name: str) -> dict[str, Any]:
    m, lap, pr = (load(d / f"{name}_{k}.json") for k in ("map", "laplace", "profile"))
    return {
        "h": m["theta"][0],
        "sd": lap["sd_marg"],
        "P": lap["P"],
        "P_LR": pr["P_LR"],
        "nuisance": dict(zip(m["free"][1:], m["theta"][1:])),
        "lnpost": m["lnpost"],
        "lnpost_at_0.73": pr["lnpost"],
        "at_bound": m["at_bound"],
        "converged": m["all_success"] and lap["posdef"],
        "h_spread": m["h_spread"],
    }


def selfcheck(out: Path, v: str) -> dict[str, Any]:
    rows = [load(p) for p in sorted(out.glob(f"selfcheck_{v}*/{v}_set*.json"))]
    h = np.array([r["theta"][0] for r in rows])
    tol = 3 * float(h.std(ddof=1)) / np.sqrt(len(h))
    succ = all(r["all_success"] for r in rows)
    off = float(h.mean()) - H_TRUE
    return {
        "n": len(h),
        "mean": float(h.mean()),
        "sd": float(h.std(ddof=1)),
        "offset": off,
        "tolerance": tol,
        "holds": bool(succ and abs(off) <= tol),
    }


def collect(out: Path) -> dict[str, Any]:
    sc = {v: selfcheck(out, v) for v in ("B1", "B2", "B3")}
    h4 = load(out / "h4" / "h4ks.json")
    draw = any(h4["exceeds_all_32"].values())
    tab = load(out / "control_seed61000" / "tabulation.json")
    R: dict[str, Any] = {"selfcheck": sc, "h4": h4, "tabulation": tab, "tables": {}}
    for t in ("seed61000", "seed62000"):
        cd = out / ("control_seed61000" if t == "seed61000" else t)
        rep, c0 = load(cd / "repro.json"), load(cd / "c0.json")
        h0 = rep["map"]["theta"][0]
        fits = {
            v: fit_row(out / (f"{v}_{t}" if t == "seed61000" else t), v) for v in ("B1", "B2", "B3")
        }
        reads = {}
        for v, f in fits.items():
            reads[v], f["f"] = reading(f["h"], h0, f["P"], sc[v]["holds"] and f["converged"])
            f["reading"] = reads[v]
        pred = load(out / f"predictive_{t}" / "predictive.json")
        defect = not c0["ok"] or not tab["ok"]
        if t == "seed61000":
            defect = defect or abs(h0 - R3_H) > 0.001
        beside = {v: fit_row(out / f"beside_{t}", v) for v in ("B1refit", "T", "Trefit")}
        beside["Tdark"] = fit_row(out / f"beside_Tdark_{t}", "Tdark")
        R["tables"][t] = {
            "repro": {
                "theta": rep["map"]["theta"],
                "sd": rep["laplace"]["sd_marg"],
                "P": rep["laplace"]["pull"],
                "P_LR": rep["P_LR"],
                "lnpost": rep["map"]["lnpost"],
                "multimodal": rep["map"]["multimodal"],
            },
            "c0": c0,
            "fits": fits,
            "predictive": pred,
            "beside": beside,
            "dark_ks": load(out / f"beside_Tdark_{t}" / "Tdark_ks.json"),
            "word": word(defect, reads, draw, pred["exceeds_all_32"]["A3_pit"]),
        }
    w1, w2 = (R["tables"][t]["word"] for t in ("seed61000", "seed62000"))
    R["word"] = w1 + (" — on both tables" if w1 == w2 else f" — on seed61000 only; seed62000: {w2}")
    return R


def figure(R: dict[str, Any], path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (a, c) = plt.subplots(1, 2, figsize=(11, 4.2), width_ratios=[1.7, 1])
    t1, t2 = R["tables"]["seed61000"], R["tables"]["seed62000"]
    rows = [("Round 3, no hosts", 0.366, 0.036, None)]
    rows.append(("Reproduction", t1["repro"]["theta"][0], t1["repro"]["sd"], t2["repro"]))
    for v, n in (
        ("B1", "Whole tabulated law"),
        ("B2", "Mass law only"),
        ("B3", "Redshift law only"),
    ):
        rows.append((n, t1["fits"][v]["h"], t1["fits"][v]["sd"], t2["fits"][v]))
    rows.append(("M342, 20 golden hosts", 0.7264, 0.0037, None))
    a.axvspan(0.669, 0.791, color="#d9dee3", lw=0, label="32 model-drawn tables")
    a.axvline(H_TRUE, color="#222222", lw=1, label="true value 0.73")
    for i, (_, h, sd, two) in enumerate(rows):
        y = -i
        lim = h > 1.229
        a.errorbar(h, y, xerr=None if lim else sd, fmt=">" if lim else "o", color="#1f6f8b", ms=8)
        if two is not None:
            h2 = two["h"] if "h" in two else two["theta"][0]
            a.plot(h2, y - 0.28, ">" if h2 > 1.229 else "o", mfc="white", mec="#1f6f8b", ms=7)
    a.axvline(1.23, color="#999999", lw=1, ls=":")
    a.text(1.225, 0.5, "end of the allowed range", ha="right", fontsize=9, color="#555555")
    a.set(xlabel="h at the best fit (filled: seed61000, open: seed62000)", xlim=(0.2, 1.27))
    a.set_yticks([-i for i in range(len(rows))], [r[0] for r in rows])
    a.set_ylim(-len(rows) + 0.4, 0.9)
    a.set_title("Where each fit lands", loc="left", fontsize=11)
    a.legend(frameon=False, fontsize=9, loc="center right", bbox_to_anchor=(0.98, 0.72))
    p = t1["predictive"]
    names = {"A1_z": "redshift", "A2_logM": "source mass", "A3_pit": "loudness at given mass"}
    for i, (k, n) in enumerate(names.items()):
        c.plot(p["sets"][k], [-i] * 32, "|", color="#8a949e", ms=14)
        c.plot(p["table"][k], -i, "o", color="#1f6f8b", ms=8)
    c.set_yticks([0, -1, -2], list(names.values()))
    c.set(xlabel="KS distance (ticks: 32 model sets)", ylim=(-2.6, 0.6))
    c.set_title("How far the table is from the model", loc="left", fontsize=11)
    for ax in (a, c):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    R = collect(args.out)
    (args.out / "MISFIT_READOUT.json").write_text(json.dumps(R, indent=2, default=float))
    figure(R, args.out / "misfit_figure.png")
    print(R["word"])
    for t, d in R["tables"].items():
        print(t, d["word"])
        for k, f in {**d["fits"], **d["beside"]}.items():
            print(
                f"| {k} | {f['h']:.4f} | {f['sd']:.4f} | {f['P']:+.2f} | {f['P_LR']:+.2f} | "
                f"{f.get('f', float('nan')):.2f} | {f['nuisance']} | {f['lnpost']:.1f} | "
                f"{f['lnpost_at_0.73']:.1f} | {f.get('reading', '')} | {f['at_bound']} |"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
