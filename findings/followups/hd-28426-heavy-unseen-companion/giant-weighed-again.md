---
parent: hd-28426-heavy-unseen-companion
id: giant-weighed-again
title: "The companion has 1.76 suns, and a better mass for the giant raises its lower limit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own orbit gives the same companion as the entry. We weighed the giant again with four TESS sectors: 1.34 +- 0.10 suns. The companion then has 1.76 suns, and at least 1.55 at 3 sigma (1.41 in the entry). One white dwarf is excluded."
reproduce:
  command: cd findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again && bash fetch.sh && bash run_h28.sh
  files:
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/jf.py
      label: "Joint orbit of positions and speeds"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/grif.py
      label: "Orbit with the speeds of Griffin; helper"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/plant2.py
      label: "Known companions planted in real Gaia data"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/plant2.txt
      label: "Its output"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/run_h28.sh
      label: "Runs every test"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/grif.txt
      label: "Output of grif.py"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/seis.py
      label: "Vibration of the giant"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/seis.txt
      label: "Its output"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/seis28.py
      label: "Noise tests and mass of the giant"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/seis28.txt
      label: "Its output"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/final28.py
      label: "Mass with every error"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/final28.txt
      label: "Its output"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/points_best.csv
      label: "Points of the plot"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/points_lo.csv
      label: "Points of the plot"
    - path: findings/followups/hd-28426-heavy-unseen-companion/code/giant-weighed-again/points_hi.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds and source table; Griffin (2006) orbit from SB9; TESS QLP from MAST; 2MASS"
plot:
  mode: scatter
  x_label: "Mass of the giant (suns)"
  y_label: "Mass of the companion (suns)"
  series:
    - label: "This work, best"
      color: "#2ecc71"
      style: line
      points:
        - [1.05, 1.57]
        - [1.15, 1.64]
        - [1.25, 1.7]
        - [1.35, 1.76]
        - [1.45, 1.82]
        - [1.55, 1.88]
    - label: "3 sigma low"
      color: "#54a0ff"
      style: line
      points:
        - [1.05, 1.49]
        - [1.15, 1.55]
        - [1.25, 1.61]
        - [1.35, 1.67]
        - [1.45, 1.73]
        - [1.55, 1.78]
    - label: "3 sigma high"
      color: "#54a0ff"
      style: line
      points:
        - [1.05, 1.66]
        - [1.15, 1.73]
        - [1.25, 1.8]
        - [1.35, 1.86]
        - [1.45, 1.92]
        - [1.55, 1.98]
    - label: "Entry"
      color: "#ff9f43"
      style: points
      points:
        - [1.44, 1.78]
    - label: "Result of this work"
      color: "#e84393"
      style: points
      points:
        - [1.34, 1.76]
evidence:
  - label: "Companion"
    value: "1.76 (1.69 to 1.83) suns, error of the giant included; entry 1.78"
  - label: "Lower limit at 3 sigma"
    value: "1.55 suns; entry 1.41"
  - label: "Giant"
    value: "1.34 +- 0.10 suns from vibrations at 32.7 +- 0.8 microhertz; entry 1.44 +- 0.19"
  - label: "Vibration noise test"
    value: "0 of 200 fake light curves look as strong"
  - label: "Planted companions of 1.38 suns"
    value: "Found as 1.37; highest 1.41 in 9 stars"
  - label: "Kind of companion"
    value: "Neutron star fits best; a close pair is about 2 sigma worse"
---

The entry says that the giant star HD 28426 has an unseen companion of 1.78 suns. Its main weak point is the mass of the giant (1.44 +- 0.19 suns). We fitted the orbit with our own code and weighed the giant again with TESS.

## Findings

**The orbit is real, and the mass agrees.** We fitted the Gaia positions, the Gaia speeds, and the old orbit of Griffin (2006) together:

| Giant | Companion, this work | Companion, entry |
|---|---|---|
| 1.44 suns | 1.81 (1.78 to 1.85) suns | 1.78 (1.66 to 1.89) suns |

The range in our column covers only the orbit. We get a period of 4115 days (entry 4072), a tilt of 66.5 degrees (entry 67.8) and a speed of 10.3 km/s.

**The giant can be weighed better.** Giants vibrate, and heavier or smaller ones vibrate faster. The entry uses one published value, 33.4 +- 2.3 microhertz. We measured all four TESS sectors ourselves (5, 31, 32 and 98) and get 32.7 +- 0.8. With the Gaia distance (451 pc) and the K brightness the giant has a radius of 11.8 suns and a mass of **1.34 +- 0.10 suns**.

**The companion has 1.76 (1.69 to 1.83) suns.** This includes the error of the giant. The lower limit goes up:

| Companion | Entry | This work |
|---|---|---|
| Limit at 3 sigma | 1.41 suns | 1.55 suns |
| Chance to be above 1.5 suns | 98.9% | 99.99% |

So one white dwarf (at most about 1.4 suns) is excluded with more room than before.

**What can it be?** We compared the light that each kind of companion would give:

| Companion | Share of the light | Motion of the light / motion of the giant | chi2, compared with dark |
|---|---|---|---|
| Neutron star | 0 | 1.00 | 0 |
| Two equal stars | 0.02 | 0.97 | about +5 |
| One normal star | 0.16 | 0.73 | excluded |

A neutron star fits best. A close pair of two small stars is a bit worse (about 2 sigma), so we cannot exclude it. In this case the pair weighs about 1.9 suns together. A white dwarf with a small red star also works: it gives only 0.3% of the light.

## How we did it

- We used 112 Gaia passes and 45 Gaia speeds. The entry used 127 and 40, because the quality cuts are different.
- We did not have the 13 single speeds of Griffin. We used the orbit numbers that Griffin published (period, time, shape, angle and speed) with their errors, as five extra data points.
- The parallax has the correction from the Gaia main table (0.064 mas). With the raw parallax the companion has 1.88 suns, and the fit is worse by 3.8.
- For the giant we use the standard relation between frequency, radius and mass. We added a 5% error for this relation.

## Controls

- **Fake light curves without vibration.** None of 200 gave a signal as strong as the real one (gain 17; the highest fake gives 9).
- **Fake vibrations.** We planted them at four frequencies, 60 times each:

| Planted (microhertz) | Found |
|---|---|
| 27 | 27.2 (26.3 to 28.3) |
| 33 | 32.8 (32.0 to 34.2) |
| 40 | 40.2 (38.9 to 41.1) |
| 50 | 49.8 (48.5 to 51.5) |

- **Planted companions.** We added orbits to the real Gaia data of 9 quiet neighbour stars. A companion of 1.38 suns was found as 1.37 (highest 1.41), never as heavy as the real one. A companion of 1.81 suns was found as 1.83 (1.78 to 1.85).
- **Gaia alone.** Without Griffin the companion has 1.88 (1.82 to 1.95) suns. This is a little higher, because Gaia saw only about half of the orbit.

## Limits

- Nine neighbour stars are few, because the star is bright.
- Our orbit is less exact than the one in the entry, because we used only the summary of the old speeds. The two periods differ by 43 days. Griffin's own error is 61 days.
- The relation for the mass of giants is itself uncertain by a few percent. If the giant had only 1.05 suns, the companion would still have 1.57 suns.
- The light of the pairs comes from tables of normal stars and is good to about 30%.

## Next steps

- Use 1.34 +- 0.10 suns for the giant and 1.76 suns for the companion.
- Look for a pair in the infrared: two small stars give several percent of the light there.
