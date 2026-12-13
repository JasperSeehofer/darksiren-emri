"""Tests for A4's comparison with round 3 (mission M329, A4 §6-§8)."""

import json
import shutil
from pathlib import Path

import numpy as np
import pytest

from analysis.rank1 import a4_compare as cmp

REPO = Path(__file__).resolve().parents[2]
R3 = REPO / cmp.R3_DIR


def _step_s_copy(tmp: Path) -> Path:
    """What a bit-identical Step S would write: round 3's pre_chain, first log line, steps 43-249."""
    d = tmp / "headline_seed61000"
    d.mkdir()
    shutil.copy(R3 / "pre_chain.json", d / "pre_chain.json")
    first = (R3 / "chain_log.jsonl").read_text().splitlines()[0]
    (d / "chain_log.jsonl").write_text(first + "\n")
    ref = np.load(R3 / "chain.npz")["chain"]  # steps 88..999
    burn = int(np.ceil(2 * json.loads(first)["tau_max"]))
    fake = np.full((250 - burn, ref.shape[1], ref.shape[2]), np.nan)
    fake[88 - burn :] = ref[: 250 - 88]
    np.savez_compressed(d / "chain.npz", chain=fake)
    return d


def test_r3_pins_hold() -> None:
    cmp.check_r3_pins(REPO)


def test_identical_start_passes(tmp_path: Path) -> None:
    d = _step_s_copy(tmp_path)
    r = cmp.compare(d, "S", REPO)
    assert r["bit_identical"] and r["rule"].startswith("PASS")
    assert r["c_samples"]["from_step"] == 88 and r["c_samples"]["to_step"] == 249


def test_one_bit_in_samples_is_a_mismatch(tmp_path: Path) -> None:
    d = _step_s_copy(tmp_path)
    ch = np.load(d / "chain.npz")["chain"]
    ch[-1, 0, 0] = np.nextafter(ch[-1, 0, 0], 1.0)
    np.savez_compressed(d / "chain.npz", chain=ch)
    r = cmp.compare(d, "S", REPO)
    assert not r["bit_identical"]
    assert r["c_samples"]["first_differing_step"] == 249
    # pre_chain identical, so the tolerance holds: GO only with a documented cause
    assert r["within_tolerance"] and "documented cause" in r["rule"]


def test_moved_map_fails_tolerance(tmp_path: Path) -> None:
    d = _step_s_copy(tmp_path)
    pc = json.loads((d / "pre_chain.json").read_text())
    pc["map"]["theta"][0] += 0.01
    (d / "pre_chain.json").write_text(json.dumps(pc))
    r = cmp.compare(d, "S", REPO)
    assert not r["within_tolerance"] and r["rule"].startswith("MISMATCH")


def test_missing_files(tmp_path: Path) -> None:
    d = _step_s_copy(tmp_path)
    (d / "chain.npz").unlink()
    r = cmp.compare(d, "S", REPO)
    assert r["rule"].startswith("FILES MISSING")


def test_log_compare_ignores_wall(tmp_path: Path) -> None:
    ref = cmp.read_log(R3 / "chain_log.jsonl")
    new = [dict(x, wall_s=1.0) for x in ref]
    assert cmp.compare_log(new, ref, 1000)["all_equal"]
    new[2]["tau_max"] += 1e-12
    out = cmp.compare_log(new, ref, 1000)
    assert not out["all_equal"] and not out["rows"][2]["equal"]


@pytest.mark.parametrize("burn_new", [43, 120])
def test_sample_overlap_bounds(burn_new: int) -> None:
    ref = np.arange(912 * 2 * 1, dtype=float).reshape(912, 2, 1)
    new = (
        ref[burn_new - 88 :]
        if burn_new >= 88
        else np.concatenate([np.zeros((88 - burn_new, 2, 1)), ref])
    )
    r = cmp.compare_samples(new, burn_new, ref, 88, 999)
    assert r["equal"] and r["from_step"] == max(88, burn_new) and r["to_step"] == 999
