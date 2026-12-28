---
parent: hip29970-heavy-faint-companion
id: orbit-holds-light-not-tested
title: "The 38-year orbit holds, but it cannot tell a dark object from a pair of small stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own blind fit gives 38.2 years and 1.51 suns, as in the entry. TESS gives the same mass for the giant. But the orbit fits equally well if the companion shines. One normal star is excluded; two small stars fit as well as a neutron star."
reproduce:
  command: cd findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/run.sh
      label: "Runs every test"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/wide.py
      label: "Orbit with Gaia and Hipparcos"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/wide.txt
      label: "Its output"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/prof.py
      label: "Mass against period and light"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/profP.txt
      label: "Its output, periods"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/profM.txt
      label: "Its output, masses and light"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/lum.py
      label: "Test of normal stars as the companion"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/lum.txt
      label: "Its output"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/speed.py
      label: "Predicted speeds and the old speeds"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/speed.txt
      label: "Its output"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/plantw.py
      label: "Known orbits planted in real Gaia data"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/plantw.txt
      label: "Its output"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/seis.py
      label: "Vibration of the giant"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/seis.txt
      label: "Its output"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/halves.py
      label: "Two halves of the TESS data and mass of the giant"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/halves.txt
      label: "Its output"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/points_dark_h29.csv
      label: "Points of the plot"
    - path: findings/followups/hip29970-heavy-faint-companion/code/orbit-holds-light-not-tested/points_pair_h29.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds and source table; HGCA (Brandt 2021); TESS QLP from MAST; 2MASS"
plot:
  mode: scatter
  x_label: "Mass of the companion (suns)"
  y_label: "chi2 above the best fit"
  series:
    - label: "Dark companion"
      color: "#e84393"
      style: line
      points:
        - [1.1, 17.6]
        - [1.2, 3.8]
        - [1.3, 0.9]
        - [1.4, 0.2]
        - [1.6, 0.1]
        - [1.8, 0.6]
        - [2.1, 1.9]
        - [2.5, 3.8]
    - label: "Two equal normal stars"
      color: "#54a0ff"
      style: line
      points:
        - [1.1, 25.9]
        - [1.2, 6.2]
        - [1.3, 1.5]
        - [1.4, 0.4]
        - [1.5, 0.1]
        - [1.6, 0.0]
        - [1.8, 0.3]
        - [2.0, 0.6]
        - [2.3, 1.0]
        - [2.6, 1.0]
        - [3.0, 0.3]
evidence:
  - label: "Orbit from a blind start"
    value: "38.2 years, companion of 1.51 suns; entry 37.4 and 1.48"
  - label: "Giant"
    value: "1.62 +- 0.13 suns from 32 TESS sectors; entry 1.61"
  - label: "Lower limit at 3 sigma"
    value: "About 1.16 suns for this giant; 1.06 for a giant of 1.4 suns"
  - label: "One normal star"
    value: "Worse by 20.7 in chi2 (6.8 for a giant of 1.45 suns)"
  - label: "Two equal small stars"
    value: "Fit as well as a dark object, from 1.4 to 3.0 suns in total"
  - label: "Planted companions of 1.0 suns"
    value: "Never look like the real one (30 tests)"
---

The entry says that the giant star HIP 29970 has a faint companion of about 1.48 suns on a 37-year orbit. We built our own fit, weighed the giant again, and tested what the companion can be.

## Findings

**We find the same orbit from a blind start.** We used the Gaia positions and speeds and the older motion from Hipparcos, but not the positions from 1925 and 1999.

| | This work | Entry |
|---|---|---|
| Period (years) | 38.2 | 37.4 |
| Shape (eccentricity) | 0.731 | 0.727 |
| Tilt (degrees) | 114.6 | 113.6 |
| Closest approach | 2022.3 | 2022.3 |
| Companion (suns) | 1.51 | 1.48 |

**The mass of the giant is right.** The entry uses 1.61 +- 0.13 suns. The giant vibrates, and TESS saw it in 32 sectors. We measure 42.0 +- 0.3 microhertz, a very clear signal. With the distance and the K brightness this gives 1.62 +- 0.13 suns. A second way that does not use the distance gives 1.83 +- 0.15 suns. The two agree within the errors.

**The lower limit holds, the upper limit does not exist.** For a giant of 1.61 suns:

| Period (years) | Companion (suns) | chi2 above the best |
|---|---|---|
| 32 | 1.19 | 7.0 |
| 34 | 1.27 | 1.7 |
| 38 | 1.50 | 0.0 |
| 45 | 1.87 | 1.2 |
| 57 | 2.32 | 4.0 |
| 85 | 3.06 | 7.6 |
| 200 | 4.50 | 11.7 |

At 3 sigma the companion has more than about 1.16 suns, or 1.06 suns if the giant has only 1.4. The entry has 1.08. Without the old positions we cannot exclude long periods. The entry says this too.

**The orbit cannot show that the companion is dark.** This is the main new point. We changed the amount of light that the companion gives. The fit stays the same (chi2 changes by 0.2 or less), but the mass changes a lot:

| Motion of the light / motion of the giant | Companion (suns) |
|---|---|
| 1.00 (dark) | 1.51 |
| 0.95 | 1.67 |
| 0.90 | 1.85 |
| 0.80 | 2.35 |

**One normal star does not fit, a pair does.** We gave the companion the light of normal stars of its mass and fitted again:

| Companion | Best chi2, compared with dark | Mass (suns) |
|---|---|---|
| One normal star, giant of 1.63 suns | +20.7 | 1.4 |
| One normal star, giant of 1.45 suns | +6.8 | 1.4 |
| Two equal stars | 0.0 | 1.4 to 3.0 all fit |

One normal star is too bright for its mass. This agrees with the entry. But two stars of 0.7 to 0.9 suns each fit exactly as well as a neutron star or a heavy white dwarf, and give only 0.5 to 2% of the light.

## How we did it

- We used 57 Gaia passes and 43 speeds, with 0.10 mas and 0.21 km/s of added noise.
- The older motion is from the catalogue of Brandt (2021): the mean motion from 1991 to 2016, and the motion that Hipparcos measured. We added 0.05 mas per year for a possible small turn between the two Gaia releases.
- We started 126 fits from random orbits between 12 and 120 years.
- For the normal stars we used a table of mass and brightness.

## Controls

- **Planted orbits.** We added orbits to the real Gaia data of 5 quiet neighbour stars, 6 times each with new noise. A companion of 1.00 suns was found as 1.01 (highest 1.08), and never looked like the real one. A companion of 1.51 suns was found as 1.40 (1.29 to 1.73).
- **Two halves of the TESS data.** They give 42.1 and 41.9 microhertz.
- **Without Hipparcos.** Gaia alone does not fix the period at all, so the result needs the older motion.

## Limits

- We used only five neighbour stars, because the star is bright and few others are like it.
- The noise that we added to the positions is large for this bright star.
- The table of normal stars is good to about 0.3 mag.

## Next steps

- Measure the speed once a year. We expect 47.5 km/s at the start of 2027 for 38 years, 49.0 for 45 years and 52.6 for 57 years.
- Look for a pair of small stars in the infrared.
