---
parent: tic-281704058-21d
id: separate-analysis-finds-the-same-dips-and-period
title: "A separate analysis of the TESS images finds the same 21.136-day dips, and five nearby stars do not show them"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We made new light curves of CD-57 141 from the raw TESS images. All 11 dips are there, 744 +- 66 ppm deep on average. A search without a starting value finds the same period. Five similar stars show nothing at those moments."
reproduce:
  command: cd findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/comp.py
      label: "Lists possible comparison stars"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/jobs.py
      label: "The five comparison stars used"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/stars.csv
      label: "Their places and brightness"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/lc.py
      label: "Own light curves, dips and planted dips"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/lc_T.txt
      label: "Output for the star"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/lc_comp.txt
      label: "Output for the comparison stars"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/comb.py
      label: "Dips compared moment by moment"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/comb.txt
      label: "Its output"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/by_dip.csv
      label: "Every dip next to the comparison stars"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/search.py
      label: "Blind period search and shuffled copies"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/fold_c.txt
      label: "C code of the search, save as fold.c"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/search.txt
      label: "Output of the search"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/halves.py
      label: "Older and newer sectors searched alone"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/halves.txt
      label: "Its output"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/length.py
      label: "Length of the dip"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/length.txt
      label: "Its output"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/length.csv
      label: "Fit for every length"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/fold.csv
      label: "Plot: the star"
    - path: findings/followups/tic-281704058-21d/code/separate-analysis-finds-the-same-dips-and-period/fold_comparison.csv
      label: "Plot: comparison stars"
  data_inputs: "TESS full-frame images through TESScut (sectors 1, 2, 28, 29, 68, 69, 95, 96, 103, 104, 105); TESS Input Catalog; dip shape of the entry"
plot:
  mode: scatter
  x_label: "Hours from the middle of the dip"
  y_label: "Change of light (parts per million)"
  series:
    - label: "CD-57 141"
      color: "#C2410C"
      style: points
      points:
        - [-6.8, 39.01, 75.25]
        - [-6.4, -125.93, 82.94]
        - [-6.0, -72.58, 76.31]
        - [-5.6, 268.78, 83.62]
        - [-5.2, -128.35, 73.45]
        - [-4.8, -44.51, 72.39]
        - [-4.4, 15.98, 77.45]
        - [-4.0, -103.7, 73.33]
        - [-3.6, -36.82, 83.62]
        - [-3.2, 60.36, 73.45]
        - [-2.8, 133.61, 72.39]
        - [-2.4, -29.22, 77.45]
        - [-2.0, -118.63, 73.33]
        - [-1.6, 136.89, 83.62]
        - [-1.2, -26.62, 73.45]
        - [-0.8, -124.07, 76.97]
        - [-0.4, -691.41, 77.45]
        - [0.0, -645.11, 73.33]
        - [0.4, -608.92, 83.62]
        - [0.8, -124.08, 73.45]
        - [1.2, 141.84, 72.39]
        - [1.6, 12.72, 77.45]
        - [2.0, -46.35, 73.33]
        - [2.4, -53.23, 83.62]
        - [2.8, -68.21, 78.25]
        - [3.2, -0.12, 72.39]
        - [3.6, -2.35, 77.45]
        - [4.0, -61.63, 73.33]
        - [4.4, 73.89, 83.62]
        - [4.8, -25.22, 73.45]
        - [5.2, -104.78, 72.39]
        - [5.6, 28.18, 79.16]
        - [6.0, 169.06, 76.02]
        - [6.4, -93.6, 90.18]
        - [6.8, 95.32, 72.93]
    - label: "Five comparison stars"
      color: "#2855A7"
      style: points
      points:
        - [-6.8, 77.41, 37.18]
        - [-6.4, 28.21, 42.75]
        - [-6.0, -9.17, 37.83]
        - [-5.6, -3.47, 40.56]
        - [-5.2, -79.53, 36.99]
        - [-4.8, 34.41, 35.85]
        - [-4.4, 11.55, 40.55]
        - [-4.0, 74.86, 37.03]
        - [-3.6, -20.57, 39.73]
        - [-3.2, -0.65, 36.9]
        - [-2.8, 37.05, 35.85]
        - [-2.4, -12.62, 40.55]
        - [-2.0, 5.74, 37.03]
        - [-1.6, 24.88, 39.73]
        - [-1.2, 66.94, 36.9]
        - [-0.8, -6.35, 38.75]
        - [-0.4, 9.62, 40.55]
        - [0.0, 10.4, 37.03]
        - [0.4, -49.23, 39.73]
        - [0.8, 21.28, 36.9]
        - [1.2, -68.98, 35.85]
        - [1.6, 30.76, 40.55]
        - [2.0, 38.92, 37.03]
        - [2.4, -47.87, 39.73]
        - [2.8, 51.02, 40.07]
        - [3.2, 40.0, 35.85]
        - [3.6, -31.48, 40.55]
        - [4.0, -52.19, 37.03]
        - [4.4, 4.0, 39.73]
        - [4.8, -101.89, 36.9]
        - [5.2, -67.32, 35.85]
        - [5.6, 37.7, 41.49]
        - [6.0, 51.81, 40.16]
        - [6.4, -80.93, 44.86]
        - [6.8, 31.46, 36.52]
