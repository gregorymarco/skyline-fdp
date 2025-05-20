"""Airspace adaptation loader.

The adaptation (fixes, sector ownership, timing parameters, SSR code pool,
STCA thresholds) lives in ``config/sectors-<version>.yaml`` and is selected at
start-up. See SDD section 5.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

from .models import Fix


@dataclass(frozen=True)
class StcaConfig:
    lookahead_s: int
    step_s: int
    horizontal_nm: float
    vertical_ft: int


@dataclass(frozen=True)
class AirspaceConfig:
    version: str
    airac: str
    departure_allowance_min: int
    handoff_lead_minutes: int
    squawk_first: str
    squawk_last: str
    stca: StcaConfig
    fixes: dict[str, Fix]

    def fix(self, name: str) -> Fix:
        try:
            return self.fixes[name]
        except KeyError:
            raise KeyError(f"unknown fix or aerodrome {name!r} in adaptation {self.version}")


def load_config(path: str | Path) -> AirspaceConfig:
    raw = yaml.safe_load(Path(path).read_text())
    fixes: dict[str, Fix] = {}
    for name, ad in raw["aerodromes"].items():
        fixes[name] = Fix(name, ad["lat"], ad["lon"], None)
    for name, fx in raw["fixes"].items():
        fixes[name] = Fix(name, fx["lat"], fx["lon"], fx["sector"])
    s = raw["stca"]
    return AirspaceConfig(
        version=raw["version"],
        airac=str(raw["airac"]),
        departure_allowance_min=raw["departure_allowance_min"],
        handoff_lead_minutes=raw["handoff_lead_minutes"],
        squawk_first=str(raw["squawk_pool"]["first"]),
        squawk_last=str(raw["squawk_pool"]["last"]),
        stca=StcaConfig(s["lookahead_s"], s["step_s"], float(s["horizontal_nm"]), s["vertical_ft"]),
        fixes=fixes,
    )
