---
parent: gaia-dr4-159946613624145408-probable-neutron-star-impostor
id: small-wobble-confirmed-no-eclipse
title: "The wobble is too small for a dark companion: none of 120 planted ones look like it"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "We confirm the entry with our own fit. The light wobbles by 0.053 mas, half of what a dark companion needs. None of 120 planted dark companions looked so small. There is no eclipse. A normal star of 1.6 to 1.7 suns fits, if the tilt is about 65 to 70 degrees."
reproduce:
  command: cd findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse && bash fetch_imp.sh && bash run_imp.sh
  files:
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/fetch_imp.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/run_imp.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/ep.py
      label: "Gaia brightness"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/ktic.py
      label: "TESS names and K brightness"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/ztf.sh
      label: "ZTF light curves"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/lcget.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/jf.py
      label: "Helper: loads positions and speeds"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/wobf.py
      label: "Orbit from speeds and size of the wobble"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/wobf.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/impplant.py
      label: "Wobbles planted in real Gaia data"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/impplant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/con_ms.py
      label: "Table of normal stars"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/budget.py
      label: "Light of a normal star of the needed mass"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/budget.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/setup2.py
      label: "Orbit in the format of the light-curve code"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/fold.py
      label: "Helper: Gaia brightness on the orbit"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/model.py
      label: "Model of a stretched giant with a companion"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/lcfit.py
      label: "Helper: light-curve fit"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/extra.py
      label: "Helper: adds ZTF and TESS"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/con.py
      label: "Helper: compares models"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/dip.py
      label: "Search for eclipses"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/dip.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/cmp.py
      label: "Three models for the light curve"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/cmp.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/points_none.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/points_half.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-159946613624145408-probable-neutron-star-impostor/code/small-wobble-confirmed-no-eclipse/points_dark.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds, epoch photometry and source table; ZTF; TESS QLP from MAST; 2MASS"
