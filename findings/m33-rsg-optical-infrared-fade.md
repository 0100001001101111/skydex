---
id: m33-rsg-optical-infrared-fade
name: Optical fading and infrared reddening at an M33 red supergiant
short_description: A red supergiant faded to half its early red brightness as an infrared source at the same position grew redder
claim: LGGS J013310.71+302714.9 faded by 0.81 and 0.72 mag in ZTF r in 2024 and 2025. The coincident unresolved NEOWISE source reddened by 0.139 mag in W1−W2, with a possible association to the optical source.
claim_type: candidate
kind: stellar variability
uat:
- Red supergiant stars
- Infrared photometry
- Stellar photometry
moving: false
hunt: episodic-mass-ejections-massive-stars
discoverer: Wentao Li (@VictorLiwentao)
github:
- VictorLiwentao
discovered_date: '2026-12-22'
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/m33-rsg-optical-infrared-fade/m33gal.webp
      label: "M33 · Legacy Surveys DR10 grz · 57.6′"
      crosshair: [0.650535, 0.652719]
    - src: findings/assets/m33-rsg-optical-infrared-fade/m33mid.webp
      label: "Local field · Legacy Surveys DR10 grz · 12.8′"
      crosshair: [0.5, 0.5]
    - src: findings/assets/m33-rsg-optical-infrared-fade/m33.webp
      label: "LGGS J013310.71+302714.9 · DR10 grz · 3.07′"
      crosshair: [0.5, 0.5]
  figure: findings/assets/m33-rsg-optical-infrared-fade/m33-fade.webp
  figure_caption: "The crosshair marks the same source at three scales. The curves compare flux with each band’s early baseline."
coords:
  ra_deg: 23.29445833
  dec_deg: 30.45408333
  epoch_mjd: null
identifiers:
- LGGS J013310.71+302714.9
- Gaia DR3 303282724697220096
- AllWISE J013310.64+302714.6
- ZTF 1648211400076161
- ZTF 651303400015892
viewer_data:
  # graph drawn from findings/code/m33-rsg-optical-infrared-fade/results/epochs.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "Measurements (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.5023, 16.7192], [2018.5392, 16.7134], [2018.57055, 16.7457], [2018.59576, 17.7428, 0.366], [2018.61994, 17.908, 0.622], [2018.64708, 17.9149, 0.0296], [2018.67325, 17.9708, 0.301], [2018.70154, 17.8864, 0.376], [2018.73335, 19.0883, 0.386], [2018.762, 16.8914], [2018.84294, 17.7281, 0.384], [2018.86275, 17.7501, 0.269], [2018.88765, 18.4626], [2018.91867, 17.6563], [2018.9657, 18.4558], [2018.9969, 19.0297], [2019.5426, 16.5816], [2019.5592, 19.214], [2019.58377, 19.1562], [2019.61726, 17.3882, 0.247], [2019.64589, 17.3363, 0.344], [2019.66647, 19.0029, 0.323], [2019.6963, 17.2975, 0.304], [2019.7238, 17.279, 0.275], [2019.7532, 16.3955], [2019.77114, 18.8215, 0.398], [2019.8081, 19.0646], [2019.82832, 18.907, 0.0483], [2019.8458, 18.9795], [2020.71695, 16.8358], [2020.7441, 16.8206], [2020.7553, 16.8306], [2020.8003, 16.8036], [2020.8835, 16.7959], [2020.90625, 16.7649], [2020.92483, 16.7921], [2020.9643, 16.7675], [2020.98335, 16.8107], [2021.01493, 16.7571], [2021.03953, 16.775], [2021.1093, 16.7943], [2021.1462, 16.7819], [2021.4509, 16.8644], [2021.4948, 16.8826], [2021.5167, 16.8882], [2021.5548, 16.8954], [2021.5768, 16.916], [2021.6014, 16.9361], [2021.62507, 16.9253], [2021.65523, 16.9951], [2021.68075, 17.01], [2021.70543, 17.0111], [2021.73322, 17.0341], [2021.76187, 17.028], [2021.7926, 17.0204], [2021.81193, 17.0162], [2021.84385, 17.0029, 0.0171], [2021.8651, 17.027], [2021.891, 16.9513], [2021.9185, 16.9942], [2022.1182, 16.8276], [2022.4639, 16.7284], [2022.4968, 16.766], [2022.50133, 16.7677], [2022.5693, 16.7012], [2022.5943, 16.6772], [2022.61912, 16.677], [2022.64683, 16.6451, 0.0094], [2022.67144, 16.6033, 0.0353], [2022.7102, 19.152], [2022.72981, 16.6059, 0.0128], [2022.75356, 16.5831, 0.00853], [2022.7813, 16.6356], [2022.80781, 17.1282, 0.455], [2022.83135, 17.0985, 0.196], [2022.8674, 16.6956], [2022.88678, 17.1643, 0.419], [2022.90835, 17.1952], [2022.9671, 16.7674], [2022.9865, 16.7828], [2023.0656, 16.8079], [2023.4632, 17.2981], [2023.47555, 17.2752], [2023.5317, 17.289], [2023.55627, 17.3103], [2023.5823, 17.3136], [2023.6137, 17.3151], [2023.63947, 17.3119], [2023.6641, 17.3366], [2023.69457, 17.3473], [2023.72167, 18.2685, 0.498], [2023.74223, 17.3048], [2023.7704, 17.3531], [2023.79693, 17.3439], [2023.82233, 17.3291], [2023.85366, 17.35, 0.0134], [2023.928, 17.3602], [2023.9581, 17.3119], [2023.98835, 17.4282], [2024.0376, 17.371], [2024.2189, 18.3609], [2024.40078, 18.3832, 0.00967], [2024.42154, 18.4335, 0.0208], [2024.4325, 18.4602], [2024.4571, 17.6522], [2024.5215, 17.7042], [2024.72803, 17.8117], [2025.40297, 18.2953, 0.0428], [2025.43116, 18.3479, 0.0272], [2025.47114, 18.3222, 0.0295]]
