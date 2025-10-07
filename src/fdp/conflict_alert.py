"""Short-term conflict alert, STCA (FDP-REQ-040..042).

Linear prediction of each track over the look-ahead window; a pair alerts
when, at any predicted step, both horizontal and vertical thresholds are
infringed simultaneously.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from itertools import combinations

from .config import StcaConfig
from .geo import great_circle_nm


@dataclass(frozen=True)
class Track:
    """Track built from the correlated flight plan (altitude = filed cruise level)."""

    callsign: str
    lat: float
    lon: float
    altitude_ft: int
    ground_speed_kt: float
    track_deg: float


@dataclass(frozen=True)
class ConflictAlert:
    a: str
    b: str
    seconds_to_conflict: int
    predicted_horizontal_nm: float
    vertical_ft: int


def predict(track: Track, seconds: float) -> tuple[float, float]:
    """Flat-earth dead reckoning; adequate over a two-minute window."""
    dist_nm = track.ground_speed_kt * seconds / 3600.0
    hdg = math.radians(track.track_deg)
    dlat = dist_nm * math.cos(hdg) / 60.0
    dlon = dist_nm * math.sin(hdg) / (60.0 * math.cos(math.radians(track.lat)))
    return track.lat + dlat, track.lon + dlon


def check_pair(a: Track, b: Track, cfg: StcaConfig) -> ConflictAlert | None:
    vertical = abs(a.altitude_ft - b.altitude_ft)  # level flight assumed
    if vertical >= cfg.vertical_ft:
        return None
    for t in range(0, cfg.lookahead_s + 1, cfg.step_s):
        alat, alon = predict(a, t)
        blat, blon = predict(b, t)
        horiz = great_circle_nm(alat, alon, blat, blon)
        if horiz < cfg.horizontal_nm:
            return ConflictAlert(a.callsign, b.callsign, t, round(horiz, 2), vertical)
    return None


def scan(tracks: list[Track], cfg: StcaConfig) -> list[ConflictAlert]:
    alerts = []
    for a, b in combinations(tracks, 2):
        alert = check_pair(a, b, cfg)
        if alert:
            alerts.append(alert)
    return alerts
