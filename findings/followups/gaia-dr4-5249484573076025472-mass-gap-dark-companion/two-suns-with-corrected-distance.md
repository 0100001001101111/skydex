---
parent: gaia-dr4-5249484573076025472-mass-gap-dark-companion
id: two-suns-with-corrected-distance
title: "The orbit is real, but the companion has about 2.1 suns, not 2.65"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The 3.1-year orbit holds up in our own fit. The mass of 2.65 suns uses the raw Gaia parallax, which needs a known correction. With it the companion has about 2.1 suns, the same as the value of the Gaia team. A black hole in the mass gap is possible but no longer likely."
reproduce:
  command: cd findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance && bash fetch.sh && bash run_g7.sh
  files:
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/run_g7.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/g7.py
      label: "Orbit and companion mass"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/g7.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/mcf.py
      label: "Parallax offset from the Large Magellanic Cloud"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/mcf.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/points_raw.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-5249484573076025472-mass-gap-dark-companion/code/two-suns-with-corrected-distance/points_corr.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry and source table"
plot:
  mode: scatter
  x_label: "Mass of the companion (suns)"
  y_label: "Share of the fits with a heavier companion (%)"
  series:
    - label: "Raw parallax"
      color: "#ff9f43"
      style: line
      points:
        - [1.2, 100.0]
        - [1.25, 100.0]
        - [1.3, 100.0]
        - [1.35, 100.0]
        - [1.4, 100.0]
        - [1.45, 100.0]
        - [1.5, 100.0]
        - [1.55, 99.6]
        - [1.6, 99.6]
        - [1.65, 98.9]
        - [1.7, 98.5]
        - [1.75, 98.5]
        - [1.8, 98.1]
        - [1.85, 97.8]
        - [1.9, 96.7]
        - [1.95, 95.6]
        - [2.0, 93.7]
        - [2.05, 91.9]
        - [2.1, 88.9]
        - [2.15, 85.6]
        - [2.2, 83.3]
        - [2.25, 79.3]
        - [2.3, 76.3]
        - [2.35, 73.0]
        - [2.4, 68.9]
        - [2.45, 63.0]
        - [2.5, 59.3]
        - [2.55, 55.2]
        - [2.6, 53.3]
        - [2.65, 50.4]
        - [2.7, 46.3]
        - [2.75, 44.8]
        - [2.8, 42.2]
        - [2.85, 37.4]
        - [2.9, 35.6]
        - [2.95, 32.6]
        - [3.0, 30.4]
        - [3.05, 28.5]
        - [3.1, 25.9]
        - [3.15, 23.3]
        - [3.2, 22.2]
        - [3.25, 19.6]
        - [3.3, 15.2]
        - [3.35, 13.7]
        - [3.4, 12.6]
        - [3.45, 12.2]
        - [3.5, 12.2]
        - [3.55, 11.1]
        - [3.6, 9.6]
        - [3.65, 8.5]
        - [3.7, 8.5]
        - [3.75, 8.1]
        - [3.8, 7.4]
        - [3.85, 6.7]
        - [3.9, 6.3]
        - [3.95, 5.9]
        - [4.0, 5.9]
        - [4.05, 5.6]
        - [4.1, 5.2]
        - [4.15, 4.8]
        - [4.2, 4.4]
        - [4.25, 4.1]
        - [4.3, 3.0]
        - [4.35, 1.5]
        - [4.4, 1.5]
        - [4.45, 1.5]
        - [4.5, 1.1]
    - label: "Corrected parallax"
      color: "#2ecc71"
      style: line
      points:
        - [1.2, 100.0]
        - [1.25, 100.0]
        - [1.3, 99.6]
        - [1.35, 99.3]
        - [1.4, 98.5]
        - [1.45, 98.5]
        - [1.5, 98.1]
        - [1.55, 97.0]
        - [1.6, 94.4]
        - [1.65, 92.2]
        - [1.7, 88.9]
        - [1.75, 84.4]
        - [1.8, 80.4]
        - [1.85, 74.8]
        - [1.9, 72.2]
        - [1.95, 63.7]
        - [2.0, 55.9]
        - [2.05, 54.1]
        - [2.1, 49.3]
        - [2.15, 44.1]
        - [2.2, 39.3]
        - [2.25, 35.6]
        - [2.3, 31.5]
        - [2.35, 27.4]
        - [2.4, 24.1]
        - [2.45, 20.7]
        - [2.5, 19.3]
        - [2.55, 14.1]
        - [2.6, 11.9]
        - [2.65, 10.7]
        - [2.7, 9.3]
        - [2.75, 8.5]
        - [2.8, 7.8]
        - [2.85, 6.7]
        - [2.9, 5.9]
        - [2.95, 5.6]
        - [3.0, 4.4]
        - [3.05, 4.1]
        - [3.1, 3.7]
        - [3.15, 1.9]
        - [3.2, 1.5]
        - [3.25, 1.1]
        - [3.3, 1.1]
        - [3.35, 1.1]
        - [3.4, 1.1]
        - [3.45, 1.1]
        - [3.5, 1.1]
        - [3.55, 1.1]
        - [3.6, 1.1]
        - [3.65, 1.1]
        - [3.7, 1.1]
        - [3.75, 1.1]
        - [3.8, 0.7]
        - [3.85, 0.7]
        - [3.9, 0.7]
        - [3.95, 0.4]
        - [4.0, 0.0]
        - [4.05, 0.0]
        - [4.1, 0.0]
        - [4.15, 0.0]
        - [4.2, 0.0]
        - [4.25, 0.0]
        - [4.3, 0.0]
        - [4.35, 0.0]
        - [4.4, 0.0]
        - [4.45, 0.0]
        - [4.5, 0.0]
