# IR-0417: Late automated handoff proposals, NGT-W / NGT-C / NGT-E

| | |
|---|---|
| Date of occurrence | 2026-11-01 (Sunday) |
| Reported by | NGT-C controller (night/day shift), via shift supervisor |
| Category | ATM system malfunction: coordination |
| Severity (initial) | 3: degraded coordination, procedural fall-back used, **no loss of separation** |
| Status | **Open: assigned to Systems Analysis for investigation** |
| Package contents | this report, `controller-statement.md`, `fdp-ops-01.log` |

## Summary
From roughly the early morning of 1 November, automated handoff proposals (HOPs) for
several flights reached receiving sectors **after the aircraft had already crossed
the boundary**. Controllers coordinated by landline. The problem went away by itself
in the afternoon. No FDP alarms were raised and the FDP health checks were green
throughout.

## Timeline (UTC, from ops log and supervisor notes)
| Time | Event |
|---|---|
| 2026-10-28 09:14 | FDP restarted after routine patching (Tech Ops WO-55012) |
| 2026-11-01 ~07:06 | NGT-C sees TSK417 enter from NGT-W with no HOP. Landline coordination. |
| 2026-11-01 ~07:50–09:30 | Further missing HOPs reported by NGT-C and NGT-W |
| 2026-11-01 09:31 | Supervisor informed, entry in OPS-LOG 1101-07. Controllers told to coordinate all boundary crossings by landline. |
| 2026-11-01 14:10 | Planned FDP restart by Tech Ops (log volume rotation, WO-55120, unrelated) |
| 2026-11-01 afternoon | Controllers report HOPs arriving normally again. Landline-only procedure cancelled 15:30. |

## Initial observations (Tech Ops)
- Network and message bus: no errors in the period.
- NTP: in sync throughout.
- Display system team: messages that did arrive were accepted normally.
- No software or adaptation change on 31 Oct or 1 Nov.

## Requested from Systems Analysis
1. Root cause.
2. Whether other functions or flights were affected, and over what period.
3. Recommended corrective action, interim mitigation, and verification approach.
4. Whether recurrence is possible, and when.