reproduce:
  command: cd findings/code/m33-rsg-optical-infrared-fade && python3 replay.py && python3 figure.py
  files:
  - path: findings/code/m33-rsg-optical-infrared-fade/presentation.py
    label: "Recreate three views of M33 and the optical and infrared light curves"
  - path: findings/code/m33-rsg-optical-infrared-fade/README.md
    label: README.md
  - path: findings/code/m33-rsg-optical-infrared-fade/replay.py
    label: replay.py
  - path: findings/code/m33-rsg-optical-infrared-fade/checks.csv
    label: checks.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/fetch.py
    label: fetch.py
  - path: findings/code/m33-rsg-optical-infrared-fade/figure.py
    label: figure.py
  - path: findings/code/m33-rsg-optical-infrared-fade/independent_plan.md
    label: independent_plan.md
  - path: findings/code/m33-rsg-optical-infrared-fade/ircheck.py
    label: ircheck.py
  - path: findings/code/m33-rsg-optical-infrared-fade/ircontrols.py
    label: ircontrols.py
  - path: findings/code/m33-rsg-optical-infrared-fade/optical_plan.md
    label: optical_plan.md
  - path: findings/code/m33-rsg-optical-infrared-fade/phot.py
    label: phot.py
  - path: findings/code/m33-rsg-optical-infrared-fade/requirements.txt
    label: requirements.txt
  - path: findings/code/m33-rsg-optical-infrared-fade/results/M31.csv
    label: M31.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/M33-1675.csv
    label: M33-1675.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/M33.csv
    label: M33.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/band_controls.csv
    label: band_controls.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/blends.csv
    label: blends.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/changes.csv
    label: changes.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/clean_m33.csv
    label: clean_m33.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/epochs.csv
    label: epochs.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/forecasts.csv
    label: forecasts.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/infrared.csv
    label: infrared.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/matched.csv
    label: matched.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/permutations.csv
    label: permutations.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/results/ps1.csv
    label: ps1.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/sources.csv
    label: sources.csv
  - path: findings/code/m33-rsg-optical-infrared-fade/ztf_sources.csv
    label: ztf_sources.csv
credit:
  observed_by: Zwicky Transient Facility, NASA NEOWISE, Pan-STARRS and DESI Legacy Imaging Surveys
  measured_by: ZTF and NEOWISE pipelines. Multiband measurements and matched controls by Wentao Li with AI assistance.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: ZTF, NEOWISE-R, Pan-STARRS, LGGS, Gaia, DESI Legacy Imaging Surveys
  release: ZTF DR24, NEOWISE-R single exposures through 2024, Pan-STARRS DR2, Gaia DR3 and Massey et al. 2021. Legacy Surveys DR10 for sky context.
  usage_rules: Public archival observations. Attached tables are derived measurements. See README.md for survey acknowledgements.
