---
parent: three-double-period-variables
id: pulsating-stars-not-a-close-binary
title: "All three stars pulsate, and the proposed 87-minute binary does not fit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The second cycles are real. In all three stars the main cycle is 1.35 to 1.5 times stronger in green than in red, as in known pulsating stars and unlike most close binaries. Gaia DR4 puts Gaia 8588 so far away that it is about four times too large for an 87-minute orbit."
reproduce:
  command: cd findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/run.sh
      label: "Runs every test"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/get.py
      label: "ZTF light curves and TESS cutouts"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/tap.py
      label: "Gaia archive queries"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/dr4.csv
      label: "Gaia DR4 values of the three stars"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/gaia.csv
      label: "Gaia DR3 neighbours"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/tlc.py
      label: "TESS light curves"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/tlc.txt
      label: "Its output"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/freq.py
      label: "Both cycles by band and sector, and sum frequencies"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/freq.txt
      label: "Its output"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/modes.py
      label: "More cycles in TESS"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/modes.txt
      label: "Its output"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/colour.py
      label: "Green to red ratio against known stars"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/colour.txt
      label: "Its output"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/orbit.py
      label: "Star size against orbit size"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/orbit.txt
      label: "Its output"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/plot.py
      label: "Plot tables"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/p_DSCT.csv
      label: "Plot: known pulsators"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/p_EW.csv
      label: "Plot: known close binaries"
    - path: findings/followups/three-double-period-variables/code/pulsating-stars-not-a-close-binary/p_main.csv
      label: "Plot: the three stars"
  data_inputs: "ZTF light curves from IRSA; TESS cutouts from MAST; Gaia DR3 and DR4; ZTF variable star catalogue of Chen et al. 2020; tables of Lin et al. 2026"
