---
id: fifty-four-eclipsing-cataclysmic-variables
name: Fifty-four eclipsing cataclysmic variables
batch_count: 54
short_description: "Orbits and eclipses for 54 known variable stars, with periods from 1.5 to 8.6 hours"
claim: "I find eclipses and orbital periods between 1.46 and 8.60 hours for 54 stars that were already known as variable, almost all of them as cataclysmic variables. TESS sees the dip in all 54. I found no earlier report of the eclipse for any of them. The orbit of one, 2MASS J19250385+3623008, was already published by Dağ et al. (2026), for the other 53 I found no earlier orbit."
claim_type: candidate
kind: eclipsing cataclysmic variable
uat:
  - Eclipsing binary stars
  - Cataclysmic variable stars
  - White dwarf stars
moving: false
discoverer: "Alex Andru (@QuantGeekDev)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
coords:
  ra_deg: 119.83314
  dec_deg: -24.15947
identifiers:
  - "Gaia DR3 5045051006028009600"
  - "Gaia DR3 1775995987945647744"
  - "ZTF18aaybzdr"
  - "Gaia DR3 3459187825797249408"
  - "Gaia DR3 5570237919060647552"
  - "Gaia23agm"
  - "ZTF18abmrryp"
  - "Gaia DR3 4904621307914604672"
  - "Gaia DR3 5582143950658821120"
  - "MGAB-V1032"
  - "Gaia DR3 5374723659063364736"
  - "Gaia DR3 6208896875919368576"
  - "Gaia DR3 5226170631601843456"
  - "Gaia DR3 4469773843637392128"
  - "Gaia DR3 6126881765274984064"
  - "Gaia DR3 5369199296029743232"
  - "Gaia DR3 5795775623972788096"
  - "Gaia DR3 6012801382286959488"
  - "Gaia DR3 6437185245377529600"
  - "ZTF18abthwkz"
  - "Gaia DR3 5818260632457532672"
  - "Gaia DR3 5526058304905719296"
  - "ASASSN-V J053134.61-124901.7"
  - "Gaia DR3 5224656569730981760"
  - "ASASSN-V J045452.11+491709.1"
  - "ZTF18abeajkh"
  - "MGAB-V1003"
  - "Gaia DR3 6653093457505110528"
  - "BMAM-V770"
  - "Gaia DR3 514513064604805760"
  - "ASASSN-14fm"
  - "Gaia DR3 869716893026609536"
  - "MLS 110428:071250+234456"
  - "ZTF18abuvmkw"
  - "Gaia DR3 4484417478797656448"
  - "Gaia DR3 5642088534337741824"
  - "MGAB-V1073"
  - "Gaia DR3 5532774332393712768"
  - "MGAB-V617"
  - "ZTF18abikpuh"
  - "Gaia25aap"
  - "2MASS J19250385+3623008"
  - "Gaia DR3 5298385700622807168"
  - "Gaia DR3 5532327548412517504"
  - "Gaia DR3 1954641579214932736"
  - "ZTF18abbmsur"
  - "NSV 14029"
  - "ZTF18aawceen"
  - "Gaia DR3 5698641777477040256"
  - "ASASSN-V J085208.47-315507.2"
  - "ASASSN-19pv"
  - "Gaia DR3 6037743051954318208"
  - "Gaia DR3 3342557065460112512"
  - "ZTF18aborosz"
summary_rows:
  - label: star in the picture and the chart
    value: "Gaia DR3 5698641777477040256"
    dim: "orbit 6.2563 h, one of the 54"
  - label: orbits
    value: "1.46 to 8.60 h"
    dim: "position, orbit and clock for each star in fifty_four_pairs.csv"
  - label: Gaia passes deep inside an eclipse
    value: "219 of 251 clearly fainter"
    dim: "at other points of the orbit it's 23 percent"
