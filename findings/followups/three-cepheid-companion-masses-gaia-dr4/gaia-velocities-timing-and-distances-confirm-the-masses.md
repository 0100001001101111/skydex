---
parent: three-cepheid-companion-masses-gaia-dr4
id: gaia-velocities-timing-and-distances-confirm-the-masses
title: "Gaia velocities, orbit timing and distances confirm the three Cepheid companion masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Gaia DR4 velocities, which the entry did not use, show the same orbits. The positions agree with them in time (errors 7 to 12 days). Distances from the pulsation period match. Companions: 4.7, 1.55 and 4.0 Suns. For FO Car, Gaia lists far too much light from the companion."
reproduce:
  command: cd findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/run.sh
      label: "Runs every test"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/tap.py
      label: "Gaia archive query"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/stars.py
      label: "Published orbits"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/rv.py
      label: "Gaia velocities against the published orbits"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/rv.txt
      label: "Its output"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/pos.py
      label: "Tilts from the positions"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/pos.txt
      label: "Its output"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/dist.py
      label: "Period-luminosity distances"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/dist.txt
      label: "Its output"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/joint.py
      label: "Light of the companions and masses"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/joint.txt
      label: "Its output"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/ctl.py
      label: "Planted orbits, pulsation shift, timing"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/ctl.txt
      label: "Its output"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/table.py
      label: "Gaia mass table against Gaia velocities"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/table.txt
      label: "Its output"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/p_gaia.csv
      label: "Plot: Gaia velocities"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/p_pub.csv
      label: "Plot: published orbit"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/gaia-velocities-timing-and-distances-confirm-the-masses/p_table.csv
      label: "Plot: orbit from the mass table"
  data_inputs: "Gaia DR4 and DR3 (ESA), VELOCE orbits (VizieR J/A+A/690/A284), dwarf table by E. Mamajek"
