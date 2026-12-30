---
parent: five-short-eclipse-cycles
id: all-five-periods-hold-and-the-odd-sectors-are-explained
title: "All five periods hold; the six TESS sectors that seemed to disagree are explained"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "New light curves of all 40 TESS sectors confirm the five periods. Two odd sectors never saw the star; the other four show the eclipse on the published clock. Gaia settles the cycle count of the 93-minute star. New: mid-eclipse wanders by about a minute."
reproduce:
  command: cd findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/run.sh
      label: "Runs every test"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/getone.sh
      label: "Downloads one TESS cutout"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/gz.py
      label: "Downloads the Gaia readings"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/base.py
      label: "Helper: stars, clocks, Gaia data"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/lc.py
      label: "TESS light curves from the images"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/chip.py
      label: "Place of the stars on the TESS chips"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/chip.txt
      label: "Its output"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/clock.py
      label: "Eclipse in every sector, one clock with Gaia"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/clock.txt
      label: "Its output"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/times.py
      label: "Eclipse times sector by sector"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/times.txt
      label: "Its output"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/rivals.py
      label: "Rival cycle counts, judged by Gaia"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/rivals.txt
      label: "Its output"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/gfold.py
      label: "Gaia readings near mid-eclipse"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/gfold.txt
      label: "Its output"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/plot.py
      label: "Plot data"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/p_5919.csv
      label: "Plot: 109-minute star"
    - path: findings/followups/five-short-eclipse-cycles/code/all-five-periods-hold-and-the-odd-sectors-are-explained/p_6003.csv
      label: "Plot: 93-minute star"
  data_inputs: "TESS full-frame images (40 sectors); Gaia DR4 epoch photometry; star list of the entry"
