---
parent: koi-3226-4d
id: dip-confirmed-shallow-first-year-mostly-fades
title: "KOI-3226.01: the dip is real, and its shallow first year mostly fades"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Our own code finds the dip again at 14 sigma, first in a blind search. The first year is shallower by only 1.4 to 2.0 sigma, not 2.9, so it may well be chance. Gaia speeds rule out a star on this orbit. TESS is too noisy to help."
reproduce:
  command: cd findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/fetch.sh
      label: "Fetches the Kepler data and star lists"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/fetch_tess.sh
      label: "Fetches the TESS light"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/fetch_gaia.sh
      label: "Fetches the Gaia speeds"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/tap.py
      label: "Gaia archive query"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/run.sh
      label: "Runs every test"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/gp.py
      label: "Models the star, measures a dip at every moment"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/test.py
      label: "Depth, parts, other clocks"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/blind.py
      label: "Blind search"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/extra.py
      label: "First year, plot files"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/rv.py
      label: "Gaia speeds"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/rv.txt
      label: "Its output"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/clock.py
      label: "Other stars with the same clock"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/clock.txt
      label: "Its output"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/tess.py
      label: "TESS test"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/dip_corrected.txt
      label: "Output of test.py, corrected light"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/dip_uncorrected.txt
      label: "Output of test.py, uncorrected light"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/blind.txt
      label: "Output of blind.py"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/extra.txt
      label: "Output of extra.py"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/tess.txt
      label: "Output of tess.py"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/p_pdc.csv
      label: "Plot: corrected light"
    - path: findings/followups/koi-3226-4d/code/dip-confirmed-shallow-first-year-mostly-fades/p_sap.csv
      label: "Plot: uncorrected light"
  data_inputs: "Kepler long-cadence light (MAST), TESS light (MAST), Gaia DR3 and DR4, KOI table, Kepler eclipsing binary catalogue"
plot:
  mode: scatter
  x_label: "Kepler quarter"
  y_label: "Depth of the dip (ppm)"
  series:
    - label: "Corrected light"
      color: "#2563EB"
      style: points
      points:
        - [0.0, 207.4]
        - [1.0, 57.9]
        - [2.0, 50.0]
        - [3.0, 77.8]
        - [4.0, 99.2]
        - [5.0, 121.0]
        - [7.0, 88.9]
        - [8.0, 90.1]
        - [9.0, 105.7]
        - [11.0, 99.5]
        - [12.0, 142.2]
        - [13.0, 92.4]
        - [15.0, 108.3]
        - [16.0, 121.3]
        - [17.0, 84.3]
    - label: "Uncorrected light"
      color: "#F59E0B"
      style: points
      points:
        - [0.0, 196.3]
        - [1.0, 60.4]
        - [2.0, 72.6]
        - [3.0, 82.0]
        - [4.0, 100.4]
        - [5.0, 124.3]
        - [7.0, 87.1]
        - [8.0, 72.7]
        - [9.0, 105.8]
        - [11.0, 100.9]
        - [12.0, 131.5]
        - [13.0, 90.2]
        - [15.0, 112.7]
        - [16.0, 112.5]
        - [17.0, 82.3]
evidence:
  - label: "Depth"
    value: "100 ± 7 ppm (entry: 99 ± 6)"
  - label: "Strength"
    value: "14.0 sigma (400 other clocks: at most 2.9)"
  - label: "First year against later"
    value: "72 ± 14 and 106 ± 8 ppm (2.0 sigma); uncorrected light 1.4 sigma"
  - label: "Companion on this orbit"
    value: "below about 74 Jupiter masses (Gaia DR4 speeds, 3 sigma)"
  - label: "TESS"
    value: "143 ± 69 and 15 ± 95 ppm: no answer"
---

## Findings

**The dip of KOI-3226.01 is real. We found it again with our own code, at 14 sigma. The weak point of the entry, a shallower first year, mostly fades in our test. It may well be chance.**

