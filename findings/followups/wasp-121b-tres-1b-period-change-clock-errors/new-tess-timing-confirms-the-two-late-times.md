---
parent: wasp-121b-tres-1b-period-change-clock-errors
id: new-tess-timing-confirms-the-two-late-times
title: "Our own timing of 118 TESS transits confirms that WASP-121 b is steady and that two published times are late"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "TESS alone puts the disputed 2013 time of WASP-121 b 74 ± 12 s late and the plotted 2023 JWST time 87 ± 4 s late. The times as first printed fit. There is no drift. For TrES-1 b a possible decay of about 8 ms per year stays open at 2 to 3 sigma."
reproduce:
  command: cd findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/run.sh
      label: "Runs every test"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/getlc.py
      label: "Fetches the TESS light curves"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/planets.csv
      label: "Planet parameters used as starting values"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/model.py
      label: "Transit shape, own code"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/model.txt
      label: "Its check against an exact formula"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/times.py
      label: "Times every TESS transit"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/times_PDCSAP.csv
      label: "Transit times, corrected light"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/times_SAP.csv
      label: "Transit times, raw light"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/pred.py
      label: "Straight-line and drift fits"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/rate.py
      label: "WASP-121 b tests"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/rate.txt
      label: "Its output"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/match.py
      label: "Same transits, Kutluay et al. against ours"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/match.txt
      label: "Its output"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/tres1.py
      label: "TrES-1 b tests"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/tres1.txt
      label: "Its output"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/small.py
      label: "Six other planets with flagged times"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/small.txt
      label: "Its output"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/plot.py
      label: "Plot tables"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/p_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/p_space.csv
      label: "Plot: Hubble, JWST and the printed 2013 time"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/p_bad.csv
      label: "Plot: disputed times"
    - path: findings/followups/wasp-121b-tres-1b-period-change-clock-errors/code/new-tess-timing-confirms-the-two-late-times/p_drift.csv
      label: "Plot: the claimed drift"
  data_inputs: "TESS SPOC and TESS-SPOC light curves of nine planets from MAST; published times from the entry and from Ivshina and Winn 2022"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Seconds after the steady orbit"
  series:
    - label: "TESS, our times by sector"
      color: "#2855A7"
      style: points
      points:
        - [2019.052, -1.6]
        - [2020.999, 2.6]
        - [2021.074, -2.7]
        - [2023.084, 5.1]
        - [2025.004, 3.3]
        - [2025.076, -5.7]
        - [2026.799, 0.7]
    - label: "Hubble, JWST and 2013 time as first printed"
      color: "#15803D"
      style: points
      points:
        - [2016.1, 3.4]
        - [2018.197, -1.3]
        - [2019.095, -14.0]
        - [2022.788, -3.0]
        - [2023.821, 1.1]
        - [2013.939, 7.7]
    - label: "The two disputed times"
      color: "#C2410C"
      style: points
      points:
        - [2013.939, 74.3]
        - [2023.821, 86.5]
    - label: "Drift of 13.9 ms/yr tied to TESS"
      color: "#9CA3AF"
      style: line
      points:
        - [2013.901, 148.2]
        - [2014.337, 132.9]
        - [2014.773, 118.5]
        - [2015.21, 104.8]
        - [2015.646, 91.8]
        - [2016.082, 79.6]
        - [2016.518, 68.2]
        - [2016.955, 57.5]
        - [2017.391, 47.6]
        - [2017.827, 38.4]
        - [2018.264, 30.0]
        - [2018.7, 22.4]
        - [2019.136, 15.5]
        - [2019.573, 9.4]
        - [2020.009, 4.0]
        - [2020.445, -0.6]
        - [2020.882, -4.4]
        - [2021.318, -7.5]
        - [2021.754, -9.9]
        - [2022.191, -11.4]
        - [2022.627, -12.3]
        - [2023.063, -12.3]
        - [2023.5, -11.6]
        - [2023.936, -10.2]
        - [2024.372, -7.9]
        - [2024.809, -5.0]
        - [2025.245, -1.2]
        - [2025.681, 3.2]
        - [2026.118, 8.5]
        - [2026.554, 14.5]
evidence:
  - label: "WASP-121 b, our TESS times only"
    value: "-1.2 ± 2.7 ms/yr (118 transits, 2019 to 2026)"
  - label: "WASP-121 b with Hubble and JWST"
    value: "-0.3 ± 1.5 ms/yr (entry: -0.3 ± 1.9)"
  - label: "December 2013 time against TESS"
    value: "printed +8 ± 12 s; database +74 ± 12 s"
  - label: "October 2023 JWST time against TESS"
    value: "printed -3 ± 4 s; as plotted +87 ± 4 s"
  - label: "TESS times of Kutluay et al. 2026"
    value: "later than ours by 13 ± 1 s (WASP-121 b) and 18 ± 2 s (TrES-1 b)"
  - label: "TrES-1 b, early times on the right clock"
    value: "-8.3 ± 3.0 ms/yr (-5.9 to -9.6 with other error choices)"
---

## Findings

**The entry is right about WASP-121 b. We timed all its TESS transits again with our own code. The orbit is steady, and the two disputed times are late by about the amount of a double clock correction. TrES-1 b stays undecided, as the entry says.**

**1. The orbit of WASP-121 b is steady.** We measured 118 single transits in seven TESS sectors, from 2019 to 2026. The entry fitted one time per sector. Our sector averages agree with it within 5 s everywhere.

