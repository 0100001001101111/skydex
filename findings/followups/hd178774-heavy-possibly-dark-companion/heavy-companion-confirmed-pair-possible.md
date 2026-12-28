---
parent: hd178774-heavy-possibly-dark-companion
id: heavy-companion-confirmed-pair-possible
title: "The heavy companion is confirmed, one normal star does not fit, a close pair does"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own orbit gives a companion of 2.71 suns for a star of 4.3 suns, as in the entry (2.65). One normal star of this mass would be too bright. A close pair of 1.4-sun stars fits as well as a dark object. Our limit on its light is weaker: about 7%."
reproduce:
  command: cd findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible && bash fetch.sh && bash run_h17.sh
  files:
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/jf.py
      label: "Joint orbit of positions and speeds"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/grif.py
      label: "Orbit with the speeds of Griffin; helper"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/plant2.py
      label: "Known companions planted in real Gaia data"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/plant2.txt
      label: "Its output"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/run_h17.sh
      label: "Runs every test"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/light17.py
      label: "Companion mass for different choices"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/light17.txt
      label: "Its output"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/star17.py
      label: "Test of a normal star as the companion"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/star17.txt
      label: "Its output"
    - path: findings/followups/hd178774-heavy-possibly-dark-companion/code/heavy-companion-confirmed-pair-possible/points_l17.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds, source table and mass table"
plot:
  mode: scatter
  x_label: "Motion of the light / motion of the star (1 = dark companion)"
  y_label: "chi2 above the best fit"
  series:
    - label: "This work, star of 4.3 suns"
      color: "#2ecc71"
      style: line
      points:
        - [0.7, 18.7]
        - [0.75, 10.3]
        - [0.8, 4.9]
        - [0.85, 1.7]
        - [0.9, 0.2]
        - [0.95, 0.0]
        - [1.0, 0.8]
        - [1.05, 2.3]
        - [1.1, 4.4]
    - label: "95% limit"
      color: "#8395a7"
      style: line
      points:
        - [0.7, 2.7]
        - [1.1, 2.7]
evidence:
  - label: "Companion if dark"
    value: "2.71 (2.63 to 2.79) suns for a star of 4.3 suns; entry 2.65"
  - label: "With the star mass from Gaia (4.9)"
    value: "About 2.9 suns"
  - label: "One normal star"
    value: "Worse by 82 or more in chi2, unless it is 0.5 mag too faint"
  - label: "Light of the companion"
    value: "Up to about 7% at 95%; entry 4.6%"
  - label: "Planted companions of 2.35 suns"
    value: "Found as 2.34; never as heavy as the real one (15 stars)"
---

The entry says that the hot star HD 178774 has a companion of about 2.6 suns that gives little or no light. We tested this with our own orbit code, with planted companions, and with a test for normal stars.

## Findings

**The orbit is real, and the masses agree.** For a star of 4.3 suns and a dark companion:

| | This work | Entry |
|---|---|---|
| Period (days) | 1248 | 1244.5 +- 4.8 |
| Tilt (degrees) | 104.9 | 104.3 +- 0.5 |
| Speed (km/s) | 14.2 | 13.9 +- 0.9 |
| Companion (suns) | 2.71 (2.63 to 2.79) | 2.65 (2.49 to 2.83) |

**The mass of the bright star matters most.** The entry uses 4.3 suns. The Gaia mass table has 4.9.

| Bright star | Companion if dark |
|---|---|
| 3.5 suns | 2.42 (2.34 to 2.50) |
| 3.9 suns | 2.56 (2.49 to 2.64) |
| 4.3 suns | 2.71 (2.63 to 2.79) |
| 4.8 suns | 2.88 (2.79 to 2.96) |
| 5.2 suns | 3.01 (2.92 to 3.10) |

So with the Gaia value the companion has about 2.9 suns. This would be in the "mass gap" between neutron stars and black holes, if it were one dark object. The entry does not claim this.

**Our limit on its light is weaker.** The entry allows at most 4.6% of the light. If the companion shines, the light moves less than the bright star does:

| Motion of the light / motion of the star | Companion | chi2 above the best |
|---|---|---|
| 1.00 (dark) | 2.71 suns | 0.8 |
| 0.95 | 2.88 suns | 0.0 |
| 0.90 | 3.07 suns | 0.2 |
| 0.85 | 3.29 suns | 1.7 |
| 0.80 | 3.54 suns | 4.9 |
| 0.75 | 3.83 suns | 10.3 |

In our fit values down to about 0.83 are allowed at 95%. That is a companion with about 7% of the light.

**One normal star does not fit.** A normal star of the needed mass is too bright. We looked for cases where the mass from the orbit and the light of a normal star agree. We tried five masses for the bright star and three amounts of dust. Every such case is worse than a dark companion by at least 82 in chi2, or there is no solution at all.

There is one way out. If the companion is 0.5 mag fainter than normal and the bright star has only 3.5 to 3.9 suns, some cases fit as well as a dark companion (chi2 from 0.6 better to 0.9 worse). The companion would then have 2.7 to 3.0 suns and 4 to 7% of the light. Our table of normal stars is good to about 0.3 mag, so this is unlikely but not impossible. The entry also leaves a small opening for a normal star.

**What is left.** A pair of two normal stars of about 1.4 suns each would give only 1 to 2% of the light. It fits as well as a dark object. We think that this is the simplest answer, because such triple stars are common.

## How we did it

- We used 48 Gaia passes and 39 speeds. The entry used 70 and 38. Our cuts are stricter for this bright star.
- We added noise until the fit was normal: 0.033 mas and 2.9 km/s. The star turns fast and its lines are wide, so its speeds are poor.
- We used the parallax with the correction from the Gaia main table. With the raw value the companion has 2.81 suns.

## Controls

We added orbits with a known companion to the real Gaia data of 15 quiet neighbour stars of the same brightness:

| Planted | Found |
|---|---|
| 2.35 suns | 2.34 (2.31 to 2.36), highest 2.39 |
| 2.71 suns | 2.69 (2.67 to 2.73) |

A companion of 2.35 suns, about the heaviest known neutron star, was never weighed as heavy as the real one. This is true only for a bright star of 4.3 suns.

## Limits

- We did not measure the mass of the bright star again. It is the largest error.
- The light limit depends on the noise that we add to the speeds.
- We did not repeat the tests of the spectra and of the ultraviolet light.

## Next steps

- Measure the mass of the bright star with a good spectrum. It decides if the companion is near 2.4 or near 3 suns.
- Look for a pair of 1.4-sun stars in the infrared, where the entry expects about 4% of the light.
