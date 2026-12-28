---
parent: hd-111406-long-period-binary
id: companion-is-an-eclipsing-pair
title: "HD 111406 is a triple star: its hidden companion is a pair that eclipses every 1.3 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "TESS and Gaia both show eclipses every 1.308 days from this star. The eclipse times shift by many minutes, just as the 10.6-year orbit needs. So the companion is a close pair of normal stars with about 2.7 suns in total, not a dark object."
reproduce:
  command: cd findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair && bash fetch.sh && bash run_h11.sh
  files:
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/ep.py
      label: "Gaia brightness"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/wide.py
      label: "Helper: orbit with Gaia and Tycho-2"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/ecl.py
      label: "Search for eclipses in TESS"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/run_h11.sh
      label: "Runs every test"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/ecl.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/times.py
      label: "Eclipse times"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/times.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/times.csv
      label: "Eclipse times as a table"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/fold.csv
      label: "Mean light curve of the pair"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/tri.py
      label: "Orbit of the triple star"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/tri.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/triprof.py
      label: "Other giant masses and data choices"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/triprof.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/check.py
      label: "Upside-down clock, masses and light"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/check.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/gdip.py
      label: "Eclipses in Gaia"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/gdip.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/pred.py
      label: "Coming eclipses"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/pred.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/spread.py
      label: "Error of the prediction"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/spread.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/seis.py
      label: "Helper: vibrations"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/seis2.py
      label: "Vibration of the giant without the eclipses"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/seis2.txt
      label: "Its output"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/points_obs.csv
      label: "Points of the plot"
    - path: findings/followups/hd-111406-long-period-binary/code/companion-is-an-eclipsing-pair/points_mod.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds, epoch photometry and source table; Tycho-2; TESS QLP from MAST"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipses late (+) or early (-) against the centre of the orbit (min)"
  series:
    - label: "Expected from the outer orbit"
      color: "#54a0ff"
      style: line
      points:
        - [2019.042, -63.56]
        - [2019.151, -63.56]
        - [2019.261, -63.51]
        - [2019.37, -63.41]
        - [2019.48, -63.26]
        - [2019.589, -63.06]
        - [2019.699, -62.81]
        - [2019.808, -62.51]
        - [2019.918, -62.16]
        - [2020.027, -61.76]
        - [2020.137, -61.3]
        - [2020.246, -60.79]
        - [2020.356, -60.21]
        - [2020.465, -59.59]
        - [2020.575, -58.9]
        - [2020.684, -58.15]
        - [2020.794, -57.34]
        - [2020.903, -56.46]
        - [2021.013, -55.51]
        - [2021.123, -54.5]
        - [2021.232, -53.41]
        - [2021.342, -52.25]
        - [2021.451, -51.01]
        - [2021.561, -49.69]
        - [2021.67, -48.28]
        - [2021.78, -46.79]
        - [2021.889, -45.19]
        - [2021.999, -43.5]
        - [2022.108, -41.7]
        - [2022.218, -39.78]
        - [2022.327, -37.74]
        - [2022.437, -35.56]
        - [2022.546, -33.24]
        - [2022.656, -30.75]
        - [2022.765, -28.09]
        - [2022.875, -25.23]
        - [2022.984, -22.15]
        - [2023.094, -18.81]
        - [2023.203, -15.18]
        - [2023.313, -11.21]
        - [2023.422, -6.86]
        - [2023.532, -2.11]
        - [2023.641, 2.82]
        - [2023.751, 6.87]
        - [2023.86, 8.06]
        - [2023.97, 6.67]
        - [2024.079, 4.18]
        - [2024.189, 1.36]
        - [2024.298, -1.53]
        - [2024.408, -4.39]
        - [2024.517, -7.17]
        - [2024.627, -9.86]
        - [2024.736, -12.46]
        - [2024.846, -14.96]
        - [2024.956, -17.38]
        - [2025.065, -19.7]
        - [2025.175, -21.94]
        - [2025.284, -24.1]
        - [2025.394, -26.18]
        - [2025.503, -28.18]
        - [2025.613, -30.11]
        - [2025.722, -31.97]
        - [2025.832, -33.77]
        - [2025.941, -35.5]
        - [2026.051, -37.17]
        - [2026.16, -38.77]
        - [2026.27, -40.32]
        - [2026.379, -41.81]
        - [2026.489, -43.24]
        - [2026.598, -44.62]
        - [2026.708, -45.94]
        - [2026.817, -47.22]
        - [2026.927, -48.44]
        - [2027.036, -49.6]
        - [2027.146, -50.72]
        - [2027.255, -51.79]
        - [2027.365, -52.81]
        - [2027.474, -53.78]
        - [2027.584, -54.71]
        - [2027.693, -55.58]
        - [2027.803, -56.41]
        - [2027.912, -57.2]
        - [2028.022, -57.94]
        - [2028.131, -58.63]
        - [2028.241, -59.28]
    - label: "Measured eclipse times"
      color: "#e84393"
      style: points
      points:
        - [2019.33, -63.68]
        - [2019.37, -62.86]
        - [2021.268, -52.95]
        - [2021.304, -52.43]
        - [2021.34, -52.41]
        - [2021.379, -51.8]
        - [2026.026, -36.27]
        - [2026.069, -37.19]
        - [2026.104, -38.47]
        - [2026.14, -39.89]
