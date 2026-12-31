---
id: eleven-eclipsing-white-dwarf-candidates
name: Eleven eclipsing white dwarf candidates
batch_count: 11
short_description: "Eleven faint white dwarf candidates that go dark for minutes at a time, once every 2 to 5 hours"
claim: "I find eclipses in eleven faint white dwarf candidates, with orbits between 2.4 and 5.1 hours. TESS sees the dip in all eleven, and in six of them camera images taken during the eclipse show the star gone or nearly gone. There are no spectra from the ground yet."
claim_type: candidate
kind: eclipsing white dwarf binary
uat:
  - Eclipsing binary stars
  - White dwarf stars
  - Close binary stars
moving: false
discoverer: "Alex Andru (@QuantGeekDev)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
coords:
  ra_deg: 167.94002
  dec_deg: -75.43544
identifiers:
  - "Gaia DR4 5225520029954800640"
  - "Gaia DR4 5805710085180602624"
  - "Gaia DR4 5370239129092463744"
  - "Gaia DR4 5458407862710444544"
  - "Gaia DR4 6396728199636391680"
  - "Gaia DR4 5224315411888897152"
  - "Gaia DR4 2892236410260575616"
  - "Gaia DR4 5794168034886614016"
  - "Gaia DR4 5473331602753702016"
  - "Gaia DR4 5243641768284604032"
  - "Gaia DR4 6851573894937734144"
summary_rows:
  - label: star in the picture and the chart
    value: "Gaia DR4 5225520029954800640"
    dim: "gone for 7 frames in a row on 14 December 2022"
  - label: orbits
    value: "2.40 to 5.12 h"
    dim: "clock, position and evidence for each star in eleven_stars.csv"
  - label: eclipses
    value: "5 to 14 min"
    dim: "in ten stars deep, in one partial"
viewer_data:
  plot:
    made_from: {"file": "findings/code/eleven-eclipsing-white-dwarf-candidates/film_5225520029954800640.csv", "x": "minutes_from_mid_eclipse", "y": ["share_of_normal_light"], "err": "error"}
    mode: "scatter"
    x_label: "Minutes from the middle of the eclipse"
    y_label: "Brightness (1 = normal)"
    series:
      - label: "Gaia DR4 5225520029954800640, Dark Energy Camera, 14 December 2022"
        style: points
        points:
          [[-4.7, 0.46, 0.022], [-3.54, 0.008, 0.02], [-2.38, 0.001, 0.022], [-1.23, 0.049, 0.021], [-0.07, 0.019, 0.02], [1.07, 0.028, 0.021], [2.23, 0.014, 0.02], [3.39, -0.011, 0.021],
           [4.55, 0.36, 0.02], [6.87, 0.962, 0.02], [9.16, 0.995, 0.021], [11.47, 0.99, 0.019], [13.77, 0.96, 0.02], [16.03, 1, 0.02], [18.49, 0.986, 0.018], [20.79, 0.992, 0.017],
           [23.09, 1, 0.018], [25.4, 0.981, 0.017], [27.69, 1.004, 0.017], [30, 1.012, 0.017], [32.3, 1.008, 0.017], [34.61, 1.022, 0.018], [36.91, 0.967, 0.017], [39.2, 1.011, 0.017]]
reproduce:
  command: null
  files:
    - path: findings/code/eleven-eclipsing-white-dwarf-candidates/film_5225520029954800640.csv
      label: "The camera frames in the chart"
    - path: findings/code/eleven-eclipsing-white-dwarf-candidates/eleven_stars.csv
      label: "Position, orbit, clock, eclipse length and evidence for all eleven stars"
    - path: findings/code/eleven-eclipsing-white-dwarf-candidates/camera_frames.csv
      label: "All Dark Energy Camera frames I measured, in and out of eclipse"
    - path: findings/code/eleven-eclipsing-white-dwarf-candidates/tess_folded.csv
      label: "TESS light around the eclipse for all eleven stars, in 2 minute steps"
  data_inputs: "Gaia DR4 epoch photometry, TESS full frame images from MAST, Dark Energy Camera images from the NOIRLab archive, ZTF and SkyMapper images"
