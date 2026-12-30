---
parent: weighing-85-dark-companions
id: eleven-orbits-fail-and-23-hold
title: "The 34 companions that could not be weighed: 11 listed orbits fail, 23 are real, and 14 of those are dark"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "Gaia DR4 single visits test the 34 companions the entry left open. Eleven listed orbits fail, including all ten the entry distrusted. The other 23 are real, and 14 of them can be neither one normal star nor an equal pair. One failed star has a real 13.1 day orbit."
reproduce:
  command: cd findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/run.sh
      label: "Runs every test"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/dlg.py
      label: "Downloads the Gaia visits"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/dlt.py
      label: "Downloads the TESS light curves"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/entry.txt
      label: "Stars with periods below 15 days, for TESS"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/vel.py
      label: "Listed velocity orbits against shuffled velocities"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/vel.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/ecc.py
      label: "Same test with full eccentric orbits"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/ecc.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/sky.py
      label: "Wobble needed and wobble seen"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/sky.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/light.py
      label: "Light of the companion, verdicts"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/light.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/verdict.csv
      label: "All 34 verdicts"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/half.py
      label: "The 13.1 day orbit"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/half.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/half2.py
      label: "The 13.1 day orbit, three shapes"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/half2.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/pair5340.py
      label: "Could it be normal stars?"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/pair5340.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/tdip.py
      label: "TESS search for eclipses"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/tdip.txt
      label: "Its output"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/screen.py
      label: "Helper: eclipse times"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/red.py
      label: "Helper: reads the Gaia positions"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/pl_good.csv
      label: "Plot: 23 real orbits"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/pl_bad.csv
      label: "Plot: 11 failed orbits"
    - path: findings/followups/weighing-85-dark-companions/code/eleven-orbits-fail-and-23-hold/pl_ctl.csv
      label: "Plot: 22 controls"
  data_inputs: "Gaia DR4 epoch velocities, epoch positions, nss_two_body_orbit, gaia_source; TESS light curves; tables of the entry"
plot:
  mode: scatter
  x_label: "Eccentricity of the listed orbit"
  y_label: "Share of the velocity changes explained at the listed period"
  series:
    - label: "Real orbits (23)"
      color: "#2855A7"
      style: points
      points:
        - [0.015, 0.99]
        - [0.048, 0.98]
        - [0.016, 0.99]
        - [0.124, 0.8]
        - [0.036, 0.98]
        - [0.042, 0.78]
        - [0.019, 0.94]
        - [0.017, 0.97]
        - [0.098, 0.97]
        - [0.017, 0.95]
        - [0.059, 0.94]
        - [0.049, 0.95]
        - [0.023, 0.99]
        - [0.013, 0.99]
        - [0.021, 0.93]
        - [0.042, 0.96]
        - [0.124, 0.98]
        - [0.004, 0.99]
        - [0.069, 0.98]
        - [0.05, 0.98]
        - [0.025, 0.97]
        - [0.022, 0.98]
        - [0.008, 0.95]
    - label: "Listed orbit fails (11)"
      color: "#C2410C"
      style: points
      points:
        - [0.271, 0.12]
        - [0.573, 0.46]
        - [0.568, 0.45]
        - [0.237, 0.35]
        - [0.465, 0.41]
        - [0.681, 0.57]
        - [0.307, 0.17]
        - [0.634, 0.15]
        - [0.505, 0.65]
        - [0.387, 0.45]
        - [0.5, 0.31]
    - label: "Weighed by Gaia, control (22)"
      color: "#6B7280"
      style: points
      points:
        - [0.044, 0.93]
        - [0.039, 0.951]
        - [0.049, 0.962]
        - [0.049, 0.985]
        - [0.03, 0.987]
        - [0.021, 0.997]
        - [0.021, 0.987]
        - [0.044, 0.986]
        - [0.034, 0.979]
        - [0.003, 0.994]
        - [0.011, 0.977]
        - [0.043, 0.849]
        - [0.044, 0.918]
        - [0.048, 0.992]
        - [0.012, 0.995]
        - [0.008, 0.976]
        - [0.027, 0.979]
        - [0.021, 0.987]
        - [0.112, 0.861]
        - [0.055, 0.911]
        - [0.006, 0.992]
        - [0.321, 0.894]