evidence:
  - label: "Orbit, own code"
    value: "P 1137 days, e 0.49, size 1.07 mas; chi2 falls from 477 to 47"
  - label: "Companion, raw parallax"
    value: "2.70 (2.18 to 3.36) suns; entry 2.65"
  - label: "Companion, corrected parallax"
    value: "2.11 (1.76 to 2.53) suns; Gaia mass table 2.05"
  - label: "Chance of more than 2.5 suns"
    value: "66% raw, 19% corrected"
  - label: "Check of the correction"
    value: "5,999 stars of the Large Magellanic Cloud give 0.055 mas; Gaia gives 0.058"
  - label: "White dwarf below 1.38 suns"
    value: "Chance about 1% or less"
---

The entry says that the faint star Gaia DR4 5249484573076025472 has a dark companion of 2.65 suns, in the "mass gap" between neutron stars and black holes. The mass comes only from the motion on the sky, so it depends strongly on the distance. We tested the orbit and the distance.

## Findings

**The orbit is real.** We searched the public Gaia passes with our own code, without using the published period:

| | This work | Entry | Gaia DR4 table |
|---|---|---|---|
| Period (days) | 1137 | 1142 | 1139 +- 16 |
| Eccentricity | 0.49 | 0.55 | 0.49 +- 0.09 |
| Size on the sky (mas) | 1.07 | 1.08 | 1.07 +- 0.08 |

The chi2 falls from 477 to 47 with the orbit (77 passes).

**The mass uses the raw parallax.** Gaia parallaxes are a little too small. The Gaia team gives a correction for each star in its main table (`tentative_parallax_bias`). For this star it is 0.057 mas. The raw parallax is only 0.431 mas, so this is 13%. The mass function changes with the third power of the parallax.

| Correction | Companion (star of 0.79 suns) | Chance above 2.5 suns |
|---|---|---|
| None, as in the entry | 2.70 (2.18 to 3.36) suns | 66% |
| 0.03 mas, the test in the entry | 2.35 (1.94 to 2.88) suns | 38% |
| 0.057 mas, the Gaia value | 2.11 (1.76 to 2.53) suns | 19% |

The entry lists the test with 0.03 mas, which is the size known from the older DR3 data. In DR4 the correction is about twice as large.

The Gaia team lists 2.05 (1.67 to 2.60) suns for this companion. This agrees with our corrected value.

**The correction is right.** We took 5,999 stars of the Large Magellanic Cloud with the same brightness (G 17 to 17.7), picked by their motion. Their true parallax is known. They show an offset of 0.055 mas. The Gaia correction for them is 0.058 mas.

**What is left.** The companion has about 2.1 suns. It is still heavy and dark. One white dwarf is almost excluded: the chance of less than 1.38 suns is about 1% or less. A neutron star, a pair of white dwarfs, or a light black hole are all possible. The exact fit without noise shuffling gives 1.94 suns.

## How we did it

- The orbit is fitted together with position, motion and parallax. A search over all periods finds the start values.
- For the errors we shuffled the leftover noise 270 times and fitted again.
- The mass assumes that the companion gives no light. The star has 0.79 suns, as in the entry and in the Gaia table.

## Controls

- **Second error method.** Drawing the 77 passes at random with repeats, also 270 times, gives 2.10 (1.76 to 2.52) suns.
- **A heavier star.** With 0.9 suns for the star, the companion has 2.21 suns, and the chance above 2.5 suns is 24%.

## Limits

- The error is large. A mass above 2.5 suns is not excluded.
- Every noise test gives a value a little above the best fit (2.11 against 1.94), because noise makes a small orbit look larger. The true mass may be on the lower side.
- There are no usable speeds for this star, so we could not test the orbit in a second way.

## Next steps

- Use the corrected parallax in the entry: about 2.1 suns instead of 2.65.
- Measure the speed of the star a few times. This gives the mass without the parallax, and it is the best way to decide between a neutron star and a black hole.
