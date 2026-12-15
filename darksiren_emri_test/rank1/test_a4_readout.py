"""Tests for A4's read-out and word (mission M329, A4 §9, §10)."""

import json
from pathlib import Path

import numpy as np

from analysis.rank1 import a4_readout as ro

REPO = Path(__file__).resolve().parents[2]


def test_band_is_round_3s() -> None:
    bd = ro.band(REPO)
    assert bd["p2_5"] == ro.BAND_LO and bd["p97_5"] == ro.BAND_HI


def test_word_rows_first_match_wins() -> None:
    assert ro.decide("no_result", True, True, False, 3.0, False)[0] == 1
    assert ro.decide("mismatch", True, True, False, 3.0, False)[0] == 2
    assert ro.decide("auto", False, False, True, 3.0, False)[0] == 3
    assert ro.decide("auto", True, False, True, 3.0, False)[0] == 4
    assert ro.decide("auto", True, True, True, 3.0, False)[0] == 5
    assert ro.decide("auto", True, True, False, ro.BAND_LO, False)[0] == 6
    assert ro.decide("auto", True, True, False, ro.BAND_HI, False)[0] == 6
    r, w = ro.decide("auto", True, True, False, 2.5, True)
    assert r == 7 and "below" in w and ro.NOT_BIT in w and ro.PROV in w
    assert "above" in ro.decide("auto", True, True, False, 4.5, False)[1]
    assert ro.NOT_BIT not in ro.decide("mismatch", True, True, False, 3.0, True)[1]


def test_settling_default_counts_only_blocks_by_the_limit() -> None:
    log = [
        {"steps": 1000, "tau_max": 40.0, "moved": 0.2, "wall_s": 30000.0},
        {"steps": 1250, "tau_max": 41.0, "moved": 0.02, "wall_s": 36000.0},
    ]
    assert ro.settling(log)["settled_by_limit"]
    log[1]["wall_s"] = 36000.5
    s = ro.settling(log)
    assert not s["settled_by_limit"] and s["late_settling"]


def _folder(tmp: Path, sd_h: float, sig_a4: float, settle_wall: float) -> Path:
    hd = tmp / "joint" / "headline_seed61000"
    hd.mkdir(parents=True)
    theta = [0.366, -1.1, 0.82, 7.48, 0.54]
    pre = {
        "map": {"theta": theta, "multimodal": False},
        "laplace": {"R_Lap": 2.16, "sd_cond": 0.0167, "sd_marg": 0.036},
    }
    (hd / "pre_chain.json").write_text(json.dumps(pre))
    log = [
        {"steps": 1250, "tau_max": 40.0, "moved": 0.5, "wall_s": 20000.0},
        {"steps": 1500, "tau_max": 41.0, "moved": 0.02, "wall_s": settle_wall},
    ]
    (hd / "chain_log.jsonl").write_text("\n".join(json.dumps(x) for x in log) + "\n")
    rng = np.random.default_rng(1)
    ch = np.tile(np.array(theta), (1418, 16, 1))
    ch[:, :, 0] = 0.60 + sd_h * rng.standard_normal((1418, 16))
    np.savez_compressed(hd / "chain.npz", chain=ch)
    fac = tmp / "factor"
    fac.mkdir()
    (fac / "best_fit_width.json").write_text(
        json.dumps(
            {
                "theta_hat": theta,
                "check_fiducials": {
                    "sd": 0.0383828,
                    "registered": 0.0383828,
                    "bit_identical": True,
                },
                "best_fit": {"sd": sig_a4, "mean": 0.37, "edge_mass": 0.0},
            }
        )
    )
    return tmp


def test_readout_agrees(tmp_path: Path) -> None:
    a4 = _folder(tmp_path, 0.05, 0.0167, 30000.0)
    r = ro.readout(a4, REPO, "auto", False)
    assert r["row"] == 6 and abs(r["F_A4"]["value"] - 0.05 / 0.0167) < 0.05
    assert r["beside_registered_R_post"]["source"] == "factor check"
    assert "AGREES" in ro.to_md(r)


def test_readout_late_settling_is_undefined(tmp_path: Path) -> None:
    a4 = _folder(tmp_path, 0.05, 0.0167, 37000.0)
    r = ro.readout(a4, REPO, "auto", False)
    assert r["row"] == 3 and "decides nothing" in ro.to_md(r)


def test_readout_failed_check(tmp_path: Path) -> None:
    a4 = _folder(tmp_path, 0.05, 0.0167, 30000.0)
    p = a4 / "factor" / "best_fit_width.json"
    d = json.loads(p.read_text())
    d["check_fiducials"]["bit_identical"] = False
    p.write_text(json.dumps(d))
    assert ro.readout(a4, REPO, "auto", False)["row"] == 4


def test_readout_at_support(tmp_path: Path) -> None:
    a4 = _folder(tmp_path, 0.2, 0.0167, 30000.0)
    assert ro.readout(a4, REPO, "auto", False)["row"] == 5
