"""Time helpers for presentation-layer conversions (FDP-REQ-052).

Internal processing is UTC throughout (FDP-REQ-005). Local time exists only
for the supervisor display.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

# Resolved once at start-up. Ops workstations and the FDP host are configured
# to the ACC's local zone, so this matches what supervisors expect to see.
_LOCAL_OFFSET: timedelta = datetime.now().astimezone().utcoffset() or timedelta(0)


def local_offset() -> timedelta:
    return _LOCAL_OFFSET


def to_local(dt_utc: datetime) -> datetime:
    """Aware UTC datetime -> naive local wall-clock time, for display."""
    if dt_utc.tzinfo is None:
        raise ValueError("expected a tz-aware UTC datetime")
    return (dt_utc.astimezone(timezone.utc) + _LOCAL_OFFSET).replace(tzinfo=None)


def from_local(dt_local: datetime) -> datetime:
    """Naive local wall-clock time -> aware UTC datetime."""
    return dt_local.astimezone(timezone.utc)


def hhmmz(dt_utc: datetime) -> str:
    return dt_utc.astimezone(timezone.utc).strftime("%H%MZ")
