---
id: makemake-methane-recurrence
name: Makemake’s methane signal returns in four Webb observations
short_description: Webb saw the same distinctive pattern in February and June 2026, three years after the original observation.
claim: Four 2026 JWST visits show a 1.65–2.44 µJy excess at 3.313 µm in a 0.22″ aperture, with a positive mean across nine other methane groups on each date. This supports recurring methane emission.
claim_type: recovery
kind: dwarf-planet-spectroscopy
uat: [Dwarf planets, Methane, Infrared spectroscopy, Trans-Neptunian objects]
moving: true
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
viewer: data-plot
coords: {ra_deg: 202.35379017, dec_deg: 20.41887975, epoch_mjd: 61074.70458}
identifiers: ['(136472) Makemake', 'JWST 9453']
summary_rows:
- label: Repeat visits
  value: 4 of 4
  dim: February 3, 4 and 6 and June 10, 2026
- label: Central methane group
  value: 2.09 µJy
  dim: Four-date mean above local continuum
- label: Nine other groups
  value: 0.44 µJy
  dim: Mean excess excluding the central feature
images:
  cutout: findings/assets/makemake-methane-recurrence/line.webp
  cutout_label: Four 3.313 µm excess maps. The plus predicts MK2. June has additional structure of uncertain origin.
  fov_arcsec: 1.0
  crosshair: false
  figure: findings/assets/makemake-methane-recurrence/spectra.webp
  figure_caption: Gold shows the central band. Teal dots set the local baseline. The lower panel excludes the central feature.
credit:
  observed_by: NASA/ESA/CSA JWST NIRSpec, programs 1254 (Alex Parker) and 9453 (Silvia Protopapa). Public products from MAST at STScI.
  measured_by: Wentao Li, archival extraction using HITRAN line positions. Protopapa et al. discovered the gas and designed the repeat observations.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: JWST NIRSpec IFU
  release: MAST G395M and G395H S3D products, calibration 3.0.0. Nine product IDs and SCI hashes accompany the reduction.
  usage_rules: Public MAST data. Only processed views, derived tables and analysis scripts are redistributed.
known_check:
  date: '2026-12-25'
  sources: [Skydex, MAST, STScI, arXiv, OpenAlex, Crossref, DataCite, Zenodo]
  result: Protopapa et al. identified the gas in 2023 data and designed program 9453 to test for changes. This is an archival recovery. Conference coverage and ADS were incomplete. No priority claim.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/makemake-methane-recurrence/replay.py
  data_inputs: Bundled aperture spectra and spatial maps. NumPy and pandas suffice for offline checks. README covers archive reconstruction and graphics.
  files:
    - path: findings/code/makemake-methane-recurrence/README.md
      label: Data, archive instructions, controls and limitations
    - path: findings/code/makemake-methane-recurrence/visits.csv
      label: MAST IDs, times, SCI hashes and predicted MK2 offsets
    - path: findings/code/makemake-methane-recurrence/groups.csv
      label: Ten methane wavelength groups derived from HITRAN
    - path: findings/code/makemake-methane-recurrence/spectra.csv
      label: Target and separate background spectra in microjanskys
    - path: findings/code/makemake-methane-recurrence/offsets.csv
      label: Spectra from 48 displaced apertures
    - path: findings/code/makemake-methane-recurrence/stamps.csv
      label: Measured map pixels relative to Makemake
    - path: findings/code/makemake-methane-recurrence/get.py
      label: MAST and HITRAN retrieval
    - path: findings/code/makemake-methane-recurrence/measure.py
      label: Cube reduction and aperture extraction
    - path: findings/code/makemake-methane-recurrence/replay.py
      label: Offline verification of the spectral measurements
    - path: findings/code/makemake-methane-recurrence/robust.py
      label: Pixel removal, channel deletion and wider passband
    - path: findings/code/makemake-methane-recurrence/specificity.py
      label: Line spacing and continuum checks
    - path: findings/code/makemake-methane-recurrence/art.py
      label: Draw both plates from the tables
    - path: findings/code/makemake-methane-recurrence/scores.csv
      label: Primary, moon and blank comparisons
    - path: findings/code/makemake-methane-recurrence/lines.csv
      label: Ten individual group measurements per date
    - path: findings/code/makemake-methane-recurrence/sensitivity.csv
      label: Aperture and spectral width grid
    - path: findings/code/makemake-methane-recurrence/shifts.csv
      label: Wavelength shift controls
    - path: findings/code/makemake-methane-recurrence/robust.csv
      label: Pixel and channel removal results
    - path: findings/code/makemake-methane-recurrence/continuum.csv
      label: Continuum contrast, two spectral branches and peak shifts
    - path: findings/code/makemake-methane-recurrence/spacing.csv
      label: Alternative spacing patterns around the central line
