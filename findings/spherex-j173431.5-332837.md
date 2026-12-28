---
id: spherex-j173431.5-332837
name: SPHEREx J173431.5-332837
short_description: 'New infrared source of September 2025, bright in March 2026, a dusty nova candidate'
claim: 'A source appeared in September 2025 (about 55 mJy at 5 micrometres), had 517 mJy at 4.4 to 5.0 micrometres in March 2026 and 28 mJy in August 2026. Its spectrum looks like warm dust. It is a nova candidate, and we found no earlier report.'
claim_type: new candidate
kind: nova
uat:
- Novae
- Infrared transient sources
- Milky Way Galaxy
moving: false
discoverer: Danielius Stasiulis (@xndanius)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 180
  survey: auto
  figure: findings/assets/spherex-j173431.5-332837/figure.webp
  figure_caption: 'The place in three seasons, its brightness in every colour, and its change against eight other places nearby.'
coords:
  ra_deg: 263.63142
  dec_deg: -33.4769
  epoch_mjd: 60933.8
summary_rows:
- label: 'started'
  value: 'between 5 and 15 September 2025'
  dim: ''
- label: 'spectrum'
  value: 'smooth, warm dust'
  dim: 'no lines'
- label: 'position'
  value: 'good to about 0.2 arcsec'
  dim: 'against the AllWISE catalogue'
- label: '8 other places nearby'
  value: 'change by at most 8 mJy'
  dim: 'same images'
- label: 'our own estimate'
  value: '80%'
  dim: 'that it is a nova; 99% that the source is real'
reproduce:
  command: python3 findings/code/spherex-j173431.5-332837/lines.py findings/code/spherex-j173431.5-332837/measurements.csv 61050 61170
  files:
  - path: findings/code/spherex-j173431.5-332837/measurements.csv
    label: 'Every measurement, with its image and quality flag'
  - path: findings/code/spherex-j173431.5-332837/lines.py
    label: Compares the hydrogen and helium colours with the colours beside them
  repo: https://doi.org/10.5281/zenodo.25637634
  data_inputs: SPHEREx level-2 images, releases DR1 and QR3 (NASA/IPAC Infrared Science Archive)
credit:
  observed_by: SPHEREx (NASA, JPL, Caltech)
  measured_by: Danielius Stasiulis with Claude (Anthropic)
  found_by: Danielius Stasiulis with Claude (Anthropic)
data:
  survey: SPHEREx
  release: DR1 and QR3
  usage_rules: Public data, with the acknowledgement that SPHEREx asks for
known_check:
  date: '2026-12-26'
  sources:
  - International Variable Star Index (AAVSO), by place
  - Transient Name Server, by circles of 5 degrees
  - All tables of the VizieR service, by place
  - NEOWISE lists of variable stars (VarWISE) and novae, and its single measurements 2014 to 2024
  - List of recent Galactic novae by Koji Mukai (14 December 2026)
  - The Astronomer''s Telegram and arXiv, by general searches
  - Skydex, the public reports of Star Hunter, about 1,700 public GitHub projects and 23,585 files of 8,318 public works on Zenodo, by place on our own computer
  - Variable stars, novae and microlensing events of OGLE, by place on our own computer
  result: 'No earlier report was found. Not read: NASA ADS, about 1,900 files on Zenodo that are too large or not handed out, and the star list OpenOrbit. Lists that other teams have not published cannot be checked.'