| Data | Change of the period (ms/yr) |
|---|---|
| Our TESS times, corrected light | -1.2 ± 2.7 |
| Our TESS times, raw light | -0.8 ± 2.7 |
| Our TESS times, Hubble and JWST | -0.3 ± 1.5 |
| Claims: Adams et al. 2024; Kutluay et al. 2026 | +13.9 ± 3.3; +15.1 ± 0.8 |

**2. The disputed times are late.** We drew a straight line through our TESS times only and compared the other times with it. The errors include the error of the line.

| Time | Seconds after the TESS line |
|---|---|
| December 2013, as printed in 2016 | +8 ± 12 |
| December 2013, as listed in the database | **+74 ± 12** |
| Hubble 2016, 2018, 2019 | +3 ± 12, -1 ± 6, -14 ± 6 |
| JWST 2022 | -3 ± 4 |
| JWST October 2023, as printed | -3 ± 4 |
| JWST October 2023, as plotted by Kutluay et al. | **+87 ± 4** |

A second clock correction would add 67 s in 2013 and 90 s in 2023. The size of the +90 s shift is the entry's reading of a published figure. We did not read the figure again.

**3. Something new: the TESS times of Kutluay et al. are also a little late.** We compared the same transits one by one. Their times come after ours by 13 ± 1 s for WASP-121 b (96 transits) and by 18 ± 2 s for TrES-1 b (37 transits). The delay is there in every sector. The Hubble and JWST times side with ours for WASP-121 b:

| Straight line through | Hubble and JWST minus the line |
|---|---|
| Their TESS times | -16.5 ± 3.3 s |
| Our TESS times | -3.0 ± 3.3 s |

We do not know the cause. It matters little for the period change, because a steady delay moves the whole line. Adding 18 s to our TrES-1 b times changes its rate by only 0.4 ms/yr.

**4. TrES-1 b is still open.** We timed 54 TESS transits. The 21 disputed early times fall 96 s before our TESS line. The 21 early times that are on the right clock fall 13 s before it. Both numbers share one error of about 43 s from the line, so only the difference counts. A free clock offset for the disputed times comes out at -74 ± 11 s. A missing clock correction gives -64 or -65 s. This supports the entry.

| Early times used with our TESS times | Change of the period (ms/yr) |
|---|---|
| Disputed times as listed | -8.7 ± 2.7 |
| Disputed times on the right clock | -5.5 ± 2.8 |
| Times already on the right clock | -8.1 ± 3.0 |
| Both, right clock, each transit once | -8.3 ± 3.0 |

These fits add 15 s to the error of every early time. With 0 s or 30 s instead, the last row becomes -9.6 ± 3.3 or -5.9 ± 2.8. With the TESS times of Kutluay et al. it is -11.9 ± 3.6. So a slow decay is possible, at 2 to 3 sigma, but not shown.

**5. The other planets with flagged times.** TESS alone is too coarse to test them one by one. We added the other published times of each planet and left the flagged ones out.

| Planet | Flagged time minus the line (s) | A clock error predicts |
|---|---|---|
| HAT-P-16 b | -71 ± 33 | -66 |
| HAT-P-25 b | -97 ± 59 | -66 |
| HAT-P-29 b | +22 ± 192 | -66 |
| HAT-P-35 b | -110 ± 113 | -66 |
| HAT-P-38 b | -100 ± 58 | -66 |
| WASP-72 b (7 times) | +23 ± 89 | +66 |

Together they show 1.17 ± 0.36 of the predicted error, where 1 means the entry is right and 0 means no error. With TESS alone it is 0.73 ± 0.58, which proves nothing. Nearly all the weight is in the HAT-P planets. WASP-72 b is not tested in a useful way, and WASP-68 b has only one TESS sector, so we skipped it. The entry [exoplanet-archive-default-transit-times-wrong-clock](https://skydex.org/exoplanet-archive-default-transit-times-wrong-clock) already found the same for 20 HATNet and HATSouth papers as a group (51 ± 15 s early).

## Controls

- **Own code.** The transit shape comes from our own ring sum, not from the package the entry used. It matches the exact formula for a plain disk within 33 parts per million.
- **Planted drifts.** With no drift planted we recover 0.1 ms/yr on average. With 13.9 planted we recover 13.9. The spread is 2.7, equal to our error.
- **Real scatter.** The 118 times of WASP-121 b scatter only 4% more than their errors. Drawing the transits at random again and again gives an error of 2.5 ms/yr.
- **Baseline.** A curved instead of a straight baseline moves the 2013 comparison by 0.1 s. Raw light moves it by 3 s.
- **Hubble times never converted.** Four Hubble times in the database fall 74 to 299 s before our line, as the entry says they should.

## Limits

- We used the time stamps in the TESS files as they are.
- We did not go back to the source papers. The printed values and their clocks come from the entry.
- That a correction was applied twice is still a conclusion from the size of the shifts.
- The other published times in part 5 can have clock errors of their own.
- The Hubble transit of February 2019 comes 14 s early (2.3 sigma). The entry notes this too.
- The census [hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905](https://skydex.org/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905) also used WASP-121 b as a steady planet.

## Next steps

- The authors of the two claims could say how they converted these times. We have not contacted them.
- For TrES-1 b, one new transit timed to a few seconds, for example with JWST, would help more than another TESS sector.
