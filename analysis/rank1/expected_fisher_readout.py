"""Readout of the Rank-1 round-2 expected Fisher (mission M316, amendment A1).

Reads the per-set scores and Hessians written by ``analysis.rank1.expected_fisher`` and writes
``EXPECTED_FISHER_READOUT.md`` + ``expected_fisher.json``. The verdict words, the regularity and
zero-mean-score flags, the kappa-prior curve and the rows are those registered in
`.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md`. Every number is
provisional until the owner approves the amended derivation (C-10).

usage: python -m analysis.rank1.expected_fisher_readout --dir results/rank1_r2_20261210
"""

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt

from analysis.rank1 import budget as b
from analysis.rank1.expected_fisher import P5, P6, SEED_BOOT

Arr = npt.NDArray[np.float64]

KILL = 1.30
KAPPA_CURVE = [0.125, 0.25, 0.5, 1.0, 2.0]
N_BOOT = 1000
N_POZZOLI = 139
HEAD = "GLADE+ today"
SCEN = ["GLADE+ today", "LSST+Euclid photometry", "pointed spectroscopy (N=20)"]
Z_BINS = b.Z_BINS  # round 1 bins (PREREGISTRATION_RANK1.md section 4), unchanged by A1


# --------------------------------------------------------------------------- loading
class Run:
    def __init__(self, d: Path) -> None:
        self.dir = d
        self.meta: dict[str, Any] = json.loads((d / "run_metadata.json").read_text())
        z = np.load(d / "sets.npz")
        self.channels: list[str] = self.meta["channels"]
        self.z: Arr = z["z"]
        self.scores = {ch: z[f"scores_{i}"] for i, ch in enumerate(self.channels)}
        self.FH = {ch: z[f"FH_{i}"] for i, ch in enumerate(self.channels) if f"FH_{i}" in z}

    @property
    def K(self) -> int:
        return int(self.z.shape[0])

    @property
    def N(self) -> int:
        return int(self.z.shape[1])

    def opg_sets(self, ch: str, mask: npt.NDArray[np.bool_] | None = None) -> Arr:
        """Per-set OPG matrices (K, 6, 6) = budget.fisher_opg on each set's scores."""
        S = self.scores[ch]
        out = []
        for k in range(self.K):
            mk = None if mask is None else mask[k]
            out.append(b.fisher_opg(S[k], np.zeros(S.shape[2]), mk))
        return np.stack(out)


# --------------------------------------------------------------------------- statistics
def sub5(F: Arr) -> Arr:
    return F[:5, :5]


def sig(
    F: Arr, params: list[str] = P5, scale: float = 1.0, over: dict[str, float] | None = None
) -> dict[str, float]:
    Fp = sub5(F) if params == P5 and F.shape[0] == 6 else F
    s = b.sigmas(Fp, params, scale, over)
    s["min_eig"] = float(np.linalg.eigvalsh(Fp + prior_matrix(params, scale, over)).min())
    return s


def prior_matrix(
    params: list[str], scale: float = 1.0, over: dict[str, float] | None = None
) -> Arr:
    return np.diag(
        [0.0 if k == "h" else 1.0 / ((over or {}).get(k, b.PRIOR[k]) * scale) ** 2 for k in params]
    )


def boot_se(
    Fk: Arr,
    key: str,
    params: list[str] = P5,
    scale: float = 1.0,
    over: dict[str, float] | None = None,
) -> float:
    """Bootstrap over sets (N_BOOT resamples, seed SEED_BOOT): s.e. of sig(...)[key]."""
    rng = np.random.default_rng(SEED_BOOT)
    K = len(Fk)
    vals = [
        sig(Fk[rng.integers(0, K, K)].mean(axis=0), params, scale, over)[key] for _ in range(N_BOOT)
    ]
    return float(np.nanstd(vals))


def assoc(full: float, pop: float) -> float:
    d = 1 / full**2 - 1 / pop**2
    return float(1 / np.sqrt(d)) if d > 0 else float("nan")


