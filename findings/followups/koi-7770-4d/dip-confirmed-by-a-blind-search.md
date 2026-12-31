---
parent: koi-7770-4d
id: dip-confirmed-by-a-blind-search
title: "KOI-7770.01: a blind search with other code finds the same dip"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Our own code finds the dip again at 11 sigma, and it is the strongest of 36,052 periods in a blind search. Its depth is steady over four years and over the detector. Gaia speeds rule out a companion above about 105 Jupiter masses. The pixels remain the weak point."
reproduce:
  command: cd findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/fetch.sh
      label: "Fetches the Kepler data and star lists"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/fetch_tess.sh
      label: "Fetches the TESS light"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/fetch_gaia.sh
      label: "Fetches the Gaia speeds"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/tap.py
      label: "Gaia archive query"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/run.sh
      label: "Runs every test"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/gp.py
      label: "Models the star, measures a dip at every moment"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/test.py
      label: "Depth, parts, other clocks"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/blind.py
      label: "Blind search"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/extra.py
      label: "First year, plot files"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/rv.py
      label: "Gaia speeds"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/rv.txt
      label: "Its output"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/clock.py
      label: "Other stars with the same clock"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/clock.txt
      label: "Its output"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/tess.py
      label: "TESS test"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/dip_corrected_7770.txt
      label: "Output of test.py, corrected light"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/dip_uncorrected_7770.txt
      label: "Output of test.py, uncorrected light"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/blind_7770.txt
      label: "Output of blind.py"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/tess_7770.txt
      label: "Output of tess.py"
    - path: findings/followups/koi-7770-4d/code/dip-confirmed-by-a-blind-search/p_scan.csv
      label: "Plot: blind search"
  data_inputs: "Kepler long-cadence light (MAST), TESS light (MAST), Gaia DR4, KOI table, Kepler eclipsing binary catalogue"
