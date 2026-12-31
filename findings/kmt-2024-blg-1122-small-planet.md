---
id: kmt-2024-blg-1122-small-planet
name: The planet that showed up 33 days before its star
short_description: About 7 Earths in mass, it lit up a distant star a month before its own sun did (KMT-2024-BLG-1122, candidate)
claim: A 10-hour anomaly 33 days before the peak of KMT-2024-BLG-1122 fits a planet with mass ratio 8.0e-5, or about 7 (3 to 15) Earth masses. A candidate that needs re-reduction of the images.
claim_type: new discovery
kind: exoplanet
uat:
- Gravitational microlensing exoplanet detection
- Exoplanets
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
coords:
  ra_deg: 267.03571
  dec_deg: -24.09014
summary_rows:
- label: planet
  value: about 7 Earths
  dim: 3 to 15
- label: star
  value: 0.26 Suns
  dim: 0.12 to 0.54
- label: mass ratio
  value: '0.00008'
- label: seen from
  value: Chile and South Africa
  dim: each in two colours
- label: main rival
  value: two source stars
  dim: worse by 250 to 340 in chi-squared
- label: weak point
  value: 14 main images
identifiers:
- KMT-2024-BLG-1122
- OGLE-2024-BLG-0788
reproduce:
  files:
  - path: findings/code/kmt-2024-blg-1122-small-planet/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/kmt-2024-blg-1122-small-planet/anomaly_1122.csv
    label: Anomaly 1122
  - path: findings/code/kmt-2024-blg-1122-small-planet/lightcurve_1122.csv
    label: Lightcurve 1122
  - path: findings/code/kmt-2024-blg-1122-small-planet/solutions_1122.csv
    label: Solutions 1122
  - path: findings/code/kmt-2024-blg-1122-small-planet/lens.py
    label: Second lens code
credit:
  observed_by: KMTNet, OGLE and MOA survey teams
  measured_by: KMTNet and OGLE public photometry; own lens models
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: KMTNet, OGLE
  release: 2024 season public light curves
  usage_rules: Public data from the KMTNet system (https://kmtnet.kasi.re.kr/ulens/) operated by KASI. Credit KMTNet, OGLE and MOA.
known_check:
  date: '2026-12-31'
  sources:
  - Skydex
  - Zenodo
  - arXiv
  - SIMBAD (mirror, data to 2026-10-14)
  result: No earlier report found, apart from the work credited in the text.
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/kmt-2024-blg-1122-small-planet/anomaly_1122.csv", "x": "hours", "y": ["magnification"], "line": ["model"], "err": "error"}
    mode: "scatter"
    x_label: "Hours from the anomaly"
    y_label: "Brightness (times normal)"
    series:
      - label: "Measured"
        style: points
        points:
          [[10.09, 1.066, 0.043], [10.51, 1.002, 0.047], [12.13, 0.973, 0.048], [13.43, 1.013, 0.047], [-2.01, 1.691, 0.029], [-1.1, 3.107, 0.054], [-0.06, 3.801, 0.072], [1.9, 2.063, 0.035],
           [2.79, 1.511, 0.024], [3.76, 1.289, 0.022], [4.78, 1.177, 0.023], [-7.94, 1.144, 0.057], [-7.38, 1.07, 0.044], [-6.26, 1.122, 0.038], [-4.95, 1.142, 0.035], [-3.65, 1.299, 0.036],
           [-2.05, 1.82, 0.041]]
      - label: "Star with planet"
        style: line
        points:
          [[-14, 1.027], [-11.06, 1.034], [-9.01, 1.044], [-8.12, 1.052], [-7.35, 1.062], [-6.71, 1.073], [-6.07, 1.088], [-5.56, 1.105],
           [-5.05, 1.128], [-4.67, 1.151], [-4.28, 1.18], [-3.9, 1.218], [-3.64, 1.25], [-3.39, 1.288], [-3.13, 1.336], [-3, 1.364],
           [-2.88, 1.396], [-2.75, 1.431], [-2.62, 1.472], [-2.49, 1.518], [-2.37, 1.571], [-2.24, 1.632], [-2.11, 1.705], [-1.98, 1.792],
           [-1.85, 1.899], [-1.73, 2.043], [-1.6, 2.236], [-1.47, 2.447], [-1.34, 2.652], [-1.22, 2.825], [-1.09, 3.316], [-0.96, 3.57],
           [-0.83, 3.609], [-0.7, 3.481], [-0.57, 3.617], [-0.32, 3.727], [-0.19, 3.774], [-0.06, 3.794], [0.06, 3.804], [0.19, 3.798],
           [0.32, 3.802], [0.45, 3.778], [0.57, 3.758], [0.7, 3.658], [0.83, 3.569], [1.09, 3.297], [1.22, 3.129], [1.34, 2.913],
           [1.47, 2.666], [1.6, 2.427], [1.73, 2.253], [1.85, 2.104], [1.98, 1.973], [2.11, 1.883], [2.24, 1.798], [2.37, 1.721],
           [2.49, 1.654], [2.62, 1.595], [2.75, 1.543], [2.88, 1.497], [3, 1.456], [3.13, 1.419], [3.26, 1.387], [3.39, 1.357],
           [3.52, 1.331], [3.77, 1.285], [4.03, 1.248], [4.28, 1.218], [4.67, 1.181], [5.05, 1.153], [5.43, 1.13], [5.95, 1.108],
           [6.46, 1.091], [6.97, 1.078], [7.61, 1.066], [8.37, 1.056], [9.14, 1.049], [11.19, 1.037], [14, 1.03]]
---

## Plain-language summary
A distant star brightened almost fourfold for about ten hours, and then more gently a month later. The best explanation is that a planet of about 7 Earth masses passed in front of it first, followed by the small star it orbits.

## Introduction
Microlensing can find planets of a few Earth masses far from their stars. Few are known with mass ratios below 1e-4, so each one helps to fix how common they are.

## Methods
I searched public 2024 light curves for short departures from a single-lens curve and fitted binary-lens models with a finite source, compared with two-source models and with no planet. A second, separately written lens code gave the same fit for a stored solution (chi-squared 2,659.5 against 2,660.0). The masses come from a Galactic model. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
The source brightened for about 10 hours on 6 May 2024, 33 days before the main peak. Telescopes in Chile and South Africa both recorded it, each in two colours. The best model has a separation of 3.1 Einstein radii, a planet of 7 (3 to 15) Earth masses and a host of 0.26 (0.12 to 0.54) solar masses. Two-source models are worse by 250 to 340 in chi-squared.

## Discussion
Only 14 main images cover the signal. A free-floating planet that crossed the same star would look identical; that is unlikely within 33 days but not excluded. The masses are model estimates, and the survey teams may already be studying the event. Re-reduction of the images would decide.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
