"""Rank-1 amendment A4: the run's start compared with round 3 (A4 §6, §7, §8; mission M329).

Registered by `.planning/missions/M192/PREREGISTRATION_RANK1_AMENDMENT_A4_20261211.md`.
Round 3's files are read in place, md5-pinned (A4 §5), never written.

Step S (A4 §6): (a) ``pre_chain.json`` byte-identical to round 3's; (b) the chain-log line at 250
steps: ``steps``, the five tau, ``tau_max`` and ``moved`` equal round 3's first line (``wall_s``
excluded); (c) the stored samples on the steps both stored equal round 3's (``numpy.array_equal``).
Step L (A4 §7): the chain-log lines at 250, 500, 750 and 1,000 steps and the samples on the steps
both stored (from the later burn-in to step 999); (a) as well.

Open ruling (i), the owner's words: "Read within a stated tolerance — and only if we can explain
why it mismatches." This module computes A4 §8's stated tolerance (MAP h within 0.0039 of round
3's, R_Lap(table) within 1 % relative) and reports it; whether a cause is explained is not a
computation and is left to the executor's written verdict (gate S).

usage (from the repo root):
  python -m analysis.rank1.a4_compare --new <A4 folder>/first_block/headline_seed61000 --stage S --out <A4 folder>/first_block/COMPARISON.json
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import numpy as np

R3_DIR = Path("results/rank1_r3_20261210/joint/headline_seed61000")
R3_PINS = {
    "pre_chain.json": "604cc8c97d4e9f004357e3cb671c9077",
    "chain_log.jsonl": "5d5916aef407854ddbb669d3df652110",
    "chain.npz": "709fd682ecd01232ad9dde66f28dddcf",
    "headline.json": "55a6337d34544e1e39e2574af13aecd3",
}
R3_BURN = 88
R3_STEPS = 1000
R3_H_MAP = 0.36592073310268197
R3_R_LAP = 2.1562451190337844
TOL_H = 0.0039  # A3 §6's restart-agreement tolerance, 0.1 sigma_h,cond (A4 §8, i-b)
TOL_R_LAP_REL = 0.01
LOG_KEYS = ("steps", "tau", "tau_max", "moved")


def md5(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()


def check_r3_pins(repo: Path) -> dict[str, str]:
    got = {k: md5(repo / R3_DIR / k) for k in R3_PINS}
    bad = {k: v for k, v in got.items() if v != R3_PINS[k]}
    if bad:
        raise SystemExit(f"STOP: round 3's pinned files differ: {bad}")
    return got


def read_log(path: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def _same(x: Any, y: Any) -> bool:
    """Exact equality for JSON values, nan == nan and inf == inf."""
    if isinstance(x, list) and isinstance(y, list):
        return len(x) == len(y) and all(_same(a, c) for a, c in zip(x, y))
    if isinstance(x, float) and isinstance(y, float) and math.isnan(x) and math.isnan(y):
        return True
    return bool(x == y)


def compare_log(new: list[dict[str, Any]], ref: list[dict[str, Any]], upto: int) -> dict[str, Any]:
    rows = []
    for r in ref:
        if r["steps"] > upto:
            break
        n = next((x for x in new if x["steps"] == r["steps"]), None)
        if n is None:
            rows.append({"steps": r["steps"], "present": False, "equal": False})
            continue
        diff = {k: (n.get(k), r[k]) for k in LOG_KEYS if not _same(n.get(k), r[k])}
        rows.append({"steps": r["steps"], "present": True, "equal": not diff, "diff": diff})
    return {"rows": rows, "all_equal": bool(rows) and all(x["equal"] for x in rows)}


def burn_of(log: list[dict[str, Any]]) -> int:
    """The landed burn-in: ceil(2 tau_max) of the last block (joint_likelihood.run_chain)."""
    return int(np.ceil(2 * log[-1]["tau_max"]))


def compare_samples(
    new: np.ndarray, new_burn: int, ref: np.ndarray, ref_burn: int, last_step: int
) -> dict[str, Any]:
    """Samples on steps [max(burns), last_step] stored by both; arrays are (steps, walkers, 5)
    starting at their own burn-in."""
    lo = max(new_burn, ref_burn)
    hi = min(last_step, new_burn + len(new) - 1, ref_burn + len(ref) - 1)
    out: dict[str, Any] = {
        "from_step": lo,
        "to_step": hi,
        "new_burn": new_burn,
        "ref_burn": ref_burn,
    }
    if hi < lo:
        out.update({"overlap": False, "equal": None})
        return out
    a = new[lo - new_burn : hi - new_burn + 1]
    r = ref[lo - ref_burn : hi - ref_burn + 1]
    eq = bool(np.array_equal(a, r))
    out.update({"overlap": True, "n_steps": hi - lo + 1, "equal": eq})
    if not eq:
        d = np.abs(a - r)
        rows = np.nonzero(np.any(d.reshape(len(d), -1) != 0, axis=1))[0]
        out["first_differing_step"] = int(lo + rows[0])
        out["max_abs_diff"] = float(np.nanmax(d))
    return out


def compare(new_dir: Path, stage: str, repo: Path) -> dict[str, Any]:
    pins = check_r3_pins(repo)
    ref_dir = repo / R3_DIR
    res: dict[str, Any] = {"stage": stage, "new_dir": str(new_dir), "r3_md5": pins}
    pc_new = new_dir / "pre_chain.json"
    res["new_md5"] = {
        p.name: md5(p)
        for p in sorted(new_dir.iterdir())
        if p.is_file() and p.name != "run_metadata.json"
    }
    a_bytes = pc_new.exists() and pc_new.read_bytes() == (ref_dir / "pre_chain.json").read_bytes()
    a: dict[str, Any] = {"present": pc_new.exists(), "byte_identical": bool(a_bytes)}
    if pc_new.exists():
        pn = json.loads(pc_new.read_text())
        pr = json.loads((ref_dir / "pre_chain.json").read_text())
        a["fields_equal"] = {k: _same(pn.get(k), pr[k]) for k in pr}
        h_new = float(pn["map"]["theta"][0])
        r_new = float(pn["laplace"]["R_Lap"])
        a["h_map"] = {"new": h_new, "r3": R3_H_MAP, "diff": h_new - R3_H_MAP}
        a["R_Lap"] = {"new": r_new, "r3": R3_R_LAP, "rel_diff": r_new / R3_R_LAP - 1}
        a["within_tolerance"] = bool(
            abs(h_new - R3_H_MAP) <= TOL_H and abs(r_new / R3_R_LAP - 1) <= TOL_R_LAP_REL
        )
    res["a_pre_chain"] = a
    upto = 250 if stage == "S" else R3_STEPS
    log_p = new_dir / "chain_log.jsonl"
    new_log = read_log(log_p) if log_p.exists() else []
    ref_log = read_log(ref_dir / "chain_log.jsonl")
    res["b_chain_log"] = compare_log(new_log, ref_log, upto)
    npz = new_dir / "chain.npz"
    if npz.exists() and new_log:
        new_chain = np.load(npz)["chain"]
        ref_chain = np.load(ref_dir / "chain.npz")["chain"]
        last = min(upto, R3_STEPS) - 1
        res["c_samples"] = compare_samples(new_chain, burn_of(new_log), ref_chain, R3_BURN, last)
    else:
        res["c_samples"] = {"overlap": None, "equal": None, "missing": True}
    c = res["c_samples"]
    c_ok = c.get("equal") is True or (stage == "L" and c.get("overlap") is False)
    res["files_complete"] = bool(pc_new.exists() and new_log and npz.exists())
    res["bit_identical"] = bool(a["byte_identical"] and res["b_chain_log"]["all_equal"] and c_ok)
    res["within_tolerance"] = bool(a.get("within_tolerance", False))
    if not res["files_complete"]:
        res["rule"] = "FILES MISSING (A4 §6/§7: resubmit once, unchanged, into its own folder)"
    elif res["bit_identical"]:
        res["rule"] = "PASS: bit-identical to round 3 (A4 §6 (a)-(c))"
    elif res["within_tolerance"]:
        res["rule"] = (
            "NOT BIT-IDENTICAL, WITHIN A4 §8's STATED TOLERANCE: GO only with a documented cause "
            "(ruling (i)); otherwise MISMATCH"
        )
    else:
        res["rule"] = "MISMATCH (A4 §8, §10 row 2)"
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--new", type=Path, required=True)
    ap.add_argument("--stage", choices=["S", "L"], required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--repo", type=Path, default=Path("."))
    args = ap.parse_args(argv)
    res = compare(args.new, args.stage, args.repo)
    args.out.write_text(json.dumps(res, indent=2, default=float))
    print(res["rule"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