viewer_data:
  # graph drawn from findings/code/makemake-methane-recurrence/spacing.csv
  plot:
    mode: "scatter"
    x_label: "Line spacing tested (methane = 1)"
    y_label: "Mean excess at nine methane groups (µJy)"
    y_ref: 0
    x_ref: 1
    series:
    - label: "Mean of four 2026 visits"
      color: "#1d4ed8"
      style: "line"
      points: [[0.5, 0.118009], [0.51, 0.160273], [0.52, 0.12705], [0.53, 0.0818038], [0.54, 0.0206712], [0.55, -0.0432788], [0.56, -0.0854815], [0.57, -0.0976521], [0.58, -0.0967894], [0.59, -0.0761686], [0.6, -0.065757], [0.61, -0.0372973], [0.62, -0.0184463], [0.63, -0.0321479], [0.64, -0.0555963], [0.65, -0.0792438], [0.66, -0.121004], [0.67, -0.151516], [0.68, -0.140446], [0.69, -0.113996], [0.7, -0.0964415], [0.71, -0.0473848], [0.72, 0.00396595], [0.73, 0.0497525], [0.74, 0.0504385], [0.75, 0.061773], [0.76, 0.0560046], [0.77, 0.041653], [0.78, 0.0245883], [0.79, 0.0470389], [0.8, 0.0649001], [0.81, 0.0908451], [0.82, 0.0935541], [0.83, 0.0843148], [0.84, 0.0685058], [0.85, 0.034091], [0.86, 0.0127324], [0.87, -0.0200881], [0.88, -0.0691428], [0.89, -0.0749335], [0.9, -0.133655], [0.91, -0.131295], [0.92, -0.136349], [0.93, -0.0902109], [0.94, -0.0084524], [0.95, 0.102501], [0.96, 0.215929], [0.97, 0.337117], [0.98, 0.410224], [0.99, 0.434951], [1.0, 0.444353], [1.01, 0.402646], [1.02, 0.328664], [1.03, 0.23333], [1.04, 0.168958], [1.05, 0.0551315], [1.06, -0.00762246], [1.07, -0.065663], [1.08, -0.0660352], [1.09, -0.0953772], [1.1, -0.0849639], [1.11, -0.0468937], [1.12, -0.0456857], [1.13, -0.0508813], [1.14, -0.0372893], [1.15, -0.0399953], [1.16, -0.0199977], [1.17, -0.0125406], [1.18, 0.0056253], [1.19, -0.00379705], [1.2, -0.0402024], [1.21, -0.133608], [1.22, -0.149624], [1.23, -0.21473], [1.24, -0.203894], [1.25, -0.171958], [1.26, -0.130674], [1.27, -0.070715], [1.28, -0.0396578], [1.29, -0.0371073], [1.3, -0.0436297], [1.31, -0.0710205], [1.32, -0.0594579], [1.33, -0.0710231], [1.34, -0.0623259], [1.35, -0.0594105], [1.36, -0.0492401], [1.37, -0.0442048], [1.38, -0.031077], [1.39, -0.0274195], [1.4, -0.0588267], [1.41, -0.0671113], [1.42, -0.0582507], [1.43, -0.0365494], [1.44, -0.0232724], [1.45, 0.0258771], [1.46, 0.085666], [1.47, 0.105639], [1.48, 0.111416], [1.49, 0.137487], [1.5, 0.14146]]
---

## Plain-language summary

Webb saw a distinctive pattern of infrared light from methane gas near the dwarf planet Makemake in 2023. The pattern appears again on four dates in 2026, leaving open whether the gas stayed there or returned between observations.

## Introduction

[Protopapa et al.](https://doi.org/10.3847/2041-8213/adfe63) found the original emission and showed that either a thin atmosphere or escaping gas could explain it. Their [Webb program 9453](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/9453/) specifically sought to learn whether the signal would fade.

## Methods

I extracted spectra within 0.22″ of Makemake from four public NIRSpec G395H cubes and estimated the local continuum from wavelengths 2–4 nm on either side of each feature. I tested the published 3.313 µm feature and averaged nine other groups selected from [HITRAN](https://hitran.org/) methane wavelengths. I repeated the measurement at shifted wavelengths, in four separate sky fields and at the [predicted positions of the moon MK2](https://skydex.org/makemake-mk2-orbit).

## Results

The central excess ranged from 1.65 to 2.44 µJy and exceeded all 198 wavelength shifts on each date. Across the four visits it averaged 2.09 µJy, while the nine other groups averaged 0.44 µJy. The respective standard deviations across shifted four-visit averages were 0.29 and 0.11 µJy. These overlapping controls measure background structure and noise and cannot give independent detection probabilities.

## Discussion

The nine-group average stayed positive in each visit after dropping the two brightest contributing pixels. In the smaller 0.14″ apertures the nine-group average was stronger at Makemake than at MK2’s predicted position. The June map of the central feature alone shows unexplained bright patches to the north, including near MK2. Individual exposure checks and a solar comparison spectrum are needed before interpreting that structure or distinguishing a bound atmosphere from escaping gas.
