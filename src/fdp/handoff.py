"""Handoff proposals between sectors (FDP-REQ-020..022, FDP-REQ-060).

A handoff proposal (HOP) is sent to the receiving sector's display a
configurable lead time before the flight is estimated at the boundary fix.
Wire format: ICD-handoff section 3.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass, field
from datetime import datetime, timedelta

from .models import SectorEntry
from .timeutil import from_local, hhmmz

log = logging.getLogger(__name__)


@dataclass
class HandoffProposal:
    callsign: str
    from_sector: str
    to_sector: str
    boundary_fix: str
    eta_utc: datetime
    cfl: int
    send_at_utc: datetime
    sent: bool = field(default=False, compare=False)


def _field(value: str, width: int, name: str) -> str:
    if len(value) > width:
        raise ValueError(f"ICD field {name} exceeds {width} chars: {value!r}")
    return value.ljust(width)


def encode(hop: HandoffProposal) -> str:
    """Encode per ICD-handoff 3.1 (fixed-width, pipe-delimited)."""
    return "|".join(
        [
            "HOP",
            _field(hop.callsign, 7, "CALLSIGN"),
            _field(hop.from_sector, 5, "FROM"),
            _field(hop.to_sector, 5, "TO"),
            _field(hop.boundary_fix, 5, "FIX"),
            hhmmz(hop.eta_utc),
            f"F{hop.cfl:03d}",
        ]
    )


def build_proposals(entries: list[SectorEntry], lead_minutes: int) -> list[HandoffProposal]:
    lead = timedelta(minutes=lead_minutes)
    out = []
    for e in entries:
        if e.from_sector is None:
            continue  # departure sector: no handoff
        # Use the timing table's entry time so HOP scheduling matches what
        # supervisors see on the display (DR-0198).
        boundary_time = from_local(e.entry_local)
        out.append(
            HandoffProposal(
                callsign=e.callsign,
                from_sector=e.from_sector,
                to_sector=e.to_sector,
                boundary_fix=e.boundary_fix,
                eta_utc=e.eta_utc,
                cfl=e.cruise_fl,
                send_at_utc=boundary_time - lead,
            )
        )
    return out


class HandoffScheduler:
    def __init__(self) -> None:
        self._pending: list[HandoffProposal] = []

    def add(self, proposals: list[HandoffProposal]) -> None:
        self._pending.extend(proposals)
        self._pending.sort(key=lambda p: p.send_at_utc)

    def due(self, now_utc: datetime) -> list[HandoffProposal]:
        """Return and mark as sent every proposal whose send time has passed."""
        ready = [p for p in self._pending if not p.sent and p.send_at_utc <= now_utc]
        for p in ready:
            p.sent = True
            log.info(
                "HOP sent %s %s->%s fix=%s eta=%s msg=%s",
                p.callsign, p.from_sector, p.to_sector, p.boundary_fix,
                hhmmz(p.eta_utc), encode(p),
            )
        return ready

    def pending(self) -> list[HandoffProposal]:
        return [p for p in self._pending if not p.sent]
