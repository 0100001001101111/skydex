---
parent: tess-69-sector-kilonova-search-null
id: grb-gw-check
title: "No short gamma-ray burst and no neutron-star merger alert fits any of the 20 events still open"
kind: follow-up
author: "Henrik (@GovNova), with AI assistance (Claude)"
date: "2026-12-31"
summary: "Time and place of the 20 open events compared with Fermi, Swift, GCN and gravitational-wave lists: no match by our rules. Three long bursts with rough places overlap, 0.7 expected by chance. All 20 stay open and the limits do not change."
evidence:
  - label: "Lists"
    value: "2,336 Fermi GBM bursts, 1,768 Swift bursts, GCN circulars, 316 significant and 51 weak gravitational-wave alerts, GWOSC catalogues"
  - label: "Short bursts"
    value: "13 in the time windows (12 different), none fits in place; 0.67 expected by chance"
  - label: "Alerts with a neutron star"
    value: "None in the time windows; only 7 of the 20 events fall in an observing run"
  - label: "Long bursts, rough places"
    value: "4 of 66 overlap, 1 of them ruled out by its Swift place; 0.72 expected by chance"
  - label: "Rules"
    value: "Written before the comparison, but not committed in public at that time"
reproduce:
  command: "python3 findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/check_results.py"
  data_inputs: "The attached tables are enough for the numbers here. The other scripts load the public lists again; RULES.md gives the order."
  files:
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/check_results.py
      label: "Recomputes the numbers in this text"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/RULES.md
      label: "The rules in English, and how to run it again"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/REGELN.md
      label: "The rules as written before the comparison (German)"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/match.py
      label: "The comparison"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/in_window.csv
      label: "Every burst and alert in a time window"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/position_matches.csv
      label: "Bursts and alerts at any time whose place fits, for the chance rate"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/catalogue_candidates.csv
      label: "Four weak catalogue entries checked afterwards"
---

## What this adds

The [ZTF](https://skydex.org/tess-69-sector-kilonova-search-null#followup-ztf-open-events) and [ATLAS](https://skydex.org/tess-69-sector-kilonova-search-null#followup-atlas-open-events) follow-ups left 20 of the 23 open events. The hunt also asks for a check against short gamma-ray bursts and gravitational-wave alerts. A real kilonova could have either one shortly before it.

- **No match.** No short burst, no well-placed burst and no alert with a neutron star fits any of the 20 in time and place.
- **All 20 stay open.** A missing match rules nothing out, so the parent's limits do not change either.

## Method

A trigger counts if it came between 5 days before and 0.5 days after the TESS peak (10 days before for the slower event J1919+4131) and the event lies in its 90% region. Matches expected by chance come from the same test with shifted times.

Short bursts, bursts placed to one degree or better, and alerts with a neutron star count as matches. Long bursts with a rough place and alerts from two black holes are only counted.

**The rules were not public beforehand.** They were written and checksummed before the comparison, but unlike in the first two follow-ups there is no public commit to prove it. Two things were known by then: the names, and so the dates, of the 16 alerts with a neutron star, and that Fermi had no burst on 17 April 2019.

**Controls.** GRB 170817A, GRB 211211A and GRB 230307A were found at their known places. Of 207 Fermi bursts with a precise Swift place, 94% lie inside Fermi's 90% region.

## Results

| List | In the windows | Place fits | Expected by chance |
|---|---|---|---|
| Short bursts (Fermi) | 13 | 0 | 0.67 |
| Fermi bursts placed by another satellite | 4 | 0 | 0.015 |
| Swift bursts | 18 | 0 | below 0.001 |
| Significant alerts with a neutron star | 0 | 0 | 0.21, without the distance limit |
| Only counted: long bursts, rough place (Fermi) | 66 | 4 | 0.72 |
| Only counted: other significant alerts | 12 | 0 | 0.82 |

A trigger in the windows of two events counts twice. None of the places given in GCN circulars by other satellites fits either.

**The four long bursts:**

| Event | Burst | Days from peak | T90 | 90% region |
|---|---|---|---|---|
| J0111−7114 | bn180801492 | −0.36 | 7 s | 532 square degrees |
| J0353−0755 | bn181119649 | −3.04 | 25 s | 6,062 square degrees |
| J0618−7137 | bn190407575 | −3.65 | 59 s | 421 square degrees |
| J0356−6147 | bn200901158 | +0.49 | 10 s | ruled out, see below |

The last one is GRB 200901A. Swift placed it precisely, 2.3 degrees from the event, and it came after the peak. For the other three we found no better place. Three or more by chance happens in about 4% of cases, four or more in 0.6%. That is somewhat many, but several lists were tested, and we do not take it as evidence. The parent leans to an artefact for J0111−7114 and J0353−0755.

**Weak gravitational-wave signals.** Of 51 weak alerts in the windows, 44 have a classification, none with more than a 5% chance of a neutron star. Four catalogue entries without published masses were checked afterwards. Three have no chance of a neutron star according to the GWTC-4.1 candidate table. The fourth, GW200311_103121, would be two neutron stars but is probably not a real signal (highest probability 0.19), and J1916+6535 lies outside the 90% region of all three of its sky maps.

## Caveats

- **Nobody watched all the time.** Fermi could see the place for 50 to 88% of each window, 66% on average.
- **Gravitational waves cover few events.** Twelve events lie outside the observing runs, and J1250−1429 falls in a break. For the other seven we could not get the detectors' actual measuring times, because the GWOSC server failed.
- **Most bursts miss us.** Their beams are narrow, so a kilonova without a burst is normal.
- **Some bursts have no published place.** One is short: GRB 230604A, seen by AstroSat 4 days before the peak of J0513−6349. It cannot be tested.
- **Kilonovae after long bursts exist** (GRB 211211A, GRB 230307A). Our rules count long bursts as matches only if they are well placed.

## Next

These lists cannot settle the 20 events. Sharper places for the three long bursts, for example from other satellites' timing, would show whether the overlaps are chance.

## Data

Fermi GBM burst files and position history (HEASARC), [Swift GRB table](https://swift.gsfc.nasa.gov/archive/grb_table/), [GCN circulars](https://gcn.nasa.gov/circulars), [GraceDB](https://gracedb.ligo.org/), [GWOSC](https://gwosc.org/) event list, candidate data of [GWTC-4.1](https://doi.org/10.5281/zenodo.20276095), [GWTC-5.0](https://doi.org/10.5281/zenodo.20348004) and [GWTC-3](https://doi.org/10.5281/zenodo.5546665).
