---
parent: k2-tess-13-eclipsing-binaries
id: two-are-triple-stars-and-one-hides-a-red-dwarf
title: "ASAS-SN confirms 12 of the 13; two look like triple stars and one hides a red dwarf"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "ASAS-SN shows the eclipses of 12 of the 13 stars. Gaia velocities show that in EPIC 249894540 and EPIC 247590385 the bright star does not move with the eclipses, so a third star must dominate the light. EPIC 246132219 swings by 25 km/s: its companion is a red dwarf."
reproduce:
  command: cd findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/run.sh
      label: "Runs every test"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/get.py
      label: "ASAS-SN and ZTF light curves"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/gaia.py
      label: "Gaia DR4 single passes"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/ecl.py
      label: "Eclipses in ASAS-SN and ZTF, with controls"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/ecl.txt
      label: "Its output"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/colour.py
      label: "Depth in green against K2 and TESS"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/colour.txt
      label: "Its output"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/rv.py
      label: "Velocity swing in step with the eclipses"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/rv.txt
      label: "Its output"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/rv2.py
      label: "Slow motion, double period, masses"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/rv2.txt
      label: "Its output"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/gphot.py
      label: "Gaia brightness during eclipses"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/gphot.txt
      label: "Its output"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/rv_phase.csv
      label: "Velocities with phase, all stars"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/rv_fit.csv
      label: "Fitted swings"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/p_246132219.csv
      label: "Plot: EPIC 246132219"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/p_249894540.csv
      label: "Plot: EPIC 249894540"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/p_247590385.csv
      label: "Plot: EPIC 247590385"
    - path: findings/followups/k2-tess-13-eclipsing-binaries/code/two-are-triple-stars-and-one-hides-a-red-dwarf/p_fit.csv
      label: "Plot: fitted orbit"
  data_inputs: "ASAS-SN V3 and ZTF light curves; Gaia DR4 single-pass velocities and brightness; tables of the entry"
