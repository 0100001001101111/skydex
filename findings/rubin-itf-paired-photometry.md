---
id: rubin-itf-paired-photometry
name: Different magnitudes for identical Rubin times, positions and filters in the MPC archive
short_description: Of 1,668 matched pairs of minor planet observations, 1,566 report different brightnesses.
claim: In the 24 December 2026 MPC Isolated Tracklet File, 1,668 pairs of Rubin X05 rows agree exactly in printed time, sky position and filter. In 97 of 255 matched groups the two sets of photometry differ in sampled brightness range by at least 0.10 mag.
claim_type: catalog-audit
kind: small-body-photometry-audit
status: candidate
uat: [Astrometry, Photometry, Minor planets, Catalogs]
moving: false
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
identifiers: [JH001F5, RL025Z5, JH001DJ, RL025WX]
viewer: data-plot
summary_rows:
- label: Matched positions
  value: 1,668
  dim: 38 UTC dates in 2025
- label: Magnitudes differ
  value: 1,566 pairs
  dim: Median absolute gap of 0.05 mag across all pairs
- label: Largest change in range
  value: 0.44 mag
  dim: Four r-band visits to JH001F5 and RL025Z5
images:
  cutout: findings/assets/rubin-itf-paired-photometry/track.webp
  cutout_label: Reported sky positions and r-band magnitudes on four dates. Both labels trace the same path.
  crosshair: false
  figure: findings/assets/rubin-itf-paired-photometry/ranges.webp
  figure_caption: Each point compares two brightness ranges on matching visits through one filter. The shaded band covers differences below 0.10 mag.
credit:
  observed_by: NSF–DOE Vera C. Rubin Observatory, station X05
  measured_by: X05 contributors to the Minor Planet Center Isolated Tracklet File
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Public MPC Isolated Tracklet File, station X05
  release: MPC80 snapshots dated 22 and 24 December 2026
  usage_rules: Selected fields from public MPC records and derived statistics. No proprietary Rubin data.
known_check:
  date: '2026-12-25'
  sources: [MPC ITF 22 December, MPC ITF 24 December, Skydex findings, Schlichter 197 candidate links]
  result: Both snapshots contain the same 1,668 pairs. The Skydex identifier search found 46 RL labels in Schlichter’s list without paired JH labels. Live literature and MPC history queries failed. No priority claim.
reported_to: not yet
reproduce:
  command: python3 findings/code/rubin-itf-paired-photometry/audit.py
  data_inputs: Included X05 extracts and reference IDs. Offline replay uses the Python standard library. Full census requires the original archives.
  files:
  - path: findings/code/rubin-itf-paired-photometry/README.md
    label: Methods, sources, checks and limitations
  - path: findings/code/rubin-itf-paired-photometry/audit.py
    label: Full census and offline replay
  - path: findings/code/rubin-itf-paired-photometry/JH.csv
    label: All 1,676 JH measurements
  - path: findings/code/rubin-itf-paired-photometry/RL.csv
    label: All 5,981 measurements under the overlapping RL labels
  - path: findings/code/rubin-itf-paired-photometry/crosswalk.csv
    label: Paired labels and counts
  - path: findings/code/rubin-itf-paired-photometry/ranges.csv
    label: Brightness ranges on matched visits
  - path: findings/code/rubin-itf-paired-photometry/references.csv
    label: Published X05 identifier comparison
  - path: findings/code/rubin-itf-paired-photometry/figures.py
    label: Generate both figures