viewer_data:
  plot:
    made_from: {"file": "findings/code/fifty-four-eclipsing-cataclysmic-variables/gaia_folded.csv", "x": "minutes_from_mid_eclipse", "y": ["gaia_g_flux"], "err": "error"}
    mode: "scatter"
    x_label: "Minutes from the middle of the eclipse"
    y_label: "Gaia G brightness (electrons per second)"
    series:
      - label: "Gaia DR3 5698641777477040256, Gaia DR4 measurements"
        style: points
        points:
          [[-95.33, 5068, 17], [-93.42, 3580, 15], [-90.47, 10050, 25], [-87.51, 7632, 32], [-84.61, 4651, 14], [-80.19, 4541, 15], [-79.59, 5248, 16], [-79.36, 4178, 13],
           [-78.24, 3423, 12], [-75.34, 10503, 30], [-72.35, 7561, 17], [-69.51, 4135, 17], [-66.3, 3274, 19], [-63, 4493, 18], [-60.21, 9749, 83], [-59.82, 3544, 13],
           [-57.9, 3750, 13], [-57.33, 3805, 12], [-51.15, 3183, 16], [-49.31, 5015, 26], [-47.86, 4323, 21], [-47.76, 3504, 21], [-45.12, 9276, 76], [-42.76, 3193, 12],
           [-40.88, 8161, 24], [-40.5, 3353, 16], [-35.95, 3250, 9], [-34.14, 4515, 23], [-32.77, 4695, 19], [-29.99, 8762, 52], [-25.91, 3596, 10], [-21.79, 2111, 13],
           [-20.76, 2662, 26], [-19, 2891, 16], [-17.57, 2764, 11], [-14.81, 4670, 31], [-10.76, 2031, 10], [-8.83, 1688, 4], [-5.65, 1824, 8], [-3.9, 1878, 7],
           [-2.47, 1926, 10], [-1.77, 1822, 13], [0.33, 2499, 10], [4.15, 2196, 12], [4.83, 2651, 18], [7.41, 1991, 12], [9.51, 1975, 10], [11.24, 2221, 12],
           [13.19, 2450, 14], [19.22, 2820, 15], [24.18, 3184, 16], [24.66, 3556, 23], [26.38, 3711, 13], [27.47, 2841, 6], [27.79, 3804, 15], [28.29, 2732, 4],
           [28.44, 3309, 14], [29.53, 3194, 10], [36.88, 8311, 18], [37.1, 3834, 18], [37.24, 3326, 4], [38.05, 3441, 16], [39.33, 3675, 18], [39.82, 3789, 16],
           [43.47, 2886, 21], [44.72, 3361, 20], [46.36, 9218, 32], [46.77, 3262, 14], [47.6, 3258, 9], [48.68, 3316, 20], [49.25, 3838, 18], [52.37, 3544, 22],
           [53.67, 5072, 28], [54.48, 3768, 16], [55.03, 3466, 17], [58.62, 3028, 7], [58.67, 4089, 10], [63.81, 3035, 18], [69.55, 7604, 19], [69.63, 4133, 16],
           [69.72, 4431, 22], [70.13, 4219, 14], [73.87, 4594, 26], [80.66, 4045, 18], [84.78, 3887, 36], [84.88, 4416, 16], [85.28, 4114, 11], [85.81, 3298, 12],
           [89.1, 8918, 26], [91.72, 10723, 23], [95.81, 4299, 15], [99.93, 4007, 20]]
reproduce:
  command: null
  files:
    - path: findings/code/fifty-four-eclipsing-cataclysmic-variables/gaia_folded.csv
      label: "The Gaia measurements in the chart"
    - path: findings/code/fifty-four-eclipsing-cataclysmic-variables/fifty_four_pairs.csv
      label: "Position, orbit, clock, eclipse length and evidence for all 54 stars"
  data_inputs: "Gaia DR4 epoch photometry, ZTF light curves from IRSA, TESS full frame images from MAST"
credit:
  observed_by: "ESA Gaia / DPAC, Zwicky Transient Facility, NASA TESS"
  measured_by: "Alex Andru"
  found_by: "Alex Andru"
data:
  survey: "Gaia, ZTF, TESS"
  release: "Gaia DR4 epoch photometry, public ZTF light curves, TESS full frame images"
  usage_rules: "Public data with credit"
known_check:
  date: "2026-12-31"
  sources:
    - "VSX: all 54 are listed as variable, none with a period or an eclipse"
    - "Gaia DR4: no eclipsing binary solution for these periods. For ZTF18abuvmkw an automatic frequency is about twice the orbital one"
    - "ALeRCE: the automatic period of Gaia DR3 3342557065460112512 is about half the orbit"
    - "Dağ et al. 2026 (arXiv 2603.03539), full catalogue: has the orbit of 2MASS J19250385+3623008, none of the other 53"
    - "Kepler et al. 2026 (arXiv 2607.08727): I couldn't get the full table. It uses the 20 and 120 second TESS data, which only 2MASS J19250385+3623008 has"
    - "SkyDex, VSNET mailing lists, SIMBAD, VizieR, NASA ADS, arXiv, Zenodo"
  result: "I found no earlier report of the eclipse for any of the 54, and an earlier orbit only for 2MASS J19250385+3623008 (Dağ et al. 2026)."
reported_to: "not yet"
---

## Plain-language summary

I found the orbits of 54 pairs of stars where one star passes in front of the other every 1.5 to 8.6 hours. In almost all of them a white dwarf is pulling gas from a small companion star.

## Introduction

All 54 were already known as variable stars, almost all as cataclysmic variables. What I couldn't find anywhere is that they eclipse. I also found no orbit for them, except for one: 2MASS J19250385+3623008 is in the TESS catalogue of Dağ et al. (2026, arXiv 2603.03539) with the same orbit I get, so the credit for that one is theirs. Eclipses matter because their timing tells you how big and how heavy the two stars are.

## Methods

I found 19 of them in ZTF and 35 in the TESS full frame images, by looking for dips that repeat on a regular clock. Then I checked that the same clock holds in the rest of the TESS data and in Gaia, which passed over most of these stars about 100 times between 2014 and 2020.

## Results

TESS sees the dip in all 54, and in 51 of them in at least two different months.

Gaia looked at 46 of them while they were deep in an eclipse, 251 times in total. In 219 of those the star was at least 15% fainter than in the passes around it. These stars flicker a lot, so I did the same count at other points of the orbit and there it's 23%.

The chart shows one of them. Position, orbit and clock of each star are in the attached list.

## Discussion

The middle of the eclipse is good to about 2 minutes, and to about 5 for four stars marked in the list. The eclipse lengths are rough because they change when a star gets brighter or fainter. Gaia23agm is the weakest case, there I only have TESS.

I left out stars that VSX already lists as eclipsing, and a few where I'm not sure of the exact period yet.

Three of them have orbits between 2 and 3 hours, where few of these pairs are known. The brightest ones are within reach of an amateur telescope - if you film one of these eclipses, please let me know!

AI was used as part of this project.
