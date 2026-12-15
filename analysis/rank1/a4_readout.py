"""Rank-1 amendment A4: the read-out of the long chain (A4 §4, §9, §10; mission M329).

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md`, width
variant A (§4-A). Derivation of the redefined factor: D4,
`docs/derivations/rank1_information_budget_ADDENDUM_A4_20261213.md` (presented / PENDING-AUTHOR).
Every number is provisional (C-10).

Reads this run's files from the A4 folder (``joint/headline_seed61000/``: ``pre_chain.json``,
``chain_log.jsonl``, ``chain.npz``, ``headline.json`` if written; ``factor/best_fit_width.json``)
and the model band from round 3's read-out in place (md5-pinned). The landed
``joint_readout.py`` is not used for A4's word (A4 §5).

F_A4 = s.d. of h over the pooled post-burn-in chain / sigma_A4 (the conditional s.d. of h with
the population at the table's best fit); its Monte Carlo error by the landed batch means.
Settled (A4 §9 default): the code's settling test met at a block whose end (``wall_s``) is at most
36,000 s. The word: A4 §10, first match wins.

usage (from the repo root):
  python -m analysis.rank1.a4_readout --a4 results/rank1_a4_<YYYYMMDD> [--status auto|no_result|mismatch] [--not_bit_identical]
"""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt

from analysis.rank1 import joint_likelihood as jl

Arr = npt.NDArray[np.float64]

A4_FILE = ".planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md"
R3_READOUT = Path("results/rank1_r3_20261210/JOINT_LIKELIHOOD_READOUT.json")
R3_READOUT_MD5 = "6be07d9c70fba165fd205fbf89924be1"
BAND_LO = 2.541154091704266
BAND_HI = 4.462963844569878
LIMIT_S = 600 * 60.0
NONGAUSS = 0.10
PROV = "provisional (C-10)"
NOT_BIT = "not bit-identical to round 3 (read as a new chain)"


def band(repo: Path) -> dict[str, float]:
    p = repo / R3_READOUT
    got = hashlib.md5(p.read_bytes()).hexdigest()
    if got != R3_READOUT_MD5:
        raise SystemExit(f"STOP: {R3_READOUT} md5 {got} != {R3_READOUT_MD5}")
    bd = json.loads(p.read_text())["band"]
    if bd["p2_5"] != BAND_LO or bd["p97_5"] != BAND_HI:
        raise SystemExit("STOP: round 3's band edges differ from A4 §2's values")
    return {
        "p2_5": bd["p2_5"],
        "p97_5": bd["p97_5"],
        "median": bd["median"],
        "n_sets": bd["n_sets"],
    }


def settling(log: list[dict[str, Any]]) -> dict[str, Any]:
    """The code's test (joint_likelihood.run_chain) per block, read under A4 §9's default."""
    met = [r for r in log if r["steps"] >= 30 * r["tau_max"] and r["moved"] < 0.05]
    first = met[0] if met else None
    return {
        "test_met": first is not None,
        "test_met_at_steps": first["steps"] if first else None,
        "test_met_at_wall_s": first["wall_s"] if first else None,
        "settled_by_limit": bool(first is not None and first["wall_s"] <= LIMIT_S),
        "late_settling": bool(first is not None and first["wall_s"] > LIMIT_S),
        "steps": log[-1]["steps"] if log else 0,
        "tau_max": log[-1]["tau_max"] if log else None,
        "tau_history": [(r["steps"], r["tau_max"], r["moved"], r["wall_s"]) for r in log],
    }


def decide(
    status: str,
    settled: bool,
    factor_ok: bool,
    touches: bool,
    F: float | None,
    not_bit: bool,
) -> tuple[int, str]:
    """A4 §10, first match wins."""
    tail = f"; {NOT_BIT}" if not_bit else ""
    if status == "no_result":
        return 1, f"NO RESULT (A4), {PROV}"
    if status == "mismatch":
        return 2, f"MISMATCH (A4), {PROV}"
    if not settled:
        return 3, f"UNDEFINED (A4: not settled at the 600-minute limit), {PROV}{tail}"
    if not factor_ok or F is None or not np.isfinite(F):
        return 4, f"UNDEFINED (A4: factor check failed), {PROV}{tail}"
    if touches:
        return 5, f"UNDEFINED (A4: 99 % interval at the h support), {PROV}{tail}"
    if BAND_LO <= F <= BAND_HI:
        return 6, f"AGREES (A4), {PROV}{tail}"
    if F < BAND_LO:
        return 7, (
            f"DIFFERS (A4), below: R_Lap(table) outside on the same side: round 1's misfit is a "
            f"candidate, not a finding; {PROV}{tail}"
        )
    return 7, f"DIFFERS (A4), above: R_Lap(table) outside on the other side; {PROV}{tail}"


