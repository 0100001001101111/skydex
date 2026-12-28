---
parent: tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants
id: a-normal-star-fits-as-well
title: "A normal star explains these four giants about as well as a dark companion"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The colour test of this entry cannot tell a dark companion from a normal star. Three pairs whose companions are known to shine pass the same test. A model with an ordinary star fits three of the four giants as well or better, and all four giants look like light, stripped stars."
reproduce:
  command: cd findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/run.sh
      label: "Runs every fit"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/ep.py
      label: "Gaia brightness of each visit"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/orbit.py
      label: "Helper"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/fold.py
      label: "Folds Gaia brightness on the speed orbit"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/fold.txt
      label: "Its output"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/fold_ctl.py
      label: "Same, for the control stars"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/ctl_setup.py
      label: "Values of the control stars"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/radius.txt
      label: "Its output"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/colour.py
      label: "Colour ratio of the double wave"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/colour.txt
      label: "Its output"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/colour_control.txt
      label: "Same, control stars"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/model.py
      label: "Two-star light-curve model"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/model_np.py
      label: "Plain version of the model"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/lcfit.py
      label: "Helper for the fits"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/con.py
      label: "Weighs both stars"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/masses.txt
      label: "Its output"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/masses_no_extra_waves.txt
      label: "Same, tides only"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/masses_control.txt
      label: "Same, control stars"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/cmp.py
      label: "Normal star against compact object"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/compare.txt
      label: "Its output"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/compare_entry_distance.txt
      label: "Same, giants 16% larger"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/compare_control.txt
      label: "Same, control stars"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/res0.py
      label: "Extra wave of the lead star"
    - path: findings/followups/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/code/a-normal-star-fits-as-well/res0.txt
      label: "Its output"
  data_inputs: "Gaia DR4 orbits, visit brightness and distances; 2MASS K brightness from the catalog of the entry"
plot:
  mode: scatter
  x_label: "Share of the blue (BP) light from the companion (%)"
  y_label: "Double wave in BP divided by double wave in RP"
  series:
    - label: "Known shining companions, measured share"
      color: "#ff9f43"
      style: points
      points:
        - [36.8, 1.176]
        - [13.0, 1.137]
        - [23.8, 1.276]
    - label: "The four giants, share if the companion is a normal star"
      color: "#3aa0ff"
      style: points
      points:
        - [8.7, 1.209]
        - [8.7, 1.21]
        - [14.9, 1.195]
        - [21.0, 1.087]
    - label: "Cut of the entry (1.02)"
      color: "#888888"
      style: line
      points:
        - [0, 1.02]
        - [40, 1.02]
evidence:
  - label: "Colour ratio of the four giants (BP/RP)"
    value: "1.21, 1.21, 1.20, 1.09"
  - label: "Same ratio for three known shining companions"
    value: "1.18, 1.14, 1.28 (they give 35%, 12%, 17% of the light)"
  - label: "Normal star against compact object"
    value: "chi2 533 / 539, 298 / 285, 216 / 216, 147 / 152"
  - label: "Same test on known shining pairs, eclipses hidden"
    value: "chi2 169 / 151, 112 / 113, 163 / 156"
  - label: "Masses of the giants"
    value: "About 0.3 to 0.5 suns; entry: 0.4, 1.0 or 1.05 to 2.46"
  - label: "Lead star, extra wave at a third of the orbit"
    value: "20 mmag, about twice what tides give"
---

The entry lists four giant stars that are stretched by an unseen companion. It calls the companions compact-object candidates (such as neutron stars), and says that a pair of small normal stars is still possible. Its main argument is colour: a normal bright star would add blue light and make the wave in the blue (BP) look too small. We tested if this argument works.

## Findings

**The colour test lets shining companions through.** In our last follow-up we found three giants whose companions clearly shine, because the light drops when the companion is hidden (entry gaia-dr4-five-missed-ellipsoidal-dark-companions). We hid these eclipses and measured the same colour ratio:

| Star | Companion's share of the BP light | Wave in BP / wave in RP |
|---|---|---|
| 5920216043594219904 (known to shine) | 37% | 1.18 +- 0.05 |
| 5199054342693839872 (known to shine) | 13% | 1.14 +- 0.06 |
| 5833310404020514432 (known to shine) | 24% | 1.28 +- 0.02 |
| TIC 304731823 (lead of this entry) | ? | 1.21 +- 0.01 |
| TIC 76803791 | ? | 1.21 +- 0.03 |
| TIC 157009348 | ? | 1.20 +- 0.02 |
| TIC 164252616 | ? | 1.09 +- 0.04 |

