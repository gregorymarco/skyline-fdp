"""Command-line entry point.

    python -m fdp plan  --config config/sectors-v13.yaml data/sample_plans.txt
    python -m fdp stca  --config config/sectors-v13.yaml data/sample_tracks.txt
"""
from __future__ import annotations

import argparse
import logging
import sys
from datetime import timezone

from . import __version__
from .config import load_config
from .conflict_alert import scan
from .handoff import build_proposals, encode
from .parser import ParseError, parse_fpl
from .radar import parse_report
from .sector_timing import timing_table
from .squawk_pool import SquawkPool
from .timeutil import local_offset

log = logging.getLogger("fdp.main")


def _fmt_offset() -> str:
    secs = int(local_offset().total_seconds())
    sign = "-" if secs < 0 else "+"
    secs = abs(secs)
    return f"{sign}{secs // 3600:02d}:{secs % 3600 // 60:02d}"


def cmd_plan(args, cfg) -> int:
    pool = SquawkPool(cfg.squawk_first, cfg.squawk_last)
    for line in open(args.file):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            fp = parse_fpl(line)
        except ParseError as exc:
            print(f"REJECT  {exc}: {line[:60]}")
            continue
        fp.squawk = pool.assign(fp.callsign)
        entries = timing_table(fp, cfg)
        print(f"\n{fp.callsign}  {fp.departure}->{fp.destination}  F{fp.cruise_fl:03d}  SSR {fp.squawk}")
        for e in entries:
            print(
                f"  enter {e.to_sector:<6} at {e.boundary_fix:<5} "
                f"{e.eta_utc.astimezone(timezone.utc):%H:%M}Z  (local {e.entry_local:%H:%M})"
            )
        for hop in build_proposals(entries, cfg.handoff_lead_minutes):
            print(f"  send {hop.send_at_utc.astimezone(timezone.utc):%H:%M}Z  {encode(hop)}")
    return 0


def cmd_stca(args, cfg) -> int:
    tracks = [parse_report(l) for l in open(args.file) if l.startswith("SUR|")]
    for alert in scan(tracks, cfg.stca):
        print(
            f"STCA {alert.a} / {alert.b}: in {alert.seconds_to_conflict}s, "
            f"{alert.predicted_horizontal_nm} NM, {alert.vertical_ft} ft"
        )
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="fdp")
    ap.add_argument("command", choices=["plan", "stca"])
    ap.add_argument("--config", required=True)
    ap.add_argument("file")
    args = ap.parse_args(argv)

    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)-5s %(name)s  %(message)s")
    cfg = load_config(args.config)
    log.info("FDP %s starting; config=%s; host utc_offset=%s", __version__, cfg.version, _fmt_offset())
    return {"plan": cmd_plan, "stca": cmd_stca}[args.command](args, cfg)


if __name__ == "__main__":
    sys.exit(main())
