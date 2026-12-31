---
parent: tic-270778428
id: two-near-equal-stars-weighed-with-faint-gaia-spectra
title: "Two nearly equal stars on a stretched orbit, weighed with 59 faint Gaia spectra"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "One orbit with eccentricity 0.33 fits the short and long eclipses. The stars are nearly equal. Adding up 59 faint Gaia spectra shows both stars moving, at 63 and 49 km/s. Together they weigh about 3.0 Suns (2.4 to 3.9)."
reproduce:
  command: cd findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/tess.py
      label: "TESS light, search at all phases"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/tess.txt
      label: "Its output"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/model.py
      label: "One orbit for both eclipses"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/model.txt
      label: "Its output, one line per size ratio"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/lines.py
      label: "Reads the spectra; calcium lines of two stars"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/lines.txt
      label: "Its output: frames and line widths"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/masses.py
      label: "Speeds, masses, redrawn and simulated spectra"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/masses.txt
      label: "Its output"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/final.py
      label: "Shuffled dates, brightness, next eclipses"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/final.txt
      label: "Its output"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/near.csv
      label: "Neighbours in Gaia DR3"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/p_short.csv
      label: "Plot: short eclipse"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/p_long.csv
      label: "Plot: long eclipse"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/p_mshort.csv
      label: "Plot: model, short"
    - path: findings/followups/tic-270778428/code/two-near-equal-stars-weighed-with-faint-gaia-spectra/p_mlong.csv
      label: "Plot: model, long"
  data_inputs: "TESS full-frame images (MAST), Gaia DR4 epoch photometry and epoch spectra (ESA)"
