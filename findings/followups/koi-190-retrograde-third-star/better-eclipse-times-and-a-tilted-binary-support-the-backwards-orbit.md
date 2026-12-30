---
parent: koi-190-retrograde-third-star
id: better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit
title: "Better eclipse times fit the published orbit more closely, and the binary is not edge-on"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "New times from raw Kepler light match the published model without a refit: 1.05 minutes instead of 1.66. The binary is tilted by about 2.6 degrees, not edge-on as assumed. This closes a gap in the case against a forward orbit, so the backwards orbit stands."
reproduce:
  command: cd findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/getkep.py
      label: "Fetches the Kepler light curves"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/getspoc.py
      label: "Fetches the TESS light curves"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/gettc.py
      label: "Fetches the TESS images"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/kt.py
      label: "Shared helpers: loading, eclipse shape, fit of one eclipse"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/times.py
      label: "First eclipse times and the common shape"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/times.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/shape.txt
      label: "The common shape"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/why.py
      label: "Is the sampling the cause of the difference?"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/why.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/sap.py
      label: "Times from raw and cleaned light, 16 ways"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/sap.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/variants.csv
      label: "All these times"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/best.csv
      label: "Adopted times"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/resid.py
      label: "Published model against own times"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/resid.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/drift.py
      label: "Drift of depth and width"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/drift.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/lcbase.py
      label: "Light curves from TESS images"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/tess.py
      label: "Eclipse width in TESS images"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/tess.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/geom.py
      label: "Star radius and tilt from the eclipse shape"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/geom.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/nb.py
      label: "Three-body model"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/fit.py
      label: "Fits from many starts"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/fits.json
      label: "Their results"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/alt.py
      label: "Simpler models"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/alt.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/mc.py
      label: "Sampling of both families"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/mc.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/check.py
      label: "Same code on the times of the entry"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/check.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/tilt.py
      label: "Tilt and eclipse width of both families"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/tilt.txt
      label: "Its output"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/tilt_forward.csv
      label: "Forward family"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/tilt_backward.csv
      label: "Backward family"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/p_own.csv
      label: "Plot: own times"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/p_entry.csv
      label: "Plot: times of the entry"
    - path: findings/followups/koi-190-retrograde-third-star/code/better-eclipse-times-and-a-tilted-binary-support-the-backwards-orbit/p_model.csv
      label: "Plot: model of the entry"
  data_inputs: "Kepler 1-minute and 30-minute light curves, TESS light curves (2024) and images (2019 to 2024), eclipse times of the entry"
