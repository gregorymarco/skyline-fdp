from datetime import datetime, timezone

import pytest

from fdp.parser import ParseError, parse_fpl

from .conftest import SAMPLE_FPL


def test_parses_valid_fpl():  # FDP-REQ-001
    fp = parse_fpl(SAMPLE_FPL)
    assert fp.callsign == "TSK417"
    assert fp.aircraft_type == "B738"
    assert fp.departure == "XNGA"
    assert fp.destination == "XNGB"
    assert fp.speed_kt == 450
    assert fp.cruise_fl == 350
    assert fp.route == ["ARVOK", "BELTA", "CIRUS", "ELKOR", "FALCO", "GOLVA"]
    assert fp.eet_minutes == 85


def test_eobt_is_utc():  # FDP-REQ-005
    fp = parse_fpl(SAMPLE_FPL)
    assert fp.eobt == datetime(2026, 11, 1, 6, 40, tzinfo=timezone.utc)


@pytest.mark.parametrize("rules", ["IS", "VG", "YS", "ZN"])
def test_accepts_flight_rules(rules):
    assert parse_fpl(SAMPLE_FPL.replace("-IS ", f"-{rules} ")).flight_rules == rules[0]


@pytest.mark.parametrize(
    "bad",
    [
        "",
        "FPL-TSK417-IS",
        SAMPLE_FPL.replace("XNGA0640", "XNGA2575"),
        SAMPLE_FPL.replace("DOF/261101", "DOF/261341"),
        SAMPLE_FPL.replace("N0450", "N0050"),
    ],
)
def test_rejects_malformed(bad):  # FDP-REQ-002
    with pytest.raises(ParseError):
        parse_fpl(bad)
