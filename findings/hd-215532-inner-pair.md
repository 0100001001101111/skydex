---
id: hd-215532-inner-pair
name: "A third star in HD 215532"
short_description: "Three stars share one point of light. Two orbit each other every 9.856 days."
claim: "I identify a third stellar spectrum in the bright component of HD 215532, where two sets of lines trace opposite sides of a 9.856-day orbit."
claim_type: new discovery
kind: multiple-star
uat: ["Trinary stars", "Spectroscopic binary stars", "Radial velocity"]
moving: false
discoverer: "Ning Ye (@Atlearia)"
discovered_date: "2026-12-31"
viewer: figure
images:
  cutout: null
  fov_arcsec: 180
  survey: dss2
  crosshair: true
  figure: "findings/assets/hd-215532-inner-pair/orbits.webp"
  figure_caption: "Over six hours, two bands of iron absorption move inward while the middle one stays put. Below, Gaia tracks the pair over an orbit."
coords:
  ra_deg: 341.77877258749834
  dec_deg: -60.076049703368156
  epoch_mjd: null
identifiers:
  - "HD 215532"
  - "HIP 112489"
  - "TIC 299754439"
  - "Gaia DR4 6503212194230117760"
  - "Gaia DR3 6503212194230117760"
  - "2MASS J22470673-6004332"
summary_rows:
  - label: "Inner orbit"
    value: "9.856 days"
    dim: "B and C"
  - label: "Astrometric orbit"
    value: "923 days"
    dim: "Gaia DR4"
  - label: "Optical test"
    value: "8 of 8 spectra"
    dim: "24 Aug 2022"
reproduce:
  command: "python3 findings/code/hd-215532-inner-pair/run.py --refit"
  files:
    - path: findings/code/hd-215532-inner-pair/README.md
      label: "How to repeat the measurements"
    - path: findings/code/hd-215532-inner-pair/PRIOR.md
      label: "Source history and previous detections"
    - path: findings/code/hd-215532-inner-pair/SCREENING.md
      label: "Sample selection and rejected leads"
    - path: findings/code/hd-215532-inner-pair/run.py
      label: "Run all tests and draw the figure"
    - path: findings/code/hd-215532-inner-pair/summary.json
      label: "Main measurements"
    - path: findings/code/hd-215532-inner-pair/iron-peaks.csv
      label: "Independent iron-line velocity peaks"
    - path: findings/code/hd-215532-inner-pair/velocities.csv
      label: "Gaia measurements shown in the figure"
    - path: findings/code/hd-215532-inner-pair/measured.csv
      label: "Optical velocities and residuals"
    - path: findings/code/hd-215532-inner-pair/harps-manifest.csv
      label: "ESO product identifiers and checksums"
    - path: findings/code/hd-215532-inner-pair/figure.py
      label: "Draw the velocity map and orbital curves"
    - path: findings/code/hd-215532-inner-pair/iron-profiles.csv
      label: "Median iron absorption by velocity"
    - path: findings/code/hd-215532-inner-pair/inner_curve.csv
      label: "Predicted velocities in the inner orbit"
    - path: findings/code/hd-215532-inner-pair/hd215532.py
      label: "Find the period and test the Gaia predictions"
    - path: findings/code/hd-215532-inner-pair/verify_gaia.py
      label: "Independent Fourier decomposition"
    - path: findings/code/hd-215532-inner-pair/refit.py
      label: "Fit early spectra in Fourier space"
    - path: findings/code/hd-215532-inner-pair/orbits.py
      label: "Orbital functions for the Fourier test"
    - path: findings/code/hd-215532-inner-pair/iron.py
      label: "Build the independent iron profiles"
    - path: findings/code/hd-215532-inner-pair/optical.py
      label: "Test the predictions with HARPS spectra"
    - path: findings/code/hd-215532-inner-pair/catalogue.py
      label: "Compare to the published Gaia velocity pairs"
    - path: findings/code/hd-215532-inner-pair/report.py
      label: "Verify the results and summarize the run"
    - path: findings/code/hd-215532-inner-pair/early_orbits.json
      label: "Early Fourier solutions"
    - path: findings/code/hd-215532-inner-pair/predictions.csv
      label: "Predicted velocities at Gaia epochs"
    - path: findings/code/hd-215532-inner-pair/results_confirm.csv
      label: "Separated Gaia visits and wavelength controls"
    - path: findings/code/hd-215532-inner-pair/predictions_late.csv
      label: "Held-out prediction errors for each model"
    - path: findings/code/hd-215532-inner-pair/catalogue.csv
      label: "Catalogue matches on separated visits"
    - path: findings/code/hd-215532-inner-pair/forecast-harps.csv
      label: "Velocities predicted for the ESO exposures"
    - path: findings/code/hd-215532-inner-pair/optical-controls.csv
      label: "Optical comparison stars and planted lines"
    - path: findings/code/hd-215532-inner-pair/calibration.csv
      label: "Gaia simulation outcomes"
    - path: findings/code/hd-215532-inner-pair/screening_stages.csv
      label: "Search stages and counts"
    - path: findings/code/hd-215532-inner-pair/screened_sources.csv
      label: "Shortlist before source-level analysis"
  data_inputs: "Gaia DR4 epoch RVS spectra for 6503212194230117760 and 4345775217221821312, Gaia double velocities, ESO HARPS programme 109.2317.001 plus two standards, Sousa et al. (2007) line list and a PHOENIX model. Public queries and product IDs are in the scripts and manifest."
