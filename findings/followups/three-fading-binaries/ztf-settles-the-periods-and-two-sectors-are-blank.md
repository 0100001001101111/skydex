---
parent: three-fading-binaries
id: ztf-settles-the-periods-and-two-sectors-are-blank
title: "ZTF eclipses confirm the chosen periods, the early eclipses vanish, and two TESS sectors never saw the stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "All three periods hold. Two unused ZTF points settle the cycle count of PB 9253. TIC 444988803 vanishes in all 5 ZTF exposures taken in eclipse, and its eclipses are on time. TESS sectors 4 and 56 are blank at the stars."
reproduce:
  command: cd findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/run.sh
      label: "Runs every test"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/gettc.sh
      label: "Downloads the TESS images"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/gz.py
      label: "Downloads Gaia and ZTF data"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/base.py
      label: "Helper: times and tables"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/lc.py
      label: "TESS light curves from the images"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/joint.py
      label: "One clock for all telescopes"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/j9893.txt
      label: "Its output: TIC 444988803"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/j5185.txt
      label: "Its output: PB 9253"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/faint.py
      label: "Faint points against both periods"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/faint.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/miss.py
      label: "ZTF exposures without the star"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/miss.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/unique.py
      label: "Other cycle counts, random times"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/unique.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/counts.py
      label: "Cycle counts that fit the faint readings"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/counts.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/chip.py
      label: "Place of the stars on the TESS chips"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/chip.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/own.py
      label: "Eclipses in our TESS light curves"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/own.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/mgab.py
      label: "MGAB-V3397, period in each data set"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/mgab.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/drift.py
      label: "MGAB-V3397, steadiness of the clock"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/drift.txt
      label: "Its output"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/plot.py
      label: "Plot data"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/p_1.csv
      label: "Plot: TIC 444988803"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/p_2.csv
      label: "Plot: PB 9253"
    - path: findings/followups/three-fading-binaries/code/ztf-settles-the-periods-and-two-sectors-are-blank/p_miss.csv
      label: "Plot: exposures without the star"
  data_inputs: "Gaia DR4 epoch photometry; ZTF light curves and exposure lists (IRSA); TESS full-frame images; light curves of the entry"
plot:
  mode: scatter
  x_label: "Minutes from mid-eclipse"
  y_label: "Light (normal = 1)"
  series:
    - label: "TIC 444988803, Gaia and ZTF"
      color: "#2855A7"
      style: points
      points:
        - [-38.7, 0.94]
        - [-38.1, 1.0]
        - [-37.4, 1.02]
        - [-36.8, 0.98]
        - [-35.6, 0.99]
        - [-35.6, 0.93]
        - [-34.7, 0.99]
        - [-33.0, 0.95]
        - [-26.9, 0.99]
        - [-22.7, 0.89]
        - [-20.6, 0.9]
        - [-18.1, 0.91]
        - [-17.5, 1.08]
        - [-13.1, 0.98]
        - [-11.3, 0.96]
        - [-5.7, 0.19]
        - [-4.1, 0.19]
        - [-1.5, 0.2]
        - [-0.8, 0.19]
        - [6.9, 0.87]
        - [7.5, 0.99]
        - [10.4, 1.0]
        - [13.8, 1.03]
        - [14.5, 0.98]
        - [14.8, 1.02]
        - [15.8, 0.84]
        - [16.3, 1.05]
        - [18.4, 1.01]
        - [18.7, 1.0]
        - [23.2, 0.97]
        - [23.8, 0.91]
        - [30.0, 1.13]
        - [30.9, 1.03]
        - [35.5, 0.92]
    - label: "PB 9253, Gaia and ZTF"
      color: "#C2410C"
      style: points
      points:
        - [-38.3, 0.97]
        - [-37.2, 0.95]
        - [-35.9, 0.92]
        - [-35.3, 0.88]
        - [-34.7, 1.03]
        - [-34.0, 0.99]
        - [-33.3, 1.0]
        - [-31.9, 0.98]
        - [-31.2, 0.97]
        - [-18.2, 1.03]
        - [-17.5, 0.94]
        - [-14.7, 1.0]
        - [2.1, 0.3]
        - [4.2, 0.25]
        - [6.9, 0.34]
        - [8.1, 0.54]
        - [9.5, 0.92]
        - [10.2, 1.0]
        - [13.9, 0.97]
        - [18.6, 0.97]
        - [21.3, 0.99]
        - [32.2, 0.98]
        - [36.3, 0.96]
        - [37.0, 1.07]
    - label: "ZTF exposures without the star (both stars)"
      color: "#6B7280"
      style: points
      points:
        - [-0.3, 0.0]
        - [0.3, 0.0]
        - [2.4, 0.0]
        - [2.5, 0.0]
        - [3.1, 0.0]
        - [3.7, 0.0]
evidence:
  - label: "PB 9253"
    value: "508.97154 +- 0.00009 min; two faint ZTF points 4 and 8 min from mid-eclipse (166 and 242 min with the rejected period)"
  - label: "TIC 444988803"
    value: "420.33469 +- 0.00028 min; ZTF loses the star in 5 of 5 exposures in eclipse, 1 of 102 outside"
  - label: "Early Gaia eclipses"
    value: "all four within 6 min of the middle of a 14-minute eclipse"
  - label: "MGAB-V3397"
    value: "92.41002 +- 0.00005 min, steady in 13 data sets"
  - label: "Blank TESS sectors"
    value: "4 (PB 9253) and 56 (MGAB-V3397), stars at columns 2125 and 2106, chip ends at 2092"
