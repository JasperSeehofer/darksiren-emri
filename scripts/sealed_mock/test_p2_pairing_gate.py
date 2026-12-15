"""Tests of the P2 pairing and invariance gate on made-up pools (no live path is read)."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import p2_pairing_gate as gate
import pandas as pd
import pytest

from darksiren_emri.physical_relations import dist_vectorized

ROWS_PER_TASK = 60


def make_record(folder: Path, seed: int = 336) -> None:
    """A 20-task pool at h = 0.73 with the column layout the injection campaign writes."""
    folder.mkdir()
    rng = np.random.default_rng(seed)
    for task in range(gate.K_TASKS):
        n = ROWS_PER_TASK
        z = rng.uniform(0.01, 1.5, n)
        d_l = dist_vectorized(z, h=gate.H_RECORD)
        pd.DataFrame(
            {
                "z": z,
                "M": 10.0 ** rng.uniform(4.5, 7.0, n),
                "phiS": rng.uniform(0.0, 2 * np.pi, n),
                "qS": np.arccos(rng.uniform(-1.0, 1.0, n)),
                "SNR": rng.lognormal(2.5, 0.8, n) / d_l,
                "h_inj": gate.H_RECORD,
                "luminosity_distance": d_l,
                "z_cut": 1.5,
                "code_rev": "a" * 40,
                "stratum": rng.choice(["a", "b", "c"], n, p=[0.5, 0.25, 0.25]),
                "t_plunge_yr": rng.uniform(0.0, 5.0, n),
                "p0": rng.uniform(8.0, 16.0, n),
            }
        ).to_csv(folder / gate.task_file(gate.H_RECORD, task), index=False)


def make_small(record: Path, folder: Path, *, rescale_snr: bool = True) -> None:
    """The same draws at h = 0.67: d_L from dist(z, h); SNR follows 1/d_L unless told not to."""
    folder.mkdir()
    for task in range(gate.K_TASKS):
        src = record / gate.task_file(gate.H_RECORD, task)
        text = pd.read_csv(src, dtype=str)
        num = pd.read_csv(src, float_precision="round_trip")
        d_l = dist_vectorized(num["z"].to_numpy(), h=gate.H_SMALL)
        text["luminosity_distance"] = d_l
        text["h_inj"] = gate.H_SMALL
        if rescale_snr:
            text["SNR"] = num["SNR"].to_numpy() * num["luminosity_distance"].to_numpy() / d_l
        text.to_csv(folder / gate.task_file(gate.H_SMALL, task), index=False)


def make_manifest(record: Path, path: Path) -> str:
    path.write_text(
        "".join(f"{gate.file_md5(p)}  {p.name}\n" for p in sorted(record.glob("*.csv")))
    )
    return gate.file_md5(path)


@pytest.fixture
def pools(tmp_path: Path) -> tuple[Path, Path, Path, str]:
    record, small, manifest = tmp_path / "record", tmp_path / "small", tmp_path / "manifest.md5"
    make_record(record)
    make_small(record, small)
    return small, record, manifest, make_manifest(record, manifest)


def edit_small(small: Path, task: int, column: str, n_rows: int, value: str) -> None:
    path = small / gate.task_file(gate.H_SMALL, task)
    frame = pd.read_csv(path, dtype=str)
    frame.loc[: n_rows - 1, column] = value
    frame.to_csv(path, index=False)


def test_paired_pool_passes(pools: tuple[Path, Path, Path, str]) -> None:
    small, record, manifest, pin = pools
    out = gate.run_gate(small, record, manifest, manifest_md5=pin)
    assert out["verdict"] == gate.PASS
    assert out["match_fraction"] == 1.0
    assert out["rows_small"] == out["rows_record"] == gate.K_TASKS * ROWS_PER_TASK
    # Horizons agree to rounding, so no row crosses a d_L centre: the difference is rounding too.
    assert out["max_abs_delta_pdet"] < 1e-9
    print("PASS fixture: max |delta p_det| =", out["max_abs_delta_pdet"])


def test_snr_not_rescaled_fails(tmp_path: Path) -> None:
    record, small, manifest = tmp_path / "record", tmp_path / "small", tmp_path / "m.md5"
    make_record(record)
    make_small(record, small, rescale_snr=False)
    out = gate.run_gate(small, record, manifest, manifest_md5=make_manifest(record, manifest))
    assert out["match_fraction"] == 1.0
    assert out["verdict"] == gate.FAIL
    # All horizons are 0.73/0.67 too large: a common rescaling must not cancel in the comparison.
    assert out["max_abs_delta_pdet"] > 0.02
    print("FAIL fixture: max |delta p_det| =", out["max_abs_delta_pdet"])


def test_ten_percent_redrawn_is_unpaired(pools: tuple[Path, Path, Path, str]) -> None:
    small, record, manifest, pin = pools
    for task in range(gate.K_TASKS):
        edit_small(small, task, "phiS", ROWS_PER_TASK // 10, "0.123")
    out = gate.run_gate(small, record, manifest, manifest_md5=pin)
    assert out["match_fraction"] == pytest.approx(0.90)
    assert out["verdict"] == gate.UNPAIRED
    assert out["max_abs_delta_pdet"] is None


def test_record_file_off_manifest_is_refused(pools: tuple[Path, Path, Path, str]) -> None:
    small, record, manifest, pin = pools
    with (record / gate.task_file(gate.H_RECORD, 7)).open("a") as fh:
        fh.write("\n")
    with pytest.raises(gate.GateError, match="task_7"):
        gate.run_gate(small, record, manifest, manifest_md5=pin)
    with pytest.raises(gate.GateError, match="pinned"):
        gate.run_gate(small, record, manifest)  # the registered pin refuses a made-up manifest


def test_pilot_reads_one_task_only(
    pools: tuple[Path, Path, Path, str],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    small, record, manifest, pin = pools
    for task in range(1, gate.K_TASKS):
        (small / gate.task_file(gate.H_SMALL, task)).unlink()
    out = gate.run_gate(small, record, manifest, manifest_md5=pin, pilot=True)
    assert out["verdict"] == gate.PILOT_PASS
    assert out["rows_small"] == ROWS_PER_TASK
    assert out["max_abs_delta_pdet"] is None
    edit_small(small, 0, "z", ROWS_PER_TASK, "0.5")
    out = gate.run_gate(small, record, manifest, manifest_md5=pin, pilot=True)
    assert out["verdict"] == gate.PILOT_FAIL

    # The command line: first line says pilot, JSON is written, and is never overwritten.
    monkeypatch.setattr(gate, "provenance", lambda: {"head": "test"})
    monkeypatch.setattr(gate, "run_gate", lambda *a, **k: out)
    target = small.parent / "gate.json"
    args = ["--pilot", "--small", str(small), "--record", str(record), "--out", str(target)]
    assert gate.main(args) == 3
    assert capsys.readouterr().out.splitlines()[0].startswith("PILOT MODE")
    assert json.loads(target.read_text())["verdict"] == gate.PILOT_FAIL
    assert gate.main(args) == 2


def test_code_rev_and_missing_columns_unpair_as_e5_is_worded(
    pools: tuple[Path, Path, Path, str],
) -> None:
    """E-5 compares every column but three, so a provenance difference alone unpairs the pools."""
    small, record, manifest, pin = pools
    for task in range(gate.K_TASKS):
        edit_small(small, task, "code_rev", ROWS_PER_TASK, "b" * 40)
    out = gate.run_gate(small, record, manifest, manifest_md5=pin)
    assert out["verdict"] == gate.UNPAIRED
    assert out["match_fraction"] == 0.0
    assert out["match_fraction_draw_columns"] == 1.0

    for path in record.glob("*.csv"):
        pd.read_csv(path, dtype=str).drop(columns=["t_plunge_yr", "p0"]).to_csv(path, index=False)
    out = gate.run_gate(small, record, manifest, manifest_md5=make_manifest(record, manifest))
    assert out["verdict"] == gate.UNPAIRED
    assert out["columns_only_in_small"] == ["p0", "t_plunge_yr"]
    assert out["match_fraction_draw_columns"] == 1.0


def test_list_md5_order_is_the_manifest_order() -> None:
    """The fingerprint's file order reproduces the tracked manifest's own order."""
    names = [line.split()[1] for line in gate.DEFAULT_MANIFEST.read_text().splitlines()]
    assert sorted(names, key=gate._collation_key) == names
    assert gate.file_md5(gate.DEFAULT_MANIFEST) == gate.MANIFEST_MD5