plot:
  mode: scatter
  x_label: "Time (BKJD, days)"
  y_label: "Shift against a fixed clock (minutes)"
  series:
    - label: "Own times, raw light"
      color: "#2855A7"
      style: points
      points:
        - [139.305, -2.088]
        - [151.569, -3.642]
        - [163.834, -2.282]
        - [176.099, -4.524]
        - [188.364, -4.282]
        - [200.629, -1.154]
        - [212.894, 0.365]
        - [225.159, 0.948]
        - [237.424, -1.751]
        - [249.688, -3.938]
        - [261.953, -2.276]
        - [274.218, 2.548]
        - [286.483, 4.202]
        - [298.748, 5.507]
        - [311.013, 5.275]
        - [335.543, 3.125]
        - [347.807, 2.907]
        - [360.072, 3.475]
        - [372.337, 2.097]
        - [384.602, -1.219]
        - [409.132, -2.927]
        - [421.397, -1.88]
        - [433.662, -3.684]
        - [544.046, 1.121]
        - [556.31, 4.424]
        - [568.575, 4.983]
        - [580.84, 5.534]
        - [593.105, 2.56]
        - [605.37, 4.438]
        - [617.635, 3.308]
        - [642.165, 0.535]
        - [654.429, -0.126]
        - [666.694, -4.412]
        - [678.959, -2.647]
        - [703.489, -5.818]
        - [715.754, -3.264]
        - [740.284, -1.349]
        - [752.548, -0.976]
        - [764.813, -1.849]
        - [777.078, -3.085]
        - [789.343, -2.55]
        - [801.608, -4.321]
        - [911.992, 0.73]
        - [924.257, -1.373]
        - [936.522, -4.488]
        - [948.787, -4.317]
        - [961.051, -3.01]
        - [973.316, -2.626]
        - [985.581, -5.182]
        - [997.846, -5.247]
        - [1010.111, -3.803]
        - [1022.376, -1.618]
        - [1034.641, -1.136]
        - [1046.906, -2.932]
        - [1059.17, -5.594]
        - [1083.7, 0.467]
        - [1095.965, 2.698]
        - [1108.23, 5.386]
        - [1120.495, 5.536]
        - [1132.76, 4.277]
        - [1145.025, 2.655]
        - [1157.29, 4.056]
        - [1169.554, 2.208]
        - [1279.938, -1.746]
        - [1304.468, -2.599]
        - [1316.733, -3.539]
        - [1328.998, -5.247]
        - [1341.263, -3.071]
        - [1353.528, -0.287]
        - [1365.792, 3.694]
        - [1378.057, 3.486]
        - [1390.322, 5.013]
        - [1402.587, 4.209]
        - [1427.117, 3.641]
        - [1439.382, 0.312]
        - [1451.647, -0.345]
        - [1463.911, -2.083]
        - [1476.176, -2.711]
        - [1500.706, -5.333]
        - [1512.971, -4.495]
        - [1537.501, -6.171]
        - [1549.766, -3.276]
    - label: "Times of the entry"
      color: "#E39A6F"
      style: points
      points:
        - [139.305, -2.385]
        - [151.569, -4.174]
        - [163.834, -2.368]
        - [176.099, -6.083]
        - [188.364, -6.49]
        - [200.629, -3.856]
        - [212.894, -1.719]
        - [225.159, -1.754]
        - [237.424, -1.391]
        - [249.688, -2.487]
        - [261.953, -2.317]
        - [274.218, 2.228]
        - [286.483, 4.111]
        - [298.748, 5.369]
        - [311.013, 5.643]
        - [335.543, 3.033]
        - [347.807, 3.079]
        - [360.072, 4.108]
        - [372.337, 5.918]
        - [409.132, -4.027]
        - [421.397, 0.313]
        - [433.662, -5.803]
        - [544.046, 3.242]
        - [556.31, 3.788]
        - [568.575, 5.956]
        - [580.84, 5.066]
        - [593.105, 3.262]
        - [605.37, 6.483]
        - [617.635, 4.998]
        - [642.165, -3.02]
        - [654.429, -0.213]
        - [666.694, -5.704]
        - [678.959, -1.636]
        - [703.489, -4.606]
        - [715.754, -1.135]
        - [740.284, -1.834]
        - [752.548, -0.709]
        - [764.813, -1.877]
        - [777.078, -2.691]
        - [789.343, -1.981]
        - [801.608, -3.711]
        - [911.992, -1.661]
        - [924.257, -3.19]
        - [936.522, -4.458]
        - [948.787, -4.216]
        - [961.051, -2.115]
        - [973.316, -4.55]
        - [985.581, -6.671]
        - [997.846, -6.573]
        - [1010.111, -5.03]
        - [1022.376, -1.603]
        - [1034.641, -1.444]
        - [1046.906, -0.51]
        - [1059.17, -3.669]
        - [1083.7, 3.348]
        - [1095.965, 6.884]
        - [1108.23, 4.87]
        - [1120.495, 4.77]
        - [1132.76, 4.361]
        - [1145.025, 3.799]
        - [1157.29, 4.774]
        - [1169.554, 1.459]
        - [1279.938, -1.36]
        - [1304.468, -1.851]
        - [1316.733, -3.529]
        - [1328.998, -5.009]
        - [1341.263, -3.666]
        - [1353.528, 0.34]
        - [1365.792, 3.9]
        - [1378.057, 2.899]
        - [1390.322, 5.432]
        - [1402.587, 4.068]
        - [1427.117, 3.655]
        - [1439.382, 0.757]
        - [1451.647, -0.398]
        - [1463.911, -1.446]
        - [1476.176, -3.039]
        - [1500.706, -5.591]
        - [1512.971, -5.89]
        - [1537.501, -6.271]
        - [1549.766, -1.831]
    - label: "Model of the entry, not refitted"
      color: "#444444"
      style: line
      points:
        - [139.305, -2.916]
        - [151.569, -3.689]
        - [163.834, -4.107]
        - [176.099, -4.06]
        - [188.364, -3.456]
        - [200.629, -2.352]
        - [212.894, -1.176]
        - [225.159, -0.857]
        - [237.424, -1.974]
        - [249.688, -3.037]
        - [261.953, -1.725]
        - [274.218, 1.444]
        - [286.483, 4.267]
        - [298.748, 5.724]
        - [311.013, 5.96]
        - [335.543, 4.39]
        - [347.807, 3.143]
        - [360.072, 1.794]
        - [372.337, 0.428]
        - [409.132, -3.125]
        - [421.397, -3.902]
        - [433.662, -4.328]
        - [544.046, 1.176]
        - [556.31, 4.012]
        - [568.575, 5.487]
        - [580.84, 5.736]
        - [593.105, 5.187]
        - [605.37, 4.181]
        - [617.635, 2.937]
        - [642.165, 0.223]
        - [654.429, -1.093]
        - [666.694, -2.301]
        - [678.959, -3.336]
        - [703.489, -4.55]
        - [715.754, -4.518]
        - [740.284, -2.838]
        - [752.548, -1.651]
        - [764.813, -1.289]
        - [777.078, -2.366]
        - [789.343, -3.466]
        - [801.608, -2.235]
        - [911.992, 0.016]
        - [924.257, -1.302]
        - [936.522, -2.512]
        - [948.787, -3.55]
        - [961.051, -4.337]
        - [973.316, -4.774]
        - [985.581, -4.75]
        - [997.846, -4.173]
        - [1010.111, -3.085]
        - [1022.376, -1.893]
        - [1034.641, -1.509]
        - [1046.906, -2.566]
        - [1059.17, -3.684]
        - [1083.7, 0.633]
        - [1095.965, 3.493]
        - [1108.23, 5.004]
        - [1120.495, 5.281]
        - [1132.76, 4.749]
        - [1145.025, 3.754]
        - [1157.29, 2.516]
        - [1169.554, 1.17]
        - [1279.938, -3.334]
        - [1304.468, -1.732]
        - [1316.733, -2.77]
        - [1328.998, -3.904]
        - [1341.263, -2.754]
        - [1353.528, 0.357]
        - [1365.792, 3.229]
        - [1378.057, 4.758]
        - [1390.322, 5.049]
        - [1402.587, 4.526]
        - [1427.117, 2.3]
        - [1439.382, 0.956]
        - [1451.647, -0.408]
        - [1463.911, -1.728]
        - [1476.176, -2.942]
        - [1500.706, -4.782]
        - [1512.971, -5.233]
        - [1537.501, -4.664]
        - [1549.766, -3.587]