reported_to: 'Zenodo doi:10.5281/zenodo.25637634; Transient Name Server: not yet'
viewer_data:
  # graph drawn from findings/code/spherex-j173431.5-332837/measurements.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Brightness at 4.4 to 5.0 µm (mJy)"
    series:
    - label: "SPHEREx"
      color: "#1d4ed8"
      style: "points"
      points: [[2025.6306, -5.75, 4.45], [2025.6306, -6.502, 4.89], [2025.6306, -3.985, 4.29], [2025.6343, -6.341, 4.51], [2025.6343, -2.503, 3.75], [2025.6343, -4.763, 4.53], [2025.6343, -5.043, 3.84], [2025.6402, -2.233, 3.71], [2025.6402, -4.772, 3.93], [2025.6403, -4.774, 4.36], [2025.6403, -3.826, 3.92], [2025.6427, -4.459, 4.54], [2025.6447, -5.208, 4.21], [2025.6447, -4.605, 4.11], [2025.6447, -6.606, 3.89], [2025.6447, -5.749, 4.21], [2025.6456, -6.38, 4.14], [2025.6456, -8.121, 4.38], [2025.6497, -4.333, 3.95], [2025.7065, 66.706, 4.26], [2025.708, 42.761, 3.59], [2026.2204, 507.626, 4.53], [2026.2204, 518.564, 4.47], [2026.2204, 519.749, 4.79], [2026.2226, 536.95, 4.41], [2026.2232, 556.275, 4.29], [2026.2232, 553.529, 4.3], [2026.2232, 562.701, 4.42], [2026.2254, 508.257, 5.36], [2026.2267, 548.504, 4.59], [2026.2267, 530.194, 4.53], [2026.2269, 476.092, 5.29], [2026.2269, 464.887, 4.89], [2026.2274, 490.629, 4.96], [2026.2304, 503.654, 3.91], [2026.2304, 498.129, 4.74], [2026.2304, 516.758, 4.01], [2026.2332, 463.004, 4.88], [2026.2341, 500.156, 4.26], [2026.6179, 36.595, 3.81], [2026.6179, 32.923, 4.74], [2026.6225, 27.967, 4.8], [2026.6225, 25.943, 4.63], [2026.6279, 31.193, 4.07], [2026.6279, 28.087, 4.52], [2026.6279, 29.166, 4.12], [2026.6279, 28.472, 4.6], [2026.6452, 25.74, 4.65], [2026.6452, 30.099, 4.0], [2026.6452, 27.049, 3.89], [2026.6452, 28.138, 4.28], [2026.6476, 25.158, 4.14], [2026.6476, 28.298, 4.78], [2026.6476, 26.614, 4.78], [2026.6476, 26.154, 4.69], [2026.6506, 27.744, 4.4], [2026.66, 20.299, 4.42], [2026.7243, 12.958, 4.32]]
---

## Plain-language summary
In September 2025 a new source of heat appeared in the Milky Way. In March 2026 it was ten times brighter, and by August it had almost gone. Many novae, explosions on small, dead stars, make a shell of dust that looks like this. It is a candidate until others confirm it.

## Introduction
Our Galaxy should have [40 to 50 novae a year](https://arxiv.org/abs/2101.04045), but only about ten are found, because dust hides the rest. SPHEREx photographs the whole sky in infrared light, which passes through dust better, twice a year.

## Methods
We compared public SPHEREx images of the same colour from different seasons along the whole Milky Way, 14,464 fields. A place was kept when at least three pairs of images show a change of more than 5 times the noise and more than 3 times in brightness. Twelve known novae came back by themselves. Then we measured each new place in all colours and looked for earlier reports. A second reviewer (also Claude) measured the images again with its own programs and could not refute the find.

## Results
| Dates | Pictures | Brightness at 4.4 to 5.0 µm |
| --- | --- | --- |
| 19 August 2025 to 26 August 2025 | 18 | nothing |
| 15 September 2025 to 16 September 2025 | 2 | 55 mJy |
| 22 March 2026 to 27 March 2026 | 17 | 517 mJy |
| 14 August 2026 to 26 August 2026 | 17 | 28 mJy |

The spectrum of March 2026 is smooth, like dust of about 700 kelvin. No lines are seen.

## Discussion
Without lines the case rests on the sudden start, the dust and the fade by a factor of 18. An ordinary, steady star (Ks magnitude 14.1) stands 0.6 arcseconds away; it may belong to the event or stand there by chance (about 3%). Merging stars or an X-ray binary would also fit. There is no spectrum from the ground, and the place is too near the Sun until about February 2027. The images are coarse (6 arcseconds a pixel), so the numbers include some light of neighbour stars. An infrared spectrum between 1 and 2.5 µm would settle it.
