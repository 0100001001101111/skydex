---
parent: tic-21184647-5h
id: new-tess-week-of-january-2026-shows-the-dip-at-2-sigma
title: "A TESS week from January 2026, not used by the entry, shows the dip at the predicted time, but only at 2 sigma"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "TESS saw this star again on 15 to 22 January 2026. At the times the entry predicts, the star is 0.7 to 0.8% fainter (+- 0.4%), as expected. That is modest support, not proof. A separate analysis of the six old sectors gives 0.77 +- 0.08%."
reproduce:
  command: cd findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/dip.py
      label: "Shape of the dip and its published times"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/their_test.py
      label: "The script of the entry on the new week"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/their_test.txt
      label: "Its output"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/own.py
      label: "Own light curves and fit, with planted dips"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/own.txt
      label: "Its output"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/own.csv
      label: "The same as a table"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/week.py
      label: "The new week against random times and periods"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/week.txt
      label: "Its output"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/cover.py
      label: "Counts the dips covered by images"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/cover.txt
      label: "Its output"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/p_old.csv
      label: "Plot: six old sectors"
    - path: findings/followups/tic-21184647-5h/code/new-tess-week-of-january-2026-shows-the-dip-at-2-sigma/p_week.csv
      label: "Plot: January 2026"
  data_inputs: "TESS full-frame images through TESScut (sectors 7, 34, 44, 45, 46, 72 and the special pointing 1751); script of the entry"
plot:
  mode: scatter
  x_label: "Minutes from the predicted middle of the dip"
  y_label: "Change of light (percent)"
  series:
    - label: "Six old sectors"
      color: "#2855A7"
      style: points
      points:
        - [-125.0, 0.182]
        - [-115.0, 0.014]
        - [-105.0, -0.031]
        - [-95.0, -0.01]
        - [-85.0, 0.148]
        - [-75.0, 0.109]
        - [-65.0, 0.002]
        - [-55.0, 0.082]
        - [-45.0, 0.133]
        - [-35.0, 0.177]
        - [-25.0, -0.059]
        - [-15.0, -0.063]
        - [-5.0, -0.547]
        - [5.0, -0.476]
        - [15.0, -0.058]
        - [25.0, 0.097]
        - [35.0, 0.011]
        - [45.0, -0.054]
        - [55.0, 0.08]
        - [65.0, 0.008]
        - [75.0, 0.085]
        - [85.0, -0.072]
        - [95.0, 0.121]
        - [105.0, 0.154]
        - [115.0, 0.1]
        - [125.0, 0.008]
    - label: "January 2026 (new)"
      color: "#C2410C"
      style: points
      points:
        - [-125.0, 0.348]
        - [-115.0, -0.208]
        - [-105.0, -0.482]
        - [-95.0, 0.057]
        - [-85.0, -0.474]
        - [-75.0, -0.205]
        - [-65.0, 0.673]
        - [-55.0, 0.031]
        - [-45.0, 0.442]
        - [-35.0, -0.124]
        - [-25.0, -0.003]
        - [-15.0, 0.462]
        - [-5.0, -0.322]
        - [5.0, -0.882]
        - [15.0, 0.365]
        - [25.0, -0.129]
        - [35.0, 0.077]
        - [45.0, 0.359]
        - [55.0, 0.272]
        - [65.0, -0.15]
        - [75.0, -0.409]
        - [85.0, 0.345]
        - [95.0, -0.221]
        - [105.0, 0.084]
        - [115.0, -0.072]
        - [125.0, 0.127]
evidence:
  - label: "Dip in January 2026, own method"
    value: "0.67 to 0.79 +- 0.38% in four versions (1.8 to 2.0 sigma)"
  - label: "Chance in that week"
    value: "67 to 130 of 3000 random periods and times do as well (2 to 4%)"
  - label: "Same week with the unchanged script of the entry"
    value: "0.25 +- 0.52%, which decides nothing"
  - label: "Six old sectors, own method"
    value: "0.77 +- 0.08% (9.6 sigma), with planted dips recovered in full"
  - label: "Alternate dips, all seven sectors"
    value: "0.66 +- 0.10% and 0.90 +- 0.10%: still 1.7 sigma apart"
