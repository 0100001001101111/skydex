---
parent: gaia-dr4-4274206214370247936-ns-cand
id: raw-data-confirm-the-orbit
title: "The raw Gaia data confirm the orbit of Gaia DR4 4274206214370247936, and a heavy white dwarf is still possible"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry could not refit the raw data because the Gaia server was down. We did it now. The orbit is real and the companion has 1.63 (1.54 to 1.80) suns for a star of 0.64 suns. In infrared light the star has only about 0.54 suns, and then the companion has 1.53."
reproduce:
  command: cd findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/eem.py
      label: "Helper: normal stars"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/bias.py
      label: "Masses from the published orbit"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/bias.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/raw.py
      label: "Orbit from the raw passes"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/raw.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/longp.py
      label: "Mass for other periods"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/longp.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/test.py
      label: "Star mass, planted white dwarfs and light"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/test.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4274206214370247936-ns-cand/code/raw-data-confirm-the-orbit/pts_4274.csv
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
        - [1050.0, 115.6]
        - [1100.0, 21.4]
        - [1125.0, 6.4]
        - [1150.0, 1.2]
        - [1175.0, 0.0]
        - [1200.0, 0.0]
        - [1225.0, 0.3]
        - [1250.0, 0.8]
        - [1300.0, 2.0]
        - [1350.0, 3.7]
        - [1400.0, 5.5]
        - [1500.0, 9.2]
        - [1600.0, 12.5]
        - [1800.0, 17.8]
        - [2100.0, 23.3]
        - [2500.0, 27.8]
        - [3200.0, 32.3]
        - [4500.0, 36.2]
evidence:
  - label: "Orbit from 78 raw passes"
    value: "1187 days, eccentricity 0.53; entry 1177 and 0.52. Up to about 1360 days fits within 2 sigma"
  - label: "Without an orbit"
    value: "chi2 4167 against 51"
  - label: "Companion, star of 0.64 suns"
    value: "1.63 (1.54 to 1.80; 95%: 1.44 to 1.94)"
  - label: "Star mass from infrared light"
    value: "0.52 to 0.55 suns; entry 0.64"
  - label: "Companion with that star"
    value: "1.51 to 1.55 suns"
  - label: "Planted white dwarf of 1.35 suns"
    value: "Looks as heavy as measured in 2 to 8% of the cases"
  - label: "Normal stars as companion"
    value: "Ruled out"
---

The entry says that this small star has a dark companion of 1.57 suns. It could not check the raw Gaia data, because the Gaia server was down. The server works again, so we did this missing test. **The orbit is real and the companion is dark. But the visible star looks lighter in infrared light, and then a heavy white dwarf is a good explanation.**

## Findings

**The raw data confirm the orbit.** We fitted 78 Gaia passes with our own code:

| | This work | Entry (Gaia catalogue) |
|---|---|---|
| Period (days) | 1187 | 1177 ± 30 |
| Eccentricity | 0.53 | 0.516 |
| Size of the orbit (mas) | 4.14 | 4.08 |
| Tilt (degrees) | 84.4 | 84.8 |

Without an orbit the chi2 is 4167. With the orbit it is 51, and no added noise is needed.

**The period is less sure than it looks, but this does not lower the mass.** Gaia saw only about 1.7 orbits. Longer periods still fit quite well, and shorter ones do not:

| Period (days) | Chi2 above the best | Companion (star of 0.64 suns) |
|---|---|---|
| 1100 | +21 | 1.66 |
| 1150 | +1.2 | 1.60 |
| 1187 | 0 | 1.63 |
| 1300 | +2.0 | 1.73 |
| 1400 | +5.5 | 1.79 |
| 1600 | +12.5 | 1.90 |

So a longer period makes the companion heavier, not lighter.

**The mass depends on the visible star.** The entry uses 0.64 suns from Gaia. We used the infrared light (2MASS K = 14.03), because dust changes it very little:

| Visible star | Companion |
|---|---|
| 0.64 suns (entry) | 1.63 suns |
| 0.52 to 0.55 suns (infrared, for different amounts of dust) | 1.51 to 1.55 suns |

When we redraw the passes at random, the companion has 1.54 to 1.80 suns for a star of 0.64 suns (95%: 1.44 to 1.94).

**A white dwarf of 1.35 suns is still possible.** We planted such a companion in the real dates and errors:

| Visible star | Planted 1.35 suns looks as heavy as measured |
|---|---|
| 0.64 suns | 2.3% |
| 0.55 suns | 8.3% |

A companion of 1.20 suns looks as heavy in 0.3% of the cases or less.

**Normal stars are ruled out.** Gaia sees the middle of all the light. A normal star or a pair of normal stars as companion would shine too much, and the light would move much less. The largest mass function that a pair can show is 0.07. We measure 0.84.

## How we did it

- We used only the raw passes from Gaia DR4, starting from 24 different orbits.
- We used the parallax with the correction from the Gaia table (0.043 mas).
- The mass in infrared light is from the table of Pecaut and Mamajek. We tried no dust, and the dust that Gaia gives for this star with two different dust laws.

## Controls

- **Other periods.** We searched from 12 to 4000 days with round orbits. There is only one minimum.
- **One pass left out.** The companion stays between 1.58 and 1.71 suns.
- **Planted companions.** With 1.20 and 1.35 suns we get back 1.20 and 1.35 on average. So the method does not make companions heavier.

## Limits

- There are no speeds. The star is too faint for the Gaia speeds.
- The infrared mass is for stars like the Sun in chemistry. The error is about 0.05 suns.
- Two white dwarfs of about 0.8 suns each are also possible, as the entry says.
- We did not do the test of the entry with ten colours again.

## Next steps

- Add to the entry that the raw data confirm the orbit.
- Give the mass of the companion as 1.5 to 1.65 suns, depending on the visible star.
- **Take two to four spectra.** They test the orbit and give the type of the visible star. The entry expects a swing of 22 km/s to each side.
