from datetime import timedelta

from fdp.parser import parse_fpl
from fdp.sector_timing import compute_estimates, timing_table

from .conftest import SAMPLE_FPL


def test_estimates_are_monotonic(cfg):  # FDP-REQ-010
    est = compute_estimates(parse_fpl(SAMPLE_FPL), cfg)
    times = [e.eta_utc for e in est]
    assert times == sorted(times)


def test_first_estimate_includes_departure_allowance(cfg):  # FDP-REQ-010
    fp = parse_fpl(SAMPLE_FPL)
    est = compute_estimates(fp, cfg)
    assert est[0].eta_utc == fp.eobt + timedelta(minutes=cfg.departure_allowance_min)


def test_sector_sequence(cfg):  # FDP-REQ-011
    entries = timing_table(parse_fpl(SAMPLE_FPL), cfg)
    assert [(e.from_sector, e.to_sector, e.boundary_fix) for e in entries] == [
        (None, "NGT-W", "ARVOK"),
        ("NGT-W", "NGT-C", "CIRUS"),
        ("NGT-C", "NGT-E", "FALCO"),
    ]