We downloaded the Kepler light again and wrote a separate program. It describes the star's own variation as random noise with a memory (a Gaussian process) and fits all points of a quarter at once. The clock and the 3.5-hour length come from the entry.

| Test | Corrected light | Uncorrected light | Entry |
|---|---|---|---|
| Depth, 225 dips | 100 ± 7 ppm | 100 ± 7 ppm | 99 ± 6 ppm |
| Strength | 14.0 sigma | 14.2 sigma | 17 sigma |
| Even dips | 112 ± 10 ppm | 112 ± 10 ppm | 105 ± 8 ppm |
| Odd dips | 88 ± 10 ppm | 88 ± 10 ppm | 93 ± 8 ppm |

A blind search of 36,052 periods between 2 and 10 days found this clock first (4.2940 days). With it taken out, the search found the second signal, KOI-3226.02 (6.9366 days). After that, the strongest dip left was 4.8 sigma, and brightenings were as strong (5.1).

**The first year.** The entry gave 58 ± 18 ppm for the first year and 115 ± 8 ppm later, a difference of 2.9 sigma.

| Light | Quarters 1 to 4 | Later | Difference | As large at other clocks |
|---|---|---|---|---|
| Corrected | 72 ± 14 ppm | 106 ± 8 ppm | 2.0 sigma | 42 of 1,000 |
| Uncorrected | 81 ± 14 ppm | 104 ± 8 ppm | 1.4 sigma | 172 of 1,000 |

Kepler's first ten days (quarter 0) are not in the entry's light. They hold only three dips, but these are deep (207 ± 56 ppm on average). With them, the difference falls to 1.6 and 1.0 sigma. The shallow dips are mostly in quarters 1 and 2. In every one of the four groups of quarters, the deepest dip comes on time, within half an hour.

**Speeds.** Gaia DR4 now gives the speed of the star at 34 visits. They limit a heavy companion with the clock of the dip.

- The swing in step with the dip is -6.0 ± 3.3 km/s. A companion would give a positive value.
- The upper limit is 7.5 km/s (3 sigma). This is a companion of about 74 Jupiter masses. So a normal star on this orbit is ruled out. A planet is far below this limit.
- At first sight, Gaia's numbers look alarming: the speeds scatter by 12 km/s with typical errors of 5.5 km/s. But this star spins fast, so its lines are broad. Of 3,000 other stars with like brightness, heat and line width, 44% have a Gaia DR3 scatter number at least as bad. Five pairs of visits only 1.8 hours apart also differ by more than their errors. So the errors are too small, and this is no sign of a companion.

## Controls

- **Other clocks.** At 400 other clocks the strongest dip was 2.9 sigma (corrected light) and the scatter was 0.92. So our errors are about right.
- **The second signal.** KOI-3226.02 went through the same steps: 89 ± 9 ppm, 9.4 sigma, with no change over the years.
- **Another star with the same clock.** We compared 9,564 KOIs and 3,001 Kepler eclipsing binaries, also at simple multiples of the period. None has dips at the same time.

## Tests that did not work

- **TESS.** We looked for the same dips in ten TESS sectors, 8 to 13 years after Kepler's middle. The official light, with one sector from a second set, gives 143 ± 69 ppm (2.1 sigma, 49 dips), and 16 of 500 other clocks were as strong. The second set alone gives 15 ± 95 ppm. TESS is too noisy for this dip, so this neither supports nor weakens the signal.
- **First run.** The first run of our noise fit started from a bad value and got stuck. We fixed it before the results above.

## Limits

- We used the same Kepler photons as the entry. Our test checks the method, not the telescope.
- The depth depends on the length used. With 2.6 or 4.6 hours instead of 3.5, it falls to 55 ppm (8.5 and 7.2 sigma).
- We did not repeat the pixel test or the calculated chance of 7% for something other than a planet of this star.
- The speed limit does not test a faint eclipsing pair behind the star, or a planet of an unseen companion.

## Next steps

- One sharp image would show or rule out close neighbours.
- The star spins too fast for a mass from speeds. The two signals together could be used for a new calculation of the chance that this is a planet.
