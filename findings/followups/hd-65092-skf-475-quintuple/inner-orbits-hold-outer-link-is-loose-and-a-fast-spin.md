---
parent: hd-65092-skf-475-quintuple
id: inner-orbits-hold-outer-link-is-loose-and-a-fast-spin
title: "HD 65092: the inner orbits hold, star C is only loosely bound, and one star spins in 8.7 hours"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The 967-day orbit of C and the close pair B both hold. C moves at about 75% of the escape speed, not 40%, so it is only just bound. TESS shows a new 8.685-hour signal at A and B that fits a young red dwarf in pair B."
reproduce:
  command: cd findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/tap.py
      label: "Gaia archive query"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/red.py
      label: "Reads Gaia passes"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/joint74.py
      label: "Joint fit of positions and speeds"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/fitC.py
      label: "Orbit of C, ranges and controls"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/fitC.txt
      label: "Its output"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/outer.py
      label: "Motions against escape speeds"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/outer.txt
      label: "Its output"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/brq.py
      label: "Sample of bright stars"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/faint.py
      label: "Faint sources beside bright stars"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/faint.txt
      label: "Its output"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/spin.py
      label: "The 8.685-hour signal"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/spin.txt
      label: "Its output"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/tess.py
      label: "First look at periods and dips"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/small.py
      label: "Small sums"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/small.txt
      label: "Its output"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/p_A.csv
      label: "Plot: A and B"
    - path: findings/followups/hd-65092-skf-475-quintuple/code/inner-orbits-hold-outer-link-is-loose-and-a-fast-spin/p_C.csv
      label: "Plot: C"
  data_inputs: "Gaia DR4 single positions, speeds and catalogue rows; Gaia DR3 catalogue; TESS sectors 7, 8, 34, 35, 61, 62, 88 and 89"
plot:
  mode: scatter
  x_label: "Phase of the 8.685-hour period (sector 88)"
  y_label: "Light against the mean (ppm)"
  series:
    - label: "A and B"
      color: "#C2410C"
      style: points
      points:
        - [0.025, -356.8]
        - [0.075, -365.0]
        - [0.125, -308.3]
        - [0.175, -157.4]
        - [0.225, -27.6]
        - [0.275, 110.2]
        - [0.325, 273.6]
        - [0.375, 427.6]
        - [0.425, 275.6]
        - [0.475, 267.3]
        - [0.525, 260.1]
        - [0.575, 129.2]
        - [0.625, 101.0]
        - [0.675, -74.6]
        - [0.725, -96.6]
        - [0.775, -132.0]
        - [0.825, -109.2]
        - [0.875, -152.2]
        - [0.925, -312.3]
        - [0.975, -335.7]
    - label: "C (control)"
      color: "#2563EB"
      style: points
      points:
        - [0.025, -130.6]
        - [0.075, -54.5]
        - [0.125, -55.2]
        - [0.175, -118.8]
        - [0.225, -18.2]
        - [0.275, -112.5]
        - [0.325, 0.5]
        - [0.375, -52.7]
        - [0.425, -13.0]
        - [0.475, -66.2]
        - [0.525, -40.4]
        - [0.575, -7.7]
        - [0.625, 47.6]
        - [0.675, 46.8]
        - [0.725, -94.0]
        - [0.775, -2.5]
        - [0.825, -31.1]
        - [0.875, -35.5]
        - [0.925, -81.0]
        - [0.975, -49.3]
evidence:
  - label: "Orbit of C"
    value: "967.1 days (965.6 to 968.0), eccentricity 0.756 ± 0.010, companion 0.35 ± 0.01 Suns"
  - label: "C against A and B"
    value: "0.71 ± 0.11 km/s; escape speed 0.94 ± 0.02 km/s"
  - label: "Chance neighbours as close as C"
    value: "0.0001 to 0.0002 expected"
  - label: "New TESS signal"
    value: "8.685 hours at A and B in 6 of 8 sectors, up to 322 ppm; not seen at C"
  - label: "Faint source beside C"
    value: "background chance about 0.4%; a real star or a false detection"
---

## Findings

**The orbit of star C and the close pair B both hold. The link between C and the other stars is weaker than the entry says: C moves at about 75% of the escape speed, not 40%. TESS also shows a new signal of 8.685 hours at A and B. It fits a fast-spinning young red dwarf in pair B.**

**1. The orbit of C.** We fitted 89 Gaia position passes and 25 Gaia speeds together. For a dark companion, the size and tilt on the sky fix the speed swing.

| | Entry | Our joint fit |
|---|---|---|
| Period (days) | 966.3 | 967.1 (965.6 to 968.0) |
| Eccentricity | 0.754 | 0.756 ± 0.010 |
| Tilt (degrees) | 65.6 | 65.2 ± 0.4 |
| Speed swing from the size (km/s) | 7.15 | 7.21 (7.02 to 7.36) |
| Speed swing measured alone (km/s) | 7.59 ± 0.54 | 7.60 ± 0.59 |
| Mass of the companion Cb (Suns) | about 0.33 | 0.35 ± 0.01 |