viewer_data:
  # graph drawn from findings/code/rubin-itf-paired-photometry/ranges.csv
  plot:
    mode: "scatter"
    x_label: "Brightness range in the JH set (mag)"
    y_label: "Brightness range in the RL set (mag)"
    equal_aspect: true
    series:
    - label: "Matched groups"
      color: "#1d4ed8"
      style: "points"
      points: [[0.05, 0.06], [0.05, 0.12], [0.05, 0.13], [0.06, 0.04], [0.06, 0.1], [0.07, 0.18], [0.07, 0.14], [0.09, 0.04], [0.09, 0.26], [0.09, 0.24], [0.09, 0.37], [0.12, 0.18], [0.13, 0.07], [0.13, 0.1], [0.13, 0.21], [0.13, 0.06], [0.13, 0.4], [0.13, 0.16], [0.14, 0.14], [0.15, 0.2], [0.15, 0.14], [0.16, 0.24], [0.17, 0.41], [0.17, 0.07], [0.18, 0.26], [0.18, 0.25], [0.19, 0.15], [0.2, 0.14], [0.2, 0.34], [0.2, 0.3], [0.2, 0.29], [0.21, 0.21], [0.21, 0.14], [0.21, 0.34], [0.22, 0.38], [0.23, 0.26], [0.24, 0.39], [0.24, 0.46], [0.24, 0.49], [0.24, 0.14], [0.24, 0.39], [0.24, 0.27], [0.26, 0.16], [0.26, 0.35], [0.27, 0.3], [0.27, 0.43], [0.27, 0.21], [0.27, 0.28], [0.28, 0.3], [0.28, 0.49], [0.29, 0.43], [0.29, 0.31], [0.29, 0.42], [0.29, 0.36], [0.29, 0.18], [0.3, 0.48], [0.3, 0.27], [0.3, 0.2], [0.3, 0.23], [0.3, 0.2], [0.31, 0.41], [0.31, 0.26], [0.32, 0.41], [0.32, 0.45], [0.32, 0.4], [0.33, 0.3], [0.33, 0.32], [0.33, 0.33], [0.34, 0.53], [0.34, 0.4], [0.34, 0.35], [0.34, 0.28], [0.35, 0.38], [0.35, 0.4], [0.35, 0.4], [0.35, 0.49], [0.35, 0.05], [0.35, 0.41], [0.35, 0.48], [0.35, 0.26], [0.36, 0.27], [0.36, 0.51], [0.37, 0.31], [0.38, 0.35], [0.38, 0.3], [0.38, 0.4], [0.38, 0.3], [0.39, 0.42], [0.39, 0.52], [0.39, 0.41], [0.39, 0.63], [0.39, 0.46], [0.39, 0.5], [0.39, 0.37], [0.4, 0.46], [0.4, 0.51], [0.4, 0.51], [0.41, 0.36], [0.41, 0.45], [0.41, 0.44], [0.41, 0.66], [0.41, 0.44], [0.42, 0.54], [0.42, 0.44], [0.42, 0.41], [0.43, 0.26], [0.43, 0.34], [0.44, 0.43], [0.44, 0.54], [0.45, 0.39], [0.45, 0.37], [0.45, 0.77], [0.46, 0.47], [0.46, 0.52], [0.46, 0.48], [0.47, 0.56], [0.47, 0.48], [0.47, 0.36], [0.48, 0.48], [0.48, 0.53], [0.48, 0.51], [0.49, 0.34], [0.49, 0.49], [0.49, 0.56], [0.49, 0.45], [0.49, 0.52], [0.5, 0.53], [0.5, 0.35], [0.5, 0.68], [0.51, 0.66], [0.51, 0.56], [0.51, 0.53], [0.52, 0.52], [0.52, 0.61], [0.53, 0.52], [0.53, 0.75], [0.54, 0.52], [0.54, 0.63], [0.55, 0.59], [0.55, 0.6], [0.56, 0.67], [0.56, 0.55], [0.56, 0.71], [0.57, 0.49], [0.57, 0.45], [0.57, 0.46], [0.58, 0.77], [0.59, 0.55], [0.59, 0.47], [0.59, 0.45], [0.59, 0.85], [0.6, 0.67], [0.6, 0.66], [0.61, 0.62], [0.62, 0.67], [0.62, 0.62], [0.62, 0.67], [0.62, 0.71], [0.62, 0.6], [0.62, 0.72], [0.63, 0.7], [0.63, 0.62], [0.63, 0.49], [0.64, 0.79], [0.64, 0.62], [0.64, 0.65], [0.64, 0.59], [0.65, 0.74], [0.66, 0.78], [0.66, 0.48], [0.67, 0.67], [0.67, 0.73], [0.68, 0.74], [0.68, 0.73], [0.69, 0.81], [0.69, 0.59], [0.69, 0.62], [0.7, 0.87], [0.71, 0.84], [0.71, 0.81], [0.71, 0.76], [0.71, 0.76], [0.71, 0.69], [0.73, 0.99], [0.73, 0.76], [0.73, 0.6], [0.73, 0.73], [0.74, 0.77], [0.74, 0.74], [0.75, 0.65], [0.75, 0.68], [0.76, 0.93], [0.76, 1.2], [0.76, 0.91], [0.78, 0.71], [0.79, 0.83], [0.79, 0.92], [0.8, 0.76], [0.8, 0.88], [0.81, 1.01], [0.81, 0.92], [0.81, 0.89], [0.83, 0.79], [0.83, 0.8], [0.84, 1.11], [0.84, 0.94], [0.85, 0.75], [0.85, 0.84], [0.85, 0.69], [0.86, 0.82], [0.87, 0.9], [0.87, 0.96], [0.87, 0.85], [0.88, 0.94], [0.88, 0.97], [0.9, 0.94], [0.9, 0.92], [0.93, 0.9], [0.94, 0.97], [0.97, 1.12], [0.99, 0.88], [0.99, 1.01], [1.0, 1.06], [1.01, 0.96], [1.02, 1.0], [1.04, 1.13], [1.05, 1.33], [1.06, 1.3], [1.06, 1.04], [1.07, 1.09], [1.08, 0.97], [1.08, 1.02], [1.12, 1.02], [1.12, 1.32], [1.13, 1.07], [1.13, 1.05], [1.15, 1.36], [1.15, 1.27], [1.16, 1.1], [1.17, 1.37], [1.2, 1.12], [1.21, 1.06], [1.22, 1.35], [1.23, 1.24], [1.23, 1.35], [1.29, 1.45], [1.32, 1.45], [1.34, 1.31], [1.38, 1.46], [1.4, 1.54], [1.44, 1.58], [1.47, 1.62], [1.5, 1.49], [1.65, 1.62], [1.71, 1.68]]
