---
parent: tess-vsx-431281-280968
id: two-equally-hot-stars-and-the-larger-one-pulsates
title: "TIC 463343422: two equally hot stars on a stretched orbit, and the larger one pulsates"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The 21.2-day orbit holds, with eccentricity 0.395. One star is about twice as wide as the other, and both are about equally hot. The extra 0.13227-day wave goes on while the smaller star is hidden, so it comes from the larger one."
reproduce:
  command: cd findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/run.sh
      label: "Runs every test"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/lc.py
      label: "Own TESS light around each eclipse"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/lc.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/win.csv
      label: "Light around the 13 eclipses"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/ecl.py
      label: "Eclipse model on a stretched orbit"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/ecl.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/four.py
      label: "Which star is hidden, which one pulsates"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/four.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/wave.py
      label: "The short wave"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/wave.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/inside.py
      label: "The wave inside the eclipses, final numbers"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/inside.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/times.py
      label: "Eclipse times, ground data, sizes"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/times.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/sb.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/lines.py
      label: "Swing from known lines"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/lines.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/two.py
      label: "Swings of both stars and controls"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/two.txt
      label: "Its output"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/best.csv
      label: "First eclipse fit, used as the clock"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/p_first.csv
      label: "Plot: first eclipse"
    - path: findings/followups/tess-vsx-431281-280968/code/two-equally-hot-stars-and-the-larger-one-pulsates/p_second.csv
      label: "Plot: second eclipse"
  data_inputs: "TESS sectors 10, 37, 63, 64, 90 and 111; Gaia DR4 single spectra and brightness; ground data of the entry"
plot:
  mode: scatter
  x_label: "Hours from the middle of the eclipse"
  y_label: "Light of the pair (%)"
  series:
    - label: "First eclipse"
      color: "#C2410C"
      style: points
      points:
        - [-11.0, 100.83]
        - [-10.5, 100.19]
        - [-10.0, 99.89]
        - [-9.5, 99.67]
        - [-9.0, 100.4]
        - [-8.5, 100.44]
        - [-8.0, 99.63]
        - [-7.5, 99.24]
        - [-7.0, 97.14]
        - [-6.5, 96.08]
        - [-6.0, 94.08]
        - [-5.5, 90.85]
        - [-5.0, 89.33]
        - [-4.5, 87.65]
        - [-4.0, 84.71]
        - [-3.5, 83.09]
        - [-3.0, 80.64]
        - [-2.5, 78.23]
        - [-2.0, 78.68]
        - [-1.5, 79.4]
        - [-1.0, 77.87]
        - [-0.5, 78.59]
        - [0.0, 78.4]
        - [0.5, 77.55]
        - [1.0, 78.46]
        - [1.5, 78.1]
        - [2.0, 78.23]
        - [2.5, 79.49]
        - [3.0, 80.41]
        - [3.5, 82.29]
        - [4.0, 85.68]
        - [4.5, 87.16]
        - [5.0, 89.65]
        - [5.5, 91.94]
        - [6.0, 94.19]
        - [6.5, 95.58]
        - [7.0, 97.35]
        - [7.5, 99.44]
        - [8.0, 100.02]
        - [8.5, 99.76]
        - [9.0, 100.08]
        - [9.5, 100.37]
        - [10.0, 100.78]
        - [10.5, 100.62]
        - [11.0, 99.16]
    - label: "Second eclipse"
      color: "#2563EB"
      style: points
      points:
        - [-11.0, 99.44]
        - [-10.5, 100.26]
        - [-10.0, 100.17]
        - [-9.5, 99.68]
        - [-9.0, 99.32]
        - [-8.5, 100.63]
        - [-8.0, 100.81]
        - [-7.5, 99.91]
        - [-7.0, 100.44]
        - [-6.5, 100.3]
        - [-6.0, 98.86]
        - [-5.5, 97.11]
        - [-5.0, 94.15]
        - [-4.5, 92.37]
        - [-4.0, 89.78]
        - [-3.5, 86.55]
        - [-3.0, 84.34]
        - [-2.5, 81.86]
        - [-2.0, 81.11]
        - [-1.5, 81.2]
        - [-1.0, 81.16]
        - [-0.5, 81.39]
        - [0.0, 81.33]
        - [0.5, 81.06]
        - [1.0, 81.51]
        - [1.5, 81.31]
        - [2.0, 81.32]
        - [2.5, 82.43]
        - [3.0, 83.92]
        - [3.5, 86.61]
        - [4.0, 90.3]
        - [4.5, 92.04]
        - [5.0, 95.09]
        - [5.5, 97.33]
        - [6.0, 99.01]
        - [6.5, 99.82]
        - [7.0, 99.47]
        - [7.5, 100.72]
        - [8.0, 100.29]
        - [8.5, 100.23]
        - [9.0, 99.27]
        - [9.5, 100.24]
        - [10.0, 100.55]
        - [10.5, 100.13]
        - [11.0, 100.0]
evidence:
  - label: "Period"
    value: "21.19954 ± 0.00002 days (entry: 21.199533)"
  - label: "Size ratio and light"
    value: "0.49; the smaller star gives 19% of the light"
  - label: "Wave while the smaller star is hidden"
    value: "1.02 ± 0.18 of its normal size"
  - label: "Depth in Gaia"
    value: "predicted 0.192 mag, seen 0.19 to 0.195 mag in three colors"
  - label: "Swapped picture of the pair"
    value: "worse by 47 in chi-squared, and the Gaia spectra reject its direction of motion"
