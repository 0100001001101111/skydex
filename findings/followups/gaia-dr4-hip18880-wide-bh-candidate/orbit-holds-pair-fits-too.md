---
parent: gaia-dr4-hip18880-wide-bh-candidate
id: orbit-holds-pair-fits-too
title: "The heavy companion is real, but a pair of hot stars fits as well as a black hole"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own blind fit gives 36 years and a companion of 6.0 suns if dark, as in the entry. One normal star is excluded. But two stars of 3 to 4.5 suns each fit the orbit as well as a black hole. Two old speeds point to a period near 38 years."
reproduce:
  command: cd findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/wide.py
      label: "Orbit with Gaia and Hipparcos"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/wide.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/prof.py
      label: "Mass against period and light"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/profP.txt
      label: "Its output, periods"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/profM.txt
      label: "Its output, masses and light"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/lum.py
      label: "Test of normal stars as the companion"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/lum.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/speed.py
      label: "Predicted speeds and the old speeds"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/speed.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/plantw.py
      label: "Known orbits planted in real Gaia data"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/plantw.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/points_dark_h18.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/points_pair_h18.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/lcdir.py
      label: "Light curves (used for the sister star)"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/seis.py
      label: "Used by run.sh for the sister star"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/halves.py
      label: "Used by run.sh for the sister star"
    - path: findings/followups/gaia-dr4-hip18880-wide-bh-candidate/code/orbit-holds-pair-fits-too/radius.py
      label: "Used by halves.py"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds and source table; HGCA (Brandt 2021); de Medeiros & Mayor (1999) speeds as quoted in the entry"
plot:
  mode: scatter
  x_label: "Mass of the companion (suns)"
  y_label: "chi2 above the best fit"
  series:
    - label: "Dark companion"
      color: "#e84393"
      style: line
      points:
        - [4.0, 25.9]
        - [4.5, 10.5]
        - [5.0, 3.1]
        - [5.5, 0.5]
        - [6.5, 0.3]
        - [7.5, 1.6]
        - [9.0, 3.9]
    - label: "Two equal normal stars"
      color: "#54a0ff"
      style: line
      points:
        - [4.5, 20.7]
        - [5.0, 11.1]
        - [5.5, 6.1]
        - [6.0, 3.3]
        - [6.5, 2.1]
        - [7.0, 1.5]
        - [8.0, 1.1]
        - [9.0, 1.1]
        - [10.0, 3.0]
evidence:
  - label: "Orbit from a blind start"
    value: "36.0 years, companion of 6.01 suns if dark; entry 35.9 and 5.94 for the same giant"
  - label: "One normal star"
    value: "Worse by at least 39 in chi2"
  - label: "Two equal hot stars"
    value: "Fit as well as a black hole (chi2 +1.1) with 9 to 16% of the light"
  - label: "Light of the companion"
    value: "The orbit cannot test it: chi2 changes by 0.3 or less"
  - label: "Old speeds from the 1980s"
    value: "Fit best at 38 years; 36 to 41 allowed"
  - label: "Planted companions of 4 suns"
    value: "Never look like 6 suns (30 tests)"
---

The entry says that the yellow giant HIP 18880 has an unseen companion of 5.8 to 6.1 suns, which could be a quiet black hole. We tested the orbit with our own code, and we asked what else the companion can be.

## Findings

**We find the same orbit from a blind start.** For a giant of 5.43 suns:

| | This work | Entry (giant of 5.10 suns) |
|---|---|---|
| Period (years) | 36.0 | 35.9 |
| Shape (eccentricity) | 0.72 | 0.78 |
| Tilt (degrees) | 125 | 128.5 |
| Companion if dark (suns) | 6.01 | 5.76 |

The entry has 5.94 suns for a giant of 5.43 suns. Our lower limit at 3 sigma is about 4.6 suns; the entry has 4.47.

