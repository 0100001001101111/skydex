---
id: kmt-2024-blg-2204-small-planet
name: The five-hour blip that gave away a small planet
short_description: A candidate planet of 3 to 4 Earth masses, caught bending the light of a distant star (KMT-2024-BLG-2204)
claim: A 12% bump lasting five hours near the peak of KMT-2024-BLG-2204 fits a planet with mass ratio 4.7e-5, or about 3 to 4 (1.6 to 8) Earth masses. A candidate seen by one telescope on one night.
claim_type: new discovery
kind: exoplanet
uat:
- Gravitational microlensing exoplanet detection
- Exoplanets
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
coords:
  ra_deg: 271.31783
  dec_deg: -28.63503
summary_rows:
- label: planet
  value: 3 to 4 Earths
  dim: 1.6 to 8
- label: star
  value: 0.2 to 0.25 Suns
  dim: 0.1 to 0.5
- label: bump
  value: 12% for five hours
  dim: 1 September 2024
- label: no planet?
  value: worse by 830 in chi-squared
- label: second colour
  value: seen at 3 sigma
- label: weak point
  value: one telescope, one night
identifiers:
- KMT-2024-BLG-2204
- OGLE-2024-BLG-1093
- MOA-2024-BLG-216
reproduce:
  files:
  - path: findings/code/kmt-2024-blg-2204-small-planet/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/kmt-2024-blg-2204-small-planet/anomaly_2204.csv
    label: Anomaly 2204
  - path: findings/code/kmt-2024-blg-2204-small-planet/lightcurve_2204.csv
    label: Lightcurve 2204
  - path: findings/code/kmt-2024-blg-2204-small-planet/solutions_2204.csv
    label: Solutions 2204
  - path: findings/code/kmt-2024-blg-2204-small-planet/lens.py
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
    made_from: {"file": "findings/code/kmt-2024-blg-2204-small-planet/anomaly_2204.csv", "x": "hours", "y": ["magnification"], "line": ["model"], "err": "error"}
    mode: "scatter"
    x_label: "Hours from the anomaly"
    y_label: "Brightness (times normal)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-1.39, 13.187, 0.217], [-0.9, 13.459, 0.249], [-0.28, 13.747, 0.305], [0, 13.902, 0.196], [0.73, 13.795, 0.201], [1.01, 14.03, 0.217], [1.29, 14.092, 0.267], [1.57, 13.761, 0.246],
           [1.84, 13.845, 0.227], [2.29, 13.364, 0.163], [2.56, 12.818, 0.178], [2.74, 12.686, 0.165], [3.06, 12.401, 0.146], [-1.89, 12.224, 0.195], [-1.61, 12.709, 0.21], [-1.03, 13.23, 0.26],
           [-0.76, 13.412, 0.158], [-0.42, 14.058, 0.212], [-0.14, 13.964, 0.199], [0.14, 13.706, 0.168], [0.59, 13.896, 0.127], [0.87, 13.835, 0.126], [1.15, 13.855, 0.135], [1.43, 13.661, 0.163],
           [1.7, 13.968, 0.169], [2.07, 13.402, 0.14], [2.43, 13.356, 0.181], [2.92, 12.271, 0.137], [-8.19, 11.646, 0.171], [-7.5, 11.582, 0.138], [-7.09, 11.77, 0.167], [-6.72, 11.748, 0.137],
           [-6.42, 11.654, 0.119], [17.54, 12.575, 0.168], [-11.32, 11.175, 0.157], [-10.83, 11.486, 0.161], [-9.75, 11.499, 0.159], [-9.68, 11.223, 0.139], [-9.27, 11.438, 0.143], [-8.87, 11.401, 0.115],
           [-8.47, 11.468, 0.1], [-7.71, 11.566, 0.101], [-7.29, 11.656, 0.104], [-6.85, 11.617, 0.102], [-6.55, 11.608, 0.109], [14.23, 13.191, 0.136], [15.48, 13.187, 0.137], [16.38, 13.002, 0.111],
           [16.96, 13.015, 0.121], [17.43, 12.892, 0.105], [-17.33, 10.29, 0.134], [-17.04, 10.621, 0.151], [-16.76, 10.467, 0.127], [-16.29, 10.641, 0.123], [-16.02, 10.474, 0.127], [-15.73, 10.614, 0.126],
           [-15.44, 10.665, 0.132], [-15.16, 10.606, 0.125], [-14.71, 10.752, 0.134], [-14.43, 10.691, 0.134], [-14.15, 10.839, 0.132], [-13.86, 10.824, 0.131], [-13.59, 10.882, 0.141], [-13.14, 10.842, 0.154],
           [-12.99, 10.711, 0.124], [-12.68, 11.131, 0.159], [6.72, 12.771, 0.148], [7.03, 12.971, 0.139], [7.31, 12.791, 0.137], [7.59, 12.682, 0.167], [7.96, 12.957, 0.134], [8.33, 12.991, 0.144],
           [8.61, 12.982, 0.158], [8.9, 13.06, 0.144], [9.17, 13.012, 0.141], [9.54, 13.131, 0.143], [9.91, 13.106, 0.143], [10.18, 13.027, 0.147], [10.46, 12.864, 0.152], [10.73, 13.047, 0.163],
           [10.92, 12.975, 0.154], [11.23, 13.113, 0.164], [-17.47, 10.319, 0.154], [-17.18, 10.355, 0.137], [-16.89, 10.545, 0.134], [-16.53, 10.562, 0.139], [-16.16, 10.64, 0.133], [-15.88, 10.474, 0.132],
           [-15.58, 10.572, 0.133], [-15.3, 10.595, 0.131], [-14.94, 10.678, 0.137], [-14.56, 10.606, 0.192], [-14.29, 10.921, 0.154], [-14, 10.619, 0.142], [-13.36, 10.956, 0.182], [-12.82, 11.043, 0.165],
           [6.53, 13.074, 0.182], [6.86, 12.955, 0.142], [7.17, 13.044, 0.158], [7.45, 12.857, 0.157], [7.73, 12.802, 0.161], [8.19, 12.961, 0.142], [8.47, 13.001, 0.162], [8.76, 12.921, 0.153],
           [9.04, 12.851, 0.145], [9.32, 13.06, 0.15], [9.77, 12.953, 0.153], [10.05, 12.628, 0.173], [10.32, 13.061, 0.169], [10.59, 12.913, 0.15], [11.09, 13.255, 0.158], [-11.28, 10.953, 0.111],
           [-9.98, 11.214, 0.113], [-8.94, 11.504, 0.105], [-7.91, 11.549, 0.094], [-6.97, 11.663, 0.106], [12.72, 13.188, 0.107], [13.68, 13.188, 0.095], [14.87, 13.048, 0.094], [15.77, 12.809, 0.093],
           [16.66, 12.884, 0.093], [17.56, 13.061, 0.094]]
      - label: "Star with planet"
        style: line
        points:
          [[-19, 10.18], [-14.14, 10.807], [-11.54, 11.135], [-10.5, 11.262], [-9.46, 11.384], [-8.59, 11.482], [-7.72, 11.573], [-7.03, 11.642],
           [-6.33, 11.704], [-5.64, 11.758], [-5.12, 11.791], [-4.6, 11.817], [-4.08, 11.835], [-3.73, 11.842], [-2.86, 11.849], [-2.69, 11.854],
           [-2.52, 11.864], [-2.34, 11.884], [-2.17, 11.919], [-2, 12.078], [-1.82, 12.365], [-1.65, 12.693], [-1.48, 12.935], [-1.3, 13.133],
           [-1.13, 13.296], [-0.78, 13.552], [-0.43, 13.742], [-0.26, 13.768], [-0.09, 13.805], [0.09, 13.831], [0.26, 13.861], [0.43, 13.96],
           [0.61, 13.991], [0.78, 13.974], [0.95, 13.882], [1.13, 13.875], [1.3, 13.79], [1.48, 13.726], [1.65, 13.673], [1.82, 13.614],
           [2, 13.619], [2.17, 13.574], [2.34, 13.382], [2.52, 13.058], [2.69, 12.715], [2.86, 12.431], [3.04, 12.29], [3.38, 12.33],
           [3.56, 12.357], [4.6, 12.549], [5.12, 12.632], [5.64, 12.703], [6.16, 12.763], [6.85, 12.83], [7.2, 12.858], [7.72, 12.895],
           [8.59, 12.945], [9.11, 12.968], [9.63, 12.988], [10.15, 13.003], [10.85, 13.019], [11.89, 13.03], [12.58, 13.031], [13.1, 13.029],
           [14.14, 13.015], [15.36, 12.985], [16.57, 12.941], [17.79, 12.883], [19, 12.814]]
---

## Plain-language summary
While one star magnified the light of another, the brightness jumped by an extra 12% for five hours. A planet only 3 to 4 times as heavy as Earth, beside the nearer star, explains the bump.

## Introduction
Microlensing can find planets of a few Earth masses far from their stars. Few are known with mass ratios below 1e-4, so each one helps to fix how common they are.

## Methods
I searched public 2024 light curves for short departures from a single-lens curve and fitted binary-lens models with a finite source, compared with two-source models and with no planet. A second, separately written lens code gave the same fit for a stored solution (chi-squared 4,167.0 against 4,168.9). The masses come from a Galactic model. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
The bump came on 1 September 2024, when the source was magnified about 13 times, and two overlapping survey fields recorded it in good seeing. The second colour shows it too, at 3 sigma, and nights with similar conditions show nothing like it. The best model gives a planet of 3 to 4 (1.6 to 8) Earth masses and a host of 0.2 to 0.25 solar masses. Models with no planet are worse by 830 in chi-squared, and models with two sources by 84 to 98.

## Discussion
Both fields belong to one telescope, in Australia, and the images themselves have not been examined, so an instrumental cause is unlikely but not ruled out. The masses are model estimates, and the survey teams may already be studying the event. Re-reduction of the images would decide.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
