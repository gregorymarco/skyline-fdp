"""SSR code assignment (FDP-REQ-030, FDP-REQ-031, FDP-REQ-033)."""
from __future__ import annotations

import logging

log = logging.getLogger(__name__)


class SquawkPool:
    """Round-robin allocator over the adaptation's SSR code range."""

    def __init__(self, first: str, last: str) -> None:
        self._codes = [f"{n:04d}" for n in range(int(first), int(last) + 1)]
        self._in_use: dict[str, str] = {}  # code -> callsign
        self._next = 0

    def assign(self, callsign: str) -> str:
        for code, cs in self._in_use.items():
            if cs == callsign:
                return code
        code = self._codes[self._next]
        self._next = (self._next + 1) % len(self._codes)
        self._in_use[code] = callsign
        log.info("SSR %s assigned to %s", code, callsign)
        return code

    def release(self, callsign: str) -> None:
        for code, cs in list(self._in_use.items()):
            if cs == callsign:
                del self._in_use[code]
                log.info("SSR %s released by %s", code, callsign)

    def in_use(self) -> dict[str, str]:
        return dict(self._in_use)
