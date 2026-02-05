"""Flight plan message parser (FDP-REQ-001, FDP-REQ-002).

Accepts the simplified FPL format described in SRS Appendix A, e.g.::

    (FPL-TSK417-IS -B738/M -XNGA0640 -N0450F350 ARVOK BELTA CIRUS -XNGB0125 -DOF/261101)
"""
from __future__ import annotations

import logging
import re
from datetime import datetime, timezone

from .models import FlightPlan

log = logging.getLogger(__name__)


class ParseError(ValueError):
    """Raised when a flight plan message is malformed."""


_FPL_RE = re.compile(
    r"^\(FPL-(?P<callsign>[A-Z0-9]{2,7})-(?P<rules>[IVYZ])(?P<flight_type>[SNGMX])"
    r"\s+-(?P<type>[A-Z0-9]{2,4})/(?P<wake>[LMHJ])"
    r"\s+-(?P<dep>[A-Z]{4})(?P<eobt>\d{4})"
    r"\s+-N(?P<speed>\d{4})F(?P<fl>\d{3})"
    r"\s+(?P<route>[A-Z0-9]+(?:\s+[A-Z0-9]+)*?)"
    r"\s+-(?P<dest>[A-Z]{4})(?P<eet>\d{4})"
    r"\s+-DOF/(?P<dof>\d{6})\)$"
)


def _hhmm(value: str, field: str) -> tuple[int, int]:
    hh, mm = int(value[:2]), int(value[2:])
    if hh > 23 or mm > 59:
        raise ParseError(f"{field}: invalid time {value!r}")
    return hh, mm


def parse_fpl(text: str) -> FlightPlan:
    text = " ".join(text.split())
    m = _FPL_RE.match(text)
    if not m:
        log.warning("FPL rejected: does not match format: %s", text[:80])
        raise ParseError("message does not match FPL format")

    hh, mm = _hhmm(m["eobt"], "EOBT")
    eet_h, eet_m = _hhmm(m["eet"], "EET")
    dof = m["dof"]
    try:
        eobt = datetime(
            2000 + int(dof[:2]), int(dof[2:4]), int(dof[4:]), hh, mm, tzinfo=timezone.utc
        )
    except ValueError as exc:
        raise ParseError(f"DOF: invalid date {dof!r}") from exc

    speed = int(m["speed"])
    if not 100 <= speed <= 650:
        raise ParseError(f"speed out of range: N{m['speed']}")

    return FlightPlan(
        callsign=m["callsign"],
        flight_rules=m["rules"],
        aircraft_type=m["type"],
        wake=m["wake"],
        departure=m["dep"],
        eobt=eobt,
        speed_kt=speed,
        cruise_fl=int(m["fl"]),
        route=m["route"].split(),
        destination=m["dest"],
        eet_minutes=eet_h * 60 + eet_m,
    )