The mass uses 1.39 ± 0.07 Suns for the bright star, from its colour and brightness. The two stars come within 0.56 au and go out to 4.0 au. The next closest approach is on about 11 March 2029 (5 to 16 March).

**2. Is C bound to A and B?** The entry gives a speed of 0.55 km/s against an escape speed of 1.4 km/s. We cannot reproduce either number.

| C against A and B together | Entry | Ours |
|---|---|---|
| Speed across the sky (km/s) | 0.55 | 0.71 ± 0.11 |
| Escape speed (km/s) | 1.4 | 0.94 ± 0.02 |
| Ratio | 0.39 | 0.75 (0.63 to 0.87) |

An escape speed of 1.4 km/s at 9,100 au needs about 10 Suns. The stars have about 4.6. We took the motion of B as the mean of its two stars, because A also moves around B. Against A alone, the speed is 0.74 km/s.

So C can be bound, but only just. Only 3% to 4% of random bound orbits show a ratio this high. The line-of-sight speeds agree: 24.70 ± 0.19 km/s for C with its orbit removed, and 24.82 ± 0.21 for A.

C is not a chance neighbour. Within 5 degrees, only 6 to 17 stars share the distance and motion of A. By chance we expect 0.0001 to 0.0002 of them this close. C was very likely born with A and B. It may be a loose member, or it may be drifting away.

**3. Pair B.** Gaia DR4 lists two solutions for the two stars of B. They move past each other at 8.3 and 7.7 mas per year, which is about 6.3 km/s. At 29 au they need at least 0.64 Suns together to stay bound. Two such red dwarfs have about 1.05. So B is a bound pair. If we see it face-on, its orbit takes roughly 220 years. B is also bound to A (ratio 0.52).

**4. A new signal of 8.685 hours.** TESS sees A and B as one star. C is 55″ away and can be measured apart. We measured the same period in all eight sectors.

| Sector (year) | At A and B (ppm) | At C (ppm) | 99% level of other periods at A and B (ppm) |
|---|---|---|---|
| 7, 8 (2019) | 16, 8 | 11, 35 | 70, 84 |
| 34, 35 (2021) | 112, 122 | 24, 66 | 51, 57 |
| 61, 62 (2023) | 155, 138 | 7, 11 | 61, 49 |
| 88, 89 (2025) | 322, 263 | 35, 33 | 64, 60 |

The wave is clear in six sectors and grows with time. Half the period (4.34 hours) also shows in 2023 and 2025. A changing wave with a half period is typical of dark spots on a spinning star.

Star A is a poor candidate. It would need to spin at 245 km/s, but Gaia measures a line width of only 39 km/s, so we would have to see A almost exactly from its pole (9 degrees). Each red dwarf of B gives about 1.1% of the light. A wave of 3% on one of them is enough, and that is normal for a young red dwarf.

This supports the young age in the entry. Each star of B is also about 0.5 to 1.1 mag brighter than an ordinary red dwarf of the same colour, as expected for a young one.

**5. A sixth star?** The entry notes a faint source (G 15.2) 0.93″ from C. We looked at 464 stars as bright as C. Eleven of them have a source this faint within 1.5″, while about 1.6 are expected from the background. So it is unlikely to be a background star (0.4%). It is either a real companion or a false detection. Some of the eleven have parallaxes that look wrong, so bad detections do happen. Gaia saw this one in only 6 periods.

This matters for point 2. A real star of about 0.45 Suns at 155 au would move C by up to about 0.7 km/s. That could account for all of the speed of C.

## Controls

- **Shuffled speeds.** We shuffled the 25 speeds of C between the dates 180 times. None gave a swing of 7 km/s.
- **Direction.** The opposite direction of the orbit fits the speeds far worse (chi-squared 720 against 46).
- **C as a control for the TESS signal.** C shows no wave above its noise level at 8.68 hours in any sector.
- **All periods together.** With all sectors added, 8.6846 hours is the strongest period at A and B, five times stronger than the next one. The next one is its half period.

## Tests that did not work

- **TESS spin of C and of A.** We found no steady period for either.
- **Dips.** We found no dip of 1% or more in sectors 7, 34, 61 and 88. A dip on a star of B would be too weak to see.

## Limits

- TESS cannot separate A from B, which are 5.3″ apart. That B carries the signal follows from the arguments above, not from an image.
- The speeds of C scatter more than their errors (chi-squared 46 for 25 speeds, with 0.3 km/s added). The error of the measured swing may be about 0.8 instead of 0.6 km/s.
- The parallaxes of C and A differ by 0.020 ± 0.012 mas. This would put C 0.5 pc deeper, but it is only 1.7 sigma.
- The colour of B is uncertain because A is so close (2.08 in Gaia DR3 and 2.26 in DR4).
- The script in the entry only checks its own typed-in numbers. It does not redo the analysis.

## Next steps

- One sharp image of C would show whether the faint source is real. It would settle both the sixth star and the motion of C.
- A sharp image of B would show the 0.17″ pair directly.
- Light curves from the ground that separate B from A could confirm the 8.685-hour spin.
