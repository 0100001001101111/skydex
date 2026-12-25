---
parent: tic-12360882-fading-eclipses
id: third-star-weighed-by-eclipse-clock
title: "A third star on the 340-day Gaia orbit explains the fading, and the primary eclipse should last until about 2031"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Sixty-three TESS eclipse times and the fading need a third star. Fitted without any Gaia orbit, they give 340.6 days, against 340.4 from Gaia. The two orbits are tilted by about 44 degrees. The primary eclipse should be about 5% deep in mid-2027 and end near 2031."
reproduce:
  command: cd findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock && python3 tess.py && python3 times.py && python3 tilt.py && python3 refine.py && python3 future.py && python3 control.py && python3 checks.py
  files:
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tess.py
      label: "Light curves from the full-frame images"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/times.py
      label: "Time, depth and width of each TESS eclipse"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tilt.py
      label: "One pair of stars with a changing tilt, fitted to TESS and ZTF"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/nbody.py
      label: "Three-star model"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/refine.py
      label: "Best solutions from many starts"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/future.py
      label: "Uncertainties, future depths and end dates"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/control.py
      label: "No third star, shifted Gaia clock, other periods"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/checks.py
      label: "Fit without Gaia, other masses, timing by sector"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/ztf_g.csv
      label: "ZTF g light curve (from the entry)"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/ztf_r.csv
      label: "ZTF r light curve (from the entry)"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tess.csv
      label: "TESS points near the eclipses"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/events.csv
      label: "The 63 eclipse times"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/nbody_starts.json
      label: "Starting points for refine.py"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tilt.json
      label: "Tilt per sector and season"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/solutions.json
      label: "Three-star solutions"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/future.json
      label: "Predictions"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/control.json
      label: "Control results"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/checks.json
      label: "Check results and plotted curve"
  data_inputs: "TESScut full-frame images of sectors 14, 15, 41, 55, 75, 81 and 82; ZTF light curves (IRSA, as attached to the entry); Gaia DR4 nss_two_body_orbit"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Tilt of the pair (degrees; 90 = edge-on)"
  series:
    - label: "Measured, TESS"
      color: "#1d4ed8"
      style: points
      points:
        - [2019.58, 85.56]
        - [2019.65, 85.57]
        - [2021.6, 84.54]
        - [2022.63, 84.04]
        - [2024.12, 83.19]
        - [2024.57, 83.09]
        - [2024.64, 83.08]
    - label: "Measured, ZTF"
      color: "#d97706"
      style: points
      points:
        - [2018.54, 86.34]
        - [2019.6, 85.81]
        - [2020.6, 85.21]
        - [2021.54, 84.94]
        - [2022.51, 84.16]
        - [2023.64, 83.5]
        - [2024.55, 82.92]
        - [2025.58, 82.02]
    - label: "Three-star model"
      color: "#0f766e"
      style: line
      points:
        - [2017.95, 86.692]
        - [2018.0, 86.674]
        - [2018.06, 86.657]
        - [2018.11, 86.64]
        - [2018.17, 86.624]
        - [2018.22, 86.611]
        - [2018.28, 86.606]
        - [2018.33, 86.602]
        - [2018.38, 86.507]
        - [2018.44, 86.313]
        - [2018.49, 86.262]
        - [2018.55, 86.262]
        - [2018.6, 86.256]
        - [2018.66, 86.243]
        - [2018.71, 86.227]
        - [2018.77, 86.211]
        - [2018.82, 86.194]
        - [2018.88, 86.176]
        - [2018.93, 86.159]
        - [2018.99, 86.142]
        - [2019.04, 86.125]
        - [2019.1, 86.109]
        - [2019.15, 86.097]
        - [2019.21, 86.092]
        - [2019.26, 86.089]
        - [2019.32, 86.005]
        - [2019.37, 85.807]
        - [2019.43, 85.748]
        - [2019.48, 85.747]
        - [2019.53, 85.741]
        - [2019.59, 85.728]
        - [2019.64, 85.713]
        - [2019.7, 85.696]
        - [2019.75, 85.679]
        - [2019.81, 85.661]
        - [2019.86, 85.644]
        - [2019.92, 85.627]
        - [2019.97, 85.61]
        - [2020.03, 85.595]
        - [2020.08, 85.583]
        - [2020.14, 85.578]
        - [2020.19, 85.571]
        - [2020.25, 85.483]
        - [2020.3, 85.295]
        - [2020.36, 85.235]
        - [2020.41, 85.231]
        - [2020.47, 85.224]
        - [2020.52, 85.211]
        - [2020.57, 85.195]
        - [2020.63, 85.178]
        - [2020.68, 85.16]
        - [2020.74, 85.143]
        - [2020.79, 85.126]
        - [2020.85, 85.109]
        - [2020.9, 85.092]
        - [2020.96, 85.077]
        - [2021.01, 85.065]
        - [2021.07, 85.061]
        - [2021.12, 85.058]
        - [2021.18, 84.966]
        - [2021.23, 84.769]
        - [2021.29, 84.716]
        - [2021.34, 84.716]
        - [2021.4, 84.709]
        - [2021.45, 84.695]
        - [2021.51, 84.679]
        - [2021.56, 84.662]
        - [2021.62, 84.644]
        - [2021.67, 84.627]
        - [2021.72, 84.61]
        - [2021.78, 84.593]
        - [2021.83, 84.576]
        - [2021.89, 84.561]
        - [2021.94, 84.55]
        - [2022.0, 84.545]
        - [2022.05, 84.542]
        - [2022.11, 84.46]
        - [2022.16, 84.264]
        - [2022.22, 84.202]
        - [2022.27, 84.2]
        - [2022.33, 84.192]
        - [2022.38, 84.178]
        - [2022.44, 84.162]
        - [2022.49, 84.145]
        - [2022.55, 84.127]
        - [2022.6, 84.11]
        - [2022.66, 84.093]
        - [2022.71, 84.076]
        - [2022.77, 84.06]
        - [2022.82, 84.045]
        - [2022.87, 84.034]
        - [2022.93, 84.03]
        - [2022.98, 84.022]
        - [2023.04, 83.926]
        - [2023.09, 83.738]
        - [2023.15, 83.685]
        - [2023.2, 83.683]
        - [2023.26, 83.675]
        - [2023.31, 83.661]
        - [2023.37, 83.644]
        - [2023.42, 83.626]
        - [2023.48, 83.609]
        - [2023.53, 83.592]
        - [2023.59, 83.575]
        - [2023.64, 83.558]
        - [2023.7, 83.542]
        - [2023.75, 83.527]
        - [2023.81, 83.516]
        - [2023.86, 83.513]
        - [2023.92, 83.509]
        - [2023.97, 83.42]
        - [2024.02, 83.223]
        - [2024.08, 83.168]
        - [2024.13, 83.167]
        - [2024.19, 83.159]
        - [2024.24, 83.145]
        - [2024.3, 83.128]
        - [2024.35, 83.11]
        - [2024.41, 83.093]
        - [2024.46, 83.075]
        - [2024.52, 83.058]
        - [2024.57, 83.042]
        - [2024.63, 83.026]
        - [2024.68, 83.012]
        - [2024.74, 83.001]
        - [2024.79, 82.997]
        - [2024.85, 82.992]
        - [2024.9, 82.909]
        - [2024.96, 82.717]
        - [2025.01, 82.654]
        - [2025.07, 82.651]
        - [2025.12, 82.642]
        - [2025.17, 82.627]
        - [2025.23, 82.61]
        - [2025.28, 82.592]
        - [2025.34, 82.575]
        - [2025.39, 82.558]
        - [2025.45, 82.541]
        - [2025.5, 82.524]
        - [2025.56, 82.509]
        - [2025.61, 82.495]
        - [2025.67, 82.484]
        - [2025.72, 82.481]
        - [2025.78, 82.475]
        - [2025.83, 82.378]
        - [2025.89, 82.186]
        - [2025.94, 82.136]
        - [2026.0, 82.135]
        - [2026.05, 82.127]
        - [2026.11, 82.111]
        - [2026.16, 82.094]
        - [2026.21, 82.076]
        - [2026.27, 82.058]
        - [2026.32, 82.041]
        - [2026.38, 82.024]
        - [2026.43, 82.008]
        - [2026.49, 81.992]
        - [2026.54, 81.979]
        - [2026.6, 81.969]
        - [2026.65, 81.965]
        - [2026.71, 81.961]
        - [2026.76, 81.874]
        - [2026.82, 81.678]
        - [2026.87, 81.621]
        - [2026.93, 81.62]
        - [2026.98, 81.612]
        - [2027.04, 81.596]
        - [2027.09, 81.579]
        - [2027.15, 81.561]
        - [2027.2, 81.543]
        - [2027.26, 81.526]
        - [2027.31, 81.509]
        - [2027.36, 81.493]
        - [2027.42, 81.478]
        - [2027.47, 81.464]
        - [2027.53, 81.454]
        - [2027.58, 81.45]
        - [2027.64, 81.443]
        - [2027.69, 81.356]
        - [2027.75, 81.169]
        - [2027.8, 81.108]
        - [2027.86, 81.104]
        - [2027.91, 81.095]
        - [2027.97, 81.079]
        - [2028.02, 81.061]
        - [2028.08, 81.043]
        - [2028.13, 81.026]
        - [2028.19, 81.009]
        - [2028.24, 80.992]
        - [2028.3, 80.976]
        - [2028.35, 80.961]
        - [2028.41, 80.948]
        - [2028.46, 80.938]
        - [2028.51, 80.936]
        - [2028.57, 80.93]
        - [2028.62, 80.837]
        - [2028.68, 80.642]
        - [2028.73, 80.592]
        - [2028.79, 80.592]
        - [2028.84, 80.582]
        - [2028.9, 80.566]
        - [2028.95, 80.548]
        - [2029.01, 80.529]
        - [2029.06, 80.512]
        - [2029.12, 80.494]
        - [2029.17, 80.478]
        - [2029.23, 80.462]
        - [2029.28, 80.447]
        - [2029.34, 80.434]
        - [2029.39, 80.425]
        - [2029.45, 80.422]
        - [2029.5, 80.418]
        - [2029.56, 80.335]
        - [2029.61, 80.139]
        - [2029.66, 80.08]
        - [2029.72, 80.078]
        - [2029.77, 80.069]
        - [2029.83, 80.053]
        - [2029.88, 80.034]
        - [2029.94, 80.016]
        - [2029.99, 79.998]
        - [2030.05, 79.981]
        - [2030.1, 79.965]
        - [2030.16, 79.949]
        - [2030.21, 79.934]
        - [2030.27, 79.922]
        - [2030.32, 79.913]
        - [2030.38, 79.909]
        - [2030.43, 79.901]
        - [2030.49, 79.809]
        - [2030.54, 79.624]
        - [2030.6, 79.569]
        - [2030.65, 79.565]
        - [2030.7, 79.555]
        - [2030.76, 79.538]
        - [2030.81, 79.52]
        - [2030.87, 79.501]
        - [2030.92, 79.484]
        - [2030.98, 79.467]
        - [2031.03, 79.45]
        - [2031.09, 79.435]
        - [2031.14, 79.42]
        - [2031.2, 79.408]
        - [2031.25, 79.399]
        - [2031.31, 79.397]
        - [2031.36, 79.392]
        - [2031.42, 79.304]
        - [2031.47, 79.109]
        - [2031.53, 79.056]
        - [2031.58, 79.055]
    - label: "Primary eclipse ends"
      color: "#b91c1c"
      style: line
      points:
        - [2018, 79.6]
        - [2031.6, 79.6]
