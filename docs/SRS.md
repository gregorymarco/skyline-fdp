# Skyline FDP: Software Requirements Specification

| | |
|---|---|
| Document | SKY-FDP-SRS |
| Issue | 2.3 (baseline for release R2.3.0) |
| Status | Approved, CCB 2026-09-15 |
| Owner | Systems Analysis, Northgate ACC Systems |
| Safety classification | System is **SWAL 3**: failure may degrade controller situational awareness or coordination; controllers retain procedural fall-back (landline coordination, manual strip marking). |

> Migrated from the requirements management tool export on 2026-09-18. IDs are stable and must not be reused.

## 1. Scope

The Flight Data Processor (FDP) receives filed flight plans, computes fix and
sector-entry estimates, generates inter-sector handoff proposals, assigns SSR
codes, and runs Short-Term Conflict Alert (STCA) against live surveillance
tracks, for the Northgate Area Control Centre (sectors NGT-W, NGT-C, NGT-E, NGT-N).

Out of scope: tower/terminal systems, flight plan distribution to adjacent
centres, controller HMI rendering (owned by the Display team).

## 2. Definitions

| Term | Meaning |
|---|---|
| EOBT | Estimated off-block time (UTC), from the flight plan |
| HOP | Handoff proposal: electronic coordination message to the next sector |
| SSR code / squawk | 4-digit octal transponder code (each digit 0–7) |
| Mode C | Pressure altitude reported by the transponder, in 100 ft increments |
| STCA | Short-Term Conflict Alert: a ground-based safety net |
| Adaptation | Site-specific configuration (`config/sectors-*.yaml`) |
| CCB | Change Control Board |

## 3. Requirements

Verification method: **T** = test, **A** = analysis, **I** = inspection, **D** = demonstration.

### 3.1 Flight plan input

| ID | Requirement | Verif. | Since |
|---|---|---|---|
| FDP-REQ-001 | The system shall accept flight plan messages in the format defined in Appendix A. | T | R1.0 |
| FDP-REQ-002 | The system shall reject a malformed flight plan message and log the reason for rejection. | T | R1.0 |
| FDP-REQ-003 | The system shall accept flight rules I, V, Y and Z. | T | R2.1 |
| FDP-REQ-005 | All times processed, stored and exchanged by the system shall be in UTC. Conversion to local time shall occur only at the presentation layer. | A, T | R1.0 |

### 3.2 Trajectory and sector sequence

| ID | Requirement | Verif. | Since |
|---|---|---|---|
| FDP-REQ-010 | The system shall compute an estimated time over (ETO) each route point as EOBT + departure allowance + cumulative great-circle distance / filed speed. | T | R1.0 |
| FDP-REQ-011 | The system shall determine the ordered sequence of sectors traversed by each flight using the sector ownership defined in the active adaptation. | T | R1.0 |

### 3.3 Handoff

| ID | Requirement | Verif. | Since |
|---|---|---|---|
| FDP-REQ-020 | The system shall generate a handoff proposal for each sector boundary crossing, excluding entry into the departure sector. | T | R1.0 |
| FDP-REQ-021 | Handoff proposals shall conform to ICD-handoff section 3. | T | R1.0 |
| FDP-REQ-022 | The system shall transmit each handoff proposal no later than `handoff_lead_minutes` (adaptation parameter, default 5) before the estimated boundary crossing time. | T | R1.0 |
| FDP-REQ-023 | If a handoff proposal cannot be transmitted, the system shall alert the transferring sector within 10 seconds. | T | planned R2.4 |

### 3.4 SSR code assignment

| ID | Requirement | Verif. | Since |
|---|---|---|---|
| FDP-REQ-030 | The system shall assign each accepted flight an SSR code from the adaptation code pool. All assigned codes shall be valid 4-digit octal codes. | T | R1.0 |
| FDP-REQ-031 | The system shall not assign the same SSR code to more than one active flight. | T | R1.0 |
| FDP-REQ-032 | When no code is available in the pool, the system shall not assign a code and shall raise a SUPERVISOR alert identifying the flight. | T | R1.0 |
| FDP-REQ-033 | The system shall return a flight's code to the pool when the flight is terminated. | T | R1.0 |

### 3.5 STCA

| ID | Requirement | Verif. | Since |
|---|---|---|---|
| FDP-REQ-040 | The system shall predict the position of every pair of tracks over a look-ahead window (adaptation, default 120 s). | T | R1.0 |
| FDP-REQ-041 | The system shall raise a conflict alert when, at any predicted time, horizontal separation is less than 5 NM and vertical separation is less than 1000 ft. | T | R1.0 |
| FDP-REQ-042 | The system shall alert the controller in a timely manner when a potential conflict is detected. | D | R1.0 |
| FDP-REQ-043 | STCA shall use Mode C altitude from the SSR surveillance feed (ICD-SUR) as the vertical position of each track. | T | R2.3 |

### 3.6 Performance, configuration, logging, display

| ID | Requirement | Verif. | Since |
|---|---|---|---|
| FDP-REQ-050 | The system shall support high traffic volumes without degradation. | A | R1.0 |
| FDP-REQ-051 | The adaptation shall be held under configuration control. Every adaptation change shall be approved by the CCB and recorded in the release notes. | I | R1.0 |
| FDP-REQ-052 | The supervisor display shall present sector entry times in local time. | D | R2.2 |
| FDP-REQ-060 | The system shall log every handoff proposal transmission with a UTC timestamp. | I | R1.0 |

## Appendix A: Flight plan message format (simplified)

```
(FPL-<callsign>-<rules><type> -<acft>/<wake> -<dep><EOBT> -N<speed>F<level> <route...> -<dest><EET> -DOF/<YYMMDD>)
```

| Field | Format | Example |
|---|---|---|
| callsign | 2–7 alphanumerics | `TSK417` |
| rules / type | I, V, Y, Z / S, N, G, M, X | `IS` |
| acft / wake | ICAO type / L, M, H, J | `B738/M` |
| dep, EOBT | 4-letter aerodrome + HHMM UTC | `XNGA0640` |
| speed, level | knots TAS (4 digits) + flight level (3 digits) | `N0450F350` |
| route | space-separated fix names from the adaptation | `ARVOK BELTA CIRUS` |
| dest, EET | aerodrome + total elapsed time HHMM | `XNGB0125` |
| DOF | date of flight | `DOF/261101` |
