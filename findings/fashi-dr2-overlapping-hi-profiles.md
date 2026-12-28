---
id: fashi-dr2-overlapping-hi-profiles
name: "Overlapping hydrogen profiles in FASHI DR2"
batch_count: 12
short_description: "Three catalogue entries may count the same gas twice in one telescope beam"
claim: "In 12 FASHI DR2 fields, a broad H I entry overlaps two narrower rows whose combined fitted flux is 0.75–1.21 times the broad flux. Archived Arecibo spectra illustrate the risk of counting the same emission twice."
claim_type: link
kind: "H I catalogue overlap candidates"
uat: ["H I line emission", "Galaxy pairs", "Radio spectroscopy"]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  survey: legacy
  fov_arcsec: 390
  crosshair: false
  figure: findings/assets/fashi-dr2-overlapping-hi-profiles/kpg601.png
  figure_caption: "The Arecibo spectrum of AGC 331074 shows both peaks. Three FAST integration windows cover much of the same signal."
coords:
  ra_deg: 0.26910
  dec_deg: 4.52267
identifiers:
  - "KPG 601"
  - "IC 5374"
  - "IC 5375"
  - "AGC 331074"
  - "AGC 331073"
  - "FASHI 20260000101"
  - "FASHI 20260000105"
  - "FASHI 20260000111"
summary_rows:
  - label: "DR2 sample"
    value: "36 entries in 12 fields"
    dim: "all separations within each field ≤ 90″"
  - label: "Two narrower rows / broad"
    value: "0.96 median"
    dim: "0.94 by direct channel sums"
  - label: "IC 5374 and IC 5375"
    value: "6.58 vs 6.37 Jy km/s"
    dim: "two components together vs broad FAST fit"
  - label: "AGC 331074 spectrum"
    value: "10.88 vs 5.32 Jy km/s"
    dim: "three FAST windows vs each channel counted once"
reproduce:
  command: "python findings/code/fashi-dr2-overlapping-hi-profiles/survey.py && python findings/code/fashi-dr2-overlapping-hi-profiles/profiles.py"
  data_inputs: "FASHI DR1, DR2 Tables 2 and 3 (NADC 10.12149/103421), Cornell ALFALFA α.100 codes 1+2 and 12 Arecibo spectra from NED."
  files:
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/README.md
      label: "Selection, controls, prior work and data credits"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/survey.py
      label: "Download catalogues and reproduce all associations"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/profiles.py
      label: "Measure the archived Arecibo spectra"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/plot.py
      label: "Rebuild the IC 5374/5375 comparison"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/triplets.csv
      label: "Twelve overlapping systems"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/members.csv
      label: "All 36 FAST rows with Table 3 links and converted limits"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/parent_pool.csv
      label: "All 296 preselection combinations"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/results.json
      label: "Control counts and sensitivity results"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/alfalfa.csv
      label: "Arecibo catalogue neighbours"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/fast_near.csv
      label: "DR2 neighbourhoods"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/dr1_near.csv
      label: "DR1 neighbourhoods"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/comparisons.csv
      label: "Flux accounting by field and Table 3 association"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/controls.csv
      label: "Isolated comparison rows"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/archive.csv
      label: "NED spectrum paths and verification hashes"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/spectra.csv
      label: "Channel accounting in twelve archived spectra"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/pair.json
      label: "IC pair geometry and off-line correlation"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/plot_data.csv
      label: "Measured Arecibo profile averaged over three channels"
credit:
  observed_by: "FAST / FASHI collaboration (Zhang et al.) and Arecibo / ALFALFA team (Haynes et al.)."
  measured_by: "Survey teams published the line parameters. OpenAI Codex agents matched the rows and integrated the archived spectra."
  found_by: "OpenAI Codex agents under @uson1x's direction performed the search, analysis, verification, plotting and drafting."
data:
  survey: "FASHI, ALFALFA, NASA/IPAC NED"
  release: "FASHI DR2 with DR1 check, ALFALFA α.100"
  usage_rules: "Public surveys and NED spectra. FAST/NAOC acknowledgment, survey citations and archive references in the accompanying methods."