evidence:
  - label: "Listed orbit fails"
    value: "11 of 34: all 10 with eccentricity above 0.25, and one at 0.24"
  - label: "Orbit real"
    value: "23 of 34, all with eccentricity below 0.13"
  - label: "Dark, and not a normal pair"
    value: "14 of the 23, including Gaia BH4"
  - label: "Gaia DR4 5590736084278574464 (17.6 parsecs)"
    value: "should wobble by 26 mas; at most 1% of that is seen"
  - label: "Gaia DR4 5340036987808434560"
    value: "real period 13.10 days, not 25.31; white dwarf candidate"
  - label: "Controls"
    value: "22 weighed systems pass; 21 masses agree with Gaia"
---

## Findings

**The entry could not weigh 34 of its 85 companions. It distrusted ten of them because their orbits are too stretched. That was right: all ten fail, and an eleventh fails too. The other 23 orbits are real. For 14 of these we can now say that the companion is dark and not a normal star or an equal pair of normal stars.**

We used two kinds of single Gaia visits. The velocities show if the star really moves with the listed period. The positions show if it wobbles on the sky as much as the velocities demand.

**1. Eleven listed orbits fail.** A real orbit explains nearly all velocity changes of a star. These eleven explain no more than the same velocities in random order do. "Wobble seen" is the wobble on the sky divided by the wobble that a dark companion on this orbit would cause.

| Gaia DR4 source | Distance (pc) | Listed period (days) | Eccentricity | Explained by the listed orbit | Random order, best of 6 | Wobble seen (95%) |
|---|---|---|---|---|---|---|
| 5590736084278574464 | 17.6 | 34.54 | 0.27 | 0.10 | 0.71 | 0.00 to 0.01 |
| 33444605391940480 | 104 | 10.11 | 0.57 | 0.45 | 0.83 | 0.00 to 0.24 |
| 5997559853330361600 | 136 | 1.01 | 0.57 | 0.80 | 0.93 | 0.01 to 0.73 |
| 5340036987808434560 | 143 | 25.31 | 0.24 | 0.26 | 0.94 | 0.00 to 0.17 |
| 5090919951080312960 | 362 | 43.49 | 0.47 | 0.37 | 0.73 | 0.01 to 0.31 |
| 2994821979007417600 | 406 | 2.45 | 0.68 | 0.56 | 0.79 | 0.01 to 1.13 |
| 5865309941945173376 | 620 | 12.29 | 0.31 | 0.31 | 0.93 | 0.01 to 1.00 |
| 2073222877489504896 | 629 | 8.70 | 0.63 | 0.03 | 0.90 | 0.01 to 0.50 |
| 6237603754426999168 | 717 | 1.99 | 0.50 | 0.24 | 0.96 | 0.03 to 2.25 |
| 5950332010681658496 | 1,080 | 27.86 | 0.39 | 0.76 | 0.96 | 0.02 to 1.60 |
| 2168583864560727040 | 1,191 | 5.76 | 0.50 | 0.43 | 0.98 | 0.02 to 1.50 |

For six stars (rows 1 to 5 and 8) the sky also speaks against a dark companion on the listed orbit. For the other five the sky cannot decide. Their orbits are not supported, which is weaker than disproved.

