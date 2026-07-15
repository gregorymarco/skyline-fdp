"""Surveillance feed adapter (FDP-REQ-043).

Converts SSR surveillance reports into ``Track`` objects for STCA.
Report layout: ICD-SUR section 4 (maintained by the Surveillance team).
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Track:
    callsign: str
    lat: float
    lon: float
    altitude_ft: int
    ground_speed_kt: float
    track_deg: float


def from_mode_c(
    callsign: str, lat: float, lon: float, mode_c: int, ground_speed_kt: float, track_deg: float
) -> Track:
    """Build a Track from one surveillance report.

    ``mode_c`` is the Mode C pressure altitude in 100 ft increments, as
    reported by the SSR feed (ICD-SUR 4.2), e.g. 350 for FL350.
    """
    return Track(
        callsign=callsign,
        lat=lat,
        lon=lon,
        altitude_ft=mode_c,
        ground_speed_kt=ground_speed_kt,
        track_deg=track_deg,
    )


def parse_report(line: str) -> Track:
    """Parse ``SUR|callsign|lat|lon|modeC|gs|trk``."""
    tag, cs, lat, lon, mode_c, gs, trk = line.strip().split("|")
    if tag != "SUR":
        raise ValueError(f"not a surveillance report: {line!r}")
    return from_mode_c(cs, float(lat), float(lon), int(mode_c), float(gs), float(trk))
