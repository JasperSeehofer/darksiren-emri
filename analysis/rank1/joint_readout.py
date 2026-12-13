"""Rank-1 round 3, item 2: the readout of the joint likelihood (mission M320, A3 section 4).

Reads the outputs of ``analysis.rank1.joint_likelihood`` and writes
``JOINT_LIKELIHOOD_READOUT.md`` and ``JOINT_LIKELIHOOD_READOUT.json``: the word, the headline, the
band, the grid check and every consistency row that ran. Every number is provisional (C-10).

usage: python -m analysis.rank1.joint_readout --dir results/rank1_r3_20261210 [--letter P]
"""

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np

A3_FILE = ".planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A3_20261210.md"
R_GLADE, R_GLADE_MC = 3.182, 0.28
R_OPG_A2, R_H_A2 = 3.080, 2.838
R_GLADE_62 = 3.229
SEED_BAND_BOOT = 192900


def load_jsonl(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def band_stats(rows: list[dict[str, Any]]) -> dict[str, Any]:
    r = np.array([x["laplace"]["R_Lap"] for x in rows], dtype=float)
    r = np.where(np.isfinite(r), r, np.inf)
    big = np.nanmax(r[np.isfinite(r)]) * 10 if np.any(np.isfinite(r)) else 1e9
    rr = np.where(np.isfinite(r), r, big)  # +inf counted at the top
    p_lo, p_med, p_hi = np.percentile(rr, [2.5, 50, 97.5])
    rng = np.random.default_rng(SEED_BAND_BOOT)
    bl, bh = [], []
    for _ in range(1000):
        s = rr[rng.integers(0, len(rr), len(rr))]
        a, c = np.percentile(s, [2.5, 97.5])
        bl.append(a)
        bh.append(c)
    cov = np.array([x["laplace"]["covers"] for x in rows])
    pulls = np.array([x["laplace"]["pull"] for x in rows], dtype=float)
    pulls = pulls[np.isfinite(pulls)]

    def inf_ok(v: float) -> float:
        return float("inf") if v >= big else float(v)

    return {
        "n_sets": len(rows),
        "p2_5": inf_ok(p_lo),
        "median": inf_ok(p_med),
        "p97_5": inf_ok(p_hi),
        "boot_p2_5": [float(np.percentile(bl, 2.5)), float(np.percentile(bl, 97.5))],
        "boot_p97_5": [
            inf_ok(float(np.percentile(bh, 2.5))),
            inf_ok(float(np.percentile(bh, 97.5))),
        ],
        "n_inf": int(np.sum(~np.isfinite(r))),
        "n_multimodal": int(sum(x["map"]["multimodal"] for x in rows)),
        "coverage_68": float(np.mean(cov)),
        "pull_mean": float(np.mean(pulls)) if len(pulls) else float("nan"),
        "pull_sd": float(np.std(pulls, ddof=1)) if len(pulls) > 1 else float("nan"),
        "bit_identical_sets_1_16": all(
            x.get("bit_identical_to_A1", True) for x in rows if x["k"] < 16
        ),
        "R_Lap_all": [float(v) for v in r],
    }


def word(
    post: dict[str, Any], chain: dict[str, Any], r_lap: float, band: dict[str, Any]
) -> dict[str, Any]:
    """A3 section 4: UNDEFINED checked first; AGREES inside the band; else DIFFERS (side)."""
    R = post["R_post"]
    if not chain["converged"] or post["touches_support"]:
        why = (
            "chain not converged in its limit"
            if not chain["converged"]
            else "99 % interval touches the h support"
        )
        return {"word": "UNDEFINED", "reason": why}
    lo, hi = band["p2_5"], band["p97_5"]
    if lo <= R <= hi:
        return {"word": "AGREES", "reason": "inside the model band"}
    side = "above" if R > hi else "below"
    lap_in = lo <= r_lap <= hi
    lap_same = (r_lap > hi) if side == "above" else (r_lap < lo)
    if lap_in:
        reading = "posterior not Gaussian (R_Lap(table) inside the band)"
    elif lap_same:
        reading = (
            "R_Lap(table) outside on the same side: round 1's misfit is a candidate, not a finding"
        )
    else:
        reading = "R_Lap(table) outside on the other side"
    return {"word": "DIFFERS", "side": side, "reason": reading}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--letter", default="P")
    args = ap.parse_args(argv)
    d: Path = args.dir
    out: dict[str, Any] = {"registration": A3_FILE, "letter": args.letter}
    gc = json.loads((d / "joint" / "gridcheck" / "gridcheck.json").read_text())
    probe = json.loads((d / "joint" / "probe" / "probe.json").read_text())
    hl = json.loads((d / "joint" / "headline_seed61000" / "headline.json").read_text())
    rows = load_jsonl(d / "joint" / "band" / "band_sets.jsonl")
    band = band_stats(rows)
    post, chain, lap = hl["posterior"], hl["chain"], hl["laplace"]
    w = word(post, chain, lap["R_Lap"], band)
    flags = []
    if np.isfinite(lap["R_Lap"]) and abs(post["R_post"] / lap["R_Lap"] - 1) > 0.10:
        flags.append("non-Gaussian")
    if not np.isfinite(lap["R_Lap"]):
        flags.append("non-Gaussian (R_Lap(table) = +inf)")
    if band["p2_5"] > 0 and band["p97_5"] / band["p2_5"] > 3:
        flags.append("uninformative band")
    if "L" in args.letter:
        flags.append("misspecified likelihood (distance-error link)")
    if hl["map"]["multimodal"]:
        flags.append("multimodal")
    out.update(
        {"word": w, "flags": flags, "probe": probe, "gridcheck": gc, "headline": hl, "band": band}
    )
    opt: dict[str, Any] = {}
    for name, sub in (("seed62000", "headline_seed62000"),):
        p = d / "joint" / sub / "headline.json"
        if p.exists():
            opt[name] = json.loads(p.read_text())
        elif (d / "joint" / sub / "pre_chain.json").exists():
            opt[name] = json.loads((d / "joint" / sub / "pre_chain.json").read_text())
        elif (d / "joint" / sub / "laplace.json").exists():  # chain cut: R_Lap only
            r0 = json.loads((d / "joint" / sub / "laplace.json").read_text())["rows"][0]
            opt[name] = {"laplace": r0["laplace"], "map": r0["map"]}
    for name, sub in (("noise_seeds", "noise_seeds"), ("population_only", "population_only")):
        p = d / "joint" / sub / "laplace.json"
        if p.exists():
            opt[name] = json.loads(p.read_text())
    out["rows"] = opt
    (d / "JOINT_LIKELIHOOD_READOUT.json").write_text(json.dumps(out, indent=2, default=float))
    (d / "JOINT_LIKELIHOOD_READOUT.md").write_text(render(out))
    print(render(out)[:3000])
    return 0


def f3(x: Any) -> str:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return str(x)
    return "+∞" if v == float("inf") else f"{v:.3f}"


def render(o: dict[str, Any]) -> str:
    hl, band, w = o["headline"], o["band"], o["word"]
    post, lap, ch = hl["posterior"], hl["laplace"], hl["chain"]
    side = f" ({w['side']})" if "side" in w else ""
    fl = "; ".join(o["flags"]) if o["flags"] else "none"
    L = [
        "# Rank 1, round 3 — the joint likelihood (the Rank-1 model's own), readout (mission M320)",
        "",
        f"**Word: {w['word']}{side} (provisional).** {w['reason']}. Flags: {fl}.",
        "",
        f"**Headline:** R_post on the seed61000 table (GLADE+ today, FULL information channel, "
        f"σ_κ = 0.5, noise seed 192000) = **{f3(post['R_post'])} ± {f3(post['R_post_mc_err'])}** "
        f"(± = Monte Carlo error, batch means); model band (2.5–97.5 % of R_Lap over "
        f"{band['n_sets']} model-drawn sets) **{f3(band['p2_5'])} – {f3(band['p97_5'])}**, median "
        f"{f3(band['median'])}. Item 1 outcome letter: **{o['letter']}**.",
        "",
        f"Beside it, never deciding: round 2's approved R_GLADE {R_GLADE} (Monte Carlo error about "
        f"{R_GLADE_MC}, K = 16); R_OPG {R_OPG_A2} and R_H {R_H_A2} (A2, K = 128). Every number here is "
        "provisional until the owner approves addendum D3 (C-10). The A1 verdict is not re-read (C-32).",
        "",
        f"Registration: `{A3_FILE}`.",
        "",
        "## Headline table (seed61000)",
        "",
        "| quantity | value |",
        "|---|---|",
        f"| R_post | {f3(post['R_post'])} ± {f3(post['R_post_mc_err'])} |",
        f"| R_Lap(table) | {f3(lap['R_Lap'])} (smallest eig(H+P) {f3(lap['min_eig'])}) |",
        f"| posterior s.d. of h (nuisances free) | {post['sd_h']:.4f} |",
        f"| conditional s.d. of h (nuisances at fiducials) | {hl['cond']['sd']:.4f} (first-grid edge mass {hl['cond']['edge_mass']:.2e}) |",
        f"| 68 % half-width | {post['half_width_68']:.4f} |",
        f"| posterior mean of h; pull (mean − 0.73)/s.d. (reference: posterior s.d., C-21) | {post['mean_h']:.4f}; {post['pull']:+.2f} |",
        f"| 99 % interval of h | [{post['q005']:.3f}, {post['q995']:.3f}] (support [0.23, 1.23]) |",
        f"| MAP θ (h, κ, s, a, σ_rel) | {', '.join(f'{v:.4f}' for v in hl['map']['theta'])}; multimodal {hl['map']['multimodal']} |",
        f"| chain | converged {ch['converged']}, {ch['steps']} steps × 16 walkers, τ_max {ch['tau_max']:.1f}, burn-in {ch['burn']}, acceptance {ch['acceptance']:.2f}, {ch['wall_s'] / 60:.0f} min, init {ch['init']} |",
        f"| share of chain samples with an event at f_cat > 0.01 outside its catalogue window | {post['share_fcat_outside_window']} |",
        "",
        "## κ curve (C-33; reweighted from the σ_κ = 0.5 chain)",
        "",
        "| σ_κ | R_post | ESS | resolved |",
        "|---|---|---|---|",
    ]
    for c in hl["kappa_curve"]:
        L.append(
            f"| {c['sigma_kappa']} | {f3(c['R'])} | {c['ess']:.0f} | {'yes' if c['resolved'] else 'not resolved'} |"
        )
    ks = hl["sigma_kappa_star"]
    L += [
        "",
        f"σ_κ* (R = 1.30): {f3(ks['sigma_kappa_star']) if ks['crossed'] else 'not crossed in the resolved range'}. Widths 1.0 and 2.0 need their own run: next round.",
        "",
        "## Model band (64 or 32 model-drawn sets, A1's recipe, seed61000 calibration)",
        "",
        f"- sets: {band['n_sets']}; R_Lap = +∞: {band['n_inf']}; flagged multimodal: {band['n_multimodal']}; sets 1–16 bit-identical to A1: {band['bit_identical_sets_1_16']}",
        f"- band {f3(band['p2_5'])} – {f3(band['p97_5'])} (bootstrap 95 % interval of p2.5 [{f3(band['boot_p2_5'][0])}, {f3(band['boot_p2_5'][1])}], of p97.5 [{f3(band['boot_p97_5'][0])}, {f3(band['boot_p97_5'][1])}]; never decides)",
        f"- median {f3(band['median'])} against R_H {R_H_A2} and R_OPG {R_OPG_A2} (round 2, K = 128)",
        f"- coverage of h = 0.73 by the Laplace 68 % interval: {band['coverage_68']:.2f} (against 0.68; over-coverage expected: the priors centre on the model's truth)",
        f"- pulls (h_MAP − 0.73)/Laplace s.d. (reference: Laplace marginal s.d., C-21): mean {band['pull_mean']:+.2f}, s.d. {band['pull_sd']:.2f}",
        "",
        "## Grid check and probe",
        "",
        f"- probe: {o['probe']['per_eval_s']:.3f} s per evaluation (threshold 0.12 s), peak RSS {o['probe']['ru_maxrss_kb'] / 1024:.0f} MB",
        f"- field bit-identical to `budget.build_comb` on round 1's grid: {o['gridcheck']['field_bit_identical_to_build_comb']}",
        f"- interpolated C against the exact sums: ok {o['gridcheck']['interp_ok']}; doubled nodes and width: ok {o['gridcheck']['grid_ok_lnL']}; score against A1's grid: ok {o['gridcheck']['grid_ok_score']}",
    ]
    for r in o["gridcheck"]["rows"]:
        L.append(
            f"  - h = {r['h']}: max |Δ ln C| {r['max_dlnC_interp']:.1e}; Δ ln L interp−exact {r['dlnL_interp_vs_exact']:+.2e}; doubled−standard {r['dlnL_doubled_vs_std']:+.3f} nat"
        )
    sa, sm, tol = (
        o["gridcheck"]["score_A1_grid"],
        o["gridcheck"]["score_data_grid"],
        o["gridcheck"]["score_tol"],
    )
    L.append(
        "  - score (h, κ, s, a, σ_rel) A1 grid / data grid / tolerance: "
        + "; ".join(f"{a:.3f} / {m:.3f} / {t:.3f}" for a, m, t in zip(sa, sm, tol))
    )
    L += ["", "## Consistency rows", ""]
    L.append(
        f"- R_Lap(table) {f3(lap['R_Lap'])} against the band {f3(band['p2_5'])} – {f3(band['p97_5'])} (like for like): {'inside' if band['p2_5'] <= lap['R_Lap'] <= band['p97_5'] else 'outside'}"
    )
    rows = o["rows"]
    if "seed62000" in rows:
        s2 = rows["seed62000"]
        p2 = s2.get("posterior")
        txt = f"R_Lap {f3(s2['laplace']['R_Lap'])}"
        if p2:
            conv = s2["chain"]["converged"]
            txt += f"; R_post {f3(p2['R_post'])} ± {f3(p2['R_post_mc_err'])}" + (
                "" if conv else " (not converged: decides nothing)"
            )
        L.append(f"- seed62000 table: {txt}; round 2's R_GLADE {R_GLADE_62}")
    else:
        L.append("- seed62000 table: cut (cut order)")
    if "noise_seeds" in rows:
        v = [x["laplace"]["R_Lap"] for x in rows["noise_seeds"]["rows"]]
        L.append(
            f"- R_Lap on the seed61000 table over noise seeds {[x['noise_seed'] for x in rows['noise_seeds']['rows']]}: "
            + ", ".join(f3(x) for x in v)
        )
    else:
        L.append("- noise-seed row: cut (cut order)")
    if "population_only" in rows:
        L.append(
            f"- R_Lap, population-only information channel (seed61000, noise 192000): {f3(rows['population_only']['rows'][0]['laplace']['R_Lap'])}"
        )
    else:
        L.append("- population-only row: cut (cut order)")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
