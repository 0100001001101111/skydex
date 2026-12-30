---
parent: gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions
id: one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not
title: "The lead companion weighs about 3.7 suns and cannot be one normal star, but a close pair of stars could still hide there"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We weighed the four giants from their true size and tidal shape. None is a light stripped giant. For the lead, one normal star of the needed mass would show clearly in the ultraviolet, and it does not. Two normal stars of half the mass would not show."
reproduce:
  command: cd findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/viz.py
      label: "Fetches the ultraviolet catalogues"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/roche.py
      label: "Light of a stretched star"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/roche.txt
      label: "Check against the simple formula"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/star.py
      label: "Size, masses and tilt"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/star.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/masses.csv
      label: "The same as a table"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/uv.py
      label: "Ultraviolet colour against field giants"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/uv.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/uv.csv
      label: "The same as a table"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/hide.py
      label: "What a hidden star would add"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/hide.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/hide.csv
      label: "The same as a table"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/run_xp.sh
      label: "Update: runs the test with Gaia spectra"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/bulk.sh
      label: "Update: fetches the Gaia spectra"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/pool.py
      label: "Update: data of the comparison stars"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/load.py
      label: "Update: reads the spectra"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/pair.py
      label: "Update: blue light, seen and expected"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/pair.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/signif.py
      label: "Update: noise carried through, control giants"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/signif.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/signif.csv
      label: "The same as a table"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/ell.py
      label: "Update: finds control giants in orbits"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/ell.csv
      label: "List of possible control giants"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/getxp.py
      label: "Update: fetches their spectra"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/getztf.py
      label: "Update: fetches ZTF averages"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/ztfcol.py
      label: "Update: green minus red"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/ztfcol.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/ztferr.py
      label: "Update: error of green minus red"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/ztferr.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/p_gaia.csv
      label: "Plot: Gaia light curve of the lead"
    - path: findings/followups/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/code/one-normal-star-is-excluded-for-the-lead-a-close-pair-is-not/p_model.csv
      label: "Plot: tidal model"
  data_inputs: "Gaia DR4 (distances, orbits), Gaia light curves of the entry, 2MASS, IGAPS and SkyMapper DR4 ultraviolet photometry, Gaia DR3 field giants and spectra, ZTF DR24"
plot:
  mode: scatter
  x_label: "Phase (0 = giant in front)"
  y_label: "Change of light (percent)"
  series:
    - label: "Gaia, lead star"
      color: "#2855A7"
      style: points
      points:
        - [0.464, -9.92]
        - [0.466, -9.991]
        - [0.266, 13.548]
        - [0.604, -7.771]
        - [0.104, -1.762]
        - [0.106, -1.29]
        - [0.744, 12.409]
        - [0.744, 12.318]
        - [0.746, 12.022]
        - [0.824, 8.513]
        - [0.826, 8.135]
        - [0.83, 7.631]
        - [0.316, 7.002]
        - [0.317, 6.772]
        - [0.321, 6.673]
        - [0.06, -8.899]
        - [0.629, -1.535]
        - [0.631, -1.317]
        - [0.588, -8.17]
        - [0.87, -0.242]
        - [0.874, -0.738]
        - [0.85, 3.879]
        - [0.852, 3.664]
        - [0.244, 10.548]
        - [0.06, -6.81]
        - [0.062, -6.673]
        - [0.776, 12.526]
        - [0.369, 1.067]
        - [0.37, 0.69]
        - [0.494, -12.433]
        - [0.496, -12.337]
        - [0.5, -12.571]
        - [0.037, -8.463]
        - [0.039, -8.556]
        - [0.923, -4.897]
        - [0.924, -4.975]
        - [0.73, 10.556]
        - [0.212, 7.837]
        - [0.214, 7.925]
        - [0.475, -11.948]
        - [0.477, -12.637]
        - [0.436, -8.287]
        - [0.887, -1.185]
        - [0.662, 4.114]
        - [0.463, -10.882]
        - [0.465, -11.176]
        - [0.006, -8.752]
        - [0.008, -8.861]
        - [0.144, 2.728]
        - [0.149, 3.117]
        - [0.543, -10.806]
        - [0.544, -9.954]
        - [0.393, -0.676]
        - [0.395, -0.962]
        - [0.83, 7.501]
        - [0.821, 5.964]
        - [0.823, 6.09]
        - [0.09, -5.91]
        - [0.091, -5.724]
        - [0.025, -8.397]
        - [0.536, -13.313]
        - [0.265, 12.477]
        - [0.267, 12.587]
        - [0.163, 4.319]
        - [0.167, 4.458]
        - [0.666, 6.236]
        - [0.784, 11.793]
        - [0.786, 11.508]
        - [0.442, -6.476]
        - [0.443, -6.482]
        - [0.157, 1.997]
        - [0.052, -7.974]
        - [0.424, -4.542]
        - [0.422, -5.74]
        - [0.715, 8.137]
        - [0.719, 8.382]
        - [0.615, -5.19]
        - [0.188, 6.682]
        - [0.878, 3.475]
        - [0.88, 3.241]
        - [0.873, 2.403]
        - [0.878, 1.758]
        - [0.879, 1.471]
        - [0.346, 7.686]
        - [0.348, 7.213]
        - [0.352, 6.613]
        - [0.354, 4.592]
        - [0.416, -2.262]
        - [0.42, -2.954]
        - [0.129, 1.466]
        - [0.13, 1.703]
        - [0.406, -1.19]
        - [0.132, 2.245]
        - [0.133, 2.387]
        - [0.162, 5.352]
        - [0.164, 5.581]
        - [0.168, 5.727]
        - [0.169, 6.151]
        - [0.631, -1.529]
        - [0.633, -1.177]
        - [0.637, -0.355]
        - [0.65, 2.958]
        - [0.652, 3.089]
        - [0.321, 8.795]
    - label: "Tidal model"
      color: "#C2410C"
      style: line
      points:
        - [0.0, -8.287]
        - [0.02, -8.042]
        - [0.04, -7.315]
        - [0.06, -6.129]
        - [0.08, -4.524]
        - [0.1, -2.561]
        - [0.12, -0.323]
        - [0.14, 2.079]
        - [0.16, 4.511]
        - [0.18, 6.817]
        - [0.2, 8.826]
        - [0.22, 10.37]
        - [0.24, 11.301]
        - [0.26, 11.506]
        - [0.28, 10.93]
        - [0.3, 9.586]
        - [0.32, 7.554]
        - [0.34, 4.976]
        - [0.36, 2.042]
        - [0.38, -1.038]
        - [0.4, -4.048]
        - [0.42, -6.793]
        - [0.44, -9.102]
        - [0.46, -10.845]
        - [0.48, -11.928]
        - [0.5, -12.295]
        - [0.52, -11.928]
        - [0.54, -10.845]
        - [0.56, -9.102]
        - [0.58, -6.793]
        - [0.6, -4.048]
        - [0.62, -1.038]
        - [0.64, 2.042]
        - [0.66, 4.976]
        - [0.68, 7.554]
        - [0.7, 9.586]
        - [0.72, 10.93]
        - [0.74, 11.506]
        - [0.76, 11.301]
        - [0.78, 10.37]
        - [0.8, 8.826]
        - [0.82, 6.817]
        - [0.84, 4.511]
        - [0.86, 2.079]
        - [0.88, -0.323]
        - [0.9, -2.561]
        - [0.92, -4.524]
        - [0.94, -6.129]
        - [0.96, -7.315]
        - [0.98, -8.042]
        - [1.0, -8.287]
