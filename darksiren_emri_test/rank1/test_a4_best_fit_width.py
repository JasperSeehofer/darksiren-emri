"""Tests for A4 §4-A's best-fit conditional width (mission M329, D4 section 5)."""

from typing import Any

import numpy as np
import pytest

from analysis.rank1 import a4_best_fit_width as a4w
from analysis.rank1 import joint_likelihood as jl


def _toy(theta: Any, D: Any) -> float:
    """A smooth, non-Gaussian ln L in h whose peak and width depend on the nuisances."""
    t = np.asarray(theta)
    h0 = 0.6 + 0.1 * t[2] + 0.02 * t[1]
    s = 0.05 * (1.0 + 0.2 * t[3] ** 2)
    return float(-0.5 * ((t[0] - h0) / s) ** 2 - 0.3 * abs(t[0] - h0) / s)


def _gauss(theta: Any, D: Any) -> float:
    t = np.asarray(theta)
    return float(-0.5 * ((t[0] - (0.7 + 0.05 * t[2])) / 0.04) ** 2)


def test_fiducials_reproduce_landed_cond_sd(monkeypatch: pytest.MonkeyPatch) -> None:
    """(D4 3a) fixed point = fiducials gives the landed cond_sd, bit for bit."""
    monkeypatch.setattr(jl, "lnlike", _toy)
    got = a4w.cond_sd_at(None, jl.fid_vec(), n=101)
    want = jl.cond_sd(None, n=101)  # type: ignore[arg-type]
    assert got == want
    assert got["sd"] == want["sd"] and got["refined"] is True


def test_full_size_grid_matches_landed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(jl, "lnlike", _toy)
    assert a4w.cond_sd_at(None, jl.fid_vec())["sd"] == jl.cond_sd(None)["sd"]  # type: ignore[arg-type]


def test_gaussian_width_independent_of_fixed_point(monkeypatch: pytest.MonkeyPatch) -> None:
    """(D4 3b) Gaussian in h with a nuisance-dependent shift: width 0.04 at any fixed point."""
    monkeypatch.setattr(jl, "lnlike", _gauss)
    f = jl.fid_vec()
    other = f.copy()
    other[1:] = [-1.1, 0.8, 7.5, 0.54]
    for th in (f, other):
        r = a4w.cond_sd_at(None, th)
        assert abs(r["sd"] - 0.04) < 1e-6
        assert r["edge_mass"] < 1e-12


def test_fixed_point_moves_the_width(monkeypatch: pytest.MonkeyPatch) -> None:
    """The fixed point is really used: another nuisance point gives another width and mean."""
    monkeypatch.setattr(jl, "lnlike", _toy)
    f = jl.fid_vec()
    other = f.copy()
    other[2], other[3] = f[2] + 0.5, f[3] + 1.0
    a, c = a4w.cond_sd_at(None, f), a4w.cond_sd_at(None, other)
    assert a["sd"] != c["sd"] and a["mean"] != c["mean"]
    h_used = other.copy()
    h_used[0] = 0.99  # theta_fix[0] is not used
    assert a4w.cond_sd_at(None, h_used) == c