plot:
  mode: scatter
  x_label: "Wobble found (mas)"
  y_label: "Share of the tests at or below (%)"
  series:
    - label: "Nothing added"
      color: "#8395a7"
      style: line
      points:
        - [0.0046, 2.5]
        - [0.0055, 5.0]
        - [0.0056, 7.5]
        - [0.0057, 10.0]
        - [0.0059, 12.5]
        - [0.006, 15.0]
        - [0.0073, 17.5]
        - [0.0075, 20.0]
        - [0.0075, 22.5]
        - [0.0078, 25.0]
        - [0.0083, 27.5]
        - [0.0088, 30.0]
        - [0.0088, 32.5]
        - [0.0092, 35.0]
        - [0.0098, 37.5]
        - [0.0105, 40.0]
        - [0.0118, 42.5]
        - [0.0122, 45.0]
        - [0.0123, 47.5]
        - [0.0128, 50.0]
        - [0.0133, 52.5]
        - [0.0141, 55.0]
        - [0.0142, 57.5]
        - [0.0153, 60.0]
        - [0.0154, 62.5]
        - [0.0156, 65.0]
        - [0.0164, 67.5]
        - [0.0164, 70.0]
        - [0.0173, 72.5]
        - [0.0188, 75.0]
        - [0.0189, 77.5]
        - [0.0199, 80.0]
        - [0.0216, 82.5]
        - [0.0252, 85.0]
        - [0.0267, 87.5]
        - [0.0284, 90.0]
        - [0.029, 92.5]
        - [0.0295, 95.0]
        - [0.0336, 97.5]
        - [0.0521, 100.0]
    - label: "Half of the dark wobble added"
      color: "#54a0ff"
      style: line
      points:
        - [0.0276, 0.8]
        - [0.03, 2.5]
        - [0.0326, 4.2]
        - [0.0342, 5.8]
        - [0.0357, 7.5]
        - [0.0376, 9.2]
        - [0.0379, 10.8]
        - [0.0408, 12.5]
        - [0.0419, 14.2]
        - [0.0426, 15.8]
        - [0.0433, 17.5]
        - [0.0439, 19.2]
        - [0.0445, 20.8]
        - [0.0447, 22.5]
        - [0.0454, 24.2]
        - [0.0459, 25.8]
        - [0.0462, 27.5]
        - [0.047, 29.2]
        - [0.0479, 30.8]
        - [0.0481, 32.5]
        - [0.0483, 34.2]
        - [0.049, 35.8]
        - [0.0493, 37.5]
        - [0.0498, 39.2]
        - [0.0501, 40.8]
        - [0.0502, 42.5]
        - [0.0505, 44.2]
        - [0.0506, 45.8]
        - [0.0512, 47.5]
        - [0.0519, 49.2]
        - [0.0529, 50.8]
        - [0.0535, 52.5]
        - [0.054, 54.2]
        - [0.0545, 55.8]
        - [0.055, 57.5]
        - [0.0553, 59.2]
        - [0.0565, 60.8]
        - [0.0572, 62.5]
        - [0.058, 64.2]
        - [0.0583, 65.8]
        - [0.0588, 67.5]
        - [0.059, 69.2]
        - [0.0592, 70.8]
        - [0.0595, 72.5]
        - [0.061, 74.2]
        - [0.0616, 75.8]
        - [0.0617, 77.5]
        - [0.0622, 79.2]
        - [0.0649, 80.8]
        - [0.0665, 82.5]
        - [0.0668, 84.2]
        - [0.068, 85.8]
        - [0.0684, 87.5]
        - [0.0693, 89.2]
        - [0.0694, 90.8]
        - [0.07, 92.5]
        - [0.0731, 94.2]
        - [0.0785, 95.8]
        - [0.0799, 97.5]
        - [0.0851, 99.2]
    - label: "Dark companion added"
      color: "#ff9f43"
      style: line
      points:
        - [0.0688, 0.8]
        - [0.0795, 2.5]
        - [0.0834, 4.2]
        - [0.0841, 5.8]
        - [0.086, 7.5]
        - [0.0878, 9.2]
        - [0.0904, 10.8]
        - [0.0915, 12.5]
        - [0.0925, 14.2]
        - [0.0929, 15.8]
        - [0.0952, 17.5]
        - [0.0957, 19.2]
        - [0.0965, 20.8]
        - [0.0971, 22.5]
        - [0.0975, 24.2]
        - [0.0979, 25.8]
        - [0.0985, 27.5]
        - [0.099, 29.2]
        - [0.1, 30.8]
        - [0.1004, 32.5]
        - [0.1011, 34.2]
        - [0.102, 35.8]
        - [0.1021, 37.5]
        - [0.1023, 39.2]
        - [0.1027, 40.8]
        - [0.1034, 42.5]
        - [0.1036, 44.2]
        - [0.104, 45.8]
        - [0.1051, 47.5]
        - [0.1058, 49.2]
        - [0.1058, 50.8]
        - [0.1062, 52.5]
        - [0.1073, 54.2]
        - [0.1078, 55.8]
        - [0.108, 57.5]
        - [0.108, 59.2]
        - [0.1083, 60.8]
        - [0.1089, 62.5]
        - [0.1101, 64.2]
        - [0.1102, 65.8]
        - [0.1107, 67.5]
        - [0.1111, 69.2]
        - [0.1119, 70.8]
        - [0.112, 72.5]
        - [0.1128, 74.2]
        - [0.1131, 75.8]
        - [0.1136, 77.5]
        - [0.115, 79.2]
        - [0.1157, 80.8]
        - [0.1182, 82.5]
        - [0.1189, 84.2]
        - [0.1201, 85.8]
        - [0.1216, 87.5]
        - [0.1242, 89.2]
        - [0.1254, 90.8]
        - [0.1275, 92.5]
        - [0.1301, 94.2]
        - [0.1313, 95.8]
        - [0.1378, 97.5]
        - [0.1395, 99.2]
    - label: "Real star"
      color: "#e84393"
      style: line
      points:
        - [0.0528, 0]
        - [0.0528, 100]
evidence:
  - label: "Wobble of the light"
    value: "0.053 mas; a dark companion needs at least 0.105"
  - label: "Planted dark companions"
    value: "0 of 120 found as small as the real one"
  - label: "Dark companion"
    value: "chi2 worse by 18.3 (13.8 with the raw parallax)"
  - label: "Eclipse"
    value: "None: 0.012 +- 0.007 mag in Gaia G, so the tilt is below about 71 degrees"
  - label: "Normal star that fits"
    value: "About 1.6 to 1.7 suns next to a giant of 0.45 to 0.6 suns"
  - label: "Light curve alone"
    value: "Does not decide between a dark and a normal companion"
---

The entry describes a giant star that moves as if it had a neutron star next to it. But its light wobbles too little on the sky, so the entry says that the companion probably shines. We tested this with our own code and with new controls.

## Findings