credit:
  observed_by: "ESA Gaia and ESO HARPS observers, including programme 109.2317.001"
  measured_by: "Ning Ye (@Atlearia)"
  found_by: "Ning Ye (@Atlearia)"
data:
  survey: "Gaia RVS and ESO HARPS"
  release: "Gaia DR4 and HARPS Phase 3"
  usage_rules: "Public archive data. Credit ESA Gaia, DPAC and the ESO Science Archive Facility (doi:10.18727/archive/33). Full acknowledgements and template sources are in README.md."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD, VizieR, WDS, MSC, SB9, GCS, VSX and ExoFOP"
    - "Gaia DR4 NSS and double velocities, ESO programme bibliography"
    - "TESS variability and rotation catalogues, arXiv, OpenAlex and Zenodo tables"
    - "Skydex entries and public pull requests"
  result: "A binary flag, brightness variations, the long orbit and a wide neighbour were known. Gaia measured velocities near all three tracks on different visits. I found no earlier report identifying three close stellar spectra and the inner spectroscopic orbit. The latest SBX and MSC rows remain unverified. See PRIOR.md."
reported_to: "not yet"
---

## Plain-language summary

The bright point at the centre of the image contains light from at least three stars. Over just six hours, two sets of iron lines shifted in opposite directions while a third barely moved, revealing which stars form the close pair.

## Introduction

Gaia lists two velocities at a time for HD 215532 and an astrometric orbit of 923 days. Earlier TESS surveys found brightness changes near five and ten days, raising a question about how many stars were contributing to the light.

## Methods

I fitted the first 35 Gaia spectra and used the resulting orbits to predict the remaining 25 and eleven spectra from ESO’s HARPS instrument. An independent analysis reconstructed the spectra in Fourier space and tested all three possible pairs against the three-star model. For the upper panel, I stacked 185 iron lines in each HARPS exposure without using the predicted velocities to locate the peaks.

## Results

The inner period is 9.85564 ± 0.00016 days, where the uncertainty is local to the early fit. All 24 peaks in the eight later Gaia spectra predicted to show well-separated lines fell within 3 km/s of their forecasts. Across all 25 later spectra, three stars reduced the total squared prediction error by 41% relative to the best pair.

| HARPS on 24 August 2022 | Velocity change over 5.74 hours |
| --- | ---: |
| B, left band | +7.47 km/s |
| A, middle band | +0.02 km/s |
| C, right band | −7.51 km/s |

All eight exposures showed three peaks, with C about 3 km/s above the forecast. On the following night, two peaks blended as predicted in all three exposures.

## Discussion

A and the centre of the pair move in opposite directions over roughly 923 days, supporting a hierarchical triple. The known neighbour 56 arcseconds away lies well outside the HARPS fibre. If spectra taken at opposite extremes of the 9.856-day orbit fail to show B and C exchanging sides, the orbital interpretation would need revision.

*Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report.*
