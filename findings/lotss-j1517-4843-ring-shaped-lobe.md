---
id: lotss-j1517-4843-ring-shaped-lobe
name: "J1517+4843: a lobe shaped like a smoke ring"
short_description: "One lobe of a known giant radio galaxy is a ring with a dark middle, like a smoke ring"
claim: "One lobe of the catalogued giant radio galaxy J151636.67+484114.1 (Oei et al. 2023, z = 0.0731) is an elliptical ring 3.4 by 2.4 arcmin across (about 280 by 200 kpc) at 144 MHz. The rim is brighter than the center in each of three separate LOFAR observations, at 5.3, 7.4 and 5.8 sigma. A vortex ring made by a rising bubble is a candidate explanation."
claim_type: morphology candidate
kind: radio-galaxy-lobe
uat:
  - Radio lobes
  - Giant radio galaxies
  - Radio continuum emission
moving: false
discoverer: "Nicolas Primeau (@NicolasPrimeau)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 420
  survey: auto
  blink_surveys: [ps1, dss2]
  crosshair: false
coords:
  ra_deg: 229.2550
  dec_deg: 48.7167
  epoch_mjd: null
identifiers:
  - LOFAR J1517+4843
  - SDSS J151636.67+484114.1 (host)
  - 2MASX J15163668+4841140 (host)
summary_rows:
  - label: Ring
    value: "3.4 × 2.4 arcmin"
    dim: "about 280 × 200 kpc at the distance of the host"
  - label: Rim minus center
    value: "310 ± 58, 340 ± 46, 265 ± 46 µJy/beam"
    dim: "February 2015, October 2015, March 2016; at most 1 of 400 shifted copies does as well"
  - label: Radio light
    value: "34 ± 2 mJy at 144 MHz"
    dim: "133 ± 17 mJy at 54 MHz; spectral index about -1.4"
  - label: Host galaxy
    value: "z = 0.0731"
    dim: "SDSS; 4.4 arcmin from the ring, about 370 kpc"
  - label: Whole radio galaxy
    value: "22.4 arcmin"
    dim: "Oei et al. (2023), who found it first; about 1.9 Mpc"
reproduce:
  command: python3 findings/code/lotss-j1517-4843-ring-shaped-lobe/verify.py
  files:
    - path: findings/code/lotss-j1517-4843-ring-shaped-lobe/profile.csv
      label: The numbers in the chart
    - path: findings/code/lotss-j1517-4843-ring-shaped-lobe/verify.py
      label: Recomputes every quoted number (standard library only)
    - path: findings/code/lotss-j1517-4843-ring-shaped-lobe/remeasure.py
      label: Fetches the three public observations and repeats the measurement
    - path: findings/code/lotss-j1517-4843-ring-shaped-lobe/observations.csv
      label: Center and rim in each observation, with 400 shifted copies
    - path: findings/code/lotss-j1517-4843-ring-shaped-lobe/flux.csv
      label: Radio light of the ring in four surveys
  data_inputs: "LoTSS DR3 single-pointing images P227+50, P229+48 and P231+50 and the 20 arcsec mosaic; LoLSS DR1; RACS-mid; NVSS; SDSS"
credit:
  observed_by: "LOFAR Surveys collaboration (LoTSS DR3, Shimwell et al. 2026; LoLSS DR1, de Gasperin et al. 2023), ASKAP (RACS), VLA (NVSS), SDSS"
  measured_by: "Nicolas Primeau with Claude"
  found_by: "Nicolas Primeau (@NicolasPrimeau), with Claude. The giant radio galaxy: Oei et al. (2023)"
data:
  survey: "LoTSS"
  release: "DR3"
  usage_rules: "Public data. LoTSS DR3 images are CC BY-SA, so none is attached here. Browse them at lofar-surveys.org/dr3_release.html"