evidence:
  - label: "Published model against the entry times"
    value: "scatter 1.66 min"
  - label: "Same model, no refit, against raw-light times"
    value: "scatter 1.05 min"
  - label: "Own fit, forward and backward orbit, times only"
    value: "equally good (chi-square 104 and 108)"
  - label: "Crossing height of the small star"
    value: "0.77 of the star radius (95%: 0.72 to 0.83), not 0"
  - label: "Forward orbit against six TESS widths, at this height"
    value: "chi-square 65 or more; backward about 1"
---

## Findings

**The main result of the entry holds: a small third star on a tilted orbit, going backwards, moves the eclipses. Better eclipse times fit its model more closely, without any change to the model.** One step in its argument had a gap. We found it and could close it.

**1. The eclipse times of the entry carry extra noise from the Kepler processing.** The entry used the cleaned 30-minute light (PDCSAP). Kepler also recorded 60 of the eclipses in 1-minute steps, and it offers the raw light (SAP) for all. We timed every eclipse in all four versions.

| Compared with raw 1-minute light | Scatter |
|---|---|
| Raw 30-minute light | 0.5 min |
| Cleaned 1-minute light | 0.4 min |
| Cleaned 30-minute light (used by the entry) | 1.8 min |

Three versions agree and one does not. The 30-minute sampling is not the cause: if we average the 1-minute data into the same 30-minute steps, the times change by only 0.3 minutes.

**2. The published model fits the better times without a refit.**

| Eclipse times (same 81 eclipses) | Scatter around the model of the entry |
|---|---|
| Entry | 1.66 min |
| Raw light | 1.05 min |