evidence:
  - label: "Fading"
    value: "confirmed with new photometry; the pair tilts by about half a degree per year"
  - label: "Outer period from eclipses alone"
    value: "340.6 d (Gaia astrometry: 340.4 +/- 2.1 d)"
  - label: "Eclipse times"
    value: "misfit 15.5 for 63 times with the third star, 130 with a steady clock"
  - label: "Angle between the two orbits"
    value: "44 +/- 2 degrees"
  - label: "Third star"
    value: "0.16 +/- 0.01 of the mass of the pair"
  - label: "Depths in mid-2027"
    value: "primary 0.053 +/- 0.004, secondary 0.065 +/- 0.003"
  - label: "Last primary eclipse"
    value: "about 2031 (entry: 2027.5 to 2030)"
---

The entry shows that both eclipses of this 5-day pair are fading. It blames a third star on Gaia's 340-day orbit, but only by order of magnitude. I measured the TESS eclipses again and tested the idea with a full three-star model.

## Findings

**The fading is real.** I took new light curves from the raw TESS images of all seven sectors that exist. The entry used a ready-made product for the same sectors.

| Sector (year) | Primary depth | Secondary depth |
|---|---|---|
| 14, 15 (2019) | 0.320, 0.302 | 0.222, 0.208 |
| 41 (2021) | 0.232 | 0.174 |
| 55 (2022) | 0.193 | 0.153 |
| 75 (2024) | 0.137 | 0.121 |
| 81, 82 (2024) | 0.124, 0.125 | 0.112, 0.114 |