plot:
  mode: scatter
  x_label: "Hours from the middle of the eclipse"
  y_label: "Light of the pair (percent)"
  series:
    - label: "Short eclipse, TESS"
      color: "#2563EB"
      style: points
      points:
        - [-11.0, 100.205]
        - [-10.5, 99.693]
        - [-10.0, 100.558]
        - [-9.5, 99.938]
        - [-9.0, 99.871]
        - [-8.5, 99.907]
        - [-8.0, 100.279]
        - [-7.5, 100.273]
        - [-7.0, 100.179]
        - [-6.5, 100.374]
        - [-6.0, 100.038]
        - [-5.5, 100.728]
        - [-5.0, 100.281]
        - [-4.5, 100.759]
        - [-4.0, 100.602]
        - [-3.5, 98.024]
        - [-3.0, 93.419]
        - [-2.5, 86.696]
        - [-2.0, 79.787]
        - [-1.5, 72.048]
        - [-1.0, 65.427]
        - [-0.5, 59.026]
        - [0.0, 56.334]
        - [0.5, 60.464]
        - [1.0, 67.359]
        - [1.5, 74.345]
        - [2.0, 82.453]
        - [2.5, 88.081]
        - [3.0, 93.796]
        - [3.5, 97.847]
        - [4.0, 99.973]
        - [4.5, 100.342]
        - [5.0, 99.868]
        - [5.5, 99.756]
        - [6.0, 100.313]
        - [6.5, 100.124]
        - [7.0, 99.696]
        - [7.5, 99.661]
        - [8.0, 100.428]
        - [8.5, 100.5]
        - [9.0, 100.171]
        - [9.5, 99.783]
        - [10.0, 100.16]
        - [10.5, 99.311]
        - [11.0, 100.359]
    - label: "Long eclipse, TESS"
      color: "#DC2626"
      style: points
      points:
        - [-11.0, 100.219]
        - [-10.5, 99.714]
        - [-10.0, 99.641]
        - [-9.5, 99.416]
        - [-9.0, 99.791]
        - [-8.5, 100.005]
        - [-8.0, 99.784]
        - [-7.5, 99.093]
        - [-7.0, 98.651]
        - [-6.5, 97.397]
        - [-6.0, 95.21]
        - [-5.5, 91.732]
        - [-5.0, 90.262]
        - [-4.5, 86.05]
        - [-4.0, 83.387]
        - [-3.5, 79.244]
        - [-3.0, 76.461]
        - [-2.5, 72.772]
        - [-2.0, 70.005]
        - [-1.5, 66.747]
        - [-1.0, 63.466]
        - [-0.5, 62.987]
        - [0.0, 62.211]
        - [0.5, 63.07]
        - [1.0, 63.955]
        - [1.5, 66.791]
        - [2.0, 70.078]
        - [2.5, 73.006]
        - [3.0, 76.224]
        - [3.5, 80.359]
        - [4.0, 83.209]
        - [4.5, 86.871]
        - [5.0, 89.886]
        - [5.5, 92.997]
        - [6.0, 94.764]
        - [6.5, 97.103]
        - [7.0, 98.753]
        - [7.5, 99.825]
        - [8.0, 99.656]
        - [8.5, 99.651]
        - [9.0, 100.309]
        - [9.5, 99.455]
        - [10.0, 99.618]
        - [10.5, 100.0]
        - [11.0, 100.26]
    - label: "Model, short"
      color: "#2563EB"
      style: line
      points:
        - [-11.0, 100.0]
        - [-10.5, 100.0]
        - [-10.0, 100.0]
        - [-9.5, 100.0]
        - [-9.0, 100.0]
        - [-8.5, 100.0]
        - [-8.0, 100.0]
        - [-7.5, 100.0]
        - [-7.0, 100.0]
        - [-6.5, 100.0]
        - [-6.0, 100.0]
        - [-5.5, 100.0]
        - [-5.0, 100.0]
        - [-4.5, 100.0]
        - [-4.0, 100.0]
        - [-3.5, 98.103]
        - [-3.0, 93.811]
        - [-2.5, 88.018]
        - [-2.0, 81.208]
        - [-1.5, 73.791]
        - [-1.0, 66.253]
        - [-0.5, 59.448]
        - [0.0, 55.757]
        - [0.5, 59.121]
        - [1.0, 65.817]
        - [1.5, 73.288]
        - [2.0, 80.756]
        - [2.5, 87.651]
        - [3.0, 93.466]
        - [3.5, 97.818]
        - [4.0, 100.0]
        - [4.5, 100.0]
        - [5.0, 100.0]
        - [5.5, 100.0]
        - [6.0, 100.0]
        - [6.5, 100.0]
        - [7.0, 100.0]
        - [7.5, 100.0]
        - [8.0, 100.0]
        - [8.5, 100.0]
        - [9.0, 100.0]
        - [9.5, 100.0]
        - [10.0, 100.0]
        - [10.5, 100.0]
        - [11.0, 100.0]
    - label: "Model, long"
      color: "#DC2626"
      style: line
      points:
        - [-11.0, 100.0]
        - [-10.5, 100.0]
        - [-10.0, 100.0]
        - [-9.5, 100.0]
        - [-9.0, 100.0]
        - [-8.5, 100.0]
        - [-8.0, 100.0]
        - [-7.5, 99.965]
        - [-7.0, 99.053]
        - [-6.5, 97.467]
        - [-6.0, 95.368]
        - [-5.5, 92.852]
        - [-5.0, 89.996]
        - [-4.5, 86.872]
        - [-4.0, 83.55]
        - [-3.5, 80.088]
        - [-3.0, 76.597]
        - [-2.5, 73.165]
        - [-2.0, 69.824]
        - [-1.5, 66.891]
        - [-1.0, 64.418]
        - [-0.5, 62.756]
        - [0.0, 62.045]
        - [0.5, 62.608]
        - [1.0, 64.199]
        - [1.5, 66.586]
        - [2.0, 69.5]
        - [2.5, 72.745]
        - [3.0, 76.182]
        - [3.5, 79.696]
        - [4.0, 83.158]
        - [4.5, 86.506]
        - [5.0, 89.662]
        - [5.5, 92.553]
        - [6.0, 95.109]
        - [6.5, 97.254]
        - [7.0, 98.894]
        - [7.5, 99.882]
        - [8.0, 100.0]
        - [8.5, 100.0]
        - [9.0, 100.0]
        - [9.5, 100.0]
        - [10.0, 100.0]
        - [10.5, 100.0]
        - [11.0, 100.0]
evidence:
  - label: "Eccentricity"
    value: "0.32 to 0.34"
  - label: "Size ratio of the stars"
    value: "0.8 to 1.2"
  - label: "Speed swings"
    value: "63 (56 to 67) and 49 (40 to 58) km/s"
  - label: "Mass of both stars together"
    value: "3.0 Suns (2.4 to 3.9)"
  - label: "Shuffled dates as good as the real ones"
    value: "0 of 200"
---

## Findings

**This is an eccentric pair of two nearly equal stars, as the entry suspected. The eccentricity is 0.33. By adding up all 59 faint Gaia spectra we also found the lines of both stars, moving in opposite directions on the 25.42-day clock. That gives a first weight: about 3.0 Suns together.**