plot:
  mode: scatter
  x_label: "Orbit phase of FO Car"
  y_label: "Speed without the pulsation (km/s)"
  series:
    - label: "Gaia DR4 velocities"
      color: "#2563EB"
      style: points
      points:
        - [0.0476, -7.582]
        - [0.0703, -11.2842]
        - [0.1392, -14.5456]
        - [0.1727, -13.6011]
        - [0.2374, -12.2635]
        - [0.2858, -9.6271]
        - [0.3235, -9.3968]
        - [0.3486, -6.7536]
        - [0.4736, -1.859]
        - [0.655, 6.1989]
        - [0.6638, 7.765]
        - [0.7002, 7.5164]
        - [0.7566, 11.6761]
        - [0.7837, 12.5302]
        - [0.8811, 14.7438]
        - [0.9468, 11.7803]
        - [0.9683, 7.4324]
        - [0.9836, 5.5913]
    - label: "Published orbit (14.9 km/s)"
      color: "#059669"
      style: line
      points:
        - [0.0, 1.7003]
        - [0.01, -0.538]
        - [0.02, -2.7272]
        - [0.03, -4.7976]
        - [0.04, -6.6941]
        - [0.05, -8.3798]
        - [0.06, -9.8362]
        - [0.07, -11.0603]
        - [0.08, -12.061]
        - [0.09, -12.8548]
        - [0.1, -13.4624]
        - [0.11, -13.9057]
        - [0.12, -14.2067]
        - [0.13, -14.3856]
        - [0.14, -14.4607]
        - [0.15, -14.4483]
        - [0.16, -14.3621]
        - [0.17, -14.2143]
        - [0.18, -14.015]
        - [0.19, -13.7727]
        - [0.2, -13.4945]
        - [0.21, -13.1866]
        - [0.22, -12.8539]
        - [0.23, -12.5007]
        - [0.24, -12.1305]
        - [0.25, -11.7461]
        - [0.26, -11.3501]
        - [0.27, -10.9444]
        - [0.28, -10.5308]
        - [0.29, -10.1106]
        - [0.3, -9.685]
        - [0.31, -9.2551]
        - [0.32, -8.8215]
        - [0.33, -8.3849]
        - [0.34, -7.946]
        - [0.35, -7.505]
        - [0.36, -7.0624]
        - [0.37, -6.6184]
        - [0.38, -6.1733]
        - [0.39, -5.7272]
        - [0.4, -5.2802]
        - [0.41, -4.8325]
        - [0.42, -4.384]
        - [0.43, -3.9347]
        - [0.44, -3.4848]
        - [0.45, -3.0341]
        - [0.46, -2.5826]
        - [0.47, -2.1302]
        - [0.48, -1.677]
        - [0.49, -1.2228]
        - [0.5, -0.7675]
        - [0.51, -0.311]
        - [0.52, 0.1467]
        - [0.53, 0.6057]
        - [0.54, 1.0662]
        - [0.55, 1.5283]
        - [0.56, 1.992]
        - [0.57, 2.4574]
        - [0.58, 2.9246]
        - [0.59, 3.3936]
        - [0.6, 3.8647]
        - [0.61, 4.3376]
        - [0.62, 4.8126]
        - [0.63, 5.2896]
        - [0.64, 5.7686]
        - [0.65, 6.2494]
        - [0.66, 6.732]
        - [0.67, 7.2162]
        - [0.68, 7.7018]
        - [0.69, 8.1884]
        - [0.7, 8.6757]
        - [0.71, 9.163]
        - [0.72, 9.6498]
        - [0.73, 10.1351]
        - [0.74, 10.618]
        - [0.75, 11.0971]
        - [0.76, 11.5707]
        - [0.77, 12.037]
        - [0.78, 12.4935]
        - [0.79, 12.9371]
        - [0.8, 13.3643]
        - [0.81, 13.7705]
        - [0.82, 14.1504]
        - [0.83, 14.4974]
        - [0.84, 14.8035]
        - [0.85, 15.059]
        - [0.86, 15.2523]
        - [0.87, 15.3698]
        - [0.88, 15.3951]
        - [0.89, 15.3094]
        - [0.9, 15.0912]
        - [0.91, 14.7168]
        - [0.92, 14.1611]
        - [0.93, 13.3991]
        - [0.94, 12.4085]
        - [0.95, 11.1731]
        - [0.96, 9.6872]
        - [0.97, 7.96]
        - [0.98, 6.0188]
        - [0.99, 3.9109]
        - [1.0, 1.7003]
    - label: "Expected from the Gaia mass table (17.3 km/s)"
      color: "#D97706"
      style: line
      points:
        - [0.0, 1.9753]
        - [0.01, -0.625]
        - [0.02, -3.1683]
        - [0.03, -5.5736]
        - [0.04, -7.7769]
        - [0.05, -9.7353]
        - [0.06, -11.4273]
        - [0.07, -12.8494]
        - [0.08, -14.012]
        - [0.09, -14.9342]
        - [0.1, -15.64]
        - [0.11, -16.1551]
        - [0.12, -16.5048]
        - [0.13, -16.7126]
        - [0.14, -16.7999]
        - [0.15, -16.7854]
        - [0.16, -16.6854]
        - [0.17, -16.5136]
        - [0.18, -16.2821]
        - [0.19, -16.0005]
        - [0.2, -15.6774]
        - [0.21, -15.3197]
        - [0.22, -14.9332]
        - [0.23, -14.5228]
        - [0.24, -14.0927]
        - [0.25, -13.6462]
        - [0.26, -13.1861]
        - [0.27, -12.7148]
        - [0.28, -12.2342]
        - [0.29, -11.7461]
        - [0.3, -11.2517]
        - [0.31, -10.7522]
        - [0.32, -10.2485]
        - [0.33, -9.7413]
        - [0.34, -9.2313]
        - [0.35, -8.719]
        - [0.36, -8.2048]
        - [0.37, -7.689]
        - [0.38, -7.1719]
        - [0.39, -6.6536]
        - [0.4, -6.1344]
        - [0.41, -5.6142]
        - [0.42, -5.0931]
        - [0.43, -4.5712]
        - [0.44, -4.0485]
        - [0.45, -3.5249]
        - [0.46, -3.0003]
        - [0.47, -2.4748]
        - [0.48, -1.9483]
        - [0.49, -1.4206]
        - [0.5, -0.8916]
        - [0.51, -0.3613]
        - [0.52, 0.1704]
        - [0.53, 0.7037]
        - [0.54, 1.2387]
        - [0.55, 1.7755]
        - [0.56, 2.3142]
        - [0.57, 2.8549]
        - [0.58, 3.3976]
        - [0.59, 3.9426]
        - [0.6, 4.4898]
        - [0.61, 5.0393]
        - [0.62, 5.5911]
        - [0.63, 6.1453]
        - [0.64, 6.7017]
        - [0.65, 7.2603]
        - [0.66, 7.821]
        - [0.67, 8.3835]
        - [0.68, 8.9476]
        - [0.69, 9.513]
        - [0.7, 10.079]
        - [0.71, 10.6452]
        - [0.72, 11.2107]
        - [0.73, 11.7746]
        - [0.74, 12.3355]
        - [0.75, 12.8921]
        - [0.76, 13.4424]
        - [0.77, 13.9841]
        - [0.78, 14.5144]
        - [0.79, 15.0298]
        - [0.8, 15.5261]
        - [0.81, 15.998]
        - [0.82, 16.4394]
        - [0.83, 16.8425]
        - [0.84, 17.1981]
        - [0.85, 17.4949]
        - [0.86, 17.7196]
        - [0.87, 17.856]
        - [0.88, 17.8854]
        - [0.89, 17.7858]
        - [0.9, 17.5324]
        - [0.91, 17.0974]
        - [0.92, 16.4518]
        - [0.93, 15.5665]
        - [0.94, 14.4157]
        - [0.95, 12.9805]
        - [0.96, 11.2542]
        - [0.97, 9.2476]
        - [0.98, 6.9924]
        - [0.99, 4.5435]
        - [1.0, 1.9753]
