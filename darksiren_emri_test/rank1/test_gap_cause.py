"""Tests for the Rank-1 round-3 gap-cause diagnostics (mission M320, amendment A3 section 3)."""

import numpy as np

from analysis.rank1 import budget as b
from analysis.rank1 import expected_fisher as ef
from analysis.rank1 import gap_cause as gc


def _cal() -> ef.Calib:
    return ef.Calib(
        table="synthetic",
        kappa0=-1.3,
        sel=b.Selection(c0=float(np.log(6.0)), c1=0.3, c2=0.0, sig=0.45),
        zmax=3.0,
        pdet_edge_3=0.0,
        c_tab=np.array([0.5, 1.0, 2.0]),
        aeff_tab=np.array([1e-4, 2e-4, 3e-4]),
        snr_tab=np.array([30.0, 40.0, 50.0]),
        n_table=3,
    )


def test_unlinked_draw_repeats_generator_calls() -> None:
    """Same z, M, d_L, SNR and sky area as A1's draw; only sigma_dL changes; the generator ends
    in the same state (calls repeated in number and order)."""
    cal = _cal()
    r1, r2 = np.random.default_rng(5), np.random.default_rng(5)
    ref = ef.draw_events(cal, 500, r1)
    sig_tab = np.array([0.01, 0.02, 0.05, 0.1])
    ev = gc.draw_events_unlinked(cal, 500, r2, sig_tab, np.random.default_rng(gc.SEED_SIG))
    for k in ("z", "Mz", "dL", "snr", "aeff"):
        assert np.array_equal(getattr(ev, k), getattr(ref, k))
    assert set(np.unique(ev.sig_dL)) <= set(sig_tab)
    assert r1.random() == r2.random()
    # sigma_dL no longer depends on distance
    assert abs(np.corrcoef(ev.sig_dL, ev.dL)[0, 1]) < 0.15


def test_halved_steps_restored() -> None:
    before = dict(b.STEP)
    with gc.halved_steps():
        assert all(b.STEP[k] == before[k] / 2 for k in before)
    assert b.STEP == before
    try:
        with gc.halved_steps():
            raise RuntimeError
    except RuntimeError:
        pass
    assert b.STEP == before


def test_readings_first_match_wins() -> None:
    assert gc.read_t1(0.08, 0.03, 0.01, 0.03) == "link"
    assert gc.read_t1(-0.05, 0.03, -0.12, 0.03) == "not the link"
    assert gc.read_t1(0.03, 0.035, -0.05, 0.03) == "unresolved"
    assert gc.read_t2(0.05, 0.03) == "stop"
    assert gc.read_t2(0.05, 0.01) == "numerics"
    assert gc.read_t2(0.01, 0.001) == "not the numerics"
    assert gc.letters("link", "numerics", False) == "LN"
    assert gc.letters("unresolved", "not the numerics", False) == "P"
    assert gc.letters("not tested", "not tested", False) == "P"
    assert gc.letters("link", "stop", False) == "S"
    assert gc.letters("link", "not the numerics", True) == "S"


def test_mean_score_z() -> None:
    rng = np.random.default_rng(2)
    s = rng.standard_normal((4, 2500, 6))
    z = gc.mean_score_z(s)
    assert len(z) == 5 and all(abs(v) < 4 for v in z)
    s[:, :, 0] += 0.2
    assert gc.mean_score_z(s)[0] > 10
