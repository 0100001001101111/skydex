---
parent: gaia-dr4-high-mass-function-ellipsoidal-giants
id: ultraviolet-light-rules-out-one-normal-star
title: "Ultraviolet light rules out a single normal star in two of the four systems"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "All four orbits hold in our own test, and no star shows an eclipse. A single normal companion would be 0.9 to 4.5 mag too bright in the ultraviolet in two systems, and almost surely too bright in a third. What is left is a compact object or a close pair of small stars."
reproduce:
  command: cd findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star && bash fetch.sh && bash fetch_uv.sh && bash run_four.sh
  files:
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/ep.py
      label: "Gaia brightness of each visit"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/orbit.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/lcget.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/ktic.py
      label: "TIC numbers and K brightness"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/ztf.sh
      label: "ZTF light curves"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/candidates_summary.csv
      label: "Periods and speeds to compare with"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/rvtest.py
      label: "Orbits from the speeds alone"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/rvtest.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/setup.py
      label: "Joins speeds and double wave"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/setup.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/mk.py
      label: "K brightness and temperatures"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/fold.py
      label: "Folds Gaia brightness on the orbit"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/dip.py
      label: "Dip search without a star model"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/model.py
      label: "Two-star light-curve model"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/model_np.py
      label: "Plain version of the model"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/lcfit.py
      label: "Helper for the fits"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/extra.py
      label: "Adds ZTF and TESS"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/con.py
      label: "Model with both stars"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/cmp.py
      label: "Compact object against normal star"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/plant.py
      label: "Planted compact objects and stars"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/run_four.sh
      label: "Runs every fit"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/fetch_uv.sh
      label: "Fetches the ultraviolet data"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/galex.py
      label: "GALEX brightness"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/g4x_nuv.csv
      label: "GALEX brightness of the stars"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/dw_nuv.csv
      label: "Normal dwarfs with GALEX brightness"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/dh_nuv.csv
      label: "Hotter normal dwarfs"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/uv.py
      label: "Ultraviolet test"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/uv.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/points_uv.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/dip_four.txt
      label: "Output of the dip search"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/compare_four.txt
      label: "Normal star against compact object in the light curve"
    - path: findings/followups/gaia-dr4-high-mass-function-ellipsoidal-giants/code/ultraviolet-light-rules-out-one-normal-star/plant_four.txt
      label: "Output of the planted tests"
  data_inputs: "Gaia DR4 visit speeds and brightness; GALEX from MAST; ZTF DR24; Gaia DR3 dwarfs"
plot:
  mode: scatter
  x_label: "Mass of a normal companion star (suns)"
  y_label: "Too bright in NUV by (mag, above 0 = brighter than seen)"
  series:
    - label: "5679054763795183616"
      color: "#3aa0ff"
      style: line
      points:
        - [1.0, -3.92]
        - [1.05, -3.31]
        - [1.1, -2.75]
        - [1.15, -2.22]
        - [1.2, -1.75]
        - [1.25, -1.38]
        - [1.3, -1.04]
        - [1.35, -0.73]
        - [1.4, -0.43]
        - [1.45, -0.15]
        - [1.5, 0.09]
        - [1.55, 0.39]
        - [1.6, 0.67]
        - [1.65, 0.86]
        - [1.7, 1.03]
        - [1.75, 1.2]
        - [1.8, 1.44]
        - [1.85, 1.65]
        - [1.9, 1.82]
        - [1.95, 1.98]
        - [2.0, 2.12]
        - [2.05, 2.23]
        - [2.1, 2.33]
        - [2.15, 2.43]
    - label: "549479634609573248"
      color: "#2ecc71"
      style: line
      points:
        - [1.0, -2.4]
        - [1.05, -1.79]
        - [1.1, -1.23]
        - [1.15, -0.7]
        - [1.2, -0.23]
        - [1.25, 0.14]
        - [1.3, 0.48]
        - [1.35, 0.79]
        - [1.4, 1.09]
        - [1.45, 1.37]
        - [1.5, 1.61]
        - [1.55, 1.91]
        - [1.6, 2.19]
        - [1.65, 2.38]
        - [1.7, 2.55]
        - [1.75, 2.72]
        - [1.8, 2.96]
        - [1.85, 3.18]
        - [1.9, 3.35]
        - [1.95, 3.5]
        - [2.0, 3.65]
        - [2.05, 3.75]
        - [2.1, 3.85]
        - [2.15, 3.95]
    - label: "4454395141998171008"
      color: "#ff9f43"
      style: line
      points:
        - [1.0, -1.7]
        - [1.05, -1.09]
        - [1.1, -0.53]
        - [1.15, -0.0]
        - [1.2, 0.47]
        - [1.25, 0.84]
        - [1.3, 1.18]
        - [1.35, 1.49]
        - [1.4, 1.79]
        - [1.45, 2.07]
        - [1.5, 2.31]
        - [1.55, 2.61]
        - [1.6, 2.89]
        - [1.65, 3.08]
        - [1.7, 3.25]
        - [1.75, 3.42]
        - [1.8, 3.66]
        - [1.85, 3.88]
        - [1.9, 4.05]
        - [1.95, 4.2]
        - [2.0, 4.35]
        - [2.05, 4.45]
        - [2.1, 4.55]
        - [2.15, 4.65]
    - label: "Smallest mass the orbit allows"
      color: "#e84393"
      style: points
      points:
        - [1.67, 0.9]
        - [1.46, 1.4]
        - [1.14, -0.1]
    - label: "As bright as seen"
      color: "#888888"
      style: line
      points:
        - [1.0, 0]
        - [2.15, 0]