The entry had only three usable Gaia speeds and asked for new spectra. The single Gaia spectra are too faint for a speed each (signal about 1.5 times the noise per point). But the eclipses tell us when each star comes towards us, so all spectra can be used at once.

| | Star A (hidden in the short eclipse) | Star B (hidden in the long eclipse) |
|---|---|---|
| Speed swing | 63 km/s (56 to 67) | 49 km/s (40 to 58) |
| Mass | 1.3 Suns (0.9 to 1.8) | 1.6 Suns (1.4 to 2.0) |
| Radius, if both are equal | 1.5 Suns | 1.5 Suns |

The ranges hold 68% of the results when we redraw the spectra at random. The masses together are 3.0 Suns (2.4 to 3.9). We cannot say which star is heavier.

### The eclipses

One orbit fits 15 eclipses in eight TESS sectors and the Gaia points near them. (The entry used 16. One in sector 11 had too few points around it for our fit.)

| Size ratio of the stars (fixed) | chi-square | Eccentricity | Light ratio |
|---|---|---|---|
| 0.6 | 718 | 0.35 | 0.47 |
| 0.7 | 611 | 0.33 | 0.51 |
| **0.8 to 1.2** | **530 to 539** | **0.32 to 0.34** | **0.61 to 1.37** |
| 1.35 | 588 | 0.35 | 1.68 |
| 1.5 | 669 | 0.36 | 2.16 |

The surfaces of the two stars are equally bright within about 5%. In the short eclipse the stars are close together and move fast. In the long one they are farther apart and slow. Gaia has seen only the long eclipse (38% deep). The model says that the short one is a little deeper, about 44%.

### The brightness agrees

This is a check that the fit did not use. Two stars of 1.52 solar radii at Gaia's temperature (6,366 K) give 6.8 times the light of the Sun. Gaia's distance, with 0.85 magnitudes of dust, gives 6.5 to 7.9 times.

## Controls for the spectra

- **Shuffled dates.** We gave the spectra each other's dates 200 times. The real dates improve the fit by 260 compared with stars at rest. The shuffles reach at most 235, and none is as good.
- **One star or two?** With only one visible star the fit value is 401 or 407. With both it is 631.
- **Free clock.** We let the spectra choose the clock themselves. The best value is 4% of an orbit away from the clock of the eclipses. The opposite side of the orbit is much worse.
- **Simulated spectra.** Planted stars with 60 and 50 km/s come back as 59.8 ± 3.2 and 49.9 ± 3.2. Two stars at rest give a gain of 2 ± 2, not 260.
- **System speed.** We find -28 km/s. Gaia's own mean speed is -22 ± 4 km/s.
- **Other phases.** TESS covers the whole orbit at least twice, and no other repeating dip is among the eight strongest.

## A mistake we made and fixed

At first we compared the spectra with wavelengths in air. Gaia uses vacuum. The lines then seemed to sit at an odd +72 km/s. With vacuum wavelengths this went away. The speed swings hardly changed.

## Limits

- The spectra improve a lot with the right clock, but wrong clocks also improve the fit (typical shuffle: 163), because moving stars blur the lines. The proof is the comparison, not the size of the gain.
- The simulation gives smaller errors (3 km/s) than redrawing the real spectra (up to 9). We use the larger ones.
- We do not know for sure in which frame Gaia gives these spectra. We tried three options. The sun's frame fits best at three of four line widths, and is level with another choice at the narrowest one (446 against 447). With the correction added, star A gets 54 to 60 and star B 42 to 60 km/s. With it taken off, the stars look less equal (72 to 84 and 24 to 42 km/s).
- We used simple line shapes, round stars and one kind of edge darkening. The mass errors do not include this.
- Two bright neighbours, 24 and 28 arcsec away, add light in TESS. We left the depth free in every sector and took the true depth from Gaia.

## Next steps

Spectra with a larger telescope can turn these rough masses into good ones. The lines are farthest apart, by about 119 km/s, 3.5 days after a short eclipse. The next eclipses (UT):

| Short | Long |
|---|---|
| | 1 January 2027, 17:52 |
| 15 January 2027, 17:16 | 27 January 2027, 03:57 |
| 10 February 2027, 03:22 | 21 February 2027, 14:03 |
| 7 March 2027, 13:28 | 19 March 2027, 00:09 |