plot:
  mode: scatter
  x_label: "Minutes from mid-eclipse"
  y_label: "Gaia light (normal = 1)"
  series:
    - label: "109-minute star"
      color: "#C2410C"
      style: points
      points:
        - [-42.9, 0.97]
        - [-40.9, 0.79]
        - [-39.1, 1.34]
        - [-38.0, 1.28]
        - [-36.0, 1.3]
        - [-31.5, 1.54]
        - [-29.8, 1.36]
        - [-29.6, 1.27]
        - [-28.6, 1.0]
        - [-27.9, 1.2]
        - [-26.6, 1.07]
        - [-24.0, 1.3]
        - [-17.0, 1.28]
        - [-15.8, 1.21]
        - [-15.1, 1.04]
        - [-14.0, 0.88]
        - [-10.5, 1.03]
        - [-9.8, 1.16]
        - [-8.8, 1.26]
        - [-6.8, 0.71]
        - [-3.6, 0.41]
        - [-3.3, 0.54]
        - [-2.5, 0.18]
        - [-2.2, 0.28]
        - [-1.6, 0.2]
        - [-1.3, 0.27]
        - [3.1, 0.74]
        - [3.2, 0.59]
        - [3.9, 0.37]
        - [5.1, 1.0]
        - [5.2, 0.65]
        - [9.7, 1.61]
        - [10.9, 0.89]
        - [12.8, 0.82]
        - [13.5, 1.05]
        - [21.4, 0.93]
        - [22.0, 0.88]
        - [24.0, 1.05]
        - [26.0, 0.93]
        - [26.4, 0.68]
        - [26.9, 3.23]
        - [28.3, 0.95]
        - [28.4, 1.5]
        - [30.3, 1.43]
        - [30.8, 0.62]
        - [31.1, 0.87]
        - [32.7, 0.49]
        - [33.0, 0.9]
        - [36.3, 1.25]
        - [37.8, 1.21]
        - [38.1, 1.11]
        - [39.7, 1.1]
        - [40.3, 0.78]
        - [40.5, 0.48]
        - [41.0, 1.01]
        - [42.9, 1.19]
    - label: "93-minute star"
      color: "#2855A7"
      style: points
      points:
        - [-43.9, 1.11]
        - [-43.3, 1.0]
        - [-43.3, 1.21]
        - [-43.2, 1.18]
        - [-41.6, 1.09]
        - [-41.2, 0.89]
        - [-41.2, 0.97]
        - [-40.8, 1.05]
        - [-38.3, 0.91]
        - [-36.4, 1.03]
        - [-35.7, 0.98]
        - [-33.0, 1.09]
        - [-30.1, 1.06]
        - [-29.8, 1.3]
        - [-29.3, 1.2]
        - [-29.1, 1.04]
        - [-28.4, 1.06]
        - [-25.6, 1.27]
        - [-23.2, 1.14]
        - [-20.3, 1.32]
        - [-19.9, 1.3]
        - [-18.9, 1.21]
        - [-17.2, 0.8]
        - [-16.6, 1.13]
        - [-16.4, 0.98]
        - [-16.1, 1.27]
        - [-14.9, 0.98]
        - [-14.8, 0.95]
        - [-7.1, 1.06]
        - [-6.8, 1.29]
        - [-4.1, 0.57]
        - [-2.0, 0.57]
        - [-1.8, 0.37]
        - [-1.4, 0.23]
        - [-1.0, 0.38]
        - [3.0, 0.38]
        - [6.0, 1.0]
        - [6.3, 0.69]
        - [6.3, 1.19]
        - [7.3, 1.25]
        - [7.7, 1.38]
        - [12.0, 0.67]
        - [12.2, 0.96]
        - [12.3, 0.84]
        - [12.8, 0.99]
        - [13.6, 0.81]
        - [16.1, 0.85]
        - [16.4, 0.87]
        - [19.5, 0.93]
        - [22.9, 0.93]
        - [24.2, 0.79]
        - [24.8, 1.13]
        - [25.2, 0.72]
        - [25.4, 1.01]
        - [25.7, 0.8]
        - [26.8, 0.75]
        - [29.6, 0.92]
        - [30.5, 1.38]
        - [32.6, 1.13]
        - [36.7, 1.0]
        - [37.3, 0.76]
        - [38.9, 0.85]
        - [39.1, 1.03]
        - [39.1, 1.09]
        - [42.0, 1.0]
        - [44.5, 1.03]
evidence:
  - label: "Five periods"
    value: "all within 1 sigma of the entry, errors 0.00002 to 0.00003 min"
  - label: "109-minute star, sectors 12, 39, 93, 103"
    value: "eclipse on the published clock at 9.6, 6.6, 26.7 and 30.7 sigma"
  - label: "Blank sectors"
    value: "65 (93-minute star, column 7.5) and 96 (144-minute star, row 2062)"
  - label: "93-minute star, cycle count"
    value: "TESS 48.2 against 47.7 for one cycle less; Gaia gain 33 against 0"
  - label: "Wander of mid-eclipse, 144-minute star"
    value: "1.18 +- 0.08 min late in sector 69, 0.42 +- 0.05 min early in sector 97"
---

## Findings

**All five periods are right. The six TESS sectors that seemed to disagree do not count against them: two never saw the star, and the other four show the eclipse on the published clock. The period called "least secure" is as solid as the rest.**

We made new light curves from the raw TESS images of all 40 sectors and read the Gaia data again.

| Gaia DR4 source | Period here (minutes) | Entry | TESS sectors with the eclipse | Gaia readings in eclipse | Their median light (normal = 1) |
|---|---|---|---|---|---|
| 6003523466959792768 | 93.41918 ± 0.00002 | 93.41918 | 4 of 4 | 6 | 0.38 |
| 5579580606800791808 | 105.96958 ± 0.00002 | 105.96958 | 10 of 10 | 7 | 0.22 |
| 5919001873523800704 | 108.52546 ± 0.00002 | 108.52547 | 8 of 8 | 9 | 0.37 |
| 2101985070870393856 | 131.42108 ± 0.00003 | 131.42111 | 10 of 10 | 4 | 0.29 |
| 4728005037157927808 | 143.58073 ± 0.00003 | 143.58073 | 6 of 6 | 7 | 0.38 |

