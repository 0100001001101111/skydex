---
parent: ucac4-805-020623-quadruple-candidate
id: no-eclipses-and-a-spin-out-of-step-with-the-orbit
title: "UCAC4 805-020623: the inner pair is confirmed, does not eclipse, and its star spins out of step with the orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Our own fits confirm the 4.26-day inner pair in the speeds and positions. Seven TESS sectors show no eclipses. Star spots show that the bright star turns once in about 5.0 days, 16% slower than the orbit. The curved path from an outer star is also there."
reproduce:
  command: cd findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/red.py
      label: "Reads Gaia passes"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/inner.py
      label: "Inner orbit in speeds and positions"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/inner.txt
      label: "Its output"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/tess.py
      label: "TESS light curves"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/tess.txt
      label: "Its output"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/ecl.py
      label: "Eclipse search"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/ecl.txt
      label: "Its output"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/spin.py
      label: "Spin period and planted waves"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/spin.txt
      label: "Its output"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/plot.py
      label: "Makes the plot tables"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/p_14.csv
      label: "Plot: sector 14"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/p_41.csv
      label: "Plot: sector 41"
    - path: findings/followups/ucac4-805-020623-quadruple-candidate/code/no-eclipses-and-a-spin-out-of-step-with-the-orbit/p_47.csv
      label: "Plot: sector 47"
  data_inputs: "Gaia DR4 single speeds and positions; TESS sectors 14, 20, 21, 40, 41, 47 and 74"