known_check:
  date: '2026-12-22'
  sources:
  - Massey et al. 2006 and 2021, LGGS and M33 1675
  - Alexeeva and Zhao 2022, Table 1 entry 52
  - Gaia DR3, Pan-STARRS DR2, AllWISE, AAVSO VSX via CfA VizieR
  - OpenAlex and DataCite, Skydex index and repository, public full-text searches
  - Pinho 2026, Zenodo 25243217, including the SIMBAD input list and reported candidates
  - TIC 61289411, ExoFOP, arXiv, NED and Zenodo. Direct SIMBAD access failed.
  result: The star and a coincident nebula are cataloged. The second hit was reported as an LBV candidate. Pinho included the star in an input catalog. In the sources reviewed, we found no earlier report of the 2023–25 optical fading together with the infrared reddening at this position.
reported_to: not yet
---

## Plain-language summary

A red supergiant in the Triangulum Galaxy was about half as bright in red light in 2024 and 2025 as it had been during our early observations. An infrared telescope also saw the light at that position grow redder, although its view includes nearby sources.

The sky images zoom in on LGGS J013310.71+302714.9 in the Triangulum Galaxy. Each shows the same position at a different scale. The small optical dots show individual nights and the larger symbols mark annual medians. A drop to 50% means the measured flux halved in that band.

The optical images come from the [DESI Legacy Imaging Surveys DR10](https://www.legacysurvey.org/dr10/). They combine g, r and z with north up and east left. See the [survey acknowledgments](https://www.legacysurvey.org/acknowledgment/).

## Introduction

[Massey et al.](https://doi.org/10.26093/cds/vizier.51610079) list M33 object 1675 as a red supergiant with an estimated luminosity of 100,000 Suns. [Pinho 2026](https://doi.org/10.5281/zenodo.25243217) listed this star in the input catalog as 2MASS J01331067+3027146. We tested whether the faint state of LGGS J013310.71+302714.9 persisted across wavelengths and exceeded earlier variability.

## Methods

We screened 14,906 positions with sufficient ZTF r coverage in M31 and M33, requiring two usable late years with annual medians at least 0.60 magnitude fainter than the 2018–20 baseline and bright quartiles at least 0.35 magnitude fainter. We checked the target against 104 similar M33 stars and fitted a sinusoid to 117 early i-band nights, reserving 47 later nights for comparison. We grouped 283 measurements from the independent NEOWISE survey within two arcseconds into 22 passes, weighting each pass equally.

## Results

![ZTF nightly measurements and annual medians with the NEOWISE pass medians in magnitudes.](findings/assets/m33-rsg-optical-infrared-fade/figure.png)

Both r hits also faded in i. The other hit is a [known luminous blue variable candidate](https://doi.org/10.3847/2515-5172/acd54d). None of the 104 comparison stars passed either band’s test, and all 47 late i measurements of the red supergiant were fainter than the early sinusoidal prediction.

| Band | Comparison | Change in magnitude |
|---|---|---:|
| ZTF r | 2024, 2025 versus 2018–19 | +0.814, +0.724 |
| ZTF i | 2023, 2024 versus 2018–20 | +0.552, +0.936 |
| NEOWISE W1, W2 | 2023–24 versus 2018–20 | +0.175, +0.034 |
| NEOWISE W1−W2 | Same passes, paired exposures | +0.139 |

Deleting one infrared pass from each interval gives a color change of +0.122 to +0.156 mag. None of 34 nearby W1 comparison sources faded as much under the single-band quality cut.

## Discussion

The star remained visible, and the 2025 r change falls to 0.438 mag if 2018 alone sets the baseline. The crowded infrared beam and a [nebular spectrum at the same position](https://doi.org/10.3847/1538-4357/ac38ab) complicate attribution. Resolved infrared imaging and a new optical spectrum could help distinguish ordinary variability, cooling and circumstellar dust. The data establish neither an ejection nor a collapse.

## Corrections

2026-12-22 — Added the earlier catalog match and clarified the scope of the priority search. The measurements are unchanged.

2026-12-24 — Added three views of M33 and a flux animation. Kept the magnitude plot in Results. Updated the AI acknowledgment. The science results are unchanged.