evidence:
  - label: "Orbits"
    value: "All four confirmed from the speeds alone; 0 of 400 shuffles as good"
  - label: "Eclipse of the companion"
    value: "None seen; Gaia G dips -6 +- 12, 9 +- 23, -6 +- 12, -13 +- 6 mmag"
  - label: "Single normal star, 5679054763795183616"
    value: "Ruled out: at least 0.9 mag too bright in NUV"
  - label: "Single normal star, 549479634609573248"
    value: "Ruled out: at least 1.4 mag too bright in NUV"
  - label: "Single normal star, 4454395141998171008"
    value: "Very unlikely: only an edge-on, very light giant would allow it"
  - label: "488102451707284608"
    value: "Open: no ultraviolet match"
---

The entry lists four giant stars with heavy unseen companions of about 2 suns. It leaves open what the companions are: compact objects, or normal stars, for example a close pair. We checked the orbits, looked for eclipses, and tested the companions in ultraviolet light.

## Findings

**The orbits are real.** We used only the Gaia speeds and our own code:

| Star | Speeds | Period (days) | Swing K (km/s) | Mass function, ours / entry |
|---|---|---|---|---|
| 5679054763795183616 | 58 | 53.071 | 61.3 +- 0.5 | 1.27 / 1.27 |
| 549479634609573248 | 61 | 41.191 | 63.0 +- 1.0 | 1.07 / 1.08 |
| 4454395141998171008 | 31 | 10.089 | 90.2 +- 2.4 | 0.77 / 0.78 |
| 488102451707284608 | 77 | 48.618 | 61.3 +- 1.0 | 1.16 / 1.16 |

None of 400 shuffled cases was as good, for any star.

**No companion is eclipsed.** We looked for a dip when the giant is in front. In other entries, this dip showed that a "dark" companion shines. Here Gaia G gives -6 +- 12, 9 +- 23, -6 +- 12 and -13 +- 6 mmag. This does not prove that the companions are dark, because a tilted orbit hides nothing.

**One normal star would be too bright in the ultraviolet.** A normal star this heavy is hot and bright in the ultraviolet, and the cool giant is not. GALEX saw three of the four stars. We compared the total light seen with the light of the companion alone, if it were a normal star:

| Star | NUV seen (mag) | Smallest companion mass | Too bright by, smallest mass | Too bright by, mass from the light curve |
|---|---|---|---|---|
| 5679054763795183616 | 19.63 +- 0.09 | 1.67 suns | 0.9 to 1.7 mag | 2.1 to 2.9 mag (2.0 suns) |
| 549479634609573248 | 22.09 +- 0.28 | 1.46 suns | 1.4 to 1.9 mag | 2.2 to 2.6 mag (1.6 suns) |
| 4454395141998171008 | 19.81 +- 0.09 | 1.14 suns | -0.1 to 0.8 mag | 1.8 to 2.7 mag (1.4 suns) |

The smallest mass assumes an exactly edge-on orbit and a giant of only 0.25 suns. The two numbers in each cell use more and less dust. For the first two stars, a single normal star does not work even in this extreme case. For the third star it works only in the extreme case, and an edge-on orbit should show an eclipse. The entry already found this for the third star. Our test adds the first two.

**What is left.** Two explanations fit all of this:

- a compact object, or
- a close pair of small normal stars. Two stars of half the mass are much fainter in the ultraviolet, and GALEX would not notice them.

488102451707284608 has no GALEX match, so there one normal star is still possible.

**The brightness curve alone cannot decide.** A model with a normal companion star fits the Gaia curves about as well as a compact object, or better: chi2 685 against 713, 265 against 263, 152 against 156, and 562 against 569. For the first star the difference of 28 is larger than in our planted tests with a compact object (-10 and 1). A planted normal star gave 20. So some extra light may be present in the first system. This would fit a close pair, but it is only a hint.

## How we did it

- Eclipse search: a smooth wave plus a narrow triangle at the chosen phase.
- Light of normal stars: we measured NUV minus G for 2,029 nearby dwarfs with GALEX and Gaia, and used a standard table for mass, brightness and colour.
- Dust: once from the dust map value in GALEX, and once from the Gaia value, which is larger. More dust makes our test weaker, so the lower numbers in the table are the careful ones.
- Distances are from Gaia DR4 with its tentative correction.

## Controls

- The scatter of normal dwarfs around our colour relation is 0.27 mag. The result for the first star in the extreme case (0.9 mag) is more than three times this value.
- We did not remove the ultraviolet light of the giant. Doing this would make the limits stronger.

## Limits

- The third star depends on the tilt and on the mass of the giant.
- A star that lost or gained mass may not follow the standard table.
- A normal star behind a thick shell of dust would be missed.
- We did not use TESS here, because one sector is shorter than most of these orbits.

## Next steps

- Take spectra of 5679054763795183616 and look for a weak second and third set of lines from a close pair.
- Look for a short period (below a few days) in the brightness of all four stars. A close pair could show its own eclipses.
- Measure 488102451707284608 in the ultraviolet.