plot:
  mode: scatter
  x_label: "Orbit phase (0 = main eclipse)"
  y_label: "Velocity minus average (km/s)"
  series:
    - label: "EPIC 246132219"
      color: "#C2410C"
      style: points
      points:
        - [0.7812, 26.7]
        - [0.8317, 19.7]
        - [0.034, -36.9]
        - [0.0552, -3.3]
        - [0.3009, -17.3]
        - [0.3221, -24.0]
        - [0.2802, -18.3]
        - [0.5748, 30.9]
        - [0.6099, 12.7]
        - [0.6312, 27.9]
        - [0.7923, 36.6]
        - [0.5794, 18.6]
        - [0.6421, 8.2]
        - [0.2505, -29.8]
        - [0.2717, -37.7]
        - [0.0623, -12.5]
        - [0.5266, -7.7]
        - [0.1414, 8.5]
        - [0.1627, -29.8]
        - [0.8676, 24.5]
        - [0.8939, -0.4]
    - label: "Orbit fitted to EPIC 246132219"
      color: "#C2410C"
      style: line
      points:
        - [0.0, -0.0]
        - [0.02, -3.13]
        - [0.04, -6.21]
        - [0.06, -9.2]
        - [0.08, -12.04]
        - [0.1, -14.69]
        - [0.12, -17.11]
        - [0.14, -19.25]
        - [0.16, -21.1]
        - [0.18, -22.61]
        - [0.2, -23.77]
        - [0.22, -24.55]
        - [0.24, -24.94]
        - [0.26, -24.94]
        - [0.28, -24.55]
        - [0.3, -23.77]
        - [0.32, -22.61]
        - [0.34, -21.1]
        - [0.36, -19.25]
        - [0.38, -17.11]
        - [0.4, -14.69]
        - [0.42, -12.04]
        - [0.44, -9.2]
        - [0.46, -6.21]
        - [0.48, -3.13]
        - [0.5, -0.0]
        - [0.52, 3.13]
        - [0.54, 6.21]
        - [0.56, 9.2]
        - [0.58, 12.04]
        - [0.6, 14.69]
        - [0.62, 17.11]
        - [0.64, 19.25]
        - [0.66, 21.1]
        - [0.68, 22.61]
        - [0.7, 23.77]
        - [0.72, 24.55]
        - [0.74, 24.94]
        - [0.76, 24.94]
        - [0.78, 24.55]
        - [0.8, 23.77]
        - [0.82, 22.61]
        - [0.84, 21.1]
        - [0.86, 19.25]
        - [0.88, 17.11]
        - [0.9, 14.69]
        - [0.92, 12.04]
        - [0.94, 9.2]
        - [0.96, 6.21]
        - [0.98, 3.13]
        - [1.0, 0.0]
    - label: "EPIC 249894540"
      color: "#2563EB"
      style: points
      points:
        - [0.6682, -10.3]
        - [0.3233, -10.6]
        - [0.3348, -7.1]
        - [0.367, 19.6]
        - [0.4859, 7.6]
        - [0.1907, 4.4]
        - [0.9025, 1.5]
        - [0.9141, -6.8]
        - [0.7368, 12.4]
        - [0.4727, 2.9]
        - [0.5227, 15.2]
        - [0.0146, -6.5]
        - [0.59, -0.5]
        - [0.3855, -2.3]
        - [0.2206, -2.1]
        - [0.2321, 1.2]
        - [0.7428, 10.8]
        - [0.8615, 1.2]
        - [0.889, 0.3]
        - [0.5287, -0.2]
        - [0.8273, 9.9]
        - [0.8548, -3.5]
    - label: "EPIC 247590385"
      color: "#15803D"
      style: points
      points:
        - [0.5783, 0.9]
        - [0.6098, 0.2]
        - [0.4502, -5.1]
        - [0.5568, -4.1]
        - [0.6111, -3.6]
        - [0.7404, -1.9]
        - [0.772, 2.7]
        - [0.6053, 1.9]
        - [0.0346, -0.5]
        - [0.0569, 2.2]
        - [0.7802, 4.7]
        - [0.8117, 6.7]
        - [0.0255, 0.1]
        - [0.11, 3.5]
evidence:
  - label: "Eclipses seen in ASAS-SN"
    value: "12 of 13 stars, each at more than 10 sigma"
  - label: "EPIC 249894540, swing in step with the eclipses"
    value: "1.2 ± 2.1 km/s (32 to 67 expected)"
  - label: "EPIC 249894540, eclipse depth"
    value: "2.6% in green, 4.6% in K2, 5.5% in TESS"
  - label: "EPIC 247590385, swing in step with the eclipses"
    value: "1.3 ± 1.7 km/s (48 to 90 expected)"
  - label: "EPIC 246132219, swing in step with the eclipses"
    value: "25.0 ± 3.5 km/s"
  - label: "EPIC 246132219, period from velocities alone"
    value: "3.4826 days (eclipses: 3.4824)"
  - label: "EPIC 246132219, companion"
    value: "0.19 to 0.25 solar masses, 0.24 solar radii"
---

## Findings

**The eclipses are real: ASAS-SN, a survey the entry did not use for its result, shows them in 12 of the 13 stars. New Gaia velocities add something the entry could not see. Two of the systems look like triple stars, and one star is orbited by a red dwarf.**

**1. Twelve stars confirmed.** We used the period and date of the entry and changed nothing. Each of the 12 fades in ASAS-SN at more than 10 sigma, over 9 to 39 eclipses per star. The exception is EPIC 224884865, which the entry already calls the least secure: 1.6 ± 0.6%, or 2.7 sigma.

**2. EPIC 246132219: period settled, companion is a red dwarf.** The entry saw no clear second eclipse and warned that the true period could be twice as long.

| Test with 21 Gaia velocities | Result |
|---|---|
| Swing at 3.4824 days, date fixed by the eclipses | 25.0 ± 3.5 km/s, chi-squared 38 (165 without a swing) |
| Same at twice the period | chi-squared 158 |
| Best period from the velocities alone | 3.4826 days |