plot:
  mode: scatter
  x_label: "Period (days)"
  y_label: "Strongest dip (sigma)"
  series:
    - label: "Blind search"
      color: "#2563EB"
      style: line
      points:
        - [2.0124, 3.83]
        - [2.0375, 3.55]
        - [2.0587, 3.06]
        - [2.0781, 3.28]
        - [2.0943, 3.46]
        - [2.1027, 3.78]
        - [2.1332, 3.4]
        - [2.1546, 3.42]
        - [2.17, 4.07]
        - [2.1857, 4.04]
        - [2.2065, 3.4]
        - [2.229, 3.77]
        - [2.2494, 3.8]
        - [2.2704, 3.84]
        - [2.2919, 3.18]
        - [2.3121, 3.71]
        - [2.3256, 3.83]
        - [2.3571, 3.81]
        - [2.3655, 4.44]
        - [2.3983, 3.35]
        - [2.4062, 3.8]
        - [2.4379, 3.35]
        - [2.4421, 3.62]
        - [2.4695, 4.07]
        - [2.4995, 3.5]
        - [2.5111, 4.02]
        - [2.5345, 4.08]
        - [2.5407, 3.86]
        - [2.5711, 3.28]
        - [2.5904, 3.2]
        - [2.6171, 3.56]
        - [2.6327, 3.87]
        - [2.6518, 3.81]
        - [2.6611, 4.02]
        - [2.6992, 4.03]
        - [2.7072, 4.44]
        - [2.7275, 3.87]
        - [2.7479, 3.51]
        - [2.7687, 3.57]
        - [2.7807, 3.2]
        - [2.8061, 3.53]
        - [2.8234, 3.58]
        - [2.8437, 3.44]
        - [2.8695, 3.57]
        - [2.8812, 3.29]
        - [2.9194, 3.68]
        - [2.9312, 3.79]
        - [2.9466, 4.58]
        - [2.9767, 3.61]
        - [2.9814, 3.53]
        - [3.0022, 3.74]
        - [3.0385, 3.59]
        - [3.0525, 3.89]
        - [3.0764, 3.35]
        - [3.0907, 4.06]
        - [3.1118, 3.08]
        - [3.1345, 3.92]
        - [3.145, 4.03]
        - [3.1625, 3.64]
        - [3.1808, 3.77]
        - [3.2046, 3.76]
        - [3.2245, 3.61]
        - [3.2568, 3.52]
        - [3.2627, 3.34]
        - [3.2826, 3.7]
        - [3.305, 3.26]
        - [3.3313, 4.06]
        - [3.3543, 3.57]
        - [3.3749, 3.91]
        - [3.3947, 3.23]
        - [3.4055, 4.18]
        - [3.4201, 3.68]
        - [3.448, 3.61]
        - [3.4698, 3.68]
        - [3.4939, 4.4]
        - [3.5093, 3.93]
        - [3.5234, 3.73]
        - [3.5482, 9.94]
        - [3.5751, 4.24]
        - [3.5991, 4.13]
        - [3.6027, 3.61]
        - [3.6204, 3.58]
        - [3.6412, 3.73]
        - [3.6646, 4.45]
        - [3.6809, 3.59]
        - [3.7043, 3.83]
        - [3.7212, 4.02]
        - [3.7494, 3.48]
        - [3.7697, 3.93]
        - [3.7845, 3.38]
        - [3.8069, 3.4]
        - [3.8369, 3.98]
        - [3.8414, 4.15]
        - [3.8617, 3.44]
        - [3.89, 3.37]
        - [3.9156, 4.31]
        - [3.9233, 3.94]
        - [3.9462, 3.42]
        - [3.9716, 3.67]
        - [3.9947, 3.99]
        - [4.0083, 4.08]
        - [4.0216, 3.95]
        - [4.0491, 3.68]
        - [4.0722, 4.25]
        - [4.0869, 3.53]
        - [4.1096, 3.63]
        - [4.1363, 3.82]
        - [4.1439, 3.56]
        - [4.1788, 3.55]
        - [4.187, 3.35]
        - [4.2183, 3.61]
        - [4.2248, 3.68]
        - [4.2499, 3.61]
        - [4.2607, 4.15]
        - [4.2844, 3.57]
        - [4.3166, 3.61]
        - [4.3365, 3.5]
        - [4.3408, 3.1]
        - [4.3713, 3.45]
        - [4.395, 4.36]
        - [4.4129, 3.9]
        - [4.437, 3.65]
        - [4.4461, 3.96]
        - [4.4702, 4.0]
        - [4.4926, 3.75]
        - [4.5037, 3.9]
        - [4.5353, 3.77]
        - [4.557, 3.95]
        - [4.5603, 3.88]
        - [4.5823, 4.01]
        - [4.6047, 3.67]
        - [4.6329, 3.5]
        - [4.6514, 3.71]
        - [4.6755, 3.11]
        - [4.6849, 4.78]
        - [4.7044, 4.17]
        - [4.731, 4.29]
        - [4.7413, 4.27]
        - [4.7736, 4.15]
        - [4.7881, 3.55]
        - [4.8033, 3.55]
        - [4.8382, 3.69]
        - [4.8546, 3.57]
        - [4.8703, 3.22]
        - [4.8923, 3.65]
        - [4.9128, 3.68]
        - [4.9328, 3.47]
        - [4.9487, 3.93]
        - [4.9769, 3.89]
        - [4.9985, 3.74]
        - [5.0065, 3.93]
        - [5.0275, 3.26]
        - [5.0473, 4.19]
        - [5.0688, 4.12]
        - [5.0963, 3.99]
        - [5.1177, 3.34]
        - [5.1264, 3.4]
        - [5.1456, 3.72]
        - [5.1716, 3.12]
        - [5.186, 3.56]
        - [5.2173, 3.67]
        - [5.229, 4.04]
        - [5.2519, 3.42]
        - [5.2735, 4.31]
        - [5.2993, 3.56]
        - [5.3135, 3.5]
        - [5.3223, 4.78]
        - [5.3554, 4.26]
        - [5.3789, 3.45]
        - [5.3981, 3.88]
        - [5.4078, 3.87]
        - [5.4298, 3.69]
        - [5.4514, 4.21]
        - [5.4623, 3.19]
        - [5.4995, 3.48]
        - [5.5054, 3.13]
        - [5.5387, 3.92]
        - [5.5575, 3.62]
        - [5.5757, 3.72]
        - [5.5944, 3.64]
        - [5.6094, 3.55]
        - [5.6315, 3.61]
        - [5.6471, 4.34]
        - [5.666, 3.63]
        - [5.6853, 4.2]
        - [5.7036, 3.86]
        - [5.735, 3.75]
        - [5.7532, 3.4]
        - [5.7699, 3.51]
        - [5.7978, 3.85]
        - [5.8105, 3.92]
        - [5.8214, 3.71]
        - [5.8542, 3.57]
        - [5.8652, 4.09]
        - [5.8933, 4.49]
        - [5.9033, 3.93]
        - [5.9363, 3.35]
        - [5.9528, 3.79]
        - [5.9626, 4.1]
        - [5.9882, 4.19]
        - [6.0, 3.17]
        - [6.0269, 3.76]
        - [6.0509, 3.49]
        - [6.0617, 3.37]
        - [6.0831, 4.03]
        - [6.1139, 4.21]
        - [6.1363, 3.56]
        - [6.153, 3.34]
        - [6.1794, 4.53]
        - [6.1902, 3.29]
        - [6.2088, 4.05]
        - [6.221, 3.55]
        - [6.2563, 3.46]
        - [6.2689, 3.98]
        - [6.2913, 3.64]
        - [6.3113, 3.57]
        - [6.3248, 3.56]
        - [6.3597, 3.48]
        - [6.3747, 3.38]
        - [6.3907, 3.22]
        - [6.4156, 4.22]
        - [6.4382, 3.45]
        - [6.4489, 3.37]
        - [6.4798, 3.41]
        - [6.4801, 3.5]
        - [6.5021, 3.71]
        - [6.5285, 3.96]
        - [6.5513, 3.9]
        - [6.5794, 3.82]
        - [6.5995, 3.75]
        - [6.6163, 3.21]
        - [6.6325, 4.12]
        - [6.6456, 3.68]
        - [6.6688, 4.1]
        - [6.695, 4.21]
        - [6.7184, 3.46]
        - [6.7355, 3.77]
        - [6.7523, 3.9]
        - [6.7641, 3.88]
        - [6.7838, 3.5]
        - [6.8147, 3.85]
        - [6.8248, 3.59]
        - [6.8568, 3.58]
        - [6.8789, 3.25]
        - [6.8826, 3.78]
        - [6.9075, 4.06]
        - [6.9242, 3.76]
        - [6.9573, 3.73]
        - [6.9642, 3.88]
        - [6.99, 3.55]
        - [7.0182, 3.94]
        - [7.0323, 4.34]
        - [7.0578, 3.47]
        - [7.0653, 3.69]
        - [7.0963, 6.69]
        - [7.1141, 4.22]
        - [7.1252, 3.39]
        - [7.143, 3.54]
        - [7.1692, 3.81]
        - [7.184, 4.0]
        - [7.2139, 3.87]
        - [7.2384, 4.25]
        - [7.2468, 3.54]
        - [7.2601, 3.56]
        - [7.2987, 3.41]
        - [7.3137, 3.44]
        - [7.3235, 3.96]
        - [7.3566, 3.46]
        - [7.3665, 4.0]
        - [7.3856, 3.17]
        - [7.4081, 3.35]
        - [7.4276, 3.33]
        - [7.4452, 3.38]
        - [7.4708, 3.76]
        - [7.4885, 3.83]
        - [7.5136, 3.9]
        - [7.522, 4.11]
        - [7.5516, 3.66]
        - [7.5712, 3.98]
        - [7.598, 3.6]
        - [7.6034, 3.89]
        - [7.6343, 4.09]
        - [7.6524, 3.57]
        - [7.6702, 3.64]
        - [7.699, 3.93]
        - [7.719, 4.03]
        - [7.7252, 3.65]
        - [7.7528, 3.81]
        - [7.7705, 3.78]
        - [7.7948, 3.77]
        - [7.807, 3.51]
        - [7.8241, 3.57]
        - [7.8525, 3.77]
        - [7.8756, 3.38]
        - [7.8992, 3.89]
        - [7.9024, 3.72]
        - [7.9289, 4.26]
        - [7.959, 4.31]
        - [7.9765, 4.49]
        - [7.9889, 4.03]
        - [8.0039, 3.64]
        - [8.0229, 3.71]
        - [8.0455, 3.71]
        - [8.0635, 3.48]
        - [8.0815, 3.49]
        - [8.1166, 3.51]
        - [8.1289, 4.2]
        - [8.142, 3.4]
        - [8.1766, 3.65]
        - [8.1981, 3.16]
        - [8.2106, 4.0]
        - [8.2278, 3.42]
        - [8.2425, 4.11]
        - [8.2779, 3.83]
        - [8.2872, 3.53]
        - [8.3161, 3.76]
        - [8.3347, 3.64]
        - [8.3518, 4.82]
        - [8.366, 3.39]
        - [8.3877, 3.39]
        - [8.4012, 3.32]
        - [8.4305, 3.86]
        - [8.4474, 3.46]
        - [8.4784, 3.68]
        - [8.4996, 4.06]
        - [8.5, 4.08]
        - [8.5217, 3.57]
        - [8.5556, 3.8]
        - [8.5743, 3.65]
        - [8.5958, 3.39]
        - [8.6173, 3.5]
        - [8.6346, 4.02]
        - [8.6504, 3.66]
        - [8.6644, 4.31]
        - [8.6888, 3.36]
        - [8.7167, 3.52]
        - [8.7347, 4.15]
        - [8.7581, 3.28]
        - [8.7608, 3.23]
        - [8.7929, 3.88]
        - [8.8091, 3.85]
        - [8.826, 3.74]
        - [8.8473, 3.47]
        - [8.8635, 3.5]
        - [8.8904, 3.62]
        - [8.9111, 3.59]
        - [8.939, 3.6]
        - [8.9518, 3.97]
        - [8.9786, 4.03]
        - [8.9975, 3.59]
        - [9.0075, 3.76]
        - [9.0349, 3.83]
        - [9.0583, 3.87]
        - [9.0717, 3.43]
        - [9.0859, 4.31]
        - [9.1058, 3.87]
        - [9.1363, 3.78]
        - [9.1473, 3.6]
        - [9.1763, 3.52]
        - [9.1948, 3.14]
        - [9.201, 4.31]
        - [9.2294, 3.73]
        - [9.2401, 3.4]
        - [9.2636, 3.29]
        - [9.286, 3.84]
        - [9.3051, 3.44]
        - [9.3375, 3.39]
        - [9.3505, 3.65]
        - [9.3659, 3.68]
        - [9.3919, 4.01]
        - [9.4091, 3.74]
        - [9.4221, 3.39]
        - [9.4579, 4.03]
        - [9.4736, 3.93]
        - [9.4863, 3.49]
        - [9.5164, 3.35]
        - [9.5351, 3.73]
        - [9.5402, 3.81]
        - [9.5799, 3.42]
        - [9.5906, 3.56]
        - [9.618, 3.28]
        - [9.6301, 3.69]
        - [9.6563, 3.56]
        - [9.6606, 3.36]
        - [9.6878, 3.8]
        - [9.7095, 3.49]
        - [9.7273, 3.75]
        - [9.7451, 3.37]
        - [9.7647, 4.14]
        - [9.7974, 3.4]
        - [9.8193, 3.71]
        - [9.8255, 3.72]
        - [9.8452, 3.77]
        - [9.8752, 3.62]
        - [9.8897, 3.75]
        - [9.9154, 3.79]
        - [9.9286, 3.78]
        - [9.9437, 3.91]
        - [9.9784, 3.65]
        - [9.9967, 4.47]