---

## Findings

**All three periods are right. ZTF data that the entry did not use settle the choice for PB 9253, and the "early" eclipses of TIC 444988803 disappear with a slightly shifted clock. Two of the TESS sectors that seemed to disagree never saw the stars at all.**

| Star | Period here (minutes) | Period in the entry | Mid-eclipse (BJD TDB) | Eclipse length (minutes) |
|---|---|---|---|---|
| TIC 444988803 | 420.33469 ± 0.00028 | 420.33406 | 2459489.0930 ± 0.0003 | 14.0 ± 1.0 |
| PB 9253 | 508.97154 ± 0.00009 | 508.97156 | 2460479.8593 ± 0.0003 | 15.6 ± 0.9 |
| MGAB-V3397 | 92.41002 ± 0.00005 | 92.40997 | faintest at 2459499.988 | no eclipse seen |

The first two rows come from one fit to TESS, Gaia and ZTF together. The length is measured at half depth.

**1. PB 9253: ZTF caught it in eclipse twice.** The entry had to choose between 508.972 and 508.889 minutes, and used two Gaia readings to do so. The ZTF data contain two very faint red points. They test that choice independently:

| ZTF point (BJD − 2457000) | Fainter by | From mid-eclipse, 508.972 min | From mid-eclipse, 508.889 min |
|---|---|---|---|
| 1429.8375 | 1.49 ± 0.15 mag | 4 minutes | 166 minutes |
| 3262.8449 | 0.66 ± 0.09 mag | 8 minutes (at the edge) | 242 minutes |

TESS alone cannot choose: in our light curves both periods are equally strong (22.9 and 22.7). With the shorter period, eight ZTF points and two Gaia readings at normal light would also lie within 10 minutes of a mid-eclipse.

**2. TIC 444988803: nothing is early.** The entry finds all four Gaia eclipses 3 to 8 minutes early, two of them outside its 10-minute window. In our fit the eclipse is longer (14 minutes) and its middle is 1.3 minutes earlier in 2022. All four Gaia readings then fall inside, 0.8 to 5.7 minutes before the middle. One steady clock is enough from 2017 to 2023.

**3. TIC 444988803 vanishes for ZTF.** ZTF has no faint point of this star. We looked for exposures in which it was not found at all, on the chip where it is normally measured:

| | Exposures | Star not measured |
|---|---|---|
| Inside a predicted eclipse | 5 | 5 |
| Outside | 102 | 1 |

The chance of this by accident is about 1 in 20 million if every exposure counts separately. The five belong to three eclipses, in 2020 and 2023, so three is the safer count. Even then an accident is very unlikely. This confirms the period with a third telescope.

**4. Two sectors are blank.** In sector 4 (PB 9253) the star lies at column 2125 of the chip, and in sector 56 (MGAB-V3397) at column 2106. The light-sensitive part ends at column 2092. The pixels there show no light at all, not even sky. So the odd result in sector 4 and the missing cycle in sector 56 are not evidence against the periods.

**5. MGAB-V3397 keeps time.** The wave has its minimum at the same phase in eight years of ZTF, three TESS sectors and two halves of the Gaia data. The next possible period fits far worse (chi² 104 against 16, for 13 data sets).

## Controls

- **Other cycle counts.** We tried every period within 1 minute of the entry's values. For both eclipsing stars, only one cycle count brings all four faint readings into one eclipse.
- **Random times.** We drew four random visits 20,000 times. They never all fell into the eclipse.
- **Own TESS light curves.** We made them again from the images. The eclipses reach 13 to 17 sigma in each sector of TIC 444988803, and 18 and 14 sigma for PB 9253. At other phases the best is 2.7 sigma, and at other places in the images 3.5.
- **Half or double the period.** There is no dip half a cycle later in either eclipsing star. Odd and even eclipses agree within about 2 sigma. For MGAB-V3397 the two halves of a doubled cycle have the same shape within 0.03 mag in red light and 0.07 in green.
- **MGAB-V3397 in TESS.** Sectors 15, 55 and 82 all give 92.36 to 92.42 minutes as the strongest period. Other places in the images are weaker. In Gaia alone 52.22 minutes is slightly stronger than 92.41. The two differ by 12 cycles a day, which points to the rhythm of Gaia's visits.

## Limits

- The Gaia, TESS and ZTF measurements are the same ones the entry had, apart from the two faint ZTF points and the missing exposures. Those were in the archive but not used.
- For PB 9253 one of three ZTF exposures in eclipse shows no star, which fits, but is too little to count.
- The edges of the eclipses are not resolved. Our edge lengths (3.5 ± 2.1 and 2.8 ± 1.0 minutes) are rough.
- MGAB-V3397 flickers a lot. We fixed the period of its brightness, which need not be its orbit.
- We did not test what kind of stars these are.

## Next steps

Fast photometry of a single eclipse would show the edges. PB 9253 can be predicted to better than a minute for years: add 508.97154 minutes to 2460479.8593 as often as needed.