---

## Findings

This follow-up is about TIC 463343422, the first star of the entry. We did not test the second star, TIC 138798618.

**The 21.2-day orbit is right, and the two eclipses now give a picture of the pair. One star is about twice as wide as the other, both are about equally hot, and the orbit is clearly stretched (eccentricity 0.395). The extra wave of 0.13227 days comes from the larger star.**

**1. The orbit.** We made our own TESS light curve from six sectors (10, 37, 63, 64, 90 and 111) with 13 eclipses.

| | Entry | Ours |
|---|---|---|
| Period (days) | 21.199533 | 21.19954 ± 0.00002 |
| First eclipse (BJD TDB) | 2460053.94381 | 2460053.9434 ± 0.0006 |
| Second eclipse after the first (days) | 5.60 | 5.60 |

**2. The two stars.** Both eclipses have a flat bottom. In the second one the smaller star is completely hidden for 4.4 hours. In the first one it passes in front of the larger star.

| | Larger star | Smaller star |
|---|---|---|
| Share of the light | 81% | 19% |
| Radius against the size of the orbit | 0.066 | 0.032 |
| Radius (Suns) for a total mass of 4 Suns | 3.4 | 1.7 |
| Light per area against the larger star | 1 | 0.95 |

The eccentricity is 0.395 and the orbit is seen from the side (89 degrees). The two stars have nearly the same light per area, so they are nearly equally hot. The larger one must have swollen with age.

The total mass is an assumption. For 3.2 to 4.8 Suns, the radii are 3.1 to 3.6 and 1.5 to 1.8 Suns. With 4 Suns, a temperature near 8,000 K and about 2 mag of dust, the pair would be 2.4 kpc away. Gaia measures 2.5 to 2.6 kpc.

**3. Which star makes the wave?** The entry left this open. The wave (we get 0.13228 days) is about 0.6% to 1% of the light and is centered on the star within 0.1 pixel.

| Time | Size of the wave against outside the eclipses |
|---|---|
| Second eclipse, smaller star completely hidden | 1.02 ± 0.18 |
| First eclipse, smaller star in front of the larger one | 0.21 ± 0.21 |

The wave goes on while the smaller star is hidden, so it comes from the larger star. The period and the temperature fit a pulsating star of the Delta Scuti kind.

The second row is a surprise. The smaller star covers only about a quarter of the light of the larger one, so we expected 0.73. The difference is 2.5 sigma. If it is real, the pulsation is strongest near the middle of the disc. More eclipses can test this.

**4. Is the picture the right way round?** The vanishing wave made us doubt it. If the smaller star were hidden in the first eclipse instead, the wave could come from that star. We tested this swapped picture in two ways.

| Test | Result for the swapped picture |
|---|---|
| Eclipse shapes, wave, and depth seen by Gaia | worse by 47 in chi-squared |
| Direction of motion in the Gaia spectra | a swing of 40 km/s the other way is worse by 29 |

Both reject it.

**5. First weak speeds.** The star is faint for Gaia's spectrograph. We added up 42 single spectra on the clock of the eclipses, with a pattern of calcium and hydrogen lines. The larger star swings by 46 ± 11 km/s and the smaller one by 82 ± 29 km/s. A pair without motion is worse by 10.9 in chi-squared, about 3 sigma. This fits a total mass of about 4 Suns, but it is far too rough to weigh the stars.

## Controls

- **Gaia light.** One Gaia pass fell into a first eclipse. The star was 0.19 mag fainter in G and 0.195 in both BP and RP. Our model gives 0.192. The equal depth in blue and red shows that the light is not from a cooler or hotter neighbor.
- **Older data.** The V and r points of the entry (2012 to 2018) show 1.01 ± 0.08 and 1.07 ± 0.10 times the predicted depth. The i points give 1.31 ± 0.17, from only seven points in eclipse.
- **Wave outside the eclipses.** We measured the wave in the same way in three normal stretches of the orbit. It has 0.99 ± 0.13, 0.70 ± 0.12 and 0.88 ± 0.15 of its mean size.
- **Wrong clocks for the speeds.** We shifted the clock in 36 steps around the whole orbit. The best fits lie within 2 days of the right clock. All others are worse by 3.7 or more.
- **Planted speeds.** Planted swings of 58 km/s came back as 57 ± 8. In 30 planted pairs without motion, the gain reached at most 7.6. The real gain with this method is 14.9.

## Tests that did not work

- **Turning of the orbit.** The gap between the two eclipses changes by 0.0 ± 0.8 minutes per year. The orbit is seen from an angle where a slow turn hardly shows, so this says little.
- **Gaia's own speeds** for single passes jump by hundreds of km/s. They are noise, not motion.
- **Our first fit** got stuck 53 minutes away from the true eclipse time because its steps were too large. We corrected this before using any result.

## Limits

- The masses are not measured. The radii in Suns depend on the assumed total mass.
- The limb darkening is assumed. Other laws change the size ratio between 0.45 and 0.51.
- The light of neighbors in the TESS pixels was left free. The depth in Gaia supports the result.
- The error bars of the TESS data are somewhat too large, so the chi-squared differences above are cautious.

## Next steps

- About six spectra with a larger telescope, spread over one orbit, would weigh both stars. The speeds are most extreme about 3.2 and 12.1 days after the first eclipse.
- A pair with total eclipses, a pulsating star and a stretched orbit is a good test for models of aging stars. It deserves a full study.
