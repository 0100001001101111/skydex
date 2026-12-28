---
parent: gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple
id: closer-star-lighter-companion
title: "The mass-gap companion drops to about 2 suns with the corrected distance"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry gives the first star a dark companion of 2.9 to 3.6 suns. We get the same with the raw Gaia parallax. But Gaia parallaxes need a known correction. With it the star is closer and the companion has about 2.0 suns: no longer a likely mass-gap black hole."
reproduce:
  command: cd findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion && bash fetch.sh && bash run_gap.sh
  files:
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/lcq.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/run_gap.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/jf.py
      label: "Joint orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/gap.py
      label: "Orbit with different data choices"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/gap.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/mass.py
      label: "Companion mass with and without the correction"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/plantgap.py
      label: "Known companions planted in real Gaia data"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/plantgap.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/mc.py
      label: "Parallax offset from the Magellanic Clouds"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/mc.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/zpfit.py
      label: "Parallax offset from six other binaries"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/zpfit.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/seis.py
      label: "Helper: oscillations"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/seisctl.py
      label: "Mass of the giant and noise test"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/seisctl.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/points_mass_raw.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-lower-mass-gap-bh-candidate-and-eclipsing-triple/code/closer-star-lighter-companion/points_mass_corr.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds and source table; TESS QLP from MAST; 2MASS"
plot:
  mode: scatter
  x_label: "Mass of the companion (suns, giant of 1.44 suns)"
  y_label: "chi2 above the best fit"
  series:
    - label: "Raw parallax"
      color: "#ff9f43"
      style: line
      points:
        - [1.7, 35.01]
        - [1.8, 23.99]
        - [1.9, 16.05]
        - [2.0, 10.47]
        - [2.1, 6.63]
        - [2.2, 4.02]
        - [2.3, 2.29]
        - [2.4, 1.16]
        - [2.5, 0.47]
        - [2.6, 0.11]
        - [2.7, 0.0]
        - [2.8, 0.09]
        - [2.9, 0.34]
        - [3.0, 0.71]
        - [3.1, 1.19]
        - [3.2, 1.76]
        - [3.3, 2.4]
        - [3.4, 3.1]
        - [3.5, 3.85]
        - [3.6, 4.64]
        - [3.7, 5.46]
        - [3.8, 6.31]
        - [3.9, 7.18]
        - [4.0, 8.08]
        - [4.4, 11.76]
        - [5.0, 17.4]
    - label: "Corrected parallax"
      color: "#2ecc71"
      style: line
      points:
        - [1.5, 25.89]
        - [1.6, 14.81]
        - [1.7, 7.52]
        - [1.8, 3.1]
        - [1.9, 0.81]
        - [2.0, 0.02]
        - [2.1, 0.26]
        - [2.2, 1.16]
        - [2.3, 2.49]
        - [2.4, 4.09]
        - [2.5, 5.86]
        - [2.6, 7.74]
        - [2.7, 9.7]
        - [2.8, 11.69]
        - [2.9, 13.7]
        - [3.0, 15.73]
        - [3.1, 17.75]
        - [3.2, 19.77]
        - [3.3, 21.77]
        - [3.4, 23.75]
        - [3.5, 25.71]
        - [3.6, 27.65]
        - [3.7, 29.56]
        - [3.8, 31.44]
        - [3.9, 33.3]
        - [4.0, 35.13]
    - label: "Value in the entry"
      color: "#e84393"
      style: points
      points:
        - [2.91, 0]
evidence:
  - label: "Companion with the raw parallax"
    value: "2.78 (2.48 to 3.16) suns, same as the entry (2.91)"
  - label: "Companion with the corrected parallax"
    value: "2.05 (1.91 to 2.23) suns, same giant mass of 1.44 suns"
  - label: "Chance of more than 2.5 suns"
    value: "83% raw, 1% corrected"
  - label: "Check of the correction"
    value: "763 Magellanic Cloud stars of the same brightness give 0.062 mas; Gaia gives 0.065"
  - label: "Mass of the giant from TESS"
    value: "About 1.3 suns, so the heavy case of the entry (2.45) does not fit"
  - label: "Planted companions of 2.0 suns"
    value: "Weighed as 2.08 with the correction and as 2.95 without it"
---

