---
id: spherex-j160650.2-521220
name: SPHEREx J160650.2-521220
short_description: 'Hidden star explosion of early 2026 with glowing hydrogen, very probably a nova (candidate)'
claim: 'A star that was not there in July and August 2025 shone with 105 mJy at 4.4 to 5.0 micrometres around 1 March 2026 and had 8 mJy in August. Its light is strongest in the colours of hydrogen. It is very probably a nova hidden by dust, and we found no earlier report.'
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
  figure: findings/assets/spherex-j160650.2-521220/figure.webp
  figure_caption: 'The place in three seasons, its brightness in every colour, and its change against eight other places nearby.'
coords:
  ra_deg: 241.70907
  dec_deg: -52.20563
  epoch_mjd: 61099.6
summary_rows:
- label: 'started'
  value: 'between 19 August 2025 and 21 February 2026'
  dim: ''
- label: 'hydrogen at 4.05 µm'
  value: '14 times the colours beside it'
  dim: ''
- label: 'position'
  value: 'good to about 0.2 arcsec'
  dim: 'against the AllWISE catalogue'
- label: '8 other places nearby'
  value: 'change by at most 18 mJy'
  dim: 'same images'
- label: 'our own estimate'
  value: '97%'
  dim: 'that it is a nova; 99% that the source is real'
reproduce:
  command: python3 findings/code/spherex-j160650.2-521220/lines.py findings/code/spherex-j160650.2-521220/measurements.csv 61050 61170
  files:
  - path: findings/code/spherex-j160650.2-521220/measurements.csv
    label: 'Every measurement, with its image and quality flag'
  - path: findings/code/spherex-j160650.2-521220/lines.py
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
  # graph drawn from findings/code/spherex-j160650.2-521220/measurements.csv
  plot:
    mode: "spectrum"
    x_label: "Wavelength (µm)"
    y_label: "Flux density (mJy)"
    y_log: true
    series:
    - label: "SPHEREx, around 1 March 2026"
      color: "#1d4ed8"
      style: "points"
      points: [[0.7568, -0.032, 0.218], [0.7747, 0.04, 0.195], [0.793, -0.205, 0.269], [0.812, -0.106, 0.285], [0.8311, -0.094, 0.279], [0.8504, -0.295, 0.307], [0.8706, -0.125, 0.325], [0.891, -0.353, 0.392], [0.912, -0.268, 0.385], [0.9176, -0.107, 0.386], [0.9394, -0.28, 0.4], [0.9616, -0.212, 0.425], [0.9844, -0.549, 0.544], [1.0077, -0.409, 0.514], [1.0564, -0.18, 0.529], [1.0815, 3.068, 0.719], [1.1077, 0.226, 0.643], [1.1117, 1.387, 0.6], [1.138, 1.211, 0.709], [1.1653, -0.429, 0.671], [1.1933, -0.481, 0.883], [1.2217, -0.404, 1.0], [1.2507, 0.476, 0.997], [1.2806, 6.632, 0.962], [1.3111, 0.931, 0.985], [1.3419, 2.038, 1.11], [1.3485, 2.714, 1.08], [1.3808, 2.934, 1.2], [1.4135, 3.521, 1.26], [1.4473, 4.52, 1.36], [1.4826, 6.303, 1.31], [1.5185, 6.202, 1.61], [1.5556, 9.604, 1.5], [1.5931, 11.445, 1.48], [1.631, 13.139, 1.85], [1.6509, 12.437, 1.62], [1.6889, 18.384, 1.48], [1.7277, 22.4, 1.89], [1.768, 17.635, 1.73], [1.8092, 34.773, 1.89], [1.8518, 221.279, 2.08], [1.8952, 197.414, 1.64], [1.9387, 46.033, 1.9], [1.9834, 25.665, 1.94], [2.0286, 38.173, 2.03], [2.0361, 51.099, 2.14], [2.0835, 46.095, 2.02], [2.1323, 53.113, 2.04], [2.1819, 81.411, 2.22], [2.2325, 45.138, 2.13], [2.2838, 44.025, 2.03], [2.3362, 49.05, 2.15], [2.3899, 53.7, 1.99], [2.4611, 57.679, 1.8], [2.5271, 63.424, 1.9], [2.5952, 171.805, 1.96], [2.7367, 81.752, 1.84], [2.811, 72.229, 1.84], [2.8871, 81.735, 1.59], [2.9657, 64.879, 1.41], [3.0468, 89.84, 1.68], [3.1523, 66.244, 1.58], [3.2389, 82.336, 1.85], [3.3277, 106.14, 2.28], [3.4166, 225.089, 1.64], [3.5098, 101.457, 1.64], [3.603, 91.907, 1.62], [3.7024, 163.5, 1.39], [3.8041, 113.863, 1.8], [3.8358, 93.611, 1.53], [3.8689, 91.461, 1.76], [3.9021, 114.146, 1.52], [3.9361, 96.065, 1.37], [3.9705, 90.518, 1.43], [4.005, 145.225, 1.5], [4.04, 1525.95, 1.79], [4.0751, 497.637, 1.34], [4.1105, 102.162, 1.31], [4.1179, 264.929, 1.52], [4.1535, 130.456, 1.3], [4.1895, 122.828, 1.48], [4.2255, 109.42, 1.57], [4.2618, 64.294, 1.43], [4.2984, 222.077, 1.29], [4.3348, 108.666, 1.49], [4.372, 162.1, 1.41], [4.4089, 104.861, 1.03], [4.4343, 96.37, 1.15], [4.4659, 99.984, 1.26], [4.4984, 101.687, 1.31], [4.5308, 101.507, 1.15], [4.5639, 99.389, 1.01], [4.5973, 93.084, 1.26], [4.6305, 291.191, 1.31], [4.6649, 367.851, 1.52], [4.6991, 115.057, 1.29], [4.7336, 151.963, 1.44], [4.7385, 171.101, 1.23], [4.7731, 160.338, 1.12], [4.8073, 110.177, 1.24], [4.8414, 104.625, 1.21], [4.8773, 105.69, 1.05], [4.9123, 104.781, 1.34], [4.9493, 104.585, 1.04], [4.9858, 103.4, 1.11]]
