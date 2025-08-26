from datetime import datetime, timedelta, timezone

from fdp.handoff import HandoffProposal, HandoffScheduler, build_proposals, encode
from fdp.parser import parse_fpl
from fdp.sector_timing import timing_table

from .conftest import SAMPLE_FPL


def _hop(**kw):
    base = dict(
        callsign="TSK417", from_sector="NGT-W", to_sector="NGT-C", boundary_fix="CIRUS",
        eta_utc=datetime(2026, 11, 1, 7, 26, tzinfo=timezone.utc), cfl=350,
        send_at_utc=datetime(2026, 11, 1, 7, 21, tzinfo=timezone.utc),
    )
    base.update(kw)
    return HandoffProposal(**base)


def test_handoff_message_format():  # FDP-REQ-021, FDP-REQ-022
    assert encode(_hop()) == "HOP|TSK417 |NGT-W|NGT-C|CIRUS|0726Z|F350"


def test_no_handoff_into_departure_sector(cfg):  # FDP-REQ-020
    hops = build_proposals(timing_table(parse_fpl(SAMPLE_FPL), cfg), cfg.handoff_lead_minutes)
    assert [(h.from_sector, h.to_sector) for h in hops] == [("NGT-W", "NGT-C"), ("NGT-C", "NGT-E")]


def test_send_time_precedes_eta(cfg):  # FDP-REQ-022
    hops = build_proposals(timing_table(parse_fpl(SAMPLE_FPL), cfg), cfg.handoff_lead_minutes)
    for h in hops:
        assert h.send_at_utc < h.eta_utc


def test_scheduler_releases_due_proposals_once():
    s = HandoffScheduler()
    hop = _hop()
    s.add([hop])
    assert s.due(hop.send_at_utc - timedelta(seconds=1)) == []
    assert s.due(hop.send_at_utc) == [hop]
    assert s.due(hop.send_at_utc + timedelta(minutes=1)) == []
