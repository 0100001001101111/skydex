---
parent: wr-142a-velocities-124-day-orbit
id: gaia-positions-and-keck-speeds-share-one-orbit
title: "Gaia positions and Keck speeds of WR 142a share one orbit of 124.9 days, and Gaia spectra show a hint of it"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Our own fit of the Gaia positions gives 124.4 ± 0.4 days, so the entry has no real conflict in the period. The phase agrees too. 45 faint Gaia spectra show the same swing, but weakly. The companion has about 10 Suns (6 to 20) and at most a quarter of the light."
reproduce:
  command: cd findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/pos.py
      label: "Orbit from the Gaia positions"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/pos.txt
      label: "Its output"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/rvs.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/direct.py
      label: "Speeds from 45 Gaia spectra, planted motion, shuffles"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/direct.txt
      label: "Its output"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/speeds.csv
      label: "Speeds, one of 18 versions"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/joint.py
      label: "All data on one orbit, companion and its light"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/joint.txt
      label: "Its output"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/light.py
      label: "Brightness on the orbit"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/light.txt
      label: "Its output"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/plot.py
      label: "Plot data"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/plot.txt
      label: "Its output"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/p_keck.csv
      label: "Plot: Keck"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/p_gaia.csv
      label: "Plot: Gaia, six bins"
    - path: findings/followups/wr-142a-velocities-124-day-orbit/code/gaia-positions-and-keck-speeds-share-one-orbit/p_orbit.csv
      label: "Plot: joint orbit"
  data_inputs: "Gaia DR4 (ESA), ZTF (IRSA), Keck speeds from the entry"
plot:
  mode: scatter
  x_label: "Part of the 124.85-day orbit (0 = moving away fastest)"
  y_label: "Speed (km/s)"
  series:
    - label: "Keck, 10 nights"
      color: "#2563EB"
      style: points
      points:
        - [0.169, 9.642]
        - [0.317, -11.758]
        - [0.366, -16.358]
        - [0.421, -39.658]
        - [0.497, -43.958]
        - [0.685, -15.858]
        - [0.698, -16.558]
        - [0.835, 24.942]
        - [0.912, 32.242]
        - [0.975, 43.942]
    - label: "Gaia, 45 spectra in six groups"
      color: "#D97706"
      style: points
      points:
        - [0.0, 14.755]
        - [0.167, 13.252]
        - [0.333, -8.174]
        - [0.5, 12.25]
        - [0.667, -44.678]
        - [0.833, 12.803]
    - label: "Joint orbit"
      color: "#059669"
      style: line
      points:
        - [0.0, 40.14]
        - [0.01, 40.061]
        - [0.02, 39.823]
        - [0.03, 39.429]
        - [0.04, 38.879]
        - [0.05, 38.175]
        - [0.06, 37.321]
        - [0.07, 36.32]
        - [0.08, 35.175]
        - [0.09, 33.891]
        - [0.1, 32.474]
        - [0.11, 30.928]
        - [0.12, 29.261]
        - [0.13, 27.478]
        - [0.14, 25.586]
        - [0.15, 23.594]
        - [0.16, 21.508]
        - [0.17, 19.338]
        - [0.18, 17.091]
        - [0.19, 14.777]
        - [0.2, 12.404]
        - [0.21, 9.982]
        - [0.22, 7.521]
        - [0.23, 5.031]
        - [0.24, 2.52]
        - [0.25, 0.0]
        - [0.26, -2.52]
        - [0.27, -5.031]
        - [0.28, -7.521]
        - [0.29, -9.982]
        - [0.3, -12.404]
        - [0.31, -14.777]
        - [0.32, -17.091]
        - [0.33, -19.338]
        - [0.34, -21.508]
        - [0.35, -23.594]
        - [0.36, -25.586]
        - [0.37, -27.478]
        - [0.38, -29.261]
        - [0.39, -30.928]
        - [0.4, -32.474]
        - [0.41, -33.891]
        - [0.42, -35.175]
        - [0.43, -36.32]
        - [0.44, -37.321]
        - [0.45, -38.175]
        - [0.46, -38.879]
        - [0.47, -39.429]
        - [0.48, -39.823]
        - [0.49, -40.061]
        - [0.5, -40.14]
        - [0.51, -40.061]
        - [0.52, -39.823]
        - [0.53, -39.429]
        - [0.54, -38.879]
        - [0.55, -38.175]
        - [0.56, -37.321]
        - [0.57, -36.32]
        - [0.58, -35.175]
        - [0.59, -33.891]
        - [0.6, -32.474]
        - [0.61, -30.928]
        - [0.62, -29.261]
        - [0.63, -27.478]
        - [0.64, -25.586]
        - [0.65, -23.594]
        - [0.66, -21.508]
        - [0.67, -19.338]
        - [0.68, -17.091]
        - [0.69, -14.777]
        - [0.7, -12.404]
        - [0.71, -9.982]
        - [0.72, -7.521]
        - [0.73, -5.031]
        - [0.74, -2.52]
        - [0.75, -0.0]
        - [0.76, 2.52]
        - [0.77, 5.031]
        - [0.78, 7.521]
        - [0.79, 9.982]
        - [0.8, 12.404]
        - [0.81, 14.777]
        - [0.82, 17.091]
        - [0.83, 19.338]
        - [0.84, 21.508]
        - [0.85, 23.594]
        - [0.86, 25.586]
        - [0.87, 27.478]
        - [0.88, 29.261]
        - [0.89, 30.928]
        - [0.9, 32.474]
        - [0.91, 33.891]
        - [0.92, 35.175]
        - [0.93, 36.32]
        - [0.94, 37.321]
        - [0.95, 38.175]
        - [0.96, 38.879]
        - [0.97, 39.429]
        - [0.98, 39.823]
        - [0.99, 40.061]
        - [1.0, 40.14]