known_check:
  date: "2026-12-31"
  sources:
    - "Giant radio galaxies: Oei et al. (2023), Mostert et al. (2024), Manik et al. (2026), Andernach and Brüggen (2025), Dabhade et al. (2020, 2025), Kuźmicz et al. (2018), Proctor (2016)"
    - "Rings: de Gasperin et al. (2026), Gupta et al. (2025)"
    - "Shapes of radio galaxies: Horton et al. (2025), Lao et al. (2025), Bera et al. (2025), Alam et al. (2025), Proctor (2011)"
    - "Clusters: Stuardi et al. (2026), Hoang et al. (2022), Botteon et al. (2022)"
    - "SIMBAD and NED within 3 arcmin"
    - "Every position in 3,891 Skydex entries and their tables; Zenodo and arXiv searches"
    - "Not checked: the table of Lao et al. (2026)"
  result: "The giant radio galaxy is known. No description of the ring was found. The Peyton Survey (Skydex, 2026-12-26) has the same patch in its working table, marked as part of the known giant."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lotss-j1517-4843-ring-shaped-lobe/profile.csv", "x": "radius_in_rim_radii", "y": ["feb_2015", "oct_2015", "mar_2016"], "err": "err_feb_2015"}
    mode: "scatter"
    x_label: "Distance from the middle (1 = rim)"
    y_label: "Radio brightness at 144 MHz (µJy per beam)"
    highlight_x: [0.84, 1.16]
    series:
      - label: "February 2015"
        style: points
        points:
          [[0.1, 12, 119], [0.3, 26, 101], [0.5, 186, 82], [0.7, 375, 83], [0.9, 426, 64], [1.1, 362, 58], [1.3, 298, 67], [1.5, 196, 71],
           [1.7, 107, 59], [1.9, 39, 41], [2.1, 72, 50]]
      - label: "October 2015"
        style: points
        points:
          [[0.1, -30], [0.3, 23], [0.5, 152], [0.7, 333], [0.9, 459], [1.1, 334], [1.3, 244], [1.5, 159],
           [1.7, 110], [1.9, 57], [2.1, 30]]
      - label: "March 2016"
        style: points
        points:
          [[0.1, -28], [0.3, 103], [0.5, 169], [0.7, 385], [0.9, 414], [1.1, 335], [1.3, 250], [1.5, 149],
           [1.7, 114], [1.9, 92], [2.1, 39]]
---

## Plain-language summary
A black hole in a galaxy a billion light-years away once blew two huge clouds of radio light, and one of them now looks like a smoke ring. Smoke rings form when a puff rises and curls into itself, and old clouds around galaxies may do the same.

## Introduction
When the jets of a radio galaxy fade, its lobes can rise through the surrounding gas like bubbles, and models turn such bubbles into vortex rings. Condon et al. (2021, arXiv:2106.05340) read an elliptical ring in a lobe of IC 4296 that way, but clear examples are few.

## Methods
We found the ring by eye while going through faint shapes in the LoTSS DR3 maps. We fixed its ellipse on the combined map, then measured rim and center in three separate observations and compared them with 400 copies of the ellipse shifted to other places in each image. The same kind of search picked out four published odd radio circles that we recognized only afterwards.

## Results
All three observations show the same profile: almost no light in the middle, a peak at the rim, and a fainter haze outside (chart). The ring has 34 ± 2 mJy at 144 MHz, and separate LOFAR observations at 54 MHz show its light at 133 ± 17 mJy.

| Observation | Center (µJy/beam) | Rim (µJy/beam) | Rim minus center |
|---|---|---|---|
| 24 February 2015 | 84 | 394 | 310 ± 58 |
| 28 October 2015 | 62 | 402 | 340 ± 46 |
| 3 March 2016 | 103 | 368 | 265 ± 46 |

## Discussion
The three observations went into the map on which we chose the ellipse, so the choice is not independent of them, though the agreement between them is. All detections come from LOFAR: NVSS and RACS-mid are too shallow, and the 54 MHz map is too noisy to show the dark middle. Totals of such wide glows are uncertain, because LOFAR's 6 arcsec maps give two to three times more light than the 20 arcsec maps used here. A chance hole in an uneven lobe is not excluded, nor is an odd radio circle around a distant galaxy: the faint infrared source WISEA J151700.70+484252.9 lies 9 arcsec from the middle. A deep image near 400 MHz with a map of the polarization would test for a vortex ring.