evidence:
  - label: "Depth"
    value: "79 ± 7 ppm (entry: 77 ± 6)"
  - label: "Strength"
    value: "11.2 sigma (400 other clocks: at most 2.4)"
  - label: "Blind search"
    value: "3.5482 days, 9.9 sigma; with it taken out at most 4.7"
  - label: "Shallow detector position"
    value: "72 ± 14 ppm (entry: 48 ± 12)"
  - label: "Companion on this orbit"
    value: "below about 105 Jupiter masses (Gaia DR4 speeds, 3 sigma)"
---

## Findings

**The dip of KOI-7770.01 is real. We found it again with our own code, at 11 sigma, and a blind search finds the same clock. It keeps its depth for four years.**

We downloaded the Kepler light again and wrote a separate program. It describes the star's own variation as random noise with a memory (a Gaussian process) and fits all points of a quarter at once. The clock comes from the entry. The length was set to 3.5 hours; the entry found 3.2.

| Test | Corrected light | Uncorrected light | Entry |
|---|---|---|---|
| Depth | 79 ± 7 ppm | 81 ± 7 ppm | 77 ± 6 ppm |
| Strength | 11.2 sigma | 11.5 sigma | 12.8 sigma |
| Even dips | 83 ± 10 ppm | 84 ± 10 ppm | 71 ± 9 ppm |
| Odd dips | 75 ± 10 ppm | 79 ± 10 ppm | 82 ± 8 ppm |
| Quarters 1 to 4 | 76 ± 15 ppm | 76 ± 15 ppm | 72 ± 13 ppm |
| Quarters 5 to 8 | 74 ± 14 ppm | 77 ± 14 ppm | 64 ± 12 ppm |
| Quarters 9 to 12 | 92 ± 14 ppm | 96 ± 14 ppm | 97 ± 12 ppm |
| Quarters 13 to 17 | 74 ± 13 ppm | 75 ± 13 ppm | 75 ± 11 ppm |

