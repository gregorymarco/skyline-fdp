# Skyline FDP: Software Design Description

| | |
|---|---|
| Document | SKY-FDP-SDD |
| Issue | 2.3 |
| Related | SKY-FDP-SRS 2.3, ICD-handoff 1.2, ICD-SUR 3.0 (Surveillance team) |

## 1. Context

```
   Flight plans (AFTN gateway)            SSR surveillance feed (ICD-SUR)
              │                                      │
              ▼                                      ▼
   ┌──────────────────────────────────────────────────────────┐
   │                        Skyline FDP                       │
   │  parser ─► sector_timing ─► handoff ─► HOP scheduler ────┼──► Sector displays (ICD-handoff)
   │     │           │                                        │
   │     ▼           └──────────► timing table ───────────────┼──► Supervisor display (local times)
   │  squawk_pool                                             │
   │  radar ─► conflict_alert ────────────────────────────────┼──► STCA alerts to sector displays
   └──────────────────────────────────────────────────────────┘
              ▲
              │  adaptation: config/sectors-<ver>.yaml (selected at start-up)
```

The FDP runs as a single process on `fdp-ops-01` (primary) with a cold standby.
Hosts are configured to the ACC's local time zone (America/Toronto) for
consistency with ops workstations. Active flight plans are persisted on
shutdown and restored on start-up.

## 2. Components

| Module | Responsibility | Requirements |
|---|---|---|
| `parser.py` | Validate and parse FPL messages into `FlightPlan` | 001–003, 005 |
| `config.py` | Load adaptation YAML | 011, 051 |
| `geo.py` | Great-circle distance | 010 |
| `sector_timing.py` | Fix estimates, sector sequence, timing table | 010, 011, 052 |
| `timeutil.py` | UTC ⇄ local conversion for presentation | 005, 052 |
| `handoff.py` | Build, encode and schedule HOPs | 020–022, 060 |
| `squawk_pool.py` | SSR code allocation | 030–033 |
| `radar.py` | Surveillance report → `Track` | 043 |
| `conflict_alert.py` | STCA prediction and alerting | 040–042 |

## 3. Data model

See `src/fdp/models.py`. Internally every `datetime` is timezone-aware UTC
(FDP-REQ-005). `SectorEntry.entry_local` is a naive local-time value that
exists only for the supervisor display (FDP-REQ-052).

## 4. Processing

### 4.1 Flight plan acceptance
FPL → `parse_fpl` → SSR assignment → timing table → HOPs added to scheduler.

### 4.2 Trajectory (simplified model)
- Ground speed = filed TAS (no wind model).
- Aircraft assumed at cruise level from the first route point.
- A sector boundary is crossed **at the first route fix owned by the new
  sector**. Sector ownership is a property of the fix only (lateral
  sectorisation; no vertical sector limits are modelled).

### 4.3 Handoff
For each `SectorEntry` with a `from_sector`, a HOP is created with
`send_at = boundary time − handoff_lead_minutes`. The scheduler is polled
every second and transmits all HOPs whose `send_at` has passed.

*R2.3 change (DR-0198):* HOP scheduling now derives the boundary time from the
timing-table entry so the HOP and the supervisor display can never disagree.

### 4.4 STCA
Every surveillance cycle (5 s), all track pairs are checked over the
look-ahead window at `step_s` resolution. Vertical separation is evaluated
once (level flight assumed).

## 5. Configuration management

- Code, tests, documents and adaptation are versioned together in this repository.
- Adaptation files are immutable once released. A change creates a new
  version file (`sectors-v13.yaml`) and requires an approved Airspace Change
  Request (ACR) plus a RELEASE-NOTES entry (FDP-REQ-051).
- Releases are tagged `R<major>.<minor>.<patch>`. CCB approval is required for
  any tag deployed to operations.
- CI (`ci/pipeline.yml`) runs the full test suite on every push.

## 6. Known limitations
- No wind or climb/descent modelling.
- FDP-REQ-023 (HOP transmission failure alert) not implemented; planned R2.4.
