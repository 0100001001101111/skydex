---
parent: gaia-dr4-312367065858785024
id: raw-data-confirm-the-orbit-one-number-wrong
title: "The raw Gaia data confirm the orbit of Gaia DR4 312367065858785024, but the entry uses a wrong distance correction"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A new fit of 94 raw Gaia passes confirms the 1173-day orbit and a companion of about 1.9 suns. The entry uses a parallax correction of -0.0258 mas, but the Gaia table has -0.0658. With the right number the odd difference to the mass table of Gaia is gone."
reproduce:
  command: cd findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/eem.py
      label: "Helper: normal stars"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/bias.py
      label: "Masses from the published orbit"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/bias.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/raw.py
      label: "Orbit from the raw passes"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/raw.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/longp.py
      label: "Mass for other periods"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/longp.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/test.py
      label: "Star mass, planted white dwarfs and light"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/test.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-312367065858785024/code/raw-data-confirm-the-orbit-one-number-wrong/pts_3123.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, source, orbit and mass tables; 2MASS; Pecaut and Mamajek table of normal stars"
plot:
  mode: scatter
  x_label: "Period (days)"
  y_label: "Chi2 above the best orbit"
  series:
    - label: "Orbit fit"
      color: "#e84393"
      style: points
      points:
        - [1100.0, 55.7]
        - [1125.0, 23.4]
        - [1150.0, 5.6]
        - [1175.0, 0.0]
        - [1200.0, 4.6]
        - [1225.0, 18.0]
        - [1250.0, 36.1]
        - [1300.0, 68.9]
        - [1350.0, 92.3]
        - [1400.0, 110.4]
evidence:
  - label: "Orbit from 94 raw passes"
    value: "1176 days, eccentricity 0.45; entry 1173 and 0.43"
  - label: "Without an orbit"
    value: "chi2 1136 against 81"
  - label: "Companion, star of 0.86 suns"
    value: "1.87 suns; redrawn passes 1.63 to 2.50 (95%: 1.25 to 3.24)"
  - label: "Parallax correction"
    value: "Gaia table -0.0658 mas; entry -0.0258"
  - label: "Mass with the right correction"
    value: "1.854 suns; Gaia mass table 1.855; entry 2.133"
  - label: "Planted white dwarf of 1.35 suns"
    value: "Looks as heavy as measured in 4% of the cases"
  - label: "Normal stars as companion"
    value: "Ruled out"
---

The entry says that this star like the Sun has a dark companion of 1.86 suns. This is based on the Gaia catalogue only. We fitted the raw Gaia data and checked the numbers. **The orbit is real and the companion is dark. One number in the entry is wrong, and it caused a false puzzle.**

## Findings

**The raw data confirm the orbit.** We fitted 94 Gaia passes with our own code:

| | This work | Entry (Gaia catalogue) |
|---|---|---|
| Period (days) | 1176 | 1173 ± 11 |
| Eccentricity | 0.45 | 0.43 ± 0.06 |
| Size of the orbit (mas) | 1.39 | 1.37 ± 0.07 |
| Tilt (degrees) | 121.4 | 121.5 |

Without an orbit the chi2 is 1136. With the orbit it is 81.

**The entry uses a wrong distance correction.** Gaia DR4 gives a small correction for the parallax of each star:

| Correction (mas) | Companion from the published orbit |
|---|---|
| -0.0258 (entry) | 2.08 suns (the entry says 2.13) |
| -0.0658 (Gaia table) | 1.854 suns |
| Gaia's own mass table | 1.855 suns |

With the right number we get exactly the mass in the Gaia table. The entry explains the difference with a "prior-shrunk" value in that table. This is not needed. The right distance is 1513 parsecs, not 1611.

**The mass has a large error.** From the raw data we get 1.87 suns for a star of 0.86 suns. When we redraw the passes at random, we get 1.63 to 2.50 suns (95%: 1.25 to 3.24). The reason is the great distance: the parallax is only 0.67 mas.

**A white dwarf is unlikely, but not ruled out.** We planted companions in the real dates and errors:

| Planted companion | Looks as heavy as measured |
|---|---|
| 1.20 suns | 1.0% |
| 1.35 suns | 3.7% |

**Normal stars are ruled out.** Gaia sees the middle of all the light. A normal star or a pair of normal stars as companion would shine too much, and the light would move much less. The largest mass function that a pair can show is 0.18. We measure 0.87. This agrees with the entry.

## How we did it

- We used only the raw passes from Gaia DR4, starting from 24 different orbits. Added noise: 0.045 mas.
- We checked the mass of the visible star with infrared light (2MASS K = 14.52). This gives 0.91 suns, close to the 0.86 suns in the entry. The companion then has 1.90 suns.

## Controls

- **Other periods.** We searched from 12 to 4000 days with round orbits. There is only one minimum. With free orbits, 1150 and 1200 days are worse by 5 to 6 in chi2, and 1300 days by 69. So the period is well fixed.
- **One pass left out.** The companion stays between 1.78 and 2.14 suns.
- **Planted companions.** With 1.20 and 1.35 suns we get back 1.24 and 1.38 on average. So the method makes companions heavier by only 0.03 to 0.04 suns.

## Limits

- There are no speeds. The star is too faint for the Gaia speeds.
- Two white dwarfs are also possible, as the entry says.
- We did not check the ZTF light curves or the images of the entry again.

## Next steps

- Correct the parallax correction in the entry to -0.0658 mas, the distance to 1513 parsecs, and the mass of 2.13 suns to 1.85.
- Give the error of the mass as 1.3 to 3.2 suns (95%).
- **Take two or three spectra.** The entry gives good dates: 2027-07-26 and 2028-04-26. Speeds give the size of the orbit without the distance, so they make the mass much better.