evidence:
  - label: "Mass of the lead giant"
    value: "1.13 suns (95%: 0.80 to 1.57); 0.4 suns does not fit"
  - label: "Mass of the lead companion"
    value: "3.7 suns (95%: 3.1 to 4.6); entry: at least 2.4 to 3.3"
  - label: "Lead, U-g against 14 field giants"
    value: "-0.23 +- 0.23 mag"
  - label: "Expected with one normal star of that mass"
    value: "-1.3 to -1.5 mag: excluded"
  - label: "Expected with two equal normal stars"
    value: "-0.2 to -0.3 mag: not excluded"
  - label: "Update: blue excess in the Gaia DR3 spectrum"
    value: "-0.103 +- 0.048 mag, not confirmed by ZTF"
---

## Findings

**The lead candidate becomes stronger. Its unseen companion weighs about 3.7 suns, and it cannot be one normal star at any tilt of the orbit. It can still be two normal stars in a close pair. That is now the main alternative to a black hole.**

The entry shows that nothing is eclipsed. It says itself that a normal star on a tilted orbit is not excluded. We tested this with light that does not depend on the tilt.

**1. How heavy are the giants?** The Gaia distances are good to 2 to 8%. With the infrared brightness and the temperature they give the true size of each giant. A giant of known size that nearly fills its tidal lobe has a known density, and so a known mass. We computed the shape of the stretched star and its light for many masses, tilts and sizes and compared it with the Gaia light curve and the measured speed.

| Gaia DR4 | Size of the giant (suns) | Mass of the giant (suns) | Mass of the companion (suns) |
|---|---|---|---|
| 2009208966914852096 (lead) | 24.0 | 1.13 (0.80 to 1.57) | **3.7 (3.1 to 4.6)** |
| 447047241583012736 | 34.7 | 1.77 (1.14 to 2.92) | 2.7 (2.2 to 3.4) |
| 5964684210833080064 | 16.6 | 0.92 (0.73 to 1.15) | 2.3 (2.0 to 2.8) |
| 5337911631850156032 | 49.0 | 3.7 (1.7 to 7.6) | 4.5 (3.2 to 9.3) |

(Brackets: 95%.) The entry worries about stripped giants of only 0.4 suns. None of the four is one: a giant that light would have to be larger than its own tidal lobe.