The entry describes three binaries. We tested the first and most important one, Gaia DR4 5388401961667825408. The entry says that this giant star has a dark companion of 2.9 suns, or 3.6 suns if the giant is heavier. This would be a black hole in the "mass gap" between neutron stars and black holes.

## Findings

**The orbit is real, and we get the same numbers with the same input.** We fitted the Gaia positions and speeds with our own code. With the raw Gaia parallax:

| Giant | Companion, this work | Companion, entry |
|---|---|---|
| 1.44 suns | 2.78 (2.48 to 3.16) suns | 2.91 (2.52 to 3.44) suns |
| 2.45 suns | 3.49 (3.14 to 3.92) suns | 3.61 (3.18 to 4.18) suns |

**But the raw parallax puts the star too far away.** Gaia parallaxes are a little too small. The Gaia team gives a correction for each star in its main table (`tentative_parallax_bias`). For this star it is 0.061 mas, or 15% of the parallax. The distance in the entry, 2,459 pc, is what we get without it. With the correction the star is at 2,170 pc.

**A closer star needs a lighter companion.** The speeds fix the true size of the orbit for each period, and the sky motion gives the size as seen. A closer star needs a smaller orbit, so a shorter period (3,255 instead of 3,723 days) and less mass:

| Giant | Companion, corrected | Chance above 2.5 suns | Chance above 3 suns |
|---|---|---|---|
| 1.30 suns | 1.96 (1.82 to 2.13) suns | 1% | 0% |
| 1.44 suns | 2.05 (1.91 to 2.23) suns | 1% | 0% |
| 2.45 suns | 2.64 (2.47 to 2.84) suns | 78% | 5% |

**The giant is probably light.** TESS shows weak oscillations at 37 microhertz. With the corrected distance this gives a giant of about 1.3 suns. A giant of 2.45 suns should oscillate near 70 microhertz, and we see nothing there. So the last row of the table does not fit.

The companion then has about 2.0 suns. This is still too heavy for one white dwarf. A neutron star, a pair of white dwarfs, or a white dwarf with a small star are the likely choices. A black hole is not needed.

## Is the correction right?

We checked it with stars whose distance is known without Gaia. We picked members of the Magellanic Clouds by their speed and motion, not by their parallax:

| Stars | Number | Offset we measure (mas) | Correction from Gaia (mas) |
|---|---|---|---|
| Large Cloud, G 12 to 13 | 763 | 0.062 | 0.065 |
| the same, red stars only | 626 | 0.062 | 0.065 |
| Small Cloud, G 12 to 13 | 250 | 0.060 | 0.063 |

The offset is real, and it has the size that Gaia gives.

## How we did it

- We fitted 162 Gaia passes and 79 speeds together. The companion gives no light in this model, as in the entry.
- Extra noise is added until the fit has a normal chi2 (0.015 mas and 0.20 km/s).
- For the ranges we moved the companion mass in small steps and fitted all other numbers again.

## Controls

- **Planted companions.** We added orbits with a known companion to the real Gaia data of 16 quiet neighbour stars, three times each. A companion of 2.02 suns was weighed as 2.08 (1.93 to 2.18) with the correction, and as 2.95 without it. None of these 48 cases reached 2.9 suns with the correction. A companion of 2.9 suns was never weighed as 2.05 or lighter.
- **Other data choices.** Using other speed errors, or no extra noise, gives 2.01 to 2.06 suns.
- **Oscillations.** In 200 fake light curves without oscillations none gave such a strong signal. Fake oscillations at 70 microhertz were never found near 37.

## Limits

- **The result needs a dark companion.** If the companion gives light, the light moves less and the mass goes up. If the light moves only 0.9 times as far as the giant, the companion has 2.45 suns. The chi2 is then lower by 2, so this is possible. The light would come from a star, not from a single black hole.
- In six other binaries with dark companions, the orbits alone prefer a smaller offset, 0.015 +- 0.016 mas. A few percent less motion of the light would explain this, for example weak light from the companions. The Magellanic Cloud test is much more exact and does not need this assumption.
- The oscillations are weak (seven sectors, faint star). The frequency is good to about 2 to 3 microhertz, so the giant's mass is good to about 0.15 suns.
- We did not test the other two binaries of the entry.

## Next steps

- Use the corrected parallax in the entry, and remove the black-hole label or give it a low chance.
- Take one spectrum with high resolution. It gives the mass of the giant and shows if the companion is a pair with a small star.
