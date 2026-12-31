---
id: roman-orion-38-cold-objects
name: 38 possible lone planets hiding around the Orion Nebula
batch_count: 38
short_description: Cold, dim and without a star. Hubble shows one is young, and most may weigh less than 13 Jupiters
claim: Public Roman images reveal 38 cold, point-like candidates in no list we could check; at an age of 3 Myr, 37 of them would lie below 13 Jupiter masses. A Hubble spectrum confirms one as cold and young.
claim_type: new discovery
kind: brown-dwarf
uat:
- Brown dwarfs
- Star formation
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
summary_rows:
- label: area searched
  value: 2.85 square degrees
  dim: 17 times the older Hubble survey
- label: weight
  value: 37 of 38 below 13 Jupiters
  dim: if 3 million years old; 26 of 38 if 5 million
- label: best proof
  value: Hubble spectrum of one
  dim: cold and young, like the brown dwarf KPNO 4
- label: group test
  value: water in the average of 28 others
  dim: SPHEREx, 1.4 and 1.9 microns
- label: likely impostors
  value: 5 to 15 of the full 42
  dim: from two control fields
images:
  cutout: findings/assets/roman-orion-38-cold-objects/orion_hubble.webp
  cutout_label: 'Hubble WFC3 F160W, program 13763: one of the 38, confirmed by its spectrum'
  crosshair: true
  fov_arcsec: 24
coords:
  ra_deg: 83.814403
  dec_deg: -5.005739
identifiers: []
reproduce:
  files:
  - path: findings/code/roman-orion-38-cold-objects/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/roman-orion-38-cold-objects/catalog.csv
    label: Full table
  - path: findings/code/roman-orion-38-cold-objects/hubble_spectrum.csv
    label: Hubble spectrum
  - path: findings/code/roman-orion-38-cold-objects/mean_spectrum.csv
    label: Mean spectrum
