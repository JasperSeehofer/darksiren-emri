"""Tests for the A2 regularity settle run (mission M316): outcome rule, paired bootstrap,
and the channel-subset reproducibility that makes sets 1-16 A1's sets."""

import numpy as np
import numpy.typing as npt
import pytest

from analysis.rank1 import a2_settle as a2
from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef


def test_outcome_rule() -> None:
    """The three registered outcomes of A2 item 4."""
    assert a2.outcome(-0.02, 0.03) == "regular at K = 128"
    assert a2.outcome(0.05, 0.025) == "regular at K = 128"
    assert a2.outcome(-0.30, 0.05) == "non-regular, confirmed at K = 128"
    assert a2.outcome(-0.124, 0.062) == "unsettled at K = 128"
    assert a2.outcome(0.11, 0.0) == "non-regular, confirmed at K = 128"


def _spd_sets(rng: np.random.Generator, K: int) -> npt.NDArray[np.float64]:
    base = np.diag([600.0, 44.0, 360.0, 1.0, 1.0])
    base[0, 1] = base[1, 0] = -0.99 * np.sqrt(600 * 44)
    out = []
    for _ in range(K):
        A = rng.normal(size=(5, 5)) * 0.5
        out.append(base + A @ A.T)
    return np.stack(out)


def test_identical_estimators_give_zero_gap() -> None:
    """F_H = F_OPG on every set => g = 0 and its paired bootstrap s.e. = 0."""
    F = _spd_sets(np.random.default_rng(3), 16)
    ro, rh, g = a2.gap(F.mean(0), F.mean(0))
    assert g == 0.0 and ro == rh
    assert a2.boot_se_g(F, F, n_boot=50) == 0.0


def test_boot_se_shrinks_with_K() -> None:
    """The paired bootstrap s.e. falls roughly as 1/sqrt(K)."""
    rng = np.random.default_rng(5)
    Fo = _spd_sets(rng, 128)
    Fh = _spd_sets(rng, 128)
    s16 = a2.boot_se_g(Fo[:16], Fh[:16], n_boot=200)
    s128 = a2.boot_se_g(Fo, Fh, n_boot=200)
    assert s128 < s16


def test_boot_se_R_is_positive_for_varying_sets() -> None:
    """Regression: the R_OPG bootstrap uses one generator, so resamples differ (s.e. > 0)."""
    F = _spd_sets(np.random.default_rng(7), 32)
    assert a2.boot_se_R(F, n_boot=100) > 0.0


def test_opg_sets_matches_budget() -> None:
    S = np.random.default_rng(1).normal(size=(2, 30, 6))
    got = a2.opg_sets(S)
    assert got.shape == (2, 5, 5)
    np.testing.assert_allclose(got[1], b.fisher_opg(S[1], np.zeros(6))[:5, :5])


@pytest.fixture(scope="module")
def cal() -> ef.Calib:
    return ef.Calib(
        table="synthetic",
        kappa0=-1.3,
        sel=b.Selection(np.log(6.0), 0.3, 0.0, 0.45),
        zmax=3.0,
        pdet_edge_3=0.0,
        c_tab=np.array([0.5, 1.0, 2.0]),
        aeff_tab=np.array([1e-4, 2e-4, 3e-4]),
        snr_tab=np.array([30.0, 40.0, 50.0]),
        n_table=3,
    )


def test_glade_scores_independent_of_channel_subset(cal: ef.Calib) -> None:
    """Sets 1-16 are A1's sets: the GLADE+ channel alone reproduces the multi-channel run."""
    one = ef.run_set(cal, 192200, 40, ["GLADE+ today"])
    many = ef.run_set(cal, 192200, 40, ["POP", "GLADE+ today"])
    assert np.array_equal(one["GLADE+ today"]["scores"], many["GLADE+ today"]["scores"])
    assert np.array_equal(one["GLADE+ today"]["F_H"], many["GLADE+ today"]["F_H"])