**The wobble is really too small for a dark companion.** The Gaia speeds give a period of 12.370 days, a speed of 84.7 +- 2.1 km/s and a mass function of 0.78 +- 0.06 suns. The entry has 86.3 km/s and 0.82. With a dark companion the light must wobble by at least 0.105 mas. We find 0.053 mas, about half:

| Wobble / dark wobble | chi2 above the best |
|---|---|
| 0 (no wobble) | 59.2 |
| 0.4 | 1.1 |
| 0.5 | 0.0 |
| 0.6 | 0.4 |
| 0.8 | 5.7 |
| 1.0 (dark) | 18.3 |

The entry has 0.064 (0.054 to 0.075) mas, which agrees. We used the parallax with the correction from the Gaia main table. With the raw parallax the dark case is still 13.8 worse.

**A planted test confirms it.** We added wobbles to the real Gaia data of 40 quiet neighbour stars:

| Added | Found (mas) | As small as the real star |
|---|---|---|
| nothing | 0.013 (highest 0.052) | |
| half of the dark wobble | 0.053 (0.043 to 0.067) | 60 of 120 |
| full dark wobble | 0.106 (lowest 0.069) | 0 of 120 |

So Gaia really sees a wobble, and a dark companion would never look like this one.

**There is no eclipse.** If the companion gives 20 to 30% of the light, the giant would hide it once per orbit when we look from the side. The star would then get 0.24 to 0.39 mag fainter. We see no such dip:

| Data | Dip when the companion is behind (mag) |
|---|---|
| Gaia G | 0.012 +- 0.007 |
| ZTF g | 0.007 +- 0.010 |
| ZTF r | 0.014 +- 0.006 |

The giant has about 8 suns of radius and the orbit about 30. So the tilt must be below about 71 degrees.

**An ordinary star fits, but only in a small range.** We asked how bright a normal star of the needed mass would be, and what wobble it would give:

| Giant | Tilt | Companion | Its share of the light | Wobble / dark wobble | chi2 above the best |
|---|---|---|---|---|---|
| 0.45 suns | 70 | 1.56 suns | 0.27 | 0.65 | 1.1 |
| 0.60 suns | 70 | 1.71 suns | 0.39 | 0.48 | 3.1 |
| 0.75 suns | 70 | 1.85 suns | 0.49 | 0.31 | 14.1 |
| 0.90 suns | 70 | 1.98 suns | 0.66 | 0.03 | 52.8 |

A light giant of 0.45 to 0.6 suns with a normal star of about 1.6 to 1.7 suns explains everything. At smaller tilts the companion must be heavier and becomes too bright. So the tilt should be about 65 to 70 degrees, just short of an eclipse. With 0.5 mag more dust, giants up to 0.75 suns fit too.

This supports the main idea of the entry: a giant that lost mass to its companion, not a neutron star.

## What does not decide

**The light curve alone gives no answer.** We fitted three models to the Gaia and ZTF light curves, and then added TESS:

| Companion | chi2, Gaia and ZTF (1204 points) | chi2, with TESS (2035 points) |
|---|---|---|
| Dark | 1187 | 3432 |
| Normal star | 1168 | 3454 |
| Free size and brightness | 1170 | 3382 |

Without TESS the normal star is better, with TESS the dark one is. The TESS pixels are large and mix in other stars, and the changes from sector to sector are bigger than the effect. We do not use this test for the result.

## How we did it

- We used 28 of 32 Gaia speeds. Four are more than 5 errors away from the orbit; the largest is off by 104 km/s. The entry left out one.
- The 28 speeds still scatter more than their errors, so we added 7 km/s of noise.
- For the wobble we fixed period and phase from the speeds, and tried all directions and tilts from 50 to 130 degrees on 68 Gaia passes. We added 0.010 mas of noise.
- Phase 0 is when the giant is in front.

## Limits

- **A third star is still possible.** A dark companion plus a separate star with about 30% of the light would give a wobble of 0.7 times the dark one, and that fits too (chi2 2.2 above the best). The entry says the same.
- The positions do not show the direction of the wobble. A companion brighter than the giant would also fit, but the spectrum is that of a K giant.
- The brightness of the normal star comes from simple tables and has an error of about 0.3 mag. A star that has taken up mass can also be larger than normal.

## Next steps

- Take spectra near the two times of highest speed. In our best case the companion moves by about 25 to 32 km/s, opposite to the giant. A third star would not move with the 12-day period.
- Look for a shallow dip of the companion in clean photometry, because the orbit is close to eclipsing.