credit:
  observed_by: Nancy Grace Roman Space Telescope, program 1083; Hubble, program 13763; SPHEREx
  measured_by: Roman public source catalogues; own calibration, image checks and spectra
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: Roman WFI, Hubble WFC3, SPHEREx
  release: Roman public data of 8 October 2026; HST program 13763; SPHEREx DR1 and quick release
  usage_rules: Public NASA data. Credit Roman, Hubble, STScI, SPHEREx and IRSA.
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
    made_from: {"file": "findings/code/roman-orion-38-cold-objects/hubble_spectrum.csv", "x": "wavelength_um", "y": ["flux_uJy"], "err": "error_uJy"}
    mode: "scatter"
    x_label: "Wavelength (microns)"
    y_label: "Brightness of J053515.46-050020.7 (microjansky)"
    highlight_x: [1.35, 1.5]
    series:
      - label: "Brightness of J053515.46-050020.7 (microjansky)"
        style: points
        points:
          [[1.09, 36.18, 2], [1.094, 35.83, 1.81], [1.098, 34.24, 1.64], [1.102, 34.63, 1.51], [1.106, 32.15, 1.38], [1.11, 32.19, 1.3], [1.114, 34.95, 1.28], [1.118, 37.12, 1.28],
           [1.122, 37.51, 1.27], [1.126, 38.95, 1.29], [1.13, 37.12, 1.26], [1.134, 33.79, 1.2], [1.138, 32.57, 1.18], [1.142, 34.24, 1.2], [1.146, 36.23, 1.22], [1.15, 37.37, 1.23],
           [1.154, 41.51, 1.29], [1.158, 39.88, 1.26], [1.162, 39.2, 1.25], [1.166, 39.33, 1.25], [1.17, 38.8, 1.23], [1.174, 37.73, 1.23], [1.178, 39.72, 1.35], [1.182, 39.38, 1.3],
           [1.186, 39.03, 1.26], [1.19, 38.68, 1.22], [1.194, 41.61, 1.24], [1.198, 45.49, 1.29], [1.202, 45.9, 1.29], [1.206, 46.3, 1.3], [1.21, 43.73, 1.26], [1.214, 44.91, 1.27],
           [1.218, 48.43, 1.32], [1.222, 50.75, 1.36], [1.226, 52.12, 1.38], [1.23, 55.1, 1.42], [1.234, 57.57, 1.46], [1.238, 57.66, 1.46], [1.242, 55.53, 1.42], [1.246, 55.67, 1.46],
           [1.25, 57.39, 1.51], [1.254, 57.43, 1.46], [1.258, 57.47, 1.45], [1.262, 58.8, 1.48], [1.266, 60.22, 1.52], [1.27, 61.21, 1.53], [1.274, 61.73, 1.53], [1.278, 61.81, 1.53],
           [1.282, 62.27, 1.53], [1.286, 62.51, 1.54], [1.29, 65.34, 1.59], [1.294, 67.47, 1.62], [1.298, 69.16, 1.65], [1.302, 70.25, 1.67], [1.306, 68.9, 1.66], [1.31, 63.93, 1.66],
           [1.314, 67.1, 1.62], [1.318, 67.66, 1.62], [1.322, 68.49, 1.63], [1.326, 67.33, 1.61], [1.33, 62.95, 1.53], [1.334, 56.74, 1.42], [1.338, 50.12, 1.31], [1.342, 45.3, 1.23],
           [1.346, 43.36, 1.2], [1.35, 42.77, 1.19], [1.354, 42.03, 1.17], [1.358, 40.34, 1.14], [1.362, 39.6, 1.14], [1.366, 41.69, 1.17], [1.37, 40.31, 1.22], [1.374, 40.99, 1.21],
           [1.378, 42.33, 1.19], [1.382, 42.54, 1.2], [1.386, 41.03, 1.18], [1.39, 41.27, 1.18], [1.394, 42.27, 1.2], [1.398, 41.84, 1.19], [1.402, 41.65, 1.19], [1.406, 41.52, 1.18],
           [1.41, 40.95, 1.17], [1.414, 39.57, 1.15], [1.418, 39.64, 1.15], [1.422, 40.13, 1.16], [1.426, 39.41, 1.15], [1.43, 37.7, 1.12], [1.434, 37.49, 1.12], [1.438, 39.36, 1.15],
           [1.442, 40.67, 1.17], [1.446, 39.84, 1.16], [1.45, 41.49, 1.19], [1.454, 42.59, 1.21], [1.458, 42.51, 1.21], [1.462, 42.9, 1.22], [1.466, 43.24, 1.23], [1.47, 41.97, 1.21],
           [1.474, 41.87, 1.22], [1.478, 41.57, 1.22], [1.482, 41.61, 1.22], [1.486, 43.68, 1.25], [1.49, 44.47, 1.26], [1.494, 42.29, 1.22], [1.498, 44.19, 1.26], [1.502, 46.22, 1.29],
           [1.506, 48.17, 1.32], [1.51, 49.39, 1.35], [1.514, 48.21, 1.33], [1.518, 50.14, 1.36], [1.522, 54.15, 1.43], [1.526, 55.29, 1.45], [1.53, 54.22, 1.44], [1.534, 54.21, 1.45],
           [1.538, 57.34, 1.52], [1.542, 56.25, 1.48], [1.546, 53.26, 1.43], [1.55, 57.98, 1.52], [1.554, 60.25, 1.56], [1.558, 60.64, 1.58], [1.562, 61.71, 1.6], [1.566, 64.41, 1.64],
           [1.57, 63.37, 1.62], [1.574, 64.68, 1.65], [1.578, 65.27, 1.66], [1.582, 66.6, 1.68], [1.586, 68.87, 1.72], [1.59, 72.07, 1.78], [1.594, 72.54, 1.8], [1.598, 74.06, 1.83],
           [1.602, 75.52, 1.86], [1.606, 75.63, 1.86], [1.61, 77.03, 1.89], [1.614, 79.25, 1.93], [1.618, 76.81, 1.9], [1.622, 81.14, 2], [1.626, 79.02, 1.96], [1.63, 79.51, 1.96],
           [1.634, 81.38, 2], [1.638, 83.05, 2.04], [1.642, 84.53, 2.07], [1.646, 89.22, 2.16], [1.65, 86.83, 2.12], [1.654, 89.34, 2.18], [1.658, 91.52, 2.24], [1.662, 93.38, 2.32],
           [1.666, 95.8, 2.42], [1.67, 96.05, 2.53], [1.674, 92.43, 2.64], [1.678, 94.48, 2.93], [1.682, 92.32, 3.3]]
---

## Plain-language summary
New images from the Roman telescope show 38 faint, cold points of light around the Orion Nebula that no list had flagged. If they are as young as the nebula, most weigh less than 13 Jupiters and formed without a parent star.

## Introduction
The lightest objects that can form alone set the lower limit of star formation. Deep infrared searches have concentrated on the centre of Orion, and Roman now covers its surroundings.

## Methods
I searched 2.85 square degrees in five filters with a colour index that separates low temperature from dust, Q = (F062 - F106) - 2.4 (F106 - F158) above about 3. I ran the same search on two control fields of 1.1 square degrees, compared positions with images 10 to 20 years older, and inspected all 42 faint candidates. I then searched the main archives for spectra and averaged SPHEREx data for 28 of the objects. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
Between F158 = 17.5 and 19.5 the control fields gave no candidates and Orion gave 77 before cleaning. Of the 42 objects fainter than 19, 38 were in no list we checked. With cloudless Sonora Bobcat models, 37 of the 38 lie below 13 Jupiter masses at 3 Myr, and 26 at 5 Myr. In an older Hubble survey, 19 of 23 objects in the full list show water absorption. An archival Hubble spectrum of J053515.46-050020.7 matches the young M9.5 brown dwarf KPNO 4 and passes both tests for very low gravity. The mean SPHEREx spectrum of 28 others has water bands at 1.4 and 1.9 microns.

## Discussion
From the control fields, 5 to 15 of the 42 are probably impostors, so apart from the one with a spectrum the claim is for the group. The masses depend on the assumed age, and the first Roman calibration drifts by 10 to 15%. The 811 sources of Robberto (arXiv:2612.37584) are brighter and do not include these. Infrared spectra of more objects would settle it.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
