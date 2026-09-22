# Changelog

## R2.3.0 (2026-09-22)
- STCA now consumes live Mode C altitude from the SSR surveillance feed via new `radar.py` adapter (FDP-REQ-043).
- Handoff: HOP scheduling uses the timing-table entry time, so HOP and supervisor display can no longer disagree (DR-0198).
- Adaptation: `sectors-v13.yaml` for AIRAC 2609.
- Docs: SRS/SDD/traceability migrated from the requirements tool into the repo.

## R2.2.0 (2026-06-03)
- Supervisor display: sector entry times shown in local time (FDP-REQ-052). New `timeutil.py`.

## R2.1.0 (2026-02-10)
- Parser accepts Y and Z flight rules (FDP-REQ-003).

## R2.0.0 (2025-11-04)
- Baseline: parser, sector timing, handoff (ICD-handoff 1.1), SSR pool, STCA v1.