---

## Plain-language summary
In early 2026 a star flared up behind the dust of the Milky Way and faded within half a year. It shone in the colours of hot hydrogen gas, as a nova does: an explosion on the surface of a small, dead star. Ordinary telescopes seem to have missed it, because the dust hides it. It is a candidate until others confirm it.

## Introduction
Our Galaxy should have [40 to 50 novae a year](https://arxiv.org/abs/2101.04045), but only about ten are found, because dust hides the rest. SPHEREx photographs the whole sky in infrared light, which passes through dust better, twice a year.

## Methods
We compared public SPHEREx images of the same colour from different seasons along the whole Milky Way, 14,464 fields. A place was kept when at least three pairs of images show a change of more than 5 times the noise and more than 3 times in brightness. Twelve known novae came back by themselves. Then we measured each new place in all colours and looked for earlier reports. A second reviewer (also Claude) measured the images again with its own programs and could not refute the find.

## Results
| Dates | Pictures | Brightness at 4.4 to 5.0 µm |
| --- | --- | --- |
| 30 July 2025 to 10 August 2025 | 27 | 3 mJy |
| 28 February 2026 to 3 March 2026 | 18 | 105 mJy |
| 9 April 2026 to 10 April 2026 | 2 | 38 mJy |
| 28 July 2026 to 12 August 2026 | 27 | 8 mJy |
| 1 September 2026 to 1 September 2026 | 3 | 7 mJy |

At 4.05 µm (hydrogen) the star was 14 times brighter than in the colours beside it, at 1.88 µm 9 times, at 4.65 and 2.63 µm about 3 times. The first three are there in two images each.

## Discussion
The hydrogen light, the sudden start and the fade by a factor of 13 fit a nova. It lies in the direction of a cold dust cloud, which can explain why it was hidden. There is no spectrum from the ground, and the place is too near the Sun until about February 2027. The images are coarse (6 arcseconds a pixel), so the numbers include some light of neighbour stars. An infrared spectrum between 1 and 2.5 µm would settle it.