So the period of the entry is right. For a star of 1.15 solar masses (Gaia), the companion has 0.19 to 0.25 solar masses. The eclipse depth gives a radius of 0.24 Suns. Both fit a small red dwarf, which explains why the second eclipse is almost missing.

**3. EPIC 249894540: probably a triple star.** Two results point the same way.

- **The bright star does not follow the eclipses.** Its 22 velocities swing by only 1.2 ± 2.1 km/s with the 6.41-day period. If it were one of the two eclipsing stars, we would expect about 32 to 67 km/s.
- **The eclipses are deeper in red light.**

| Eclipse | ASAS-SN green | K2 | TESS (reddest) |
|---|---|---|---|
| Main | 2.6 ± 0.3% | 4.6% | 5.5% |
| Second | 1.2 ± 0.3% | 3.0% | 4.1% |

No other star in the list shows this in both eclipses. It fits a pair of cool stars that eclipse each other next to a brighter, bluer star. Gaia sees a wobble in the position of the source (RUWE 4.3 in DR4, where 1 is normal), as expected for a close unseen neighbour. The known neighbours within 45 arcsec are at least 60 times fainter and cannot cause this.

**4. EPIC 247590385: probably also a triple star.** The bright star swings by 1.3 ± 1.7 km/s with the 2.35-day period. The eclipsing stars should swing by about 48 to 90 km/s. RUWE is 3.3. The eclipses are 13 to 15% deep, so the pair gives at least that share of the light.

**5. Other stars.**

| Star | Swing with the eclipses (km/s) | Note |
|---|---|---|
| EPIC 228835662 | 39.0 ± 0.9 | same as the Gaia orbit |
| EPIC 249399381 | 38.8 ± 1.6 | close to the Gaia orbit (36.4) |
| EPIC 249798872 | 57 ± 6 | extra scatter, two similar stars |
| EPIC 248660220 | 55 ± 9 | only 6 usable passes; Gaia sees both stars |
| EPIC 250109480 | 9 ± 4 | unclear, large extra scatter, RUWE 2.2 |
| EPIC 246110750 | 9 ± 6 | unclear, has a neighbour at 0.3 arcsec |
| EPIC 246127372 | 28 ± 12 | unclear |
| EPIC 224884865 | -9 ± 5 | follows its known 1,136-day orbit instead |

EPIC 211786195 has an oval orbit, which this simple test does not cover. EPIC 212759326 has no valid Gaia velocity.

## Controls

- **Other phases.** For the 12 stars, the ASAS-SN fading at other places in the orbit scatters by 0.2 to 0.7%, against depths of 3 to 19%.
- **Shuffled velocities.** Putting the velocities in random order gives a swing below 14.2 km/s in 95% of 500 trials for EPIC 246132219 (measured: 25), and below 3.8 and 3.1 km/s for the two triple candidates.
- **Known orbits.** The method finds the swing of the two stars with a single-star Gaia orbit.
- **ASAS-SN depths.** For the other stars the main eclipse in green is about as deep as in K2 or a little deeper. So the small depth of EPIC 249894540 is not a general fault.

## Limits

- The swings expected in parts 3 and 4 assume eclipsing stars of 0.7 to 0.8 solar masses with a partner of 0.3 or of equal mass.
- When two stars have similar light, their lines can blend and hide the motion. At these speeds Gaia should separate them, and EPIC 249798872 shows the large scatter that this causes. The two triple candidates do not.
- Gaia DR3 listed a velocity range of 103 km/s for EPIC 249894540, from 12 passes. The new DR4 values of 22 passes do not show it (scatter 8 km/s).
- We found no orbit of the third star. A slow motion is possible in EPIC 247590385 (chi-squared 54 for 13), but the data are too few.
- ZTF covers only a few eclipses. It confirms EPIC 246132219 and three others.

## Next steps

- Sharp images or spectra of EPIC 249894540 and EPIC 247590385, to find the light of the eclipsing pairs.
- Do not use the depths of these two for star sizes without a correction for the third star.