def kappa_star(F: Arr, lo: float = 1e-3, hi: float = 2.0) -> float:
    """sigma_kappa where R = 1.30, by bisection with F fixed (A1 item 9)."""

    def g(x: float) -> float:
        return sig(F, over={"kappa": x})["R"] - KILL

    glo, ghi = g(lo), g(hi)
    if not (np.isfinite(glo) and np.isfinite(ghi)) or glo * ghi > 0:
        return float("nan")
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        gm = g(mid)
        if gm * glo > 0:
            lo, glo = mid, gm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def mean_score(run: Run, ch: str) -> dict[str, dict[str, float]]:
    S = run.scores[ch].reshape(-1, run.scores[ch].shape[2])
    out = {}
    for j, p in enumerate(P6):
        m = float(S[:, j].mean())
        se = float(S[:, j].std(ddof=1) / np.sqrt(len(S)))
        out[p] = {"mean": m, "se": se, "z": m / se if se > 0 else 0.0}
    return out


def fmt(x: float, nd: int = 4) -> str:
    return "—" if x is None or not np.isfinite(x) else f"{x:.{nd}f}"


# --------------------------------------------------------------------------- tables
def cell(run: Run, ch: str) -> dict[str, Any]:
    Fk = run.opg_sets(ch)
    F = Fk.mean(axis=0)
    full = sig(F)
    full["R_se"] = boot_se(Fk, "R")
    full["cond_se"] = boot_se(Fk, "cond")
    full["marg_se"] = boot_se(Fk, "marg")
    return {"F": F, "Fk": Fk, "s": full}


def table_block(run: Run) -> dict[str, Any]:
    pop = cell(run, "POP")
    blk: dict[str, Any] = {"POP": pop["s"], "F_POP": pop["F"].tolist()}
    for sc in SCEN:
        if sc not in run.channels:
            continue
        c = cell(run, sc)
        blk[sc] = {
            "FULL": c["s"],
            "POPULATION": pop["s"],
            "ASSOCIATION": {
                "cond": assoc(c["s"]["cond"], pop["s"]["cond"]),
                "marg": assoc(c["s"]["marg"], pop["s"]["marg"]),
            },
            "pop_share_cond_info": float(pop["F"][0, 0] / c["F"][0, 0]),
            "F_exp": c["F"].tolist(),
            "mean_score": mean_score(run, sc),
        }
        if sc in run.FH:
            FH = run.FH[sc].mean(axis=0)
            blk[sc]["F_H"] = FH.tolist()
            blk[sc]["hessian"] = sig(FH)
    blk["mean_score_POP"] = mean_score(run, "POP")
    return blk


def regularity(run: Run, blk: dict[str, Any]) -> dict[str, Any]:
    FH = np.array(blk[HEAD]["F_H"])
    sH = sig(FH)
    R_opg = blk[HEAD]["FULL"]["R"]
    pd = bool(sH["min_eig"] > 0)
    close = bool(pd and abs(sH["R"] - R_opg) <= 0.10 * R_opg)
    return {
        "F_H_plus_P_posdef": pd,
        "min_eig_F_H_plus_P": sH["min_eig"],
        "R_H": sH["R"],
        "R_OPG": R_opg,
        "rel_diff": (sH["R"] - R_opg) / R_opg if pd else float("nan"),
        "regular": pd and close,
    }


def mean_score_flag(blk: dict[str, Any]) -> dict[str, Any]:
    ms = blk[HEAD]["mean_score"]
    fails = [p for p in P5 if abs(ms[p]["z"]) > 3.0]
    return {"per_param": {p: ms[p] for p in P5}, "fails": fails, "pass": not fails}


def verdict(R: float, se: float, R62: float, min_eig: float) -> tuple[str, str]:
    if not (min_eig > 0) or not np.isfinite(R):
        return "UNDEFINED", f"smallest eigenvalue of F_exp + P is {min_eig:.4g} <= 0"
    if R - 2 * se >= KILL and R62 >= KILL:
        return "ABOVE", "R - 2 s.e. >= 1.30 on seed61000 and the seed62000 row >= 1.30"
    if R + 2 * se < KILL and R62 < KILL:
        return "BELOW", "R + 2 s.e. < 1.30 on seed61000 and the seed62000 row < 1.30"
    failed = []
    if not (R - 2 * se >= KILL):
        failed.append(f"R - 2 s.e. = {R - 2 * se:.3f} < 1.30")
    if not (R62 >= KILL):
        failed.append(f"seed62000 row {R62:.3f} < 1.30")
    return "STRADDLES", "ABOVE fails: " + "; ".join(failed)


