# Skyline FDP

Flight Data Processor for the (fictional) **Northgate Area Control Centre**.
It parses filed flight plans, computes sector-entry estimates, sends handoff
proposals between sectors, assigns SSR codes, and runs Short-Term Conflict
Alert on live surveillance tracks.

> **Training system.** The airspace, organisation, callsigns and incidents are all fictional,
> built for systems-analysis interview practice.

## Repository map

| Path | What |
|---|---|
| `docs/SRS.md` | Requirements (FDP-REQ-xxx) |
| `docs/SDD.md` | Design |
| `docs/ICD-handoff.md` | Interface to sector displays |
| `docs/ops-concept.md` | How controllers use the system |
| `docs/traceability.csv` | Requirement → design → code → test |
| `src/fdp/` | Implementation |
| `tests/` | Regression suite |
| `config/` | Airspace adaptation, versioned |
| `incidents/` | Incident investigation packages |
| `backlog/` | Open defect reports, change requests, stakeholder asks |
| `CHANGELOG.md`, `RELEASE-NOTES.md` | Release history |

## Running

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[test]"
pytest -q
python -m fdp plan --config config/sectors-v13.yaml data/sample_plans.txt
python -m fdp stca --config config/sectors-v13.yaml data/sample_tracks.txt
```

## Process
Changes go through the backlog (DR = defect report, CR = change request), and
CCB approval is needed before ops deployment. See SDD section 5.