The entry rejects a star when the ratio is below 1.02. All three shining pairs pass this cut. One of them has a higher ratio than all four stars of the entry.

**A normal star fits about as well as a compact object.** We fitted both cases to the Gaia data. The normal star has the size, temperature and light of an ordinary main-sequence star of its own mass. The compact object gives no light. Lower chi2 is better.

| Star | Normal star: mass, share of G light | chi2, normal star | chi2, compact object |
|---|---|---|---|
| TIC 304731823 | 1.4 suns, 6% | 533 | 539 |
| TIC 76803791 | 1.1 suns, 6% | 298 | 285 |
| TIC 157009348 | 1.3 suns, 11% | 216 | 216 |
| TIC 164252616 | 2.1 suns, 15% | 147 | 152 |

TIC 76803791 prefers the compact object by 13. This is not strong evidence: with the eclipses hidden, a companion that is known to shine preferred the compact object by 19.

**The giants are probably light, stripped stars.** The giant's size from its distance and K brightness, together with the strength of the wave, gives its mass. All values are rough, with 95% ranges:

| Star | Radius from distance (suns) | Giant mass | Companion mass |
|---|---|---|---|
| TIC 304731823 | 13.1 | 0.34 (0.23 to 0.47) | 1.5 (1.2 to 2.9) |
| TIC 76803791 | 14.1 | 0.39 (0.26 to 0.57) | 1.0 (0.9 to 2.1) |
| TIC 157009348 | 9.5 | 0.51 (0.31 to 0.78) | 1.9 (1.3 to 2.8) |
| TIC 164252616 | 13.5 | 0.42 (0.23 to 0.77) | 2.0 (1.2 to 3.8) |

The entry gives companion masses for giants of 0.4 suns, 1 sun and a catalog mass (1.05 to 2.46 suns). The light case fits best. There, its own lower limits for the companions are 0.97 to 1.22 suns. A normal star of this mass is hard to see next to such a giant.

**The lead star has an extra wave.** TIC 304731823 shows a wave with a third of the orbital period. Its size is 20 mmag in G. Tides of a giant this size give about 9 to 14 in our models. The wave is there in all three parts of the 5-year Gaia data (26, 17 and 20 mmag). Spots or a pulsation driven by the tides could be the reason, but we did not test this.

**What holds.** The orbits, the double waves and their timing are real. We also see no clear eclipse in any of the four. We do not show that the companions shine. They may still be compact objects, but nothing here requires it.

## How we did it

- We folded the Gaia DR4 brightness (BP, G, RP; 60 to 193 visits per star) on Gaia's own speed orbit.
- The model has a giant with tidal shape, gravity darkening and limb darkening, plus a companion. Eclipses are included.
- The radius of the giant is a second, separate input. We used the K band, because temperature and dust change it little: the Gaia and the entry temperatures give radii within 4% of each other.
- We allowed extra waves at the full and at a third of the orbital period in all fits above. Without them, the lead star fits badly (chi2 about 1,010 instead of 530).

## Controls

- **Masses.** With hidden eclipses, our method gives 0.58, 0.29 and 0.36 suns for the three control giants. The eclipses give 0.38, 0.27 and 0.27. All three are inside our 95% ranges. Companion masses came out too high by 13 to 31%, so the companion masses above may be too high as well.
- **Normal star against compact object.** For the three known shining companions, with hidden eclipses, chi2 was 169 against 151, 112 against 113, and 163 against 156. So this test cannot find a shining companion without eclipses.
- **Other distance.** Gaia DR4 gives a tentative correction to its distances, and we used it. Without it, as in the entry, the giants are 12 to 43% larger (16% for the lead star), and so also heavier. A check with 16% larger giants gives 0.4 to 0.7 suns for the giants, and the comparison changes by at most 4 in chi2.

## Limits

- In the comparison the normal star has not aged. An older, larger star would give more light. The known shining companions are of this kind.
- The model can also fit TIC 76803791 with a dark disk of 1.9 suns in radius that covers part of the giant (chi2 248). No neutron star or black hole is that large. The gain comes from the Gaia data only, and the entry's TESS curve shows no such dip, so we do not trust it.
- For some stars the error search moved slowly, so the ranges are rough.
- We did not use TESS in the fits.

## Next steps

- Take a spectrum in blue light when the two stars move fastest. A normal star of 1 to 2 suns would show its own lines, moving against the giant by 10 to 20 km/s.
- Look for extra ultraviolet light. A star of 1.4 suns or more would stand out next to a cool giant.
- Follow the wave at a third of the period in the lead star.