**The orbit alone cannot show that the companion is dark.** We changed the amount of light that the companion gives. The fit stays the same (chi2 changes by 0.3 or less), but the mass changes a lot:

| Motion of the light / motion of the giant | Companion (suns) |
|---|---|
| 1.00 (dark) | 6.0 |
| 0.95 | 6.6 |
| 0.90 | 7.3 |
| 0.85 | 8.2 |
| 0.80 | 9.2 |

Gaia sees less than a fifth of the orbit, and this is not enough to test the light.

**One normal star does not fit.** We gave the companion the light of normal stars of its mass and fitted again. One star (up to the mass of the giant) is worse than a dark companion by at least 39 in chi2, for every giant mass and dust value that we tried.

**A pair of hot stars fits as well as a black hole.** Two equal stars, for a giant of 5.43 suns:

| Pair in total (suns) | Each star (suns) | Share of the light | chi2, compared with dark |
|---|---|---|---|
| 5.0 | 2.5 | 3% | +11.1 |
| 6.0 | 3.0 | 5% | +3.3 |
| 7.0 | 3.5 | 9% | +1.5 |
| 8.0 | 4.0 | 12% | +1.1 |
| 9.0 | 4.5 | 16% | +1.1 |

The entry also keeps this option open, and it uses the colours to limit it. Our result says that the orbit gives no help against it. Pairs like this are common around heavy stars. So "massive companion" is safe, but "black hole" is only one of two choices.

**The old speeds point to a period near 38 years.** De Medeiros & Mayor (1999) give two old speeds without dates: a mean of -47.1 km/s, 314 days apart, with a difference of about 3.4 km/s. We looked for dates between 1985 and 1998 where each orbit gives this:

| Period (years) | chi2 of the Gaia and Hipparcos fit | chi2 of the old speeds | Best date of the first speed |
|---|---|---|---|
| 34 | 0.4 | 31.7 | 1989.0 |
| 36 | 0.0 | 5.5 | 1987.8 |
| 38 | 0.2 | 0.2 | 1986.6 |
| 41 | 0.6 | 3.5 | 1985.0 |
| 45 | 1.4 | 65.3 | 1985.0 |
| 57 | 3.3 | 163.5 | 1985.0 |

So the period is about 36 to 41 years, and a dark companion then has 6.0 to 6.6 suns.

## How we did it

- We used 56 Gaia passes and 39 speeds, with 0.027 mas and 0.17 km/s of added noise.
- The older motion is from the catalogue of Brandt (2021): the mean motion from 1991 to 2016, and the motion that Hipparcos measured. We added 0.05 mas per year for a possible small turn between the two Gaia releases.
- We started 126 fits from random orbits between 12 and 120 years.
- For the dust we tried 1.1, 1.25 and 1.45 mag in G. For the normal stars we used a table of mass and brightness.
- For the old speeds we allowed 0.6 km/s of error for the mean and 0.7 for the difference.

## Controls

We added known orbits to the real Gaia data of 5 quiet neighbour stars, 6 times each with new noise:

| Planted | Found |
|---|---|
| 4.0 suns | 4.13 (3.87 to 4.28), highest 5.06 |
| 6.0 suns | 5.70 (5.37 to 6.42) |

A companion of 4 suns never looked like one of 6 suns. The method does not make heavy companions out of nothing.

## Limits

- **We did not weigh the giant again.** For a giant of 4.5 suns the companion has about 5.4 suns, for 6.0 suns about 6.4.
- The old speeds have no dates, and we assume that there were only two of them. If there were more, this test is weaker.
- We used only five neighbour stars, because the star is bright.
- We did not repeat the colour tests of the entry.
- The table of normal stars is good to about 0.3 mag.

## Next steps

- One speed now is useful. At the start of 2027 we expect -38.2 km/s for 36 years, -41.0 for 38 years and -44.8 for 41 years.
- One blue or ultraviolet spectrum decides between the pair and the black hole. A pair of hot stars would be very bright there.