These are 1 to 4 points shallower than the entry's numbers, but the trend is the same.

**Only the tilt changes.** One pair of round stars with fixed sizes fits every TESS eclipse and all ZTF eclipse points from 2018 to 2025. The tilt is the only thing in the pair that moves. It goes from 86.3 degrees in 2018 to 83.1 in late 2024, about half a degree per year. The eclipses also get shorter, as they should.

**The eclipse clock shows the third star.** The 63 TESS eclipses do not follow a steady clock. In sector 75 the primary eclipses come 4.4 minutes early while the secondary ones are on time. A third star pulls the pair about and does exactly this.

| Model | Misfit of the 63 times |
|---|---|
| Steady clock, no third star | 130 |
| Third star | 15.5 |

**The eclipses find Gaia's orbit by themselves.** I fitted the times and tilts with no Gaia orbit in the fit, from 42 starting periods and phases between 240 and 460 days.

| Outer orbit | Eclipses only | Gaia |
|---|---|---|
| Period (days) | 340.6 | 340.4 +/- 2.1 |
| Closest approach | 4 days after Gaia's date | +/- 13 days |
| Eccentricity | 0.40 | 0.44 +/- 0.15 |
| Tilt (degrees) | 78 | 75 +/- 6 |

This solution has a misfit of 35 for 79 data points. The best one found at any clearly different period, here or in the controls below, has 60. So the same third star that Gaia saw is the one that tilts the pair. This turns the entry's inference into a measurement.