---

## Plain-language summary

On four July nights, two sets of Rubin records trace exactly the same path across the sky. One set shows a brightness range of 0.76 magnitudes in red light and the other shows 1.20.

## Introduction

The [Minor Planet Center’s Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/) helps astronomers connect sightings of moving objects across nights. A search for nearby moving pairs raised a practical question. How often do different labels point to the same reported observation?

## Methods

We grouped all 70,621 Rubin rows in the 24 December file by exact printed time and sky position, then checked the filters. We repeated the count with numerical coordinates and an earlier export. Shifting the right ascensions of the JH records by one unit of printed precision in either direction left zero exact matches to other labels.

## Results

Across 38 dates, 1,668 pairs share a position, time and filter, but 1,566 differ in brightness by up to 0.39 mag. For each pair of labels with at least three matching visits in a filter, we compared the brightest and faintest reported magnitudes on just those visits. The range differed by at least 0.10 mag in 97 of 255 groups, with 71 larger under RL and 26 larger under JH.

## Discussion

Counting each position once protects against giving the same measurement extra weight, while dropping the 261 overlapping RL labels would also remove 4,313 other positions. Forty-six RL labels appear in [Brandon Schlichter’s candidate links](https://skydex.org/sky-hunt-itf-links-2026-12) without their JH counterparts, so that list gives no evidence of double counting. The sampled ranges cannot establish a rotation amplitude or tell us which brightness to use. That requires the original measurement histories and calibration information.

## Corrections

2026-12-26 — Specified the matching criteria and the number of pairs compared.
