---
id: rubin-nine-supernova-candidates-2026
name: "Nine supernova candidates from Rubin alerts (AT 2026aptz and 8 more)"
batch_count: 9
short_description: "Nine likely exploding stars found in public Rubin alerts, now with official names but no spectra"
subtitle: "AT 2026aptz, apua, apub, apuc, apud · AT 2025anfj, anfk, anfl, anfm · none has a spectrum"
claim: "Public Rubin alerts contain nine supernova candidates beside galaxies, first detected between 15 December 2025 and 16 January 2026 and now listed by the Transient Name Server as AT 2026aptz-apud and AT 2025anfj-anfm. None has a spectrum, so none is a confirmed supernova."
claim_type: archival survey
status: candidate
kind: supernova-candidates
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  figure: "findings/assets/rubin-nine-supernova-candidates-2026/light_curves.webp"
  figure_caption: "Rubin brightness of all nine candidates, averaged by night and filter. Only detections of at least 5 sigma are shown."
  crosshair: false
  scale_label: "Each image is about 6 arcsec wide; orientations differ"
coords: null
identifiers:
  - AT 2026aptz
  - Rubin diaObject 313932564866269223
  - AT 2026apua
  - Rubin diaObject 313928194288779300
  - AT 2026apub
  - Rubin diaObject 313994139403812933
  - AT 2026apuc
  - Rubin diaObject 313963357353279730
  - AT 2026apud
  - Rubin diaObject 313963357429825638
  - AT 2025anfj
  - Rubin diaObject 313853497540870166
  - AT 2025anfk
  - Rubin diaObject 313853497577046043
  - AT 2025anfl
  - Rubin diaObject 313897381909757968
  - AT 2025anfm
  - Rubin diaObject 313853497287639046
summary_rows:
  - label: candidates
    value: "9, each with an official AT name"
    dim: "reported to the Transient Name Server on 2026-12-24"
  - label: detections
    value: "580 at 5 sigma or more"
    dim: "9 to 113 per object, on 5 to 26 nights"
  - label: brightness
    value: "20.4 to 22.8 AB at brightest"
    dim: "22.1 to 23.3 AB at first detection"
  - label: search test
    value: "73 of 82 known supernovae recovered"
    dim: "89.0%, just below the preset 90% requirement · 0 of 1,726 known contaminants accepted"
  - label: earlier limits
    value: "3 dated, 6 from older image stacks"
    dim: "dated limits are 3 to 5 days before the first detection"
credit:
  observed_by: "NSF-DOE Vera C. Rubin Observatory; archival images from DECam on the CTIO Blanco telescope"
  catalogs: "Rubin alerts through the Fink and ALeRCE brokers; Transient Name Server; DESI Legacy Imaging Surveys DR10; NED"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Rubin public alerts; DECam archive; DESI Legacy Imaging Surveys DR10"
  release: "Public alerts available on 2026-12-24"
  usage_rules: "Public data. Please credit Rubin Observatory, the alert brokers and DECam."
known_check:
  date: "2026-12-24"
  sources:
    - "Transient Name Server public catalogue (local copy, 217,670 entries, to 14:00 UTC, before these reports)"
    - "SIMBAD, NED and VSX"
    - "Gaia DR4"
    - "Milliquas, SDSS and DESI quasars"
    - "SkyBoT known asteroids"
    - "Skydex findings"
  result: "No earlier Transient Name Server entry lies within 10 arcsec; the nearest is 26.7 arcsec away. No known star, variable, quasar or asteroid matches. Unpublished discoveries would not be found."
reported_to: "Transient Name Server, 2026-12-24 (report 302283): AT 2026aptz, 2026apua, 2026apub, 2026apuc, 2026apud, 2025anfj, 2025anfk, 2025anfl, 2025anfm"
reproduce:
  command: "python3 findings/code/rubin-nine-supernova-candidates-2026/verify.py"
  files:
    - path: findings/code/rubin-nine-supernova-candidates-2026/catalog.csv
      label: "All nine candidates: names, positions, magnitudes, earlier limits, hosts and remarks"
    - path: findings/code/rubin-nine-supernova-candidates-2026/photometry.csv
      label: "All 580 Rubin detections of at least 5 sigma"
    - path: findings/code/rubin-nine-supernova-candidates-2026/verify.py
      label: Checks the catalogue against the photometry and the numbers quoted here (standard library only)
  repo: null
  data_inputs: "Public Rubin alerts from the Fink and ALeRCE brokers, archival DECam exposures and Legacy Surveys DR10 images. The script checks the tables; it does not repeat the image search."