def bins(run: Run, ch: str) -> list[dict[str, Any]]:
    rows = []
    for lo, hi in zip(Z_BINS[:-1], Z_BINS[1:]):
        mask = (run.z >= lo) & (run.z < hi)
        F = run.opg_sets(ch, mask).mean(axis=0)
        s = sig(F)
        rows.append({"bin": f"[{lo}, {hi})", "n_per_set": float(mask.sum(axis=1).mean()), **s})
    return rows


# --------------------------------------------------------------------------- main
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    args = ap.parse_args(argv)
    d: Path = args.dir
    runs = {t: Run(d / f"run_{t}") for t in ("seed61000", "seed62000")}
    res: dict[str, Any] = {"calibration": {}, "tables": {}}
    for t, r in runs.items():
        res["calibration"][t] = {
            k: r.meta[k]
            for k in ("kappa0", "zmax", "selection", "pdet_edge_at_z3_heaviest_Mz", "n_table", "K")
        }
        res["tables"][t] = table_block(r)
        res["tables"][t]["census_mean"] = {
            sc: {
                kk: float(np.mean([c[sc][kk] for c in r.meta["census"]]))
                for kk in r.meta["census"][0][sc]
            }
            for sc in SCEN
            if sc in r.meta["census"][0]
        }
    t61, t62 = res["tables"]["seed61000"], res["tables"]["seed62000"]
    h61, h62 = t61[HEAD]["FULL"], t62[HEAD]["FULL"]

    # convergence row (A1 item 7)
    conv: dict[str, Any] = {}
    cdir = d / "converge_seed61000"
    if (cdir / "sets.npz").exists():
        rc = Run(cdir)
        Rc = sig(rc.opg_sets(HEAD).mean(axis=0))["R"]
        conv = {"R_standard": h61["R"], "R_doubled": Rc, "rel_change": (Rc - h61["R"]) / h61["R"]}
        conv["doubled_is_headline"] = bool(abs(conv["rel_change"]) >= 0.01)
    res["convergence"] = conv
    R_head = h61["R"]
    if conv.get("doubled_is_headline"):
        R_head = conv["R_doubled"]

    reg = regularity(runs["seed61000"], t61)
    msf = mean_score_flag(t61)
    word, why = verdict(R_head, h61["R_se"], h62["R"], h61["min_eig"])
    non_regular = (not reg["regular"]) or (not msf["pass"])
    res["verdict"] = {
        "word": word,
        "non_regular": non_regular,
        "reason": why,
        "R_seed61000": R_head,
        "R_se_seed61000": h61["R_se"],
        "R_seed62000": h62["R"],
        "R_se_seed62000": h62["R_se"],
    }
    res["regularity"] = reg
    res["mean_score_flag"] = msf

    # kappa curve (A1 item 9)
    curve: dict[str, Any] = {}
    for t, r in runs.items():
        Fk = r.opg_sets(HEAD)
        F = Fk.mean(axis=0)
        curve[t] = {
            "points": [
                {
                    "sigma_kappa": sk,
                    "R": sig(F, over={"kappa": sk})["R"],
                    "R_se": boot_se(Fk, "R", over={"kappa": sk}),
                }
                for sk in KAPPA_CURVE
            ],
            "sigma_kappa_star": kappa_star(F),
        }
    res["kappa_curve"] = curve

    # robustness rows, seed61000 (A1 item 11)
    rob: dict[str, Any] = {}
    r61 = runs["seed61000"]
    for sc in SCEN:
        if sc not in r61.channels:
            continue
        F = r61.opg_sets(sc).mean(axis=0)
        rob[sc] = {
            "N139_scaled": sig(F * N_POZZOLI / r61.N),
            "Om_free": sig(F, P6),
            "priors_x0.5": sig(F, scale=0.5),
            "priors_x2": sig(F, scale=2.0),
        }
    res["robustness_seed61000"] = rob
    res["bins"] = {t: {ch: bins(r, ch) for ch in ("POP", HEAD)} for t, r in runs.items()}

    # diagnostic row (A1 item 12)
    diag: dict[str, Any] = {}
    for t in runs:
        p = d / f"diag_{t}" / "observed.npz"
        if p.exists():
            o = np.load(p)
            diag[t] = {
                "GLADE+ today": sig(o["FH_GLADE"].mean(axis=0)),
                "POP": sig(o["FH_POP"].mean(axis=0)),
                "F_obs_GLADE": o["FH_GLADE"].mean(axis=0).tolist(),
            }
    res["diagnostic"] = diag
    probe = d / "probe" / "run_metadata.json"
    res["probe"] = json.loads(probe.read_text()) if probe.exists() else {}

    (d / "expected_fisher.json").write_text(json.dumps(res, indent=2, default=float))
    (d / "EXPECTED_FISHER_READOUT.md").write_text(render(res))
    return 0