**What the third star is like.** With Gaia's orbit included, the best fit has a misfit of 36 for 84 data points.

- The two orbits are tilted by 44 +/- 2 degrees to each other.
- The third star has 0.16 +/- 0.01 of the pair's mass. For an assumed pair of 5 suns that is 0.8 suns.
- It should move the pair's light by 0.13 milliarcseconds. Gaia measured 0.143 +/- 0.013.

**The eclipses last longer than the entry says.**

| Date | Primary depth | Secondary depth |
|---|---|---|
| 2026.5 | 0.077 +/- 0.004 | 0.081 +/- 0.003 |
| 2027.6 (sectors 120-121) | 0.053 +/- 0.004 | 0.065 +/- 0.003 |
| 2028.5 | 0.033 +/- 0.004 | 0.051 +/- 0.003 |
| 2029.5 | 0.018 +/- 0.003 | 0.037 +/- 0.003 |

- The mid-2027 depths agree with the entry's "under about 0.06" and "0.05-0.08". But the primary should not be gone by then.
- The primary should end between 2030.7 and 2031.5, not between 2027.5 and 2030.
- The secondary should end between 2031.4 and 2034, close to the entry's 2031 to 2035.
- From about 2026 on, the secondary should be the deeper of the two.

## Controls

- **Gaia's clock moved on purpose.** With Gaia's date of closest approach moved by eighths of an orbit, the misfit rises from 36 to between 49 and 119.
- **Other outer periods.** With the period held near 150, 200, 250, 300, 380, 450, 550 or 700 days, the misfit is 60 to 248. Near 340 days it is 35.
- **Fixed tilt.** A tilt that never changes gives a misfit of 2,657 for 15 tilt values.
- **A mistake that the controls caught.** I first counted Gaia's date from 2016.0. DR4 counts from 2017.5. The wrong date gave a misfit of 61 and a period of 332 days. The shifted-clock control showed the fault, and I redid everything.

## Limits

- The mass of the pair is assumed (5 suns). For 3 to 7 suns the angle between the orbits runs from 45 to 42 degrees and the mass ratio does not change. The mass of the third star in suns does scale with it.
- In the fit without Gaia, the period and phase were scanned but the other starting values came from the earlier fit.
- A mirror image of the best solution has the same angle, but Gaia's tilt disfavours it (misfit 51). Other solutions fit less well: angles of 35 to 59 degrees, and backward orbits near 137 degrees (misfit 62 and up). Most of them also end the primary eclipse between 2030 and 2032.5.
- The stars are treated as points when they pull on each other. Swelling by tides is left out.
- The error run was short, so the error bars are approximate.
- The depth scale of single TESS sectors varies by up to 10% because of crowding. Compare new TESS depths with that in mind.
- The Gaia velocities are no help. Most of the 40 visits scatter by hundreds of km/s.

## Next steps

I suggest replacing "possibly gone by mid-2027" with about 0.05, and moving the end of the primary eclipse to about 2031. TESS in mid-2027 can test this. If the primary is missing then, this model is wrong. Spectra would give the real masses.
