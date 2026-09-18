# Operational Concept (summary)

**Northgate ACC** controls en-route traffic in four lateral sectors:

```
            ┌───────────── NGT-N ─────────────┐
            │          IKVAL   HAKOS          │
   ┌────────┴───────┬──────────────┬──────────┴───────┐
   │     NGT-W      │    NGT-C     │      NGT-E       │
   │  ARVOK  BELTA  │ CIRUS DOMEK  │   FALCO  GOLVA   │
   │                │    ELKOR     │                  │
   └────────────────┴──────────────┴──────────────────┘
 XNGA (west)                                      XNGB (east)
```

## How controllers use the FDP

- **Handoffs.** About 5 minutes before a flight reaches the next sector, the receiving
  controller gets a HOP on their display and accepts it. If no HOP arrives,
  controllers fall back to **landline coordination**: a phone call between
  sectors. That works, but it adds workload and puts the coordination at risk during busy periods.
- **SSR codes.** The code is printed on the flight strip and passed to the pilot
  at clearance delivery. Duplicate codes in the same airspace cause
  track/label swaps on radar, which is a known hazard.
- **STCA.** A safety net, not a separation tool. It has to be credible: frequent
  nuisance alerts lead controllers to ignore it ("cry wolf"). Ops has said
  they will ask for it to be inhibited if nuisance alerts exceed about 1 per hour per sector.
- **Supervisor display.** Shows sector entry times and loads in local time
  for staffing decisions (sector split/merge, breaks).

## Hours and seasons
24/7 operation. Clocks change twice a year (second Sunday of March, first
Sunday of November), at 02:00 local, overnight in low traffic.