evidence:
  - label: "Depth at the 11 predicted times, own light curves"
    value: "744 +- 66 ppm, 11.3 sigma (entry: 808 +- 58)"
  - label: "Five comparison stars, 50 measurements at the same moments"
    value: "-21 +- 33 ppm"
  - label: "Blind search from 8 to 25 days"
    value: "21.136 d comes first; 10.1 sigma against at most 8.0 in 45 shuffled copies"
  - label: "Older and newer sectors searched alone"
    value: "21.1359 d and 21.1340 d come first"
  - label: "Length of the dip"
    value: "1.6 h (2 sigma: 1.4 to 1.9); a crossing of 4.1 h fits much worse"
---

## Findings

**The dips are real, and the period holds. We made new light curves from the raw TESS images with our own method. All 11 dips are at the predicted times. Five similar stars show nothing at the same moments.**

**1. The 11 dips.**

| Sector | Dip of CD-57 141 (ppm) | Mean of the comparison stars (ppm) |
|---|---|---|
| 1 | 804 ± 260 | 39 ± 180 |
| 2 | 369 ± 218 | 2 ± 109 |
| 2 | 498 ± 218 | 43 ± 109 |
| 29 | 564 ± 213 | -7 ± 99 |
| 68 | 906 ± 197 | -172 ± 107 |
| 95 | 696 ± 196 | 118 ± 109 |
| 96 | 983 ± 207 | -104 ± 99 |
| 103 | 469 ± 216 | 154 ± 105 |
| 104 | 803 ± 216 | -141 ± 105 |
| 105 | 1100 ± 218 | -82 ± 106 |
| 105 | 1081 ± 265 | -24 ± 120 |
| **All** | **744 ± 66** | **-21 ± 33** |

That is 11.3 sigma. The entry has 808 ± 58 ppm. The dips agree with one depth (chi2 13.1 for 10 degrees of freedom). Six odd dips have 735 ± 90 ppm and five even dips 754 ± 96 ppm, so there is no sign of a pair of stars with twice the period.

**2. A search without a starting value.** We looked for the published dip shape at every period from 8 to 25 days.

| Data | Best period | Next period that is not half of it |
|---|---|---|
| All sectors | 21.136 d, 10.1 sigma | 18.278 d, 6.0 sigma |
| Sectors before 100 | 21.1359 d, 8.1 sigma | 20.777 d, 6.1 sigma |
| Sectors from 100 | 21.1340 d, 7.1 sigma | 11.582 d, 5.6 sigma |

In 45 copies of the light curve with every sector shifted by a random time, the strongest signal reaches 6.8 sigma in the middle case and 8.0 at most. The real one has 10.1. The older and the newer data share no images, and each finds the period alone. This is the best argument against chance. (We did not shuffle the two halves; the entry did.)

At the claimed period, 1,505 other phases with five or more moments reach at most 2.9 sigma. Halfway between the dips the light changes by 2 ± 75 ppm.

**3. The length of the dip.** We stretched the published shape. The best length is 1.6 hours (2 sigma: 1.4 to 1.9). A dip of 4.1 hours, as for a planet that crosses the middle of the star, fits much worse (chi2 higher by 101). So the weak point that the entry names is real. Either the planet only crosses the edge of the star, or the dips come from a smaller star that is hidden in the light of this one.

## Controls

- **Planted dips.** We put dips of 800 ppm into the raw images 7.4 hours before the real ones. They come back at 98 to 100% of their depth (10 of 11 dips; for sector 103 there is a gap at that time).
- **Four versions of the light curve.** A small circle gives 725 ± 77 ppm, a large one 712 ± 64, and no correction from surrounding pixels 745 ± 66.
- **Comparison stars.** TIC 281705264, 281710389, 281639468, 281657695 and 281729039 have TESS magnitudes of 9.6 to 10.4 (this star: 9.8) and lie 12 to 36 arcminutes away. The 50 single values scatter as the errors say (0.88 sigma), and the highest is 2.4 sigma.

## Limits

- We used the same TESS images as the entry. Our result tests the method and not the sky. No other telescope has seen a dip.
- The search uses the dip shape of the entry, which was fitted to all 11 dips. That helps the search a little, also in the two halves.
- We did not repeat the test of the place of the missing light, the Gaia speeds or the search of the 18,357 stars.
- The mass is still unknown. Nothing here shows that the object is a planet.
- Two mistakes were found and fixed on the way. Three comparison stars were on dead pixels in sector 1 and are now left out there. We first divided by the catalogue brightness, now by the measured light (740 became 744 ppm).

## Next steps

- A sharp image of the star (adaptive optics or speckle) can show or exclude a faint star within 1 arcsecond. We think this should come before anything else.
- A single dip seen by CHEOPS would give its shape. The entry lists the times, the next one on 15 January 2027 at 04:04 UTC.
