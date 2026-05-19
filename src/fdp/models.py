"""Core data model for the Flight Data Processor."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Fix:
    """A named point from the airspace adaptation.

    ``sector`` is None for aerodromes, which sit outside sectorised airspace.
    """

    name: str
    lat: float
    lon: float
    sector: str | None


@dataclass
class FlightPlan:
    callsign: str
    flight_rules: str
    aircraft_type: str
    wake: str
    departure: str
    eobt: datetime  # estimated off-block time, tz-aware UTC
    speed_kt: int
    cruise_fl: int
    route: list[str]
    destination: str
    eet_minutes: int
    squawk: str | None = None


@dataclass
class FixEstimate:
    fix: str
    sector: str | None
    eta_utc: datetime


@dataclass
class SectorEntry:
    """One row of the timing table: a flight entering a sector."""

    callsign: str
    from_sector: str | None  # None for the departure sector
    to_sector: str
    boundary_fix: str
    eta_utc: datetime
    cruise_fl: int
    # Naive local wall-clock time. Supervisor display only (FDP-REQ-052).
    entry_local: datetime | None = None