**Blind search.** NASA rejected the signal because other events in the same light looked as strong. We searched 36,052 periods between 2 and 10 days without using the clock. The strongest was 3.5482 days, with 9.9 sigma. The next was twice this period, which is the same signal. With the dip taken out, the strongest one left was 4.7 sigma, and brightenings were as strong (5.2). So no other event comes near it.

**The shallow detector position.** The entry noted that one of the four places on the detector shows a shallower dip (48 ± 12 ppm). We get 72 ± 14 ppm there, and 72 to 88 ppm at the other three. We see no difference between them.

**Clock.** In each of the four groups of quarters, the deepest dip comes on time, within half an hour.

**Speeds.** Gaia DR4 gives the speed of the star at 41 usable visits. Two are wild (-194 and 245 km/s) and were left out. The swing in step with the dip is -8.2 ± 5.0 km/s; a companion would give a positive value. The upper limit is 11.7 km/s (3 sigma), or a companion of about 105 Jupiter masses. So nearly every kind of star is ruled out on this orbit. A planet is far below this limit.

## Controls

- **Other clocks.** At 400 other clocks the strongest dip was 2.4 sigma (corrected light) and the scatter was 0.99. So our errors are about right.
- **Another star with the same clock.** We compared 9,564 KOIs and 3,001 Kepler eclipsing binaries, also at simple multiples of the period. Two KOIs have nearly the same period, but they are about 8 degrees away and their dips come 40 hours or more off. None has dips at the same time.
- **A second star.** The same program also finds both signals of KOI-3226, one of which is a listed NASA candidate.

## Tests that did not work

- **TESS.** Nine TESS sectors give 59 ± 169 ppm. TESS is far too noisy for this dip, so this says nothing.

## Limits

- We used the same Kepler photons as the entry. Our test checks the method, not the telescope.
- The depth depends on the length used: 62 ppm for 2.6 hours and 45 ppm for 4.6 hours (9.3 and 6.0 sigma).
- We did not repeat the pixel test. The entry places the dip on this star with 4.6 sigma, and this stays its weakest point.
- We did not repeat the calculated chance of 7% for something other than a planet of this star.
- The speed limit does not test a faint eclipsing pair behind the star, or a planet of an unseen companion.

## Next steps

- One sharp image would show or rule out close neighbours.
- A new calculation of the chance that this is a planet, with a real model of the background stars, could then follow.