plot:
  mode: scatter
  x_label: "Colour g - r (mag)"
  y_label: "Strength in green divided by strength in red"
  series:
    - label: "Known pulsating stars"
      color: "#9CC3E6"
      style: points
      points:
        - [0.056, 1.451]
        - [0.095, 1.65]
        - [0.083, 1.539]
        - [0.133, 1.444]
        - [0.078, 1.17]
        - [0.123, 1.469]
        - [0.036, 1.231]
        - [0.099, 1.483]
        - [0.043, 1.375]
        - [0.069, 1.879]
        - [0.024, 1.439]
        - [0.008, 1.452]
        - [0.038, 1.839]
        - [0.077, 1.038]
        - [0.046, 1.47]
        - [0.086, 1.509]
        - [0.07, 1.434]
        - [0.107, 1.511]
        - [0.065, 1.361]
        - [0.106, 1.485]
        - [0.069, 1.421]
        - [0.089, 1.648]
        - [0.102, 1.393]
        - [0.142, 1.598]
        - [0.068, 1.41]
        - [0.113, 1.239]
        - [0.023, 1.446]
        - [0.06, 1.286]
        - [0.139, 1.341]
        - [0.04, 1.461]
        - [0.068, 1.321]
        - [0.095, 1.48]
        - [0.118, 1.5]
        - [0.037, 1.513]
        - [0.018, 1.465]
        - [0.058, 1.456]
        - [0.113, 1.302]
        - [0.054, 1.36]
        - [-0.045, 1.365]
        - [0.15, 1.49]
        - [0.055, 1.49]
        - [0.112, 1.192]
        - [0.144, 1.453]
        - [0.062, 1.485]
        - [0.055, 1.576]
        - [0.038, 1.455]
        - [0.146, 1.346]
        - [0.065, 1.467]
        - [0.117, 1.5]
        - [0.147, 1.414]
        - [0.074, 1.241]
        - [0.116, 1.36]
        - [0.044, 1.419]
        - [0.075, 1.702]
        - [0.023, 1.583]
        - [0.075, 1.444]
        - [0.149, 1.543]
        - [0.041, 1.369]
        - [0.05, 1.385]
        - [0.109, 1.341]
        - [0.119, 1.272]
        - [0.021, 1.387]
        - [0.06, 1.459]
        - [0.125, 1.497]
        - [0.083, 1.505]
        - [0.095, 1.474]
        - [0.033, 1.387]
        - [0.036, 1.664]
        - [0.148, 1.604]
        - [-0.007, 1.425]
        - [0.12, 1.604]
        - [0.08, 1.484]
        - [0.102, 1.491]
        - [0.113, 1.647]
        - [0.049, 1.505]
        - [0.083, 1.026]
        - [0.065, 1.462]
        - [0.096, 1.21]
        - [0.093, 1.53]
        - [0.103, 1.523]
        - [0.118, 1.619]
        - [0.015, 1.449]
        - [0.098, 1.253]
        - [0.14, 1.225]
        - [0.047, 1.322]
        - [0.079, 1.522]
        - [0.115, 1.325]
        - [0.101, 1.595]
        - [-0.013, 1.441]
        - [0.127, 1.402]
        - [0.06, 1.486]
        - [0.079, 1.393]
        - [0.022, 1.503]
        - [0.07, 1.467]
        - [0.075, 1.421]
        - [0.087, 1.365]
        - [0.135, 1.466]
        - [0.087, 1.462]
        - [0.123, 1.464]
        - [0.091, 1.706]
        - [0.004, 1.358]
        - [0.053, 1.49]
        - [0.067, 1.402]
        - [0.073, 1.315]
        - [0.142, 1.479]
        - [0.119, 1.545]
        - [0.05, 1.452]
        - [0.005, 1.435]
        - [0.03, 1.504]
        - [0.125, 1.421]
        - [0.091, 1.489]
        - [0.037, 1.412]
        - [0.072, 1.392]
        - [0.104, 1.369]
        - [0.085, 1.589]
        - [0.027, 1.476]
        - [0.097, 1.37]
        - [0.072, 1.258]
        - [0.038, 1.587]
        - [0.094, 1.422]
        - [0.067, 1.351]
        - [0.027, 1.56]
        - [0.003, 1.463]
        - [0.075, 1.483]
        - [0.075, 1.539]
        - [0.077, 1.61]
        - [0.117, 1.518]
        - [0.048, 1.406]
        - [0.007, 1.412]
        - [0.069, 1.668]
        - [0.055, 1.422]
        - [0.038, 1.373]
        - [0.143, 1.43]
        - [0.02, 1.464]
        - [0.05, 1.726]
        - [0.031, 1.402]
        - [0.08, 1.485]
        - [0.113, 1.393]
        - [0.059, 1.531]
        - [0.077, 1.672]
        - [0.09, 1.526]
        - [0.064, 1.481]
        - [0.071, 1.352]
        - [0.106, 1.465]
        - [0.0, 1.309]
        - [0.147, 1.478]
        - [0.147, 1.52]
        - [0.143, 1.456]
        - [-0.015, 1.431]
        - [0.009, 1.477]
    - label: "Known contact binaries"
      color: "#C9C9C9"
      style: points
      points:
        - [-0.008, 1.09]
        - [0.056, 1.161]
        - [0.131, 1.037]
        - [0.079, 1.316]
        - [-0.058, 1.164]
        - [0.147, 0.9]
        - [0.132, 0.968]
        - [-0.006, 0.685]
        - [0.076, 1.019]
        - [0.148, 0.971]
        - [0.146, 0.989]
        - [0.136, 0.817]
        - [-0.029, 0.869]
        - [0.123, 1.236]
        - [-0.005, 1.036]
        - [-0.018, 1.262]
        - [0.142, 0.897]
        - [-0.067, 0.703]
        - [0.103, 1.033]
        - [-0.034, 0.921]
        - [0.051, 0.915]
        - [0.075, 1.607]
        - [0.057, 1.103]
        - [0.146, 1.0]
        - [0.121, 1.257]
        - [-0.008, 1.107]
        - [0.106, 0.954]
        - [-0.01, 1.094]
        - [0.131, 0.92]
        - [0.102, 1.141]
        - [-0.106, 1.088]
        - [0.129, 1.26]
        - [0.088, 0.6]
        - [0.127, 1.053]
        - [0.044, 0.893]
        - [0.136, 0.885]
        - [0.038, 1.256]
        - [-0.011, 1.033]
        - [-0.121, 1.078]
        - [0.078, 1.414]
        - [0.113, 1.055]
        - [-0.041, 1.108]
        - [0.149, 1.062]
        - [0.146, 1.313]
        - [-0.036, 1.009]
        - [0.039, 1.092]
        - [0.096, 1.086]
        - [-0.09, 1.061]
        - [-0.006, 1.436]
        - [0.0, 1.318]
        - [0.149, 1.06]
        - [0.028, 1.361]
        - [0.103, 0.964]
        - [0.007, 1.403]
        - [0.134, 1.061]
        - [0.116, 1.098]
        - [0.033, 1.308]
        - [0.127, 1.124]
        - [0.134, 1.244]
        - [0.046, 1.087]
        - [0.092, 1.034]
        - [0.029, 1.075]
        - [0.14, 0.902]
        - [0.142, 1.037]
        - [-0.099, 0.851]
        - [0.136, 0.817]
        - [0.052, 1.063]
        - [0.146, 0.98]
        - [0.048, 0.989]
        - [-0.01, 1.487]
        - [-0.003, 1.007]
        - [0.129, 1.278]
        - [0.017, 1.361]
        - [0.147, 0.763]
        - [0.121, 1.054]
        - [0.101, 1.01]
        - [0.117, 1.163]
        - [0.082, 0.874]
        - [0.031, 1.005]
        - [0.07, 0.943]
        - [0.128, 1.024]
        - [0.135, 0.838]
        - [0.143, 0.98]
        - [0.147, 0.981]
        - [0.09, 0.559]
        - [-0.068, 0.853]
        - [0.128, 0.974]
        - [-0.005, 1.39]
        - [0.117, 0.975]
        - [0.089, 0.955]
        - [-0.015, 1.559]
        - [0.119, 0.988]
        - [0.14, 1.068]
        - [0.084, 1.519]
        - [0.023, 1.348]
        - [0.057, 1.018]
        - [0.039, 1.097]
        - [0.056, 1.091]
        - [0.093, 1.033]
        - [0.002, 1.074]
        - [0.091, 1.046]
        - [-0.055, 1.089]
        - [0.14, 1.294]
        - [0.141, 0.938]
        - [0.119, 0.994]
        - [0.029, 0.981]
        - [0.052, 0.672]
        - [0.03, 1.0]
        - [-0.092, 1.149]
        - [0.11, 1.008]
        - [0.085, 1.028]
        - [0.148, 0.952]
        - [0.102, 0.983]
        - [0.138, 0.797]
        - [0.086, 0.955]
        - [0.147, 1.066]
        - [-0.005, 1.553]
        - [0.044, 1.6]
        - [0.083, 1.358]
        - [-0.032, 1.007]
        - [0.103, 1.032]
        - [0.141, 1.774]
        - [0.021, 1.03]
        - [0.118, 0.979]
        - [0.013, 1.158]
        - [-0.046, 1.035]
        - [0.104, 1.004]
        - [0.128, 0.882]
        - [0.13, 0.985]
        - [0.12, 1.202]
        - [0.024, 1.054]
        - [0.143, 1.049]
        - [-0.07, 1.2]
        - [-0.062, 1.319]
        - [0.114, 0.921]
        - [0.092, 1.131]
        - [0.015, 1.371]
        - [0.078, 1.031]
        - [-0.03, 1.049]
        - [0.023, 1.333]
        - [-0.002, 1.456]
        - [0.137, 1.048]
        - [0.128, 1.01]
        - [0.073, 0.992]
        - [0.048, 1.457]
        - [0.134, 1.055]
        - [0.123, 0.897]
        - [0.096, 1.119]
        - [0.141, 0.929]
        - [0.028, 1.354]
    - label: "The three stars, main cycle"
      color: "#C2410C"
      style: points
      points:
        - [-0.007, 1.37]
        - [-0.055, 1.5]
        - [-0.097, 1.35]