credit:
  observed_by: "ESA Gaia / DPAC, NASA TESS, Dark Energy Camera (NOIRLab), Zwicky Transient Facility, SkyMapper"
  measured_by: "Alex Andru"
  found_by: "Alex Andru"
data:
  survey: "Gaia, TESS, DECam, ZTF, SkyMapper"
  release: "Gaia DR4 epoch photometry, TESS full frame images, public DECam, ZTF and SkyMapper images"
  usage_rules: "Public data with credit"
known_check:
  date: "2026-12-31"
  sources:
    - "Gaia DR4: lists a matching frequency for most of them as an automatic number, none as an eclipsing binary"
    - "Gentile Fusillo et al. 2021: all eleven are in its white dwarf catalogue"
    - "Vincent et al. 2024: 5805710085180602624 is classified DA from its Gaia spectrum"
    - "Culpan et al. 2022: 5243641768284604032 is a hot subdwarf candidate"
    - "GFCAT: 6396728199636391680 is a known ultraviolet variable"
    - "SkyDex: 5224315411888897152 and 5243641768284604032 are in gaia-compact-star-dimming by Xinghang Yu, without a period"
    - "VSX, SIMBAD, NASA ADS, arXiv, Zenodo"
  result: "I found no earlier report of eclipses with a period for any of the eleven."
reported_to: "not yet"
---

## Plain-language summary

I found eleven faint white dwarf candidates that go dark for 5 to 14 minutes, once every 2 to 5 hours. Something small and dim passes in front of each of them. It's probably a small red dwarf, but I can't tell yet.

## Introduction

A white dwarf is about as big as the Earth, so even a very small companion can hide it completely. That makes these pairs a good way to measure sizes and masses.

## Methods

I searched the Gaia DR4 measurements of 353,711 white dwarf candidates for stars that fade or go missing on a regular clock. Then I checked every clock in TESS and looked for camera images that happened to be taken during an eclipse.

## Results

TESS sees the dip in all eleven. For six of them there are Dark Energy Camera or ZTF images from inside the eclipse, and the star is gone or nearly gone. The best case is the one in the chart, where the Dark Energy Camera took a frame about every 70 seconds and the star is missing in seven in a row.

| Gaia DR4 | G | Orbit (h) | Eclipse (about, min) |
|---|---|---|---|
| 5225520029954800640 | 19.7 | 4.511306 | 9 |
| 5805710085180602624 | 18.8 | 2.952141 | 7 |
| 5370239129092463744 | 18.7 | 3.982979 | 5 |
| 5458407862710444544 | 18.8 | 5.124090 | 10 |
| 6396728199636391680 | 20.1 | 2.502902 | 9 |
| 5224315411888897152 | 20.1 | 2.863883 | 6 |
| 2892236410260575616 | 20.4 | 3.306361 | 11 |
| 5794168034886614016 | 20.3 | 2.403148 | 7 |
| 5473331602753702016 | 20.2 | 5.075823 | 14 |
| 5243641768284604032 | 19.4 | 3.479015 | 11 |
| 6851573894937734144 | 20.0 | 2.669643 | 7 |

## Discussion

Three of them (5805710085180602624, 5370239129092463744 and 5243641768284604032) only have TESS and Gaia, and TESS pixels are large. 5243641768284604032 dims only partly and may be a hot subdwarf instead of a white dwarf. 6851573894937734144 is weak in TESS, there the camera images are the main evidence.

Xinghang Yu listed two of these stars before me as stars that dim, without a period: 5224315411888897152 and 5243641768284604032.

What passes in front of them is still open. Spectra over one orbit would tell - if you can take them, please get in touch!

AI was used as part of this project.