The model was made from the noisier times, so this is a fair test. It passes well. The entry noted that its scatter was 1.6 times too large. The processing explains much of that.

**3. Our own fits of the times.** We wrote a separate three-body model and started it from 90 random orbits.

| Model | Chi-square (82 eclipses) |
|---|---|
| Fixed clock | 1443 |
| Light travel time only | 273 |
| Third star in the same plane, forward | 199 |
| Third star in the same plane, backward | 162 |
| Tilted orbit, forward (38 degrees) | 104 |
| Tilted orbit, backward (147 degrees) | 108 |

So light travel time and flat orbits fail, as the entry says. The backward orbit gives a third star of 0.10 solar masses, a period of 270.2 days and an eccentricity of 0.26, all close to the entry. **The times alone cannot tell forward from backward.** That choice rests only on how the binary tilts later.

**4. The gap, and how it closes.** A forward orbit turns the binary by about 1.5 to 2 degrees until 2024. The entry assumes that the binary is exactly edge-on at the start. Then the eclipses must change. But if the binary starts slightly tilted, it could turn through edge-on and come out on the other side with the same eclipse length. We found such forward orbits. They fit all TESS widths (chi-square 1 to 3 for six values) if the small star crosses at 0.3 to 0.5 of the star radius.

The 1-minute data rule this out. The slope of the eclipse edges shows how high the small star crosses:

| Crossing height (star radius = 1) | Chi-square of the eclipse shape (87 points) |
|---|---|
| 0 (edge-on) | 225 |
| 0.4 | 167 |
| 0.5 | 140 |
| 0.7 | 93 |
| **0.77 (best)** | **87** |

The range from repeated random picks of the eclipses is 0.72 to 0.83 (95%). The main star then has about 1.5 solar radii, and the binary is tilted by about 2.6 degrees from edge-on. At this height, a forward orbit would make the 2024 eclipses at least 1.4 times longer or remove them. TESS sees neither:

| TESS data | Eclipse length against Kepler |
|---|---|
| 2019 to 2020, images | 1.03 ± 0.17 |
| 2021, images | 1.23 ± 0.22 |
| 2022, images | 1.04 ± 0.18 |
| 2024, three sectors | 1.04 ± 0.07, 1.04 ± 0.11, 0.95 ± 0.08 |

The best forward orbit has a chi-square of 65 or more for these six values. The best backward orbit has about 1. The years 2019 to 2022 are new here.

## Controls

- **Same code on the times of the entry.** We get a chi-square of 197 for 81 eclipses, and again no difference between forward and backward. The entry quotes 202 with TESS included. So our lower value comes from the times, not from the code.
- **Our times from the cleaned 30-minute light** match the entry within 0.2 minutes. The method is therefore not the cause of the difference.
- **Baseline and window.** Four choices change the raw-light times by 0.1 to 0.3 minutes.
- **An error that we fixed.** Our first shape fit used a coarse sum over the star and jumped between answers. We replaced it with a smooth formula. The table shows the new fit.

## Limits

- The crossing height depends on the radius of the small star. We assumed 0.22 ± 0.02 solar radii, normal for its 0.2 solar masses. With ± 0.05 the best height stays at 0.77, and 0.5 is still worse by 40 in chi-square. A height below 0.5 would need a radius above 0.30.
- The share of light from other stars was left free. The fit gives about half, but it is not well fixed.
- Masses from 0.9 to 1.6 solar masses for the main star give heights of 0.76 to 0.79. The orbit fits use 1.24 only, so we do not test the mass range of the entry.
- Our random sampling of the orbits is short. Its ranges are rough.
- The eclipse length may shrink a little during the Kepler years: -0.8 ± 0.25% per 1000 days. This is only 3 sigma, and the raw light has its own slow drifts. We do not claim it.
- TESS timing is too coarse to test the model (6 to 9 minutes per sector in 2024).

## Next steps

- Repeat the full fit of the entry with raw-light times and a starting tilt near 2.6 degrees. At this tilt the eclipse length reacts much more strongly to any turn of the binary, so the constant Kepler eclipses will limit the orbit more tightly.
- Radial velocities remain the direct test: the entry predicts a swing of 2.2 km/s over 270 days.