evidence:
  - label: "Green to red strength of the main cycle"
    value: "1.37 ± 0.06, 1.50 ± 0.11 and 1.35 ± 0.04"
  - label: "Same ratio for known stars"
    value: "pulsators 1.45 (483 stars), contact binaries 1.04 (429 stars)"
  - label: "Gaia DR4 parallax of Gaia 8588"
    value: "-0.030 ± 0.044 mas (DR3: 0.157 ± 0.065)"
  - label: "Size of Gaia 8588 against an 87-minute orbit"
    value: "at least 1.0 to 1.4 Sun; the orbit allows 0.36"
  - label: "Second cycle of Gaia 4567"
    value: "also in TESS Sectors 25 and 26, not used before"
  - label: "Third cycle of Gaia 4567"
    value: "53.02 min in TESS Sectors 52 and 79"
  - label: "Sum of both cycles as one frequency"
    value: "not seen in any star; the test is too weak"
---

## Findings

**The second cycles are real. All three stars look like pulsating stars. The idea that one of them, Gaia 8588, is a close binary with an 87-minute orbit does not work: the star is far too large for that orbit.**

The entry says Gaia 8588 "may be a close binary", after a catalogue by Lin et al. (2026). It leaves the cause of all six cycles open. We tested this with new data.

**1. The colour of the cycles fits pulsation.** A pulsating star changes its temperature, so it varies more in green than in red. In a close binary the shape of the star changes, and both colours vary by nearly the same amount. We compared the three stars with known stars of similar colour in the ZTF catalogue of Chen et al. (2020).

| Star or group | Green / red strength |
|---|---|
| 483 known pulsating stars (type DSCT) | 1.45 (68% lie between 1.35 and 1.55) |
| 429 known contact binaries (type EW) | 1.04 (68% lie between 0.95 and 1.28) |
| Gaia 4607, main and second cycle | 1.37 ± 0.06 and 1.35 ± 0.08 |
| Gaia 8588, main and second cycle | 1.50 ± 0.11 and 1.24 ± 0.16 |
| Gaia 4567, main and second cycle | 1.35 ± 0.04 and 1.17 ± 0.37 |

The green and red cycles also run in step, within 2% of a cycle for every main cycle.