def readout(a4: Path, repo: Path, status: str, not_bit: bool) -> dict[str, Any]:
    bd = band(repo)
    res: dict[str, Any] = {
        "registration": A4_FILE,
        "width_variant": "A",
        "band": bd,
        "status_in": status,
        "not_bit_identical": not_bit,
    }
    hd = a4 / "joint" / "headline_seed61000"
    if status in ("no_result", "mismatch"):
        row, word = decide(status, False, False, False, None, not_bit)
        res.update({"row": row, "word": word})
        return res
    pre = json.loads((hd / "pre_chain.json").read_text())
    log = jl_log(hd / "chain_log.jsonl")
    st = settling(log)
    head_p = hd / "headline.json"
    head = json.loads(head_p.read_text()) if head_p.exists() else None
    st["code_flag_converged"] = head["chain"]["converged"] if head else None
    res["settling"] = st
    theta_hat = [float(x) for x in pre["map"]["theta"]]
    lap = pre["laplace"]
    res["map"] = {"theta": theta_hat, "multimodal": pre["map"]["multimodal"]}
    res["laplace"] = lap
    fac_p = a4 / "factor" / "best_fit_width.json"
    fac = json.loads(fac_p.read_text()) if fac_p.exists() else None
    factor_ok = bool(
        fac is not None
        and fac["check_fiducials"]["bit_identical"]
        and fac["theta_hat"] == theta_hat
        and np.isfinite(fac["best_fit"]["sd"])
        and fac["best_fit"]["sd"] > 0
    )
    res["factor_check"] = {
        "present": fac is not None,
        "fiducial_sd": fac["check_fiducials"]["sd"] if fac else None,
        "fiducial_registered": fac["check_fiducials"]["registered"] if fac else None,
        "bit_identical": fac["check_fiducials"]["bit_identical"] if fac else None,
        "theta_hat_matches_pre_chain": (fac["theta_hat"] == theta_hat) if fac else None,
        "ok": factor_ok,
    }
    chain = np.load(hd / "chain.npz")["chain"]
    hs = chain[:, :, 0]
    tau_max = float(log[-1]["tau_max"])
    q = np.percentile(hs, [0.5, 99.5])
    touches = bool(q[0] < jl.H_LO + jl.EDGE or q[1] > jl.H_HI - jl.EDGE)
    sd_h = float(np.std(hs))
    res["posterior"] = {
        "sd_h": sd_h,
        "mean_h": float(np.mean(hs)),
        "q005": float(q[0]),
        "q995": float(q[1]),
        "touches_support": touches,
        "n_steps_stored": int(chain.shape[0]),
        "burn": int(np.ceil(2 * tau_max)),
    }
    F: float | None = None
    if fac is not None:
        sig_a4 = float(fac["best_fit"]["sd"])
        F, F_err = jl.batch_R(hs, sig_a4)
        res["F_A4"] = {
            "value": F,
            "mc_err": F_err,
            "sigma_A4": sig_a4,
            "sigma_A4_mean_h": fac["best_fit"]["mean"],
            "sigma_A4_edge_mass": fac["best_fit"]["edge_mass"],
        }
        res["kappa_curve_A4"] = [jl.reweight(chain, sig_a4, tau_max, s) for s in (0.125, 0.25, 0.5)]
    # beside, never deciding
    if np.isfinite(lap["sd_cond"]):
        Fc, Fc_err = jl.batch_R(hs, float(lap["sd_cond"]))
        res["beside_curvature"] = {"value": Fc, "mc_err": Fc_err, "sd_cond": lap["sd_cond"]}
    fid_sd = head["cond"]["sd"] if head else (fac["check_fiducials"]["sd"] if fac else None)
    if fid_sd is not None:
        Rp, Rp_err = jl.batch_R(hs, float(fid_sd))
        res["beside_registered_R_post"] = {
            "value": Rp,
            "mc_err": Rp_err,
            "fiducial_cond_sd": fid_sd,
            "source": "headline.json" if head else "factor check",
        }
        res["kappa_curve_fiducial"] = [
            jl.reweight(chain, float(fid_sd), tau_max, s) for s in (0.125, 0.25, 0.5)
        ]
    if F is not None and np.isfinite(lap["R_Lap"]):
        res["flag_non_gaussian"] = bool(abs(F / lap["R_Lap"] - 1) > NONGAUSS)
    row, word = decide(status, st["settled_by_limit"], factor_ok, touches, F, not_bit)
    res.update({"row": row, "word": word})
    return res