def render(res: dict[str, Any]) -> str:
    v = res["verdict"]
    nr = " — **non-regular**" if v["non_regular"] else ""
    L: list[str] = []
    L.append("# Rank 1, round 2 — expected Fisher readout (mission M316)\n")
    L.append(
        f"**Verdict: {v['word']}{nr} (provisional).** R_GLADE (GLADE+ today, FULL information "
        f"channel, all events, σ_κ = 0.5) = **{fmt(v['R_seed61000'], 3)} ± {fmt(v['R_se_seed61000'], 3)}** "
        f"on seed61000 and **{fmt(v['R_seed62000'], 3)} ± {fmt(v['R_se_seed62000'], 3)}** on "
        f"seed62000 (± = bootstrap s.e. over the model-drawn sets: the Monte Carlo error of the "
        f"expectation, not data noise). Rule: {v['reason']}. Kill line 1.30 (the 2026-11-10 "
        f"reviewer's judgment). Every number here is provisional until the owner approves the "
        f"amended derivation (C-10).\n"
    )
    L.append(
        "Registration: `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A1_20261210.md`. "
        "Derivation: `docs/derivations/rank1_information_budget_ADDENDUM_A1_20261210.md` "
        "(presented / PENDING-AUTHOR). σ_h in units of h (truth 0.73).\n"
    )
    # kappa curve
    L.append(
        "## κ-prior curve (A1 item 9; σ_κ = 0.5 is the headline, every other width is sensitivity)\n"
    )
    L.append("| σ_κ | R seed61000 | s.e. | R seed62000 | s.e. |")
    L.append("|---|---|---|---|---|")
    c61, c62 = res["kappa_curve"]["seed61000"], res["kappa_curve"]["seed62000"]
    for p1, p2 in zip(c61["points"], c62["points"]):
        L.append(
            f"| {p1['sigma_kappa']} | {fmt(p1['R'], 3)} | {fmt(p1['R_se'], 3)} | "
            f"{fmt(p2['R'], 3)} | {fmt(p2['R_se'], 3)} |"
        )
    L.append(
        f"\nCrossing width σ_κ* (R = 1.30, bisection with F_exp fixed): "
        f"**{fmt(c61['sigma_kappa_star'], 3)}** (seed61000), {fmt(c62['sigma_kappa_star'], 3)} (seed62000).\n"
    )
    # checks
    reg, ms, cv = res["regularity"], res["mean_score_flag"], res["convergence"]
    L.append("## Registered checks (flags, never decisive)\n")
    L.append(
        f"- **Regularity** (seed61000, GLADE+ today, FULL, σ_κ = 0.5): F_H + P positive definite: "
        f"{reg['F_H_plus_P_posdef']} (smallest eigenvalue {fmt(reg['min_eig_F_H_plus_P'], 2)}); "
        f"R_H = {fmt(reg['R_H'], 3)} vs R_OPG = {fmt(reg['R_OPG'], 3)} (relative difference "
        f"{fmt(reg['rel_diff'], 3)}, tolerance 0.10). **{'regular' if reg['regular'] else 'NOT regular'}**."
    )
    zs = ", ".join(f"{p} {ms['per_param'][p]['z']:+.2f}" for p in P5)
    L.append(
        f"- **Zero mean score** (headline cell, pooled over all K·N_T events, mean/s.e.): {zs}. "
        f"**{'pass' if ms['pass'] else 'FAIL: ' + ', '.join(ms['fails'])}** (tolerance 3 s.e.)."
    )
    if cv:
        L.append(
            f"- **Convergence** (both node counts doubled on the same draws, seed61000, GLADE+ FULL): "
            f"R {fmt(cv['R_standard'], 4)} → {fmt(cv['R_doubled'], 4)} ({100 * cv['rel_change']:+.3f} %); "
            f"{'≥ 1 %: the doubled grid is the headline' if cv['doubled_is_headline'] else '< 1 %: the standard grid stands'}."
        )
    else:
        L.append("- **Convergence**: not run.")
    L.append("")
    # scenario tables
    for t in ("seed61000", "seed62000"):
        tb = res["tables"][t]
        cal = res["calibration"][t]
        L.append(f"## Scenarios — {t} (K = {cal['K']} sets of N_T = {cal['n_table']})\n")
        L.append(
            "| scenario | information channel | σ_h,cond | σ_h,marg | R | R s.e. | smallest eig(F_exp+P) |"
        )
        L.append("|---|---|---|---|---|---|---|")
        for sc in SCEN:
            if sc not in tb:
                continue
            f, p, a = tb[sc]["FULL"], tb[sc]["POPULATION"], tb[sc]["ASSOCIATION"]
            L.append(
                f"| {sc} | FULL | {fmt(f['cond'])} | {fmt(f['marg'])} | {fmt(f['R'], 3)} | "
                f"{fmt(f['R_se'], 3)} | {fmt(f['min_eig'], 2)} |"
            )
            L.append(
                f"| {sc} | POPULATION only | {fmt(p['cond'])} | {fmt(p['marg'])} | {fmt(p['R'], 3)} | "
                f"{fmt(p.get('R_se', float('nan')), 3)} | {fmt(p['min_eig'], 2)} |"
            )
            L.append(
                f"| {sc} | ASSOCIATION increment | {fmt(a['cond'])} | {fmt(a['marg'])} | | | |"
            )
        L.append("")
        L.append(
            "Population share of the conditional h information (F_POP,hh / F_FULL,hh): "
            + "; ".join(f"{sc} {tb[sc]['pop_share_cond_info']:.4f}" for sc in SCEN if sc in tb)
            + ".\n"
        )
        Fe = np.array(tb[HEAD]["F_exp"])
        L.append(
            f"GLADE+ F_exp (h, κ, s) block: F_hh {Fe[0, 0]:.1f}, F_κκ {Fe[1, 1]:.2f}, F_ss {Fe[2, 2]:.1f}, "
            f"F_hκ {Fe[0, 1]:.1f}, F_hs {Fe[0, 2]:.1f}, F_κs {Fe[1, 2]:.2f}; corr(h, κ) "
            f"{Fe[0, 1] / np.sqrt(Fe[0, 0] * Fe[1, 1]):+.3f}.\n"
        )
        cm = tb.get("census_mean", {})
        if cm:
            L.append(
                "Census (mean over sets): "
                + "; ".join(
                    f"{sc}: catalogued hosts {100 * cm[sc]['host_catalogued_share']:.2f} %, empty "
                    f"{100 * cm[sc]['frac_empty']:.1f} %, median K {cm[sc]['median_K_nonempty']:.0f}"
                    for sc in cm
                )
                + ".\n"
            )
    # calibration
    L.append("## Calibration (A1 item 5)\n")
    L.append("| table | κ₀ | z_max | P_det(d_L(3.0), heaviest M_z) | μ_hor c0, c1, c2 | σ_hor |")
    L.append("|---|---|---|---|---|---|")
    for t, cal in res["calibration"].items():
        s = cal["selection"]
        L.append(
            f"| {t} | {cal['kappa0']:.2f} | {cal['zmax']} | {cal['pdet_edge_at_z3_heaviest_Mz']:.2e} | "
            f"{s['c0']:.3f}, {s['c1']:.3f}, {s['c2']:.4f} | {s['sig']:.3f} |"
        )
    L.append(
        "\nκ₀ is the exponent offset of p_pop ∝ (dV_c/dz)(1+z)^(κ₀+κ−1); the mock's own rate runs "
        "about (1+z)^1.3 (repo G7 note) — not reconciled (the read's open item).\n"
    )
    # robustness
    L.append(
        "## Robustness rows, seed61000 (A1 item 11; R at the registered priors unless named)\n"
    )
    L.append("| scenario | row | σ_h,cond | σ_h,marg | R | smallest eig |")
    L.append("|---|---|---|---|---|---|")
    for sc, rows in res["robustness_seed61000"].items():
        for name, s in rows.items():
            L.append(
                f"| {sc} | {name} | {fmt(s['cond'])} | {fmt(s['marg'])} | {fmt(s['R'], 3)} | {fmt(s['min_eig'], 3)} |"
            )
    L.append("\nN139_scaled = F_exp × 139/N_T + P (never subset medians; erratum E-3).\n")
    # bins
    L.append("## Redshift bins (additive per-bin expected information, true z)\n")
    L.append("| table | information channel | bin | events per set | σ_h,cond | σ_h,marg | R |")
    L.append("|---|---|---|---|---|---|---|")
    for t, chs in res["bins"].items():
        for ch, rows in chs.items():
            for r in rows:
                L.append(
                    f"| {t} | {'FULL (GLADE+)' if ch == HEAD else 'POPULATION only'} | {r['bin']} | "
                    f"{r['n_per_set']:.0f} | {fmt(r['cond'])} | {fmt(r['marg'])} | {fmt(r['R'], 3)} |"
                )
    L.append("")
    # diagnostic
    L.append(
        "## Diagnostic row (A1 item 12, never decisive): observed information on the frozen table\n"
    )
    if res["diagnostic"]:
        L.append(
            "| table | information channel | σ_h,cond | σ_h,marg | R | smallest eig(F_obs+P) |"
        )
        L.append("|---|---|---|---|---|---|")
        for t, dd in res["diagnostic"].items():
            for ch in ("GLADE+ today", "POP"):
                s = dd[ch]
                L.append(
                    f"| {t} | {ch} | {fmt(s['cond'])} | {fmt(s['marg'])} | {fmt(s['R'], 3)} | {fmt(s['min_eig'], 2)} |"
                )
    else:
        L.append("Not run (cut).")
    L.append("")
    # mean scores elsewhere
    L.append(
        "## Mean per-event score, every cell (reported, never flagged outside the headline cell)\n"
    )
    L.append("| table | cell | " + " | ".join(P6) + " |")
    L.append("|---|---|" + "---|" * len(P6))
    for t, tb in res["tables"].items():
        L.append(
            f"| {t} | POPULATION only | "
            + " | ".join(f"{tb['mean_score_POP'][p]['z']:+.2f}" for p in P6)
            + " |"
        )
        for sc in SCEN:
            if sc in tb:
                L.append(
                    f"| {t} | {sc} FULL | "
                    + " | ".join(f"{tb[sc]['mean_score'][p]['z']:+.2f}" for p in P6)
                    + " |"
                )
    L.append("\n(entries are mean/s.e. of the pooled per-event score.)\n")
    pr = res.get("probe", {})
    if pr:
        L.append(
            f"Probe (LSST+Euclid, seed61000, seed {pr.get('seed')}): one set {pr.get('set_wall_s', 0):.0f} s, "
            f"peak RSS {pr.get('ru_maxrss_kb', 0) / 1024:.0f} MB.\n"
        )
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