The two blank sectors are left out of the counts. The errors come from the eclipse times of the single sectors.

**1. The 109-minute star is secure.** In the entry, sectors 12, 39, 93 and 103 have other strongest peaks. That does not mean the eclipse is missing. With the published period and time held fixed, we find it in all four:

| Sector | 12 | 39 | 93 | 103 |
|---|---|---|---|---|
| Strength of the eclipse (sigma) | 9.6 | 6.6 | 26.7 | 30.7 |
| Best of 60 other phases | 7.4 | 2.1 | 0.1 | 0.1 |

In sector 12 the images are 30 minutes long, so the eclipse is smeared out and that sector says little. The other three are clear. Gaia agrees: the entry counts 2 deep fades, but all nine readings in our eclipse window are faint (0.18 to 0.74 of normal).

**2. Two sectors are blank.** In sector 65 the 93-minute star lies at column 7.5 of the chip, and in sector 96 the 144-minute star lies at row 2062. The light-sensitive part covers columns 45 to 2092 and rows 1 to 2048. These images hold no light, not even sky. They cannot disagree with anything.

**3. The "missing" fade of the 144-minute star is a fade.** One Gaia reading near mid-eclipse (day −105.77, BJD − 2457000) shows normal light, 1.11. But 4.3 hours later the star was at 3.49: it was in a bright state. Against that level the reading is about a third.

**4. For the 93-minute star, TESS alone cannot fix the cycle count.** Counting one cycle more or less between the sectors changes the period by 0.0033 minutes and fits TESS almost equally well (47.7 against 48.2). Gaia decides it. At the published period its readings show the eclipse clearly (gain in chi² of 33). At the four strongest rivals the gain is 0 to 4. The entry picked the right one. For the other four stars TESS already prefers the published count clearly, and Gaia agrees.

**5. New: the middle of the eclipse wanders.** It moves by up to about a minute between sectors, far more than the errors:

| Star | Example | Straight clock, chi² |
|---|---|---|
| 144 minutes | sector 69: 1.18 ± 0.08 late; sector 97: 0.42 ± 0.05 early | 356 for 5 |
| 106 minutes | sector 88: 0.51 ± 0.06 early; sector 108: 0.59 ± 0.08 late | 203 for 9 |

A curved clock does not remove it. A likely reason is that these stars take in gas. The light then comes from different places in bright and faint states, and the middle of the dip moves. We did not test this.

## Controls

- **Other places.** We measured the same dip at other places in each cutout. The highest value is 3.3 sigma, except in sector 69 of the 144-minute star (11.6 against 100.9 on the star, which lies at the very edge of the chip there).
- **Other phases.** In the sectors with images of 10 minutes or shorter, the eclipse beats every other phase by a factor of 3 or more. In the 30-minute images it is only 1.3 to 1.9 times stronger, because the dip is smeared.
- **Double or half period.** There is no second eclipse half a cycle later that comes near the first (at most 4.3 sigma against 35.8). Odd and even eclipses have the same depth in every sector, within 2.2 sigma.
- **Rival cycle counts.** We tried changes of up to six cycles over the whole TESS span for every star.

## Limits

- We use the same TESS and Gaia observations as the entry. Only the method is new.
- The size of the Gaia gain rests on an assumed flicker of 25% of the light.
- Because the mid-eclipse wanders, predictions are good to about one minute, not to seconds.
- We did not test which kind of binary each star is, nor the Gaia short periods.
- ZTF covers only the 131-minute star, and has no light curve for it, probably because of the bright neighbour.

## Next steps

Fast photometry of the 144-minute star in a bright and a faint state would show whether the eclipse really shifts with brightness.