viewer_data:
  # graph drawn from findings/code/rubin-nine-supernova-candidates-2026/photometry.csv
  plot:
    mode: "timeseries"
    x_label: "Date (MJD)"
    y_label: "Magnitude (AB)"
    invert_y: true
    series:
    - label: "AT 2026aptz, z"
      color: "#1d4ed8"
      style: "points"
      points: [[61044.14, 21.913, 0.107], [61046.149, 21.527, 0.064], [61046.149, 21.5, 0.073], [61046.15, 21.441, 0.063], [61046.15, 21.462, 0.061], [61046.15, 21.462, 0.063], [61046.151, 21.505, 0.067], [61048.096, 21.165, 0.061], [61048.097, 21.047, 0.056], [61048.097, 21.082, 0.06], [61048.098, 21.031, 0.057], [61048.098, 21.103, 0.06], [61048.099, 21.067, 0.054], [61050.096, 20.924, 0.05], [61050.097, 20.893, 0.049], [61050.097, 20.956, 0.051], [61050.097, 20.962, 0.05], [61050.098, 20.886, 0.03], [61050.098, 20.914, 0.031], [61058.093, 20.888, 0.04], [61058.093, 20.872, 0.041], [61058.094, 20.826, 0.041], [61058.095, 20.932, 0.037], [61058.096, 20.955, 0.038], [61058.096, 20.932, 0.039], [61060.078, 20.915, 0.038], [61060.079, 20.949, 0.041], [61060.08, 20.913, 0.037], [61060.08, 20.928, 0.038], [61060.081, 20.782, 0.038]]
    - label: "AT 2026aptz, i"
      color: "#c83232"
      style: "points"
      points: [[61042.1, 22.457, 0.101], [61042.101, 22.541, 0.113], [61043.073, 22.063, 0.076], [61043.075, 21.994, 0.073], [61045.066, 21.579, 0.039], [61045.066, 21.566, 0.039], [61047.147, 21.044, 0.038], [61047.147, 21.063, 0.039], [61047.147, 21.135, 0.043], [61047.148, 21.132, 0.042], [61047.148, 21.12, 0.039], [61047.149, 21.179, 0.042], [61049.094, 20.817, 0.033], [61049.095, 20.85, 0.043], [61049.095, 20.764, 0.035], [61049.096, 20.839, 0.031], [61049.096, 20.858, 0.03], [61049.096, 20.868, 0.029], [61051.061, 20.737, 0.02], [61051.061, 20.743, 0.019], [61069.08, 20.788, 0.032]]
    - label: "AT 2026aptz, g"
      color: "#d97706"
      style: "points"
      points: [[61043.062, 22.336, 0.104], [61043.063, 22.112, 0.093], [61045.073, 21.638, 0.038], [61047.141, 21.183, 0.042], [61047.141, 21.189, 0.044], [61047.142, 21.172, 0.043], [61047.142, 21.191, 0.042], [61047.143, 21.22, 0.041], [61047.143, 21.278, 0.043], [61049.089, 20.985, 0.017], [61049.089, 20.984, 0.017], [61049.09, 20.994, 0.018], [61049.09, 21.046, 0.022], [61051.065, 20.851, 0.012], [61051.065, 20.825, 0.01], [61051.066, 20.821, 0.011], [61051.066, 20.786, 0.012], [61051.066, 20.83, 0.012], [61051.067, 20.803, 0.012], [61069.071, 21.175, 0.04], [61069.072, 21.131, 0.039]]
    - label: "AT 2026aptz, r"
      color: "#047857"
      style: "points"
      points: [[61044.128, 21.775, 0.081], [61044.128, 21.893, 0.09], [61046.138, 21.322, 0.035], [61046.138, 21.319, 0.034], [61046.139, 21.295, 0.038], [61046.139, 21.298, 0.039], [61046.139, 21.269, 0.036], [61046.14, 21.323, 0.036], [61050.087, 20.746, 0.014], [61056.113, 20.391, 0.011], [61056.113, 20.419, 0.011], [61056.114, 20.415, 0.011], [61056.115, 20.421, 0.011], [61056.116, 20.409, 0.011], [61056.116, 20.408, 0.012], [61058.065, 20.403, 0.01], [61058.065, 20.405, 0.01], [61060.062, 20.379, 0.011], [61060.062, 20.357, 0.011]]