---

## Findings

**The candidate passes a fresh test, but a weak one. TESS observed the star again in January 2026, and it is fainter at the predicted times, at 2 sigma. The dips in the old data hold up in a separate analysis.**

The entry uses six TESS sectors from 2019 to 2023 and says that TESS is not scheduled to see the star again. But TESS did see it, on 15 to 22 January 2026, in a special pointing that the archive calls sector 1751. The images are public. This is more than two years, or almost 4,000 orbits, after the last data of the entry.

**1. The new week.** We took the period, the time, the length and the shape of the dip from the entry and changed nothing. The prediction is good to 5 minutes. The good images cover 22 of the 38 dips in that week, because there is a gap of 67 hours in the data.

| Version of our light curve | Dip in January 2026 | Random periods and times that do as well |
|---|---|---|
| No correction from nearby pixels | 0.79 ± 0.39% | 67 of 3000 |
| Three common trends removed | 0.72 ± 0.38% | 116 of 3000 |
| Eight common trends removed | 0.67 ± 0.38% | 130 of 3000 |
| Wider circle | 0.78 ± 0.39% | 84 of 3000 |

The old sectors predict 0.77%. At the same period, none of 160 other phases is as deep. The deepest point lies within 5 minutes of the predicted time.

**The same week with the script of the entry gives no answer.** Unchanged, it gives 0.25 ± 0.52%. This fits a real dip (1 sigma lower) and also no dip. The script averages images to 10 minutes and takes out slow changes first; ours fits the dip and the slow changes together. We show both results, because one could pick the nicer one.

**2. The old sectors in a separate analysis.** We wrote our own light curves from the raw images.

| Sector | Dip |
|---|---|
| 7 | 0.80 ± 0.23% |
| 34 | 0.93 ± 0.17% |
| 44 | 1.16 ± 0.20% |
| 45 | 0.63 ± 0.16% |
| 46 | 0.71 ± 0.15% |
| 72 | 0.60 ± 0.16% |
| **All six** | **0.78 ± 0.08%** |

This is the version with three common trends. The four versions give 0.77 or 0.78% (9.5 to 9.7 sigma). The six depths agree with each other (chi2 4 to 7 for about 5 degrees of freedom). The entry has 0.80 ± 0.08% before it corrects the brightness scale, which we did not do.

**3. Every second dip.** With all seven sectors the two sets are 0.66 ± 0.10% and 0.90 ± 0.10% deep. They differ by 1.7 sigma (entry: 1.5 to 1.6). The new week is too short to help. So the entry's main doubt, a pair of faint stars with a period of 9.3 hours, remains open.

## Controls

- **Planted dips.** We added dips of 0.97% to the raw images of every sector at four other phases. The analysis returns 99 to 100% of their depth.
- **Other phases.** At 39 other phases the results of each sector scatter by 0.15 to 0.27%. We used the larger of this scatter and the formal error for the total.

## Limits

- A result of 2 sigma happens by chance in 2 to 4 of 100 cases. Alone it would prove nothing. It counts because the time and the depth were fixed beforehand.
- The old sectors are the same light that the entry used. Our analysis checks the method, not the sky.
- We did not repeat the search of the 5,812 dwarfs, the position test or the size of the planet.
- TESScut gives times for the middle of the chip, not for this star. The error is about 1 minute at most and does not matter here.

## Next steps

- The entry lists good dates for a one-metre telescope in January 2027. The odd and even dips should be added up separately.
- With the new week the best period stays 0.1937567 days, so these dates still hold.

**Correction, 30 December 2026.** The first version said "about 3,900 orbits". The right number is about 3,970. The gap in the data was added too. No result changes.