def jl_log(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def to_md(res: dict[str, Any]) -> str:
    bd = res["band"]
    L = [
        "# A4 read-out — Rank 1, round 3's headline chain on the cluster (M329)",
        "",
        f"**Word on record: {res['word']}.** Round 3's UNDEFINED stays on record unchanged beside it.",
        "",
    ]
    if "F_A4" in res:
        f = res["F_A4"]
        dec = "" if res["row"] in (5, 6, 7) else " — decides nothing (A4 §10)"
        L.append(
            f"F_A4 = {f['value']:.4f} ± {f['mc_err']:.4f} (one table, provisional){dec}, beside the "
            f"model band {bd['p2_5']:.4f}–{bd['p97_5']:.4f} (round 3's 32 sets, median {bd['median']:.4f})."
        )
        L.append("")
    L += [
        f"Registration: `{res['registration']}`, width variant A (a new grid width at the table's best fit).",
        f"A4 §10 row: {res['row']}.",
        "",
    ]
    if "settling" in res:
        st = res["settling"]
        L += [
            "## Settling (A4 §9 default: test met at a block ending by 36,000 s)",
            "",
            f"- steps {st['steps']}, last tau_max {st['tau_max']}; test met: {st['test_met']}"
            f" (at {st['test_met_at_steps']} steps, wall {st['test_met_at_wall_s']} s);"
            f" settled by the limit: {st['settled_by_limit']}; late settling: {st['late_settling']};"
            f" the code's own flag: {st['code_flag_converged']}",
            "",
            "| steps | tau_max | moved | wall_s |",
            "|---|---|---|---|",
        ]
        L += [f"| {s} | {t:.2f} | {m:.4f} | {w:.0f} |" for s, t, m, w in st["tau_history"]]
        L.append("")
    if "factor_check" in res:
        fc = res["factor_check"]
        L += [
            "## The factor's check (A4 §4-A)",
            "",
            f"- fixed point at the fiducials: {fc['fiducial_sd']!r} vs registered {fc['fiducial_registered']!r};"
            f" bit-identical: {fc['bit_identical']}; θ̂ matches pre_chain.json: {fc['theta_hat_matches_pre_chain']};"
            f" ok: {fc['ok']}",
            "",
        ]
    L += ["## Beside, never deciding", ""]
    if "beside_curvature" in res:
        c = res["beside_curvature"]
        L.append(
            f"- curvature width at θ̂ (1/√H_hh = {c['sd_cond']!r}): ratio {c['value']:.4f} ± {c['mc_err']:.4f}"
        )
    if "beside_registered_R_post" in res:
        r = res["beside_registered_R_post"]
        L.append(
            f"- registered R_post (fiducial denominator {r['fiducial_cond_sd']!r}, {r['source']}): "
            f"{r['value']:.4f} ± {r['mc_err']:.4f}"
        )
    if "laplace" in res:
        L.append(f"- R_Lap(table) {res['laplace']['R_Lap']:.4f}; MAP θ̂ {res['map']['theta']}")
    if "flag_non_gaussian" in res:
        L.append(f"- non-Gaussian flag (|F_A4/R_Lap − 1| > 0.10): {res['flag_non_gaussian']}")
    if "posterior" in res:
        p = res["posterior"]
        L.append(
            f"- posterior h: mean {p['mean_h']:.4f}, s.d. {p['sd_h']:.5f}; 99 % [{p['q005']:.4f}, {p['q995']:.4f}];"
            f" touches support: {p['touches_support']}"
        )
    L += ["", "Every number here is provisional (C-10); D3 and D4 await the owner.", ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--a4", type=Path, required=True)
    ap.add_argument("--repo", type=Path, default=Path("."))
    ap.add_argument("--status", choices=["auto", "no_result", "mismatch"], default="auto")
    ap.add_argument("--not_bit_identical", action="store_true")
    args = ap.parse_args(argv)
    res = readout(args.a4, args.repo, args.status, args.not_bit_identical)
    (args.a4 / "A4_READOUT.json").write_text(json.dumps(res, indent=2, default=float))
    (args.a4 / "A4_READOUT.md").write_text(to_md(res))
    print(res["word"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