plot:
  mode: scatter
  x_label: "Trial spin period (days)"
  y_label: "Scatter left in the light (parts per thousand)"
  series:
    - label: "Sector 14 (2019)"
      color: "#2563EB"
      style: line
      points:
        - [3.6, 8.08]
        - [3.65, 8.05]
        - [3.7, 8.01]
        - [3.75, 7.94]
        - [3.8, 7.88]
        - [3.85, 7.86]
        - [3.9, 7.86]
        - [3.95, 7.87]
        - [4.0, 7.85]
        - [4.05, 7.8]
        - [4.1, 7.74]
        - [4.15, 7.7]
        - [4.2, 7.69]
        - [4.25, 7.66]
        - [4.3, 7.56]
        - [4.35, 7.36]
        - [4.4, 7.04]
        - [4.45, 6.6]
        - [4.5, 6.1]
        - [4.55, 5.56]
        - [4.6, 5.03]
        - [4.65, 4.53]
        - [4.7, 4.05]
        - [4.75, 3.6]
        - [4.8, 3.17]
        - [4.85, 2.76]
        - [4.9, 2.39]
        - [4.95, 2.11]
        - [5.0, 2.01]
        - [5.05, 2.1]
        - [5.1, 2.35]
        - [5.15, 2.68]
        - [5.2, 3.03]
        - [5.25, 3.36]
        - [5.3, 3.65]
        - [5.35, 3.88]
        - [5.4, 4.04]
        - [5.45, 4.15]
        - [5.5, 4.22]
        - [5.55, 4.27]
        - [5.6, 4.3]
        - [5.65, 4.34]
        - [5.7, 4.38]
        - [5.75, 4.44]
        - [5.8, 4.51]
        - [5.85, 4.6]
        - [5.9, 4.7]
        - [5.95, 4.82]
        - [6.0, 4.95]
        - [6.05, 5.09]
        - [6.1, 5.24]
        - [6.15, 5.39]
        - [6.2, 5.54]
    - label: "Sector 41 (2021)"
      color: "#C2410C"
      style: line
      points:
        - [3.6, 9.07]
        - [3.65, 9.11]
        - [3.7, 9.13]
        - [3.75, 9.09]
        - [3.8, 9.04]
        - [3.85, 9.02]
        - [3.9, 9.01]
        - [3.95, 8.98]
        - [4.0, 8.87]
        - [4.05, 8.72]
        - [4.1, 8.58]
        - [4.15, 8.52]
        - [4.2, 8.54]
        - [4.25, 8.56]
        - [4.3, 8.5]
        - [4.35, 8.28]
        - [4.4, 7.89]
        - [4.45, 7.39]
        - [4.5, 6.86]
        - [4.55, 6.34]
        - [4.6, 5.88]
        - [4.65, 5.48]
        - [4.7, 5.11]
        - [4.75, 4.73]
        - [4.8, 4.31]
        - [4.85, 3.83]
        - [4.9, 3.33]
        - [4.95, 2.91]
        - [5.0, 2.66]
        - [5.05, 2.68]
        - [5.1, 2.92]
        - [5.15, 3.31]
        - [5.2, 3.72]
        - [5.25, 4.11]
        - [5.3, 4.41]
        - [5.35, 4.63]
        - [5.4, 4.76]
        - [5.45, 4.82]
        - [5.5, 4.84]
        - [5.55, 4.82]
        - [5.6, 4.8]
        - [5.65, 4.78]
        - [5.7, 4.78]
        - [5.75, 4.8]
        - [5.8, 4.84]
        - [5.85, 4.9]
        - [5.9, 4.98]
        - [5.95, 5.08]
        - [6.0, 5.18]
        - [6.05, 5.28]
        - [6.1, 5.39]
        - [6.15, 5.5]
        - [6.2, 5.61]
    - label: "Sector 47 (2022)"
      color: "#6B7280"
      style: line
      points:
        - [3.6, 11.75]
        - [3.65, 11.73]
        - [3.7, 11.71]
        - [3.75, 11.7]
        - [3.8, 11.7]
        - [3.85, 11.72]
        - [3.9, 11.73]
        - [3.95, 11.7]
        - [4.0, 11.59]
        - [4.05, 11.4]
        - [4.1, 11.15]
        - [4.15, 10.87]
        - [4.2, 10.57]
        - [4.25, 10.24]
        - [4.3, 9.85]
        - [4.35, 9.39]
        - [4.4, 8.86]
        - [4.45, 8.24]
        - [4.5, 7.54]
        - [4.55, 6.77]
        - [4.6, 5.93]
        - [4.65, 5.09]
        - [4.7, 4.32]
        - [4.75, 3.68]
        - [4.8, 3.19]
        - [4.85, 2.83]
        - [4.9, 2.59]
        - [4.95, 2.43]
        - [5.0, 2.38]
        - [5.05, 2.46]
        - [5.1, 2.68]
        - [5.15, 3.02]
        - [5.2, 3.44]
        - [5.25, 3.92]
        - [5.3, 4.4]
        - [5.35, 4.88]
        - [5.4, 5.33]
        - [5.45, 5.74]
        - [5.5, 6.11]
        - [5.55, 6.45]
        - [5.6, 6.77]
        - [5.65, 7.09]
        - [5.7, 7.4]
        - [5.75, 7.72]
        - [5.8, 8.04]
        - [5.85, 8.37]
        - [5.9, 8.69]
        - [5.95, 8.99]
        - [6.0, 9.27]
        - [6.05, 9.52]
        - [6.1, 9.76]
        - [6.15, 9.97]
        - [6.2, 10.16]
evidence:
  - label: "Inner orbit"
    value: "4.25881 ± 0.00007 days, swing 46.63 ± 0.58 km/s; chi-squared gain 145 in the positions"
  - label: "Tilt"
    value: "about 103 degrees (90% range 95 to 110)"
  - label: "Eclipses"
    value: "none: 95 and 68 ppm, like random times (95% below 180)"
  - label: "Spin period"
    value: "4.96 days, scatter 0.09 between seven sectors; orbit 4.26 days"
  - label: "Control"
    value: "60 planted waves locked to the orbit come back at 4.24 ± 0.01 days"
  - label: "Outer star"
    value: "a straight path fails (chi-squared 33,421 for 96 passes); three curve terms give 75"
---

## Findings

**The inner pair of star A is real: the speeds and the positions agree in our own fits too. TESS adds two new facts. There are no eclipses, and the bright star turns once in about 5.0 days, not in step with the 4.26-day orbit. The far star Ac is also supported by a strongly curved path, but we could not test its period.**

**1. The inner orbit, by speed and by position.**

| | Entry | Our fit |
|---|---|---|
| Period (days) | 4.25881 | 4.25881 ± 0.00007 |
| Speed swing (km/s) | 46.63 ± 0.55 | 46.63 ± 0.58 |
| Improvement of chi-squared in the positions | about 13 sigma | 145 for 4 numbers |
| Tilt of the orbit | | about 103 degrees (95 to 110) |