evidence:
  - label: "Speed swing of FO Car, IT Car, SY Nor in Gaia velocities"
    value: "14.7 ± 0.3, 9.0 ± 0.1, 15.3 ± 0.6 km/s; published 14.9, 8.9, 15.3"
  - label: "Tilts with the timing held"
    value: "54, 65 and 135 deg (entry: 54, 66, 134)"
  - label: "Companion masses, all tests together (95%)"
    value: "4.7 (4.2 to 5.5), 1.55 (1.35 to 1.7), 4.0 (3.4 to 4.7) Suns"
  - label: "Light share of the FO Car companion"
    value: "1% (95%: -4 to 6); from the Gaia flux ratio 12%"
  - label: "Planted orbits"
    value: "119 of 120 tilts inside the 3-sigma range"
---

## Findings

**The three companion masses hold. We tested the entry with data it did not use: Gaia's own velocities, the time of closest approach, and distances from the pulsation period. All agree. With everything together the companions have 4.7, 1.55 and 4.0 Suns (entry: 4.6, 1.5 and 4.0).**

### Gaia's velocities show the same orbits

The entry took the orbits from ground-based velocities (VELOCE). Gaia DR4 also gives single velocities for the three stars. We fitted the pulsation (four harmonics) and the published orbit, with the size of the swing free:

| Star | Velocities | Gaia swing (km/s) | Published | Left over | Left over without an orbit |
|---|---|---|---|---|---|
| FO Car | 18 | 14.7 ± 0.3 | 14.93 | 0.5 | 11.9 |
| IT Car | 50 | 9.0 ± 0.1 | 8.93 | 0.2 | 5.3 |
| SY Nor | 14 | 15.3 ± 0.6 | 15.34 | 0.3 | 5.5 |

We also moved the orbit to 19 wrong phases. None fits as well for any of the stars. For SY Nor only four measurements are to spare, so its test is weak.

### The positions agree in time

The entry left the time of closest approach free and did not report a comparison with the velocities. That gives a test. For SY Nor, which has a circular orbit, we used the published reference time.

| Star | Positions minus velocities | Period |
|---|---|---|
| FO Car | -1 ± 12 days | 1,668 days |
| IT Car | 5 ± 7 days | 1,249 days |
| SY Nor | -8 ± 8 days | 552 days |

With the time held as well, the ranges of the tilts become smaller:

| Star | Tilt | 3-sigma range | Entry's range |
|---|---|---|---|
| FO Car | 54 deg | 47 to 59 | 46 to 61 |
| IT Car | 65 deg | 59 to 70 | 59 to 72 |
| SY Nor | 135 deg | 128 to 143 | 126 to 146 |

The entry warns that doubled errors would leave SY Nor almost open. We see no need for doubling: with an extra error of only 0.035 to 0.042 mas the scatter is as expected.

### The distances hold

The entry compares the size of the orbit from the positions with the size from the velocities. This needs the distance. For FO Car it rests on a correction of 0.06 mas to a parallax of only 0.18 mas. We checked this with 519 Cepheids in the Large Magellanic Cloud, whose distance is known:

| Star | Gaia parallax | With correction | From the pulsation period |
|---|---|---|---|
| FO Car | 0.178 | 0.238 | 0.229 ± 0.013 |
| IT Car | 0.549 | 0.608 | 0.622 ± 0.037 |
| SY Nor | 0.380 | 0.439 | 0.442 ± 0.026 |

So the correction is right, and the entry's size comparison is valid.

### Light and mass of the companions

A bright companion makes the orbit look smaller to Gaia. This gives the companion's share of the light:

| Star | Measured share (95%) | Expected for a normal star of this mass |
|---|---|---|
| FO Car | 1% (-4 to 6) | 5% |
| IT Car | 1% (-1 to 3) | below 1% |
| SY Nor | 4% (-1 to 10) | 3% |

All three fit normal companions. The light is not clearly detected in any of them. Tilt, speeds, distance and this light together give:

| Star | Companion (Suns, 95%) | Entry's full range |
|---|---|---|
| FO Car | 4.7 (4.2 to 5.5) | 3.7 to 6.1 |
| IT Car | 1.55 (1.35 to 1.7) | 1.3 to 1.9 |
| SY Nor | 4.0 (3.4 to 4.7) | 3.0 to 6.3 |

The Cepheid masses may be wrong by up to 20% in this, as in the entry.

### Why Gaia lists 5.6 Suns for FO Car

The entry already doubted this number. Gaia's mass table gives the companion 14% of the Cepheid's light (range 9 to 19%), or 12% of the total. The measured share is 1%, and 12% is excluded (probability below 0.1%). If the companion is given too much light, the true orbit comes out too large and the companion too heavy. The table's masses also imply a swing of 17.3 km/s (95%: 14.8 to 19.8). Gaia's own velocities give 14.7 ± 0.3. This second test alone is only a mild conflict.

## Controls

- **Planted orbits.** We put 40 orbits per star on the real visits, with the found tilt and noise. The mean tilt found was 53.4, 66.5 and 134.2 deg (true: 54, 66 and 134). 119 of 120 were inside the 3-sigma range, and 73 of 120 inside the 1-sigma range (82 expected).
- **Pulsation shift.** If another star is in the image, the pulsation moves the centre of light. The entry did not model this. We added it with the brightness Gaia measured at each visit. The fit gets hardly better (chi-square falls by 1 to 4 for two more numbers), and no tilt changes by more than 1 deg.
- **Rejected passes.** Gaia did not use some passes. With or without them, the tilts agree within 1 deg.

## Tests that did not settle anything

- **Ultraviolet spectra** would show a hot companion directly. Our search of the MAST archive failed, so we do not know what exists.
- **SY Nor's spectral type.** B4.5 stars normally have about 4.9 Suns. That is slightly above our 95% range, which allows 4.7. A heavier Cepheid would remove the difference.

## Limits

- The Cepheid masses are still assumed, not measured. They are the largest source of error.
- The expected light is for unevolved single stars. The companion could itself be a pair. Then it would be fainter for its mass.
- The metal content in the distances is a round value for the Milky Way, not measured for each star. The light of the companions is not removed from the colours; for FO Car this could change the parallax by about 3%.
- For the expected light we took a typical colour for the Cepheids (BP - RP near 0.95 without dust).
- We held the published orbits fixed, without their small errors.

## Next steps

- An ultraviolet spectrum of FO Car would show a B5 star if the mass is right. A velocity of the companion would then give the mass of the Cepheid itself.
- Other Gaia DR4 masses that rest on a brightness ratio could be checked with Gaia's own velocities in the same way.