evidence:
  - label: "Eclipses in TESS"
    value: "Every 1.3084 days, 1.25% and 0.5% deep, in all five sectors"
  - label: "Eclipses in Gaia"
    value: "All 7 passes in the deep eclipse are fainter by 1.4 to 2.5%; 1 of 129 others"
  - label: "Outer orbit"
    value: "10.6 years, eccentricity 0.79; entry 8.8 and 0.65"
  - label: "Mass of the pair"
    value: "2.7 (2.4 to 3.0) suns for a giant of 2.9 suns; entry 0.7 to 5.7"
  - label: "Clock turned upside down (control)"
    value: "Fit worse by 41 in chi2"
  - label: "Next test"
    value: "Deep eclipse at 2027-03-01 02:55 UTC"
---

The entry gives the bright giant star HD 111406 a companion on an orbit of about 9 years. It says that the companion is probably a normal star, but its mass is open (0.7 to 5.7 suns). We found out what the companion is: **a close pair of stars that eclipse each other every 1.3 days.** So HD 111406 is a triple star.

## Findings

**TESS shows eclipses.** All five TESS sectors (11, 37, 38, 99 and 100, from 2019 to 2026) show two dips in each cycle of 1.3084 days:

| | Depth in TESS |
|---|---|
| Deep eclipse | 1.25% |
| Shallow eclipse | 0.5% |

The entry does not mention them. We found no variable star at this place in the catalogue of variable stars (VSX) or in the TESS and Gaia catalogues of eclipsing stars that we checked.

**The dips come from this star.** TESS pixels are large, so we checked with Gaia, which has very sharp images. From our orbit we calculated which Gaia passes from 2014 to 2020 fall in the deep eclipse. There are seven, on seven different days. The star is fainter in all seven. Outside the eclipses only 1 of 129 passes is as faint.

| Gaia colour | Light in the deep eclipse | Normal scatter |
|---|---|---|
| Blue (BP) | -2.8% | 0.3% |
| G | -2.0% | 0.15% |
| Red (RP) | -1.4% | 0.5% |

The dips are deeper in blue light, so the hidden star is hotter than the giant. The only other star brighter than G = 14 within 108 arcsec is 200 times fainter. It could not make such deep dips.

**The eclipses are a clock, and the clock shows the big orbit.** The pair moves around the giant. When it is farther away from us, its light comes later. The eclipse times are not steady:

| Year | Eclipses early (-) or late (+), against a steady clock of 1.30845 days (min) |
|---|---|
| 2019.3 | -15.3, -14.5 |
| 2021.3 | -7.0, -6.6, -6.6, -6.0 |
| 2026.0 | +3.5, +2.5, +1.1, -0.3 |

We fitted this together with the Gaia positions, the Gaia speeds and the position from Tycho-2 (1991). One orbit explains everything (chi2 of the ten times: 8). A steady clock gives 68.

**The orbit and the masses:**

| | This work | Entry |
|---|---|---|
| Period (years) | 10.6 | 8.8 (6.5 to 14) |
| Shape (eccentricity) | 0.79 | 0.65 (0.50 to 0.80) |
| Tilt (degrees) | 89 | 97 (93 to 103) |
| Companion, for a giant of 2.9 suns | 2.7 (2.4 to 3.0) suns in total | 1.35 (0.7 to 5.7) suns |

**The light fits too.** The orbit needs light that moves only 0.91 times as far as the giant. A pair with 2.7 suns, for example two stars of 1.5 and 1.2 suns, gives about 5% of the light and an expected value of 0.90. We did not put this in; the fit found it. So there is no room and no need for a dark object.

## How we did it

- We first looked for vibrations of the giant in TESS. We saw a very regular pattern of peaks. All were multiples of one frequency, which is the sign of eclipses and not of a vibrating giant.
- We made a mean eclipse shape and measured one time for each half sector.
- We fitted 104 Gaia passes, 80 speeds, the Tycho-2 position and ten eclipse times together. We started from 120 random orbits. Added noise: 0.057 mas and 0.17 km/s.
- The mass of the giant (2.9 suns) is from Gaia, as in the entry.

## Controls

- **Clock turned upside down.** We flipped the early and late times and fitted again. The fit gets worse by 41 in chi2, and it needs a strange pair of 11.5 suns. So the direction of the clock agrees with the motion of the giant.
- **Without the eclipse times.** Gaia and Tycho-2 alone give 9.9 years and 2.5 suns, so they already point to the same orbit.
- **Without sector 11.** The fit gives 11.9 years and 3.3 suns. So the first sector is important for the exact numbers.
- **Shifted phases.** The dips in Gaia are 5 times stronger than at wrong phases.

## Limits

- **The mass of the giant is not measured here.** If we leave it free, the fit goes to 9.8 suns, which is not possible for this star. The chi2 is lower by 7, which is about 2.6 sigma. We think that small errors in the eclipse times cause this. For a giant of 2.5 or 3.5 suns the pair has 2.5 or 3.0 suns.
- After we remove the eclipses, there is a weak bump at 35 microhertz. This is close to what a giant of 2.9 suns should show (32), but it is too weak to count.
- We did not split the pair into two masses. This needs a model of the eclipses.
- The speeds of Gaia cover only half of the orbit, and not the closest approach in 2023.8.

## Next steps

- **Time one deep eclipse in 2027.** The dip is 1 to 3% and lasts about 3 hours, so a small telescope in the south can see it. We expect the middle at these times (UTC at the centre of the solar system):

| Date | Time |
|---|---|
| 2027-01-15 | 15:15 |
| 2027-03-01 | 02:55 |
| 2027-05-01 | 14:49 |

- The pair will then be about 50 minutes early compared with a clock at the centre of the big orbit. Different good fits move the time in May by only 4 minutes.
- Change the entry from "binary" to "triple star with an eclipsing pair".