**2. Gaia 8588 is too big for the orbit.** Lin et al. used the parallax of Gaia DR3, 0.157 ± 0.065 mas, and placed the star near the hot subdwarfs. Gaia DR4 gives -0.030 ± 0.044 mas. The star is therefore very far away, and must be large and bright.

| Gaia 8588 | Radius (Sun = 1) |
|---|---|
| Star, if it is as near as DR4 allows (3 sigma, 9.9 kpc) | 1.4 (1.0 to 1.7 for 10,100 to 7,800 K) |
| Largest star of 1.5 solar masses that fits an 87.4-minute orbit | 0.36 |
| Largest star of 0.5 solar masses that fits | 0.25 |

To fit, the star would need a parallax near 0.4 mas. DR4 excludes that by about 9 sigma. The two other stars would also be too big for an orbit of twice their main cycle.

**3. The second cycles in TESS.** We made our own light curves from all TESS images. The entry used Sectors 53, 79 and 80 for Gaia 4607 and Sectors 52 and 79 for Gaia 4567.

| Star | Sector | Main cycle (parts per 1,000) | Second cycle | Error |
|---|---|---|---|---|
| 4567 | **25** | 15.5 | 2.75 | 0.11 |
| 4567 | **26** | 16.9 | 3.18 | 0.14 |
| 4567 | 52 | 15.8 | 2.13 | 0.09 |
| 4567 | 79 | 16.2 | 2.24 | 0.07 |
| 4607 | **25** | 5.4 | 2.7 | 0.8 |
| 4607 | **26** | 3.9 | 6.0 | 1.1 |
| 4607 | **40** | 3.5 | 1.2 | 0.8 |
| 4607 | **52** | 4.6 | 2.8 | 0.6 |
| 4607 | 53, 79, 80 | 4.1 to 5.1 | 2.9 to 4.7 | 0.4 to 0.7 |

Sectors in bold are new. Gaia 8588 is faint in TESS. Its main cycle is seen in five sectors at 3 to 7 sigma, and its second cycle at only 1.6 to 3.5 sigma. So for this star the second cycle rests on Gaia and ZTF.

**4. Gaia 4567 has at least one more cycle.** After removing the two known cycles, TESS shows half the main period (22.85 minutes) and a new cycle at 53.02 minutes, both in Sector 52 and in Sector 79. The new one has 0.47 and 0.58 parts per 1,000. The highest peak in shuffled data was 0.43 and 0.32. Three cycles close together are normal for a pulsating star. The 73.776-minute cycle listed by Gaia is not there: 0.04 parts per 1,000 in Sector 79.

**5. Old, fast stars.** Gaia 4607 and Gaia 4567 cross the sky at about 175 and 273 km/s. Gaia 8588 has at least 220 km/s if DR4 is right. Such speeds are typical of the old stars of the halo. Pulsating stars of this kind, with these short periods, are known as SX Phoenicis stars. This name is our suggestion, and a spectrum is needed to confirm it.

**6. One star or two?** The entry asks for images that separate the neighbours. For Gaia 4607 and Gaia 8588, ZTF already does this well. Both cycles are strong there, and Gaia lists no star brighter than magnitude 20.5 within 4 arcsec of Gaia 4607 or within 45 arcsec of Gaia 8588. For Gaia 4567 the nearest one is 20 arcsec away, but its second cycle is weak in ZTF (3 to 5 mmag in green, 2.8 times the noise). In TESS a neighbour could still add to it.

We also looked for the sum of the two frequencies. It appears when one star makes both cycles. We did not find it in any star. We would expect less than 1 mmag, below what these data can show, so this test says nothing either way.

## Controls

- **Known stars.** The colour test separates pulsating stars and contact binaries well, but not perfectly: 95% of the contact binaries lie between 0.70 and 1.54.
- **Half the main frequency.** A binary with two unequal halves would show a signal at twice the main period. We see none in Gaia 8588 (1.6 mmag or less in green, against 28.5 for the main cycle).
- **Periods.** Our ZTF fits give the same periods as the entry within 0.0002 minutes.
- **Shuffled data.** The limits in part 4 come from 12 shuffled light curves per case.

## Limits

- The radius uses an estimated temperature of 8,600 K from Gaia. We show the range from 7,800 to 10,100 K. No spectrum was found in SDSS.
- The orbit test assumes that the star which varies is the bright one that we see. A faint, hidden binary next to it is not excluded.
- The second cycle of Gaia 4567 looks 25% weaker in 2022 and 2024 than in 2020. The older data have a slower cadence, so this may not be real.
- We left out Sector 48 for Gaia 8588, because almost no light was measured there.

## Next steps

- A spectrum of each star. It would show the low metal content of a halo star, and constant or slowly changing speeds in Gaia 8588.
- Lin et al. list 147 candidates for close binaries. Their distances could be checked again with Gaia DR4 in the same way.