evidence:
  - label: "Period from Gaia positions alone"
    value: "124.4 ± 0.4 days (95%: 123.8 to 125.2)"
  - label: "Period from all data"
    value: "124.9 ± 0.1 days"
  - label: "Phase of largest speed"
    value: "0.30 ± 0.04 from Gaia positions, 0.34 from Keck"
  - label: "Gaia spectra on this orbit"
    value: "swing 5 to 44 km/s in 18 versions; 11 have a chance below 5%"
  - label: "Companion"
    value: "10 Suns (95%: 6 to 20); share of light below 25%"
---

## Findings

**The main claim holds. The Keck speeds and the Gaia positions fit one orbit of about 124.9 days, in period and in phase. The conflict between the periods, which the entry could not explain, mostly goes away. Gaia's own faint spectra show a hint of the same motion. The nature of the companion stays open.**

### The period is not in conflict

The entry compares its 124.97 days with one published Gaia value, 124.34 ± 0.24 days, and finds a difference of 2.6 errors. We fitted the 95 Gaia passes ourselves:

| | Result |
|---|---|
| Straight path | chi-square 237 for 90 free values |
| With an orbit | 86 for 85 |
| Best other period (54 days) | 118 |
| Period | 124.4 days (68%: 124.0 to 124.8) |
| Tilt | 50 deg (68%: 41 to 58) |

The period of the Keck speeds costs only 1.9 in chi-square. Our error is larger than the published one, so the conflict is weak. We needed an extra error of 0.14 mas per pass, which is large for a star of magnitude 13.8.

### The phase agrees

The entry did not report this test. On a round orbit the star is fastest along our sight line when it crosses the line of nodes. The positions give this moment, but not whether the star comes or goes.

| Data | Period (days) | Phase of largest speed (after MJD 57912) |
|---|---|---|
| Gaia positions | 124.4 ± 0.4 | 0.30 ± 0.04 (or half a turn later) |
| Keck speeds | 125.0 ± 0.1 | 0.34 |
| Both together | 124.9 ± 0.1 | 0.32 |

One common period and phase cost 2.5 in chi-square for two shared numbers. That is good agreement. The test is not very sharp: 2 of 24 made-up phases for the Keck speeds would do as well or better.

### Gaia's own spectra

Gaia took 45 spectra from 2014 to 2020. The star's lines are very broad, and the signal is about 5 times the noise per point. We fitted the shift of each spectrum against the mean spectrum.

We then held the orbit at the period and phase from the positions and Keck. Only the size of the swing was free. We tried 18 versions, with three smoothings, two level corrections and three parts of the spectrum:

- All 18 give the right sense, with 5 to 44 km/s. The errors are 7 to 25 km/s.
- In 11 of 18 versions, shuffled dates do as well in fewer than 5% of cases. The range is 0.1% to 27%.

This supports the orbit, but it is not proof. Most of the signal comes from one of six groups of spectra in the plot. And if the phase is left free, only 6 of 18 versions stay below 5%.

### The companion

| | Result (95% range) |
|---|---|
| Size of the path of light (Gaia) | 0.67 au (0.54 to 0.83) |
| Size of the star's orbit (speeds) | 0.60 au (0.47 to 0.94) |
| Companion | 10 Suns (6 to 20) |
| Its share of the light | below 23%, or below 25% if the parallax is 0.04 mas larger |

A bright companion would make the path of light smaller than the orbit of the star. It is not smaller. This limit is independent of the entry's limit of 29% from the helium line, and it holds in Gaia's red light. It excludes a companion as bright as the star. It does not exclude an ordinary star of about 10 Suns, because Wolf-Rayet stars are often much brighter than that.

### No change in brightness

We looked for a 124-day cycle in the brightness. ZTF in r (792 nights) and Gaia (57 nights) show a swing of only about 0.001 mag, which is not significant. In g and i there are weak signals of 0.005 and 0.008 mag. Many other periods do as well in g, and i has only 85 nights.

## Controls

- **Planted motion.** We built 60 sets of 45 spectra with a swing of 40 km/s and the real noise. The method gave back 27 to 60 km/s, depending on the version. So the size of the swing from Gaia's spectra is uncertain by up to 50%. The phase came back within 0.05.
- **Sets without motion** gave 6 to 21 km/s when the phase was free.
- **Shuffled dates** are used for all chances above, so real changes of the wind are included.

## Tests that did not settle anything

- **Period search in the Gaia spectra.** Without help from the other data, 200 days fits better than 124.4 days. About 8% of all periods between 40 and 400 days do as well as the real one.
- **An eccentric orbit.** Four more numbers improve the fit of the positions by only 1. So we cannot measure the eccentricity.

## Limits

- The speeds from the Gaia spectra scatter more than the noise allows, by up to a factor of 2.3. The wind probably changes the lines.
- For the companion we took 7 to 20 Suns for the star, like the entry, and a swing of 40 ± 3.3 km/s.
- We used the Keck speeds as published and did not measure the Keck spectra again.
- The orbit is assumed to be round.

## Next steps

- A few good infrared or optical spectra at phases 0.32 and 0.82 would settle the size of the swing. With 124.85 days, the star moves away fastest around 11 February 2027 and comes towards us fastest around 15 April 2027.
- Lines of the companion, moving the other way, would show an ordinary star.