known_check:
  date: "2026-12-26"
  sources: ["Karachentsev pair 601", "ALFALFA α.100 and Haynes et al. 2018", "Zhang et al. DR2 and Tables 2–3", "NASA/IPAC NED", "Skydex FASHI entries", "arXiv and web searches for split profiles and example names"]
  result: "The galaxy pair and beam confusion are known. Haden Wasserbaech already highlighted the J131353 triple as possibly one line. Wentao Li established shared catalogue positions. No prior inventory of this twelve-field window and flux comparison was located."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/fashi-dr2-overlapping-hi-profiles/plot_data.csv
  plot:
    mode: "scatter"
    x_label: "Velocity cz (km/s)"
    y_label: "Flux density (mJy)"
    y_ref: 0
    series:
    - label: "Arecibo, AGC 331074"
      color: "#1d4ed8"
      style: "line"
      points: [[8604.2862, 2.43551], [8609.7392, 3.43183], [8615.1924, 3.95485], [8620.6458, 2.7725], [8626.0993, -0.257402], [8631.5531, -3.72887], [8637.007, -5.8082], [8642.4612, -6.45859], [8647.9155, -5.93992], [8653.37, -4.15672], [8658.8248, -1.31865], [8664.2797, 1.108], [8669.7348, 2.19775], [8675.1901, 2.44124], [8680.6456, 2.01304], [8686.1012, 0.968002], [8691.5571, -0.611779], [8697.0132, -1.16944], [8702.4695, -1.34637], [8707.9259, -2.09917], [8713.3826, -3.56735], [8718.8394, -4.04685], [8724.2964, -2.68039], [8729.7537, -1.00251], [8735.2111, -1.12677], [8740.6687, -3.06553], [8746.1265, -4.37234], [8751.5845, -3.2937], [8757.0427, -1.23095], [8762.5011, -1.41325], [8767.9597, -3.24704], [8773.4184, -5.28641], [8778.8774, -6.83689], [8784.3366, -7.6499], [8789.7959, -7.26355], [8795.2555, -6.18118], [8800.7152, -5.87372], [8806.1751, -5.38091], [8811.6353, -3.5848], [8817.0956, -1.05974], [8822.5561, 1.46246], [8828.0168, 2.78719], [8833.4777, 2.96808], [8838.9388, 1.83695], [8844.4001, 1.99789], [8849.8616, 4.21694], [8855.3232, 6.67633], [8860.7851, 8.65265], [8866.2472, 11.1817], [8871.7094, 14.845], [8877.1718, 18.097], [8882.6345, 18.9746], [8888.0973, 18.5494], [8893.5603, 18.3739], [8899.0236, 18.2186], [8904.487, 17.8409], [8909.9506, 17.3765], [8915.4144, 17.6182], [8920.8784, 17.7617], [8926.3426, 16.4197], [8931.8069, 14.3918], [8937.2715, 13.3453], [8942.7363, 13.48], [8948.2012, 13.8731], [8953.6664, 14.3538], [8959.1317, 15.458], [8964.5973, 16.4284], [8970.063, 15.7896], [8975.5289, 14.2199], [8980.995, 13.9828], [8986.4614, 15.6462], [8991.9279, 17.0621], [8997.3946, 16.3233], [9002.8615, 13.861], [9008.3285, 12.1926], [9013.7958, 12.8707], [9019.2633, 15.1661], [9024.731, 16.6362], [9030.1988, 15.8626], [9035.6669, 13.4295], [9041.1351, 11.1232], [9046.6036, 9.90006], [9052.0722, 8.82695], [9057.541, 7.53534], [9063.0101, 5.80969], [9068.4793, 4.19183], [9073.9487, 3.02479], [9079.4183, 2.73774], [9084.8881, 3.62067], [9090.3581, 5.04645], [9095.8283, 6.48536], [9101.2987, 7.22954], [9106.7692, 6.75793], [9112.24, 5.3326], [9117.711, 4.35525], [9123.1821, 5.20557], [9128.6535, 7.9668], [9134.125, 10.602], [9139.5968, 11.4118], [9145.0687, 10.1144], [9150.5408, 7.71167], [9156.0131, 6.63446], [9161.4856, 7.6362], [9166.9583, 9.76221], [9172.4312, 11.7663], [9177.9043, 12.9635], [9183.3776, 12.6857], [9188.8511, 10.9419], [9194.3248, 9.31773], [9199.7987, 9.79561], [9205.2727, 11.5163], [9210.747, 12.2466], [9216.2214, 11.3138], [9221.6961, 10.0978], [9227.1709, 9.7884], [9232.6459, 11.2795], [9238.1212, 13.877], [9243.5966, 15.3782], [9249.0722, 14.9401], [9254.548, 13.7401], [9260.024, 12.9879], [9265.5002, 13.1738], [9270.9766, 13.1736], [9276.4532, 13.2465], [9281.93, 14.1355], [9287.4069, 14.473], [9292.8841, 13.9752], [9298.3615, 12.862], [9303.839, 11.8466], [9309.3168, 10.5096], [9314.7947, 8.19391], [9320.2729, 6.38761], [9325.7512, 5.06255], [9331.2297, 3.45699], [9336.7085, 2.24692], [9342.1874, 2.61328], [9347.6665, 3.44151], [9353.1458, 3.09319], [9358.6253, 2.25846], [9364.105, 1.79948], [9369.5849, 1.21569], [9375.0649, -0.167404], [9380.5452, -1.32351], [9386.0257, -1.41224], [9391.5063, -1.21793], [9396.9872, -1.4206], [9402.4683, -1.74783], [9407.9495, -1.14155], [9413.4309, -0.188706], [9418.9126, 0.048017], [9424.3944, -0.423388], [9429.8764, -0.23069], [9435.3587, 1.20806], [9440.8411, 2.32077], [9446.3237, 1.64019], [9451.8065, 0.356869], [9457.2895, -0.457847], [9462.7727, -0.526604], [9468.256, -0.252662], [9473.7396, -0.123363], [9479.2234, 0.198946], [9484.7074, -0.353995], [9490.1915, -1.67325], [9495.6759, -2.30267], [9501.1604, -2.13904], [9506.6452, -1.58189], [9512.1301, -0.874667], [9517.6153, -0.27697], [9523.1006, 0.133927], [9528.5861, -0.052846], [9534.0718, -0.276307], [9539.5578, -0.286728], [9545.0439, 0.07427], [9550.5302, 0.851872], [9556.0167, 1.37522], [9561.5034, 0.650781], [9566.9902, -1.02073], [9572.4773, -1.92374], [9577.9646, -1.52484], [9583.4521, -0.700442], [9588.9397, 0.736623], [9594.4276, 2.24164], [9599.9156, 2.6729]]
