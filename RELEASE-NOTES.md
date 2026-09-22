# Release Notes: Skyline FDP

## R2.3.0
**CCB approval:** 2026-09-15 (CCB-26-031). **Ops deployment:** 2026-10-06, night shift.

### Changes
| Ref | Description | Ops impact |
|---|---|---|
| FDP-REQ-043 | STCA uses Mode C altitude from SSR feed instead of filed cruise level | STCA now reflects actual altitude; fewer missed alerts during climb/descent expected |
| DR-0198 | HOP send time and supervisor display entry time aligned | None visible; fixes 1-minute discrepancy reported by supervisors |
| ACR-2609-04 | Adaptation v13: new fix KELVO (NGT-N) for AIRAC 2609 | New fix available in flight plans |

### Verification
- Full regression suite passed in CI (26 tests).
- SAT on test platform 2026-09-29 to 2026-10-01: HOP and STCA scenarios witnessed by Ops.

### Known issues
- FDP-REQ-023 still outstanding (R2.4).

## R2.2.0
**CCB approval:** 2026-05-26. **Ops deployment:** 2026-06-09.
| Ref | Description | Ops impact |
|---|---|---|
| FDP-REQ-052 | Supervisor display shows local times | Supervisors no longer convert from UTC |

## R2.1.0
**CCB approval:** 2026-02-03. **Ops deployment:** 2026-02-17.
| Ref | Description | Ops impact |
|---|---|---|
| FDP-REQ-003 | Y/Z flight rules accepted | Mixed IFR/VFR plans no longer rejected |