For the positions we kept the period, shape and phase from the speeds. We allowed a slow curve for the outer star. The size of the wobble matches the speeds, so the tilt can be measured. The range is 90%. With this tilt, the inner companion has about 0.40 Suns if the bright star has 0.75. The entry gives 0.43.

**2. No eclipses.** We looked at seven TESS sectors (14, 20, 21, 40, 41, 47 and 74) at the two times when the inner stars line up.

| | Dip (ppm) |
|---|---|
| Companion in front | 95 |
| Companion behind | 68 |
| 200 random times in the orbit | middle 111, 95% below 180, largest 216 |
| Planted dip of 0.2% | 2,070 |

A red dwarf of 0.42 Suns would block up to about 31% of the light. It would graze the bright star if the orbit were within about 5.7 degrees of edge-on. So for a red dwarf, tilts from about 84 to 96 degrees are excluded. The tilt from the positions (about 103 degrees) agrees with that.

**3. The spin does not match the orbit.** The light changes by 1% to 2% in waves, as star spots cause.

| Sector | Best spin period (days) | Scatter left (ppm) | Scatter left at 4.26 days (ppm) |
|---|---|---|---|
| 14 | 5.00 | 2,006 | 7,645 |
| 20 | 4.86 | 2,286 | 9,262 |
| 21 | 4.98 | 3,235 | 8,091 |
| 40 | 5.04 | 3,403 | 9,476 |
| 41 | 5.02 | 2,637 | 8,560 |
| 47 | 5.00 | 2,385 | 10,174 |
| 74 | 4.80 | 8,973 | 10,995 |

The mean is 4.96 days, with a scatter of 0.09 between sectors. That is 16% longer than the orbit. In a pair this close, tides usually bring spin and orbit into step. Two simple reasons are possible. The spots may sit near the poles, which turn more slowly than the equator on many stars. Or the pair is not yet in step.

The waves most likely come from the bright star. Star B is 2.1 arcseconds away and mixed into the TESS light, but it gives only about 6% of it. It would have to change by about 30% to each side to make the wave of sector 20. The inner companion is fainter still.

**4. The outer star Ac.** A straight path fits star A very badly.

| Path of A, with the inner orbit | Chi-squared (96 passes) |
|---|---|
| Straight line | 33,421 |
| One curve term | 1,793 |
| Two curve terms | 315 |
| Three curve terms | 75 |
| Four curve terms | 56 |

So something heavy pulls on A over years, as the entry says. The speeds show no slope: 0.21 ± 0.26 km/s per year. The entry's orbit for Ac allows up to about 0.6, so this does not contradict it.

## Controls

- **Wrong periods.** In the positions, We tried 393 other periods between 3.2 and 5.6 days in the positions. 95% of them gain less than 46 in chi-squared, and the largest gain is 80. The true period gains 145. So the positions alone also prefer the period from the speeds.
- **Slow curve.** With three, four or five curve terms, the best tilt stays between 97 and 105 degrees.
- **Planted waves.** We planted 60 slowly changing spot waves locked to the orbit in the same TESS times. We found 4.24 ± 0.01 days, and never more than 4.30. So 5.0 days is not an error of the method.

## Tests that did not work

- A simple search with single waves gave periods from 4.5 to 5.6 days. The spots change within a sector and split the signal. A model with a changing wave and one overtone removed this scatter.
- Sector 74 has strong slow drifts. Its spin period is less certain than the others.

## Limits

- The missing eclipses do not show what the companion is. A white dwarf of the same mass would block far less than 0.02% of the light, and we would not see that.
- The masses use an assumed mass for the bright star.
- We did not fit the period or mass of Ac. We also did not repeat the entry's test that star B cannot cause the curve.

## Next steps

- **A few sharp spectra.** The width of the lines gives the spin speed at the equator. It should be about 7.6 km/s for 5.0 days and 8.9 for a spin in step with the orbit, if the star has 0.75 Sun radii.
- **An ultraviolet image** would show a warm white dwarf as the inner companion.
- **Speeds over several more years** are still needed for the period of Ac.