---

## Plain-language summary

The FAST radio telescope lists three hydrogen signals toward the galaxy pair IC 5374 and IC 5375. One entry spans both peaks in an older Arecibo spectrum, while the other two cover roughly one peak each, so adding all three may count much of the same gas twice.

## Introduction

[Karachentsev's pair 601](https://ned.ipac.caltech.edu/level5/Sept02/Keel/Keel_app1f.html) fits within one FAST beam. [FASHI DR2 Table 3](https://nadc.china-vo.org/res/r103421/) associates two narrower entries with separate ALFALFA sources, while Table 2 also contains a broad profile between their velocities.

## Methods

After a pilot comparison with ALFALFA, the search tested all 156,411 DR2 entries for a line at least 150 km/s wide flanked by two narrower entries, all within 90″ of each other. The narrower integration windows had to meet within 30 km/s and together span at least 70% of the broad window, with no cut on the flux ratio. For seven fields, the check applied each set of windows to archived [Arecibo spectra](https://arxiv.org/abs/1805.11499), counting channels separately in each window and then once across the union.

## Results

Twelve fields pass. The combined fitted flux of the two narrower entries divided by the broad flux ranges from 0.75 to 1.21, with median 0.96, or 0.94 using direct sums.

| DR2 ID toward IC 5374/5375 | Optical velocity ± catalogue error (km/s) | Fitted flux (Jy km/s) |
| --- | ---: | ---: |
| 20260000101 | 8,949.50 ± 1.24 | 3.745 |
| 20260000105 | 9,070.24 ± 1.28 | 6.365 |
| 20260000111 | 9,217.59 ± 4.02 | 2.834 |

In AGC 331074 the three windows yield 10.88 Jy km/s against 5.32 counting each channel once. The two Arecibo spectra share a grid and correlated noise. Across seven fields, catalogue flux totals within 270″ and 500 km/s give FAST/ALFALFA ratios of 1.77–2.41 in six and 1.33 in crowded UGC 5506.

## Discussion

The selection favours overlap, and somewhat wider triplets show similar flux agreement. [Haden Wasserbaech](https://skydex.org/fashi-dr2-hidden-oh-megamasers) already flagged one triple near J131353, and [shared catalogue coordinates](https://skydex.org/fashi-alfalfa-position-dependence) limit independent positional checks. Extended gas and distinct galaxies can contribute. Comparing the original FAST spatial and spectral masks would show exactly where measurements share emission and whether any rows should be combined.
