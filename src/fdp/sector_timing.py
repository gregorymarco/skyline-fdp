"""Fix estimates and sector sequence (FDP-REQ-010, FDP-REQ-011, FDP-REQ-052).

Simplifications (see SDD 4.2): ground speed equals filed TAS (no wind), flight
is at cruise level from the first route fix, and a sector boundary is crossed
at the first route fix owned by the new sector.
"""
from __future__ import annotations

from datetime import timedelta

from .config import AirspaceConfig
from .geo import great_circle_nm
from .models import FixEstimate, FlightPlan, SectorEntry
from .timeutil import to_local


def compute_estimates(fp: FlightPlan, cfg: AirspaceConfig) -> list[FixEstimate]:
    points = [fp.departure, *fp.route, fp.destination]
    t = fp.eobt + timedelta(minutes=cfg.departure_allowance_min)
    prev = cfg.fix(points[0])
    out = [FixEstimate(prev.name, prev.sector, t)]
    for name in points[1:]:
        fx = cfg.fix(name)
        dist = great_circle_nm(prev.lat, prev.lon, fx.lat, fx.lon)
        t = t + timedelta(hours=dist / fp.speed_kt)
        out.append(FixEstimate(fx.name, fx.sector, t))
        prev = fx
    return out


def sector_entries(fp: FlightPlan, estimates: list[FixEstimate]) -> list[SectorEntry]:
    entries: list[SectorEntry] = []
    current: str | None = None
    for est in estimates:
        if est.sector is None or est.sector == current:
            continue
        entries.append(
            SectorEntry(
                callsign=fp.callsign,
                from_sector=current,
                to_sector=est.sector,
                boundary_fix=est.fix,
                eta_utc=est.eta_utc,
                cruise_fl=fp.cruise_fl,
                entry_local=to_local(est.eta_utc),
            )
        )
        current = est.sector
    return entries


def timing_table(fp: FlightPlan, cfg: AirspaceConfig) -> list[SectorEntry]:
    return sector_entries(fp, compute_estimates(fp, cfg))
