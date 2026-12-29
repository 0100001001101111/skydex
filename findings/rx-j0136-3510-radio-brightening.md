---
id: rx-j0136-3510-radio-brightening
name: "RX J0136.9−3510"
short_description: "A feeding giant black hole, faint in radio in the 1990s, now shines more than 30 times brighter."
claim: "The narrow-line Seyfert 1 galaxy RX J0136.9-3510 (z = 0.289) was not detected at 1.4 GHz by NVSS in 1993-1996 (0.5 ± 0.45 mJy/beam) and is a 59.7 mJy/beam source at 1.37 GHz in RACS-mid (2020-2022), a rise of more than 32 times (3 sigma). VLASS and two other RACS surveys confirm the present emission. We found no earlier report of this brightening."
claim_type: new discovery
status: candidate
kind: radio-brightening-candidate
uat:
  - Active galactic nuclei
  - Extragalactic radio sources
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 24.22693
  dec_deg: -35.16436
  epoch_mjd: null
identifiers:
  - "RX J0136.9-3510"
  - "2MASSi J0136544-350952"
  - "WISEA J013654.45-350952.2"
  - "VLASS1QLCIR J013654.46-350951.6"
  - "RACS-DR1 J013654.3-350951"
summary_rows:
  - label: "1990s, 1.4 GHz"
    value: "0.5 ± 0.45 mJy/beam"
    dim: "NVSS map, 1993-1996, not detected; ceiling 1.85 mJy/beam (3 sigma)"
  - label: "1997-2003, 0.843 GHz"
    value: "2.9 ± 1.5 mJy/beam"
    dim: "SUMSS map, not detected"
  - label: "2019, 3 GHz"
    value: "50.0 ± 0.3 mJy"
    dim: "VLASS epoch 1.2 quick look, catalogue error; absolute scale uncertain by about 10%"
  - label: "March 2020, 0.8875 GHz"
    value: "51.1 ± 0.2 mJy/beam"
    dim: "RACS-low catalogue, peak"
  - label: "2020-2022, 1.3675 GHz"
    value: "59.7 mJy/beam"
    dim: "RACS-mid catalogue, peak"
  - label: "2021-2022, 1.6555 GHz"
    value: "48.8 mJy/beam"
    dim: "RACS-high catalogue, peak"
  - label: "Low frequency, 0.2 GHz"
    value: "5.4 mJy/beam"
    dim: "GLEAM-X DR2 wide band, observed 2018-2020"
  - label: "Radio loudness, 5 GHz over B band"
    value: "below 6, then about 80 to 190"
    dim: "Extrapolated from 1.4 GHz with spectral index 0 to -0.7; B = 17.79"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy per beam)"
    y_ref: 0
    series:
      - label: "1990s to 2003, not detected (NVSS, SUMSS map values)"
        points: [[0.843, 2.9, 1.5], [1.4, 0.5, 0.45]]
      - label: "2018 to 2022 (GLEAM-X, RACS, VLASS catalogue peaks)"
        points: [[0.2, 5.416], [0.8875, 51.097, 0.229], [1.3675, 59.7], [1.6555, 48.8], [3.0, 40.244, 0.152]]
reproduce:
  command: "python findings/code/rx-j0136-3510-radio-brightening/check_radio.py"
  files:
    - path: findings/code/rx-j0136-3510-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, SUMSS, RACS-low and RACS-mid maps
    - path: findings/code/rx-j0136-3510-radio-brightening/map_values.csv
      label: Values measured in the four maps
  repo: null
  data_inputs: "NVSS, SUMSS, RACS-low and RACS-mid HiPS maps (CDS); VLASS, RACS and GLEAM-X catalogues (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), Molonglo Observatory (SUMSS), CSIRO ASKAP (RACS), MWA (GLEAM-X)"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, SUMSS, RACS, VLASS, GLEAM-X"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look, GLEAM-X DR2"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-28"
  sources: ["SciX/ADS full text and object index", "OpenAlex full text", "Klare et al. 2026 (arXiv:2608.15711)", "Chen et al. 2018, 2020, 2022 (southern narrow-line Seyfert 1 galaxies)", "Shao et al. 2025", "Nyland et al. 2020", "Kunert-Bajraszewska et al. 2025", "Gordon et al. 2023 (VLASS)", "Milliquas v8", "Skydex"]
  result: "The galaxy is well known in X-rays, and its present radio emission is listed in VLASS, RACS and Milliquas. The papers since 2017 that these searches returned for it are X-ray studies, and none of the sources describes a radio brightening. SIMBAD and NED could not be queried directly that day."
reported_to: "not yet"
---

## Plain-language summary

In this galaxy, whose light took 3.4 billion years to reach us, a black hole of about 80 million Suns is swallowing gas very fast. Radio telescopes saw nothing there in the 1990s; today it is a bright radio source, perhaps because it has launched a jet of matter.

## Introduction

Most black holes that feed this fast are weak in radio. A few galaxies have changed from radio-quiet to radio-loud within decades, and they may show jets just after launch. RX J0136.9-3510 is an extreme case of fast feeding: Jin et al. (2009) estimated 2.7 times the Eddington limit.

## Methods

We compared the SUMSS maps (1997-2003) with the RACS-low maps (2019-2020) over the sky south of declination -30°, at nearly the same frequency, and kept sources that rose at least three times and that RACS-mid also shows. The search returned 29 sources, among them Supernova 1987A, which was not given as an input. We then took catalogue values for this source and measured its position in the NVSS map, which has the same band as RACS-mid.

## Results

| Survey | Years | Frequency (GHz) | Brightness (mJy/beam) |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 0.5 ± 0.45 |
| SUMSS | 1997-2003 | 0.843 | 2.9 ± 1.5 |
| VLASS 1.2 | 2019 | 3.0 | 40.2 ± 0.2 |
| RACS-low | 2020 | 0.8875 | 51.1 ± 0.2 |
| RACS-mid | 2020-2022 | 1.3675 | 59.7 |
| RACS-high | 2021-2022 | 1.6555 | 48.8 |

The errors are the catalogue's and leave out the calibration of each survey, about 10%. The radio source lies 0.6" from the galaxy's nucleus in Gaia. The 1.4 GHz ceiling of the 1990s corresponds to a radio-quiet galaxy (radio loudness below 6), and the present brightness to a radio-loud one (about 80 to 190). At 0.2 GHz the source is much fainter, 5.4 mJy/beam, so its spectrum rises steeply up to about 1 GHz, as in compact, young or flaring jets.

## Discussion

The data do not show when the source brightened, only that it happened between the 1990s and 2019. A newly launched jet is one explanation; a flare of an older jet that points toward us is another, and these data cannot separate them. The recent surveys were not simultaneous, so the shape of the spectrum is approximate. Radio monitoring and very-long-baseline images, which would measure the size of the source, can decide.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