**The clearest case is only 17.6 parsecs away.** The listed orbit of 5590736084278574464 needs a companion of at least 11.5 solar masses, a black hole. It would swing the star by 26 milliarcseconds. Gaia sees at most 1% of that. There is no such black hole. The [Vultur BH1 entry](https://skydex.org/vultur-bh1-dark-companion-pool-closure) had already set this star aside because the positions did not fit.

**2. One failed star has a real orbit with another period.** For 5340036987808434560, Gaia lists 25.31 days from velocities and 13.10 days from positions. Only 13.10 days is right.

| | 25.31 days | 13.10 days |
|---|---|---|
| Velocity changes explained | 0.26 | 0.92 |
| Wobble seen / needed (95%) | 0.03 (0.00 to 0.17) | 1.04 (0.93 to 1.15) |

This orbit was already confirmed in [a large velocity test by Wentao Li](https://skydex.org/gaia-dr4-substellar-orbits-velocity-test), which lists the star as a dark companion. We add that a normal star would shrink the wobble to 0.4 or less, and two equal ones to 0.82 or less. We see at least 0.93. The tilt is 88° (84 to 90). The companion has 0.41 solar masses (0.28 to 0.56) if the star has 0.37, or about 0.5 if the star has 0.55 as in the earlier list. This is a white dwarf candidate at 143 parsecs.

**3. Twenty-three orbits are real, 14 companions are dark.** All 23 explain at least 0.78 of the velocity changes, always more than random order. For these 14 the wobble leaves too little light for one normal star or two equal ones:

| Gaia DR4 source | Distance (pc) | Period (days) | Companion (solar masses, 95%) | Tilt |
|---|---|---|---|---|
| 2374484527999034112 | 24.7 | 1.18 | 0.66 (0.60 to 0.71) | 85° |
| 6843893501273424768 | 38.7 | 0.31 | 0.63 (0.54 to 0.76) | 79° |
| 3719202126535830912 | 38.7 | 0.66 | 0.84 (0.78 to 0.92) | 81° |
| 1398724961154109056 | 106 | 5.50 | 0.61 (0.51 to 0.73) | 84° |
| 6758083902997983360 | 180 | 5.10 | 0.70 (0.61 to 0.78) | 81° |
| 74295173215442944 | 214 | 6.97 | 1.03 (0.85 to 1.22) | 59° |
| 1583774486095457664 | 311 | 4.95 | 1.39 (1.23 to 1.55) | 80° |
| 2571987740112268288 | 337 | 29.43 | 0.86 (0.73 to 0.99) | 88° |
| 1377591557394804352 | 452 | 6.35 | 1.13 (0.96 to 1.32) | 70° |
| 4514142951778396928 | 514 | 23.55 | 1.14 (0.99 to 1.29) | 80° |
| 6652919670247409408 | 528 | 21.87 | 1.15 (0.93 to 1.38) | 75° |
| 3970171423716393472 | 564 | 32.22 | 1.31 (1.19 to 1.43) | 88° |
| 3338444273495299072 | 609 | 3.04 | 1.45 (1.16 to 2.17) | 67° |
| 6081751760764752640 (Gaia BH4) | 808 | 1.88 | 8.3 (6.9 to 10.0) | 83° |

Most are white dwarfs or neutron stars. The heaviest after Gaia BH4 (1.31 to 1.45) are the best places to look for a neutron star, but heavy white dwarfs fit too. We treated the first three stars in earlier follow-ups; two of them have better masses there (0.63 ± 0.03 and 0.90).

For eight more real orbits the wobble is too uncertain to exclude a pair. The last one, 3566106883398704384, has a third body on a 1,642 day orbit that hides the short wobble.

## Controls

- **Systems that Gaia already weighed:** we ran the same steps on 21 of them without using Gaia's result. The masses agree within about 0.02 solar masses. The light agrees too, including the companion that shines at 30% (6148808535395675648: 0.299 here, 0.301 in Gaia).
- **Stretched orbits that are real:** our test does not reject an orbit only because it is stretched. Two weighed systems with eccentricities of 0.32 and 0.29 explain 0.99 of the velocity changes. Random order reaches 0.64 and 0.43.
- **Wrong periods for the 13.1 day orbit:** they improve the fit on the sky by 16 at most. The right one gives 231 to 315.
- **Eclipses:** TESS shows no convincing eclipse in the 29 stars with short periods and data. The strongest at a predicted time is 0.026 ± 0.006% (1355264565043431040), but its tilt of 67° does not allow one, and noise reaches the same level at other phases.

## A warning sign in the catalogue

All eleven failed orbits have a significance of 15.5 to 21.2 in Gaia's table, near the low end. Their period confidence is 0.996 to 0.999999, while most real ones have exactly 1. Neither number separates the groups perfectly, since some real orbits start at 17.7. A stretched short orbit with a significance near 20 should be checked with the single visits first.

## Limits

- Some failed stars have only 12 to 16 velocities. With so few, random order also fits well, so a real orbit with large errors could be missed.
- 5090919951080312960 does change its velocity, from -22 to 133 km/s. We found no period that explains this.
- We used 6 random orders for stretched orbits and 12 for round ones. This is enough to see large gaps, not to give small probabilities.
- Star masses come from colours, with 8% error assumed. Two stars of unequal mass, or a white dwarf with a small star, are not excluded in every case.

## Next steps

- Remove the eleven orbits from lists of dark companions. This leaves 23 targets from the 34, one fewer than the entry's 24, plus the 13.1 day system on its new period.
- Two or three velocities of 5340036987808434560, a week apart, would check the 13.1 day orbit independently of Gaia.
- Ultraviolet or X-ray data for 1583774486095457664, 3970171423716393472 and 3338444273495299072 could tell a hot white dwarf from a neutron star.
