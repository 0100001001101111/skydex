---
parent: gaia-dr4-345412574298262656
id: normal-pair-fits-as-well
title: "The companion of Gaia DR4 345412574298262656 can be dark or a pair of normal stars: the data fit both"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A new fit of the Gaia passes and speeds confirms the 645-day orbit. A dark companion of 1.28 suns and a pair of normal stars with 1.43 suns fit equally well. So the data do not show a neutron star, and one good spectrum is needed."
reproduce:
  command: cd findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/vtic.py
      label: "TIC numbers"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/five.py
      label: "Orbit with the light left free"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/five.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/ratio.py
      label: "The ratio test with the published numbers"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/ratio.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/eem.py
      label: "Helper: normal stars"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/pairs.py
      label: "Dark, two normal stars or one normal star"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/pairs.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/sim.py
      label: "Planted orbits"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/sim.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/rob.py
      label: "Other data choices"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/rob.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/ir.py
      label: "Infrared test with planted pairs"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/ir.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/ecl.py
      label: "Helper: TESS light curves"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/scan.py
      label: "Search for eclipses"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/scan5.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-345412574298262656/code/normal-pair-fits-as-well/pts_3454.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds, source, orbit and mass tables; 2MASS; TESS QLP from MAST; Pecaut and Mamajek table of normal stars"
plot:
  mode: scatter
  x_label: "Motion of the light / motion of the star (1 = dark companion)"
  y_label: "Chi2 above the best fit"
  series:
    - label: "Orbit fit"
      color: "#e84393"
      style: points
      points:
        - [0.7, 11.8]
        - [0.73, 8.6]
        - [0.76, 6.05]
        - [0.79, 4.05]
        - [0.82, 2.52]
        - [0.85, 1.41]
        - [0.88, 0.65]
        - [0.91, 0.2]
        - [0.94, 0.0]
        - [0.97, 0.03]
        - [1.0, 0.25]
        - [1.03, 0.64]
        - [1.06, 1.16]
        - [1.09, 1.81]
        - [1.12, 2.56]
        - [1.15, 3.39]
evidence:
  - label: "Orbit"
    value: "644.4 days, eccentricity 0.31: confirmed"
  - label: "Mass if dark"
    value: "1.28 suns (1.23 to 1.33 for a star of 1.25 to 1.45); entry 1.40"
  - label: "Two equal normal stars"
    value: "1.43 suns in total; chi2 -0.2, -0.2 or +0.9 against dark"
  - label: "Motion of the light / motion of the star"
    value: "0.95 (0.87 to 1.05); dark needs 1, the pair needs 0.93"
  - label: "Infrared light"
    value: "+0.050 mag against normal stars (scatter 0.030); a pair adds about +0.03"
  - label: "One normal star"
    value: "Ruled out"
---

The entry says that this star of about 1.3 suns has a dark companion of 1.40 suns, in the range of neutron stars. We fitted the raw Gaia data again and asked if a close pair of normal stars could be hidden there. **The orbit is right, but the data cannot tell a dark companion from a pair of normal stars.** Both fit equally well.

## Findings

**The orbit is confirmed.** From 83 Gaia passes and 44 speeds we get 644.4 days and an eccentricity of 0.308. The entry has 644.7 days and 0.302.

**A pair of normal stars fits as well as a dark companion.** We gave two equal normal stars their normal light and fitted again:

| Mass of the visible star | Dark companion | Two equal normal stars (total) | Pair against dark, chi2 |
|---|---|---|---|
| 1.25 suns | 1.23 suns | 1.30 suns | -0.2 |
| 1.35 suns | 1.28 suns | 1.43 suns | -0.2 |
| 1.45 suns | 1.33 suns | 1.56 suns | +0.9 |

A difference below 1 means nothing. The pair for a star of 1.35 suns is two stars of about 0.7 suns. They give only 4% of the light. One normal star is ruled out.

**Why the orbit cannot decide.** Gaia sees the middle of all the light. With a dark companion it moves as far as the star. With the pair it moves 0.93 times as far. We measure 0.95 (0.87 to 1.05), which fits both.

**The infrared does not decide either.** Small stars are red, so they add infrared light. We compared the star with 131 normal stars of the same colour and brightness:

| | Extra infrared light (mag) |
|---|---|
| This star | +0.050 |
| Scatter of normal stars | 0.030 |
| After we add two stars of 0.75 suns | +0.034 |

Only 4% of the normal stars have more extra light than this star. This is in the direction of a pair, but it is weak: 1.7 times the scatter.

**The mass for a dark companion is lower than in the entry.** We get 1.28 suns (1.23 to 1.33), not 1.40. The reason is the distance: Gaia DR4 gives a correction of 0.059 mas for the parallax of this star. Without this correction we also get 1.38 suns. With 1.28 suns, a heavy white dwarf fits well.

## How we did it

- We wrote the orbit fit from scratch. It uses the sky position from each Gaia pass and the speed from each visit together, starting from 40 random orbits. Added noise: 0.015 mas and 2.70 km/s.
- The infrared data (K) are from 2MASS. The light of normal stars is from the table of Pecaut and Mamajek. Mass and dust of the visible star are from Gaia.

## Controls

- **Planted orbits.** We made 120 false data sets with a dark companion and 120 with a pair, at the real times and with the real errors. We got back 1.00 ± 0.09 and 0.93 ± 0.09. The error is larger than the difference, so these data cannot separate the two.
- **Stars where the same code can decide.** For [Gaia DR4 3138415654972991488](/gaia-dr4-3138415654972991488) and [Gaia DR4 3082412751767070720](/gaia-dr4-3082412751767070720), from the same list, it rules out a pair by more than 70 in chi2. So the test works when the data are good enough.
- **One point left out.** Without any one speed the value is 0.92 to 0.98. Without any one pass it is 0.93 to 0.98.

## Limits

- We do not say that the companion is a pair. We say that it is possible.
- The speeds scatter more than their errors (2.7 km/s). We did not find the reason. This makes the test weaker.
- A white dwarf next to a normal star is also possible. We did not fit this.
- We searched three TESS sectors for eclipses with periods of 0.3 to 12 days and found nothing convincing. A pair eclipses only if we see it from the side.

## Next steps

- **Take one good spectrum in red light.** Two stars of 0.7 suns give about 4% of the light in G, and more in the red. Their lines move fast.
- **Take ten speeds with errors of 0.1 km/s over one orbit.** This makes the size of the orbit much better and separates 0.93 from 1.
- Change the entry to "unseen companion: 1.28 suns if dark, about 1.4 suns if it is a pair of normal stars".