---

## Plain-language summary

Nine points of light appeared beside distant galaxies in images from the Rubin Observatory, and most then faded over weeks. They are probably exploding stars, but nobody has yet taken the spectra needed to confirm that.

## Introduction

Rubin issues far more alerts than astronomers can inspect. We looked for likely supernovae that had not been reported to the Transient Name Server (TNS), the official registry for new transients.

## Methods

We selected Rubin sources that were seen on several nights, stayed at a fixed position beside a galaxy, and had nothing at that position in older images. We inspected each one by eye. In a test, the search recovered 73 of 82 known supernovae (89.0%), just below our preset requirement of 90%, and accepted none of 1,726 known quasars, variable stars and asteroids.

## Results

| TNS name | RA (deg) | Dec (deg) | First detection | AB magnitude | Brightest | Nights |
|---|---:|---:|---|---|---:|---:|
| [AT 2026aptz](https://www.wis-tns.org/object/2026aptz) | 8.573674 | -43.573316 | 2026-01-02 | 22.46 i | 20.4 | 14 |
| [AT 2026apua](https://www.wis-tns.org/object/2026apua) | 61.648553 | -48.223926 | 2026-01-01 | 23.14 i | 21.9 | 21 |
| [AT 2026apub](https://www.wis-tns.org/object/2026apub) | 53.436929 | -27.003757 | 2026-01-16 | 23.29 r | 22.8 | 6 |
| [AT 2026apuc](https://www.wis-tns.org/object/2026apuc) | 51.195241 | -29.108099 | 2026-01-09 | 22.14 i | 21.3 | 5 |
| [AT 2026apud](https://www.wis-tns.org/object/2026apud) | 61.869587 | -48.281435 | 2026-01-09 | 22.99 i | 22.3 | 15 |
| [AT 2025anfj](https://www.wis-tns.org/object/2025anfj) | 64.642486 | -47.716474 | 2025-12-15 | 22.45 i | 21.8 | 24 |
| [AT 2025anfk](https://www.wis-tns.org/object/2025anfk) | 62.735060 | -47.264578 | 2025-12-15 | 23.11 i | 22.1 | 21 |
| [AT 2025anfl](https://www.wis-tns.org/object/2025anfl) | 7.168646 | -44.166694 | 2025-12-25 | 23.15 g | 21.9 | 12 |
| [AT 2025anfm](https://www.wis-tns.org/object/2025anfm) | 60.243436 | -48.365554 | 2025-12-15 | 22.71 i | 21.9 | 26 |

**AT 2026aptz is the strongest case.** It brightened by about 2 magnitudes in two weeks, reached r = 20.4, then began to fade. Its host galaxy has a redshift of 0.149 in NED. The other host redshifts are photometric estimates between 0.26 and 0.58.

## Discussion

**The types are unknown.** Active galactic nuclei and unusual variable stars remain possible.

- **AT 2026apuc** has the least data: nine detections on five nights, with no decline seen.
- **AT 2026apua and AT 2026apub** have earlier limits close to their first-detection brightness, so those limits only weakly constrain when they appeared.
- **Six candidates** have limits only from 2018–2020 image stacks. These exclude a permanent source but do not date the event.
- **AT 2025anfl** also appears in an archival DECam image taken about a day before the first Rubin detection.

This page lists only the nine objects reported to TNS, not the full output of the search. The events are now about a year old, so host-galaxy spectra are the most useful next step: they would give distances and true brightnesses.

![All nine: new image, reference and difference. Days count from the first detection](findings/assets/rubin-nine-supernova-candidates-2026/images.webp)