**2. Is there ultraviolet light of a hidden star?** A normal star of 3 to 4 suns is hot and blue. The giants are faint in the ultraviolet, so such a star would stand out. We compared the ultraviolet colour of each giant with field giants nearby that have the same colours in red and infrared light. A negative number means more ultraviolet light.

| Star | Colour | Field giants | Seen | Expected with one normal star | Expected with two equal stars |
|---|---|---|---|---|---|
| **Lead** | U-g | 14 | **-0.23 ± 0.23** | **-1.31 to -1.47** | -0.22 to -0.31 |
| 447047241583012736 | U-g | 52 | -0.07 ± 0.22 | -0.48 to -0.69 | -0.05 to -0.09 |
| 5964684210833080064 | u-g | 78 | -0.17 ± 0.12 | -0.50 to -0.62 | -0.06 to -0.08 |
| 5964684210833080064 | v-g | 72 | -0.20 ± 0.11 | -0.31 to -0.38 | -0.03 to -0.05 |
| 5337911631850156032 | v-g | 253 | -0.32 ± 0.18 | -0.60 to -0.80 | -0.08 to -0.18 |

The errors are the scatter among the field giants. The two expected values belong to a mass at the lower end (1 sigma) and in the middle of our range.

- **Lead:** one normal star is excluded by more than 4 times the scatter.
- **Second and third star:** one normal star is unlikely (1.9 to 3.8 times the scatter in U or u).
- **Fourth star:** not decided. It has slightly more ultraviolet light than most field giants (231 of 253 have less).
- **All four:** two equal normal stars in a close pair are not excluded. They are far fainter than one star of the same total mass.

## Update, 30 December 2026: archive spectra cannot settle the close pair

The published Gaia DR3 spectra could be downloaded shortly after this report was merged. We tested them for the blue light of a hidden pair. **They do not decide the question.** We write this down because the lead shows a tempting excess of blue light that does not hold up.

Method: the light between 420 and 500 nm was predicted from the light redward of 500 nm, using the 600 most similar steady giants around each star. Then we added the light of real normal stars to those giants to see what a hidden pair would do.

| Star | Excess at 460 to 500 nm (minus = bluer) | Excess at 420 to 460 nm |
|---|---|---|
| **Lead** | -0.103 ± 0.048 mag | -0.152 ± 0.092 mag |
| 447047241583012736 | -0.006 ± 0.054 | -0.110 ± 0.109 |
| 5964684210833080064 | -0.036 ± 0.039 | -0.061 ± 0.068 |
| 5337911631850156032 | -0.014 ± 0.029 | -0.047 ± 0.056 |

- **The excess of the lead looks strong at first.** All 600 comparison giants are less blue, and their own scatter is only 0.016 to 0.020 mag.
- **But its spectrum is about five times noisier than theirs.** One likely reason is that Gaia averages visits while the star changes its brightness by about 20%. With this noise the excess is only 1.7 to 2.1 sigma.
- **ZTF does not confirm it.** Averaged over years of images, green minus red is +0.033 ± 0.044 mag from the prediction, so not bluer. Compared only with giants of the same Gaia colour it is -0.001 ± 0.040 mag.
- **Nine ordinary giants** in orbits of 15 to 150 days, with small mass functions and visible changes of light, show no excess beyond 2 sigma.
- **A pair of 3.7 suns** would give only -0.01 to -0.03 mag at 460 to 500 nm and -0.02 to -0.07 mag at 420 to 460 nm. That is below the errors.

The share of blue light that a pair would give depends on the dust in front of the star. The infrared colours give 3.05 mag of visual extinction, the Gaia estimate about 2.25 mag. Between 420 and 460 nm the pair would add 17% to 44% of the light that is seen now.

## Controls

- **Tidal model.** For a small star our model gives a wave of 0.0213 mag, and the well-known simple formula 0.0203.
- **Temperature.** With giants 300 degrees cooler or hotter the lead companion has 3.6 to 3.7 suns.
- **Field giants.** They were chosen by distance and by the same colours, so they lie behind similar dust.

## Limits

- The ultraviolet limit for the lead rests on 14 field giants.
- The brightness of normal stars is taken from standard tables. Two unequal stars would show more light than two equal ones, but less than one star.
- A star inside a thick disc of gas could be redder than we assume.
- The wave of three giants is shifted by 3 to 4 degrees in phase. Our model is symmetric and does not explain this. Spots could.
- The Gaia light curves are those that the entry supplies, because the Gaia light curve service returned errors today. The speeds are the orbits published by Gaia. We did not check single speeds.

## Next steps

- **A spectrum in blue light** (below 450 nm) of the lead can show or exclude a close pair of two stars of about 1.8 suns. By our estimate they would give about a third of the light at 365 nm and a fifth at 440 nm; the exact share depends on the dust. The published Gaia spectrum is too noisy for this (see the update).
- X-rays would show whether gas falls onto a compact object.
