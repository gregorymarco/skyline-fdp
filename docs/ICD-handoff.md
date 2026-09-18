# ICD-handoff: FDP → Sector Display Handoff Proposal Interface

| | |
|---|---|
| Issue | 1.2 |
| Parties | Skyline FDP (producer), Sector Display System (consumer, Display team) |
| Change control | Joint: both parties' CCBs must approve changes |

## 1. Transport
One message per line over the ops LAN message bus, topic `ngt.hop`. ASCII.

## 2. Timing
A HOP is published no later than `handoff_lead_minutes` before the
estimated boundary crossing (SRS FDP-REQ-022). On receipt, the display shows
the flight in the receiving sector's *incoming* list and starts a flashing
acceptance prompt.

## 3. Message format

### 3.1 HOP (handoff proposal)

Fixed-width, pipe-delimited. The display parser relies on **fixed field widths**.
Values shorter than the width are right-padded with spaces. A value longer than
its width is a protocol violation, and the display drops the message.

| # | Field | Width | Format | Example |
|---|---|---|---|---|
| 1 | Type | 3 | `HOP` | `HOP` |
| 2 | CALLSIGN | 7 | alphanumeric | `TSK417 ` |
| 3 | FROM | 5 | sector ID | `NGT-W` |
| 4 | TO | 5 | sector ID | `NGT-C` |
| 5 | FIX | 5 | boundary fix name | `CIRUS` |
| 6 | ETA | 5 | `HHMMZ`, UTC | `0706Z` |
| 7 | CFL | 4 | `F` + 3-digit flight level | `F350` |

Example:
```
HOP|TSK417 |NGT-W|NGT-C|CIRUS|0706Z|F350
```

### 3.2 Sector identifiers
Sector IDs are allocated by Airspace & Procedures. Current IDs: `NGT-W`,
`NGT-C`, `NGT-E`, `NGT-N`. The display system holds a matching sector table
in its own adaptation.

## 4. Revision history
| Issue | Date | Change |
|---|---|---|
| 1.0 | 2025-08 | Initial |
| 1.1 | 2025-11 | CFL field added |
| 1.2 | 2026-03 | Clarified padding rules |
