---
id: lotss-dr3-eleven-diffuse-glows
name: "LOFAR J0711+5010 (NGC 2340)"
batch_count: 11
short_description: "A sail of radio light beside the galaxy NGC 2340, and ten more faint glows in LOFAR's radio sky"
claim: "Eleven faint, extended radio sources in LoTSS DR3 at 144 MHz whose glow or shape we could not find described before. Each is seen in at least two separate LOFAR observations (lowest single detection 4.8 sigma). The lead is a curved ridge with diffuse emission behind it, 16 arcmin across, beside NGC 2340 (z = 0.0198), the brightest galaxy of an X-ray group. All are candidates."
claim_type: new discovery
status: candidate
kind: diffuse-radio-sources
uat:
  - Radio lobes
  - Radio galaxies
  - Galaxy groups
  - Radio continuum emission
moving: false
discoverer: "Nicolas Primeau (@NicolasPrimeau)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 900
  survey: auto
  blink_surveys: [ps1, dss2]
  crosshair: false
coords:
  ra_deg: 107.8204
  dec_deg: 50.1681
  epoch_mjd: null
identifiers:
  - LOFAR J0711+5010
  - NGC 2340
  - NVSS J114516+030844
  - NVSS J122650+803008
  - 2MASX J10443576+1117458
summary_rows:
  - label: Lead object
    value: "16 arcmin · 465 ± 12 mJy at 144 MHz"
    dim: "beside NGC 2340 at z = 0.0198; about 390 kpc if it belongs to that group"
  - label: Sample
    value: "2 wide glows · 5 round glows · 2 odd shapes · 2 lobes"
    dim: "29 separate LOFAR observations in all, 2 to 4 for each glow"
  - label: Seen by other surveys
    value: "4 of 11"
    dim: "J1145+0308 and J2151+0726 with ASKAP; J1315+5208 with LOFAR at 54 MHz; J0726+2825 weakly with ASKAP"
  - label: Distances
    value: "5 measured · 3 estimated · 3 unknown"
    dim: "redshifts of the likely host galaxies"
  - label: Left out
    value: "24 more shapes"
    dim: "others had described them first, among them 9 in the Peyton Survey's Skydex entries"
reproduce:
  command: python3 findings/code/lotss-dr3-eleven-diffuse-glows/verify.py
  files:
    - path: findings/code/lotss-dr3-eleven-diffuse-glows/two_observations.csv
      label: The numbers in the chart
    - path: findings/code/lotss-dr3-eleven-diffuse-glows/catalog.csv
      label: "All 11: position, size, likely host, radio light, other surveys and what was listed before"
    - path: findings/code/lotss-dr3-eleven-diffuse-glows/observations.csv
      label: Every glow measured in every separate observation
    - path: findings/code/lotss-dr3-eleven-diffuse-glows/remeasure.py
      label: Fetches the public observations and repeats the measurements
    - path: findings/code/lotss-dr3-eleven-diffuse-glows/verify.py
      label: Recomputes the quoted numbers (standard library only)
  data_inputs: "LoTSS DR3 20 arcsec mosaics and single-pointing images; LoLSS DR1; RACS-low and RACS-mid; NVSS; redshifts from NED, SIMBAD and the Legacy Surveys DR9"
credit:
  observed_by: "LOFAR Surveys collaboration (LoTSS DR3, Shimwell et al. 2026; LoLSS DR1, de Gasperin et al. 2023), ASKAP (RACS), VLA (NVSS), DESI Legacy Surveys, SDSS, LAMOST"
  measured_by: "Nicolas Primeau with Claude"
  found_by: "Nicolas Primeau (@NicolasPrimeau), with Claude"
data:
  survey: "LoTSS"
  release: "DR3"
  usage_rules: "Public data. LoTSS DR3 images are CC BY-SA, so none is attached here. Browse them at lofar-surveys.org/dr3_release.html"
known_check:
  date: "2026-12-31"
  sources:
    - "Giant radio galaxies: Oei et al. (2023), Mostert et al. (2024), Manik et al. (2026), Andernach and Brüggen (2025), Dabhade et al. (2020, 2025), Kuźmicz et al. (2018), Proctor (2016)"
    - "Shapes and rings: Horton et al. (2025), Lao et al. (2025), Bera et al. (2025), Alam et al. (2025), Sasmal et al. (2022), Proctor (2011), de Gasperin et al. (2026), Gupta et al. (2025)"
    - "Clusters: Stuardi et al. (2026) cluster table, Hoang et al. (2022), Botteon et al. (2022)"
    - "SIMBAD and NED within 3 arcmin, and the LoTSS DR3 source list"
    - "Every position in 3,891 Skydex entries and their tables; Zenodo and arXiv searches"
    - "Not checked: the table of Lao et al. (2026)"
  result: "No earlier description of these glows or shapes was found. Several galaxies and parts are catalogued, and the catalog says so for each. The Peyton Survey lists the patch at NGC 2340 in a working table without describing it."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lotss-dr3-eleven-diffuse-glows/two_observations.csv", "x": "first_mJy", "y": ["second_mJy"], "line": ["same_light"], "err": "second_err_mJy", "log": "xy"}
    mode: "scatter"
    x_label: "First observation (mJy)"
    y_label: "Second observation (mJy)"
    x_log: true
    y_log: true
    series:
      - label: "Second observation"
        style: points
        points:
          [[382.3, 471.1, 14.2], [31.5, 23.3, 2.8], [38, 43.2, 2.4], [39.5, 27.7, 1.9], [19, 27, 3.4], [27.2, 23.4, 1.5], [51, 37.2, 5.4], [208.6, 175.4, 11.5],
           [54.1, 43.5, 3.3], [33.8, 29.8, 6.1], [398.6, 359.4, 5.2]]
      - label: "Same light in both"
        style: line
        points:
          [[19, 19], [398.6, 398.6]]
---

## Plain-language summary
We looked through thousands of faint shapes on LOFAR's new radio map of the northern sky and found eleven that no one seems to have described. The lead looks like a sail full of wind beside the galaxy NGC 2340, and most of the others are probably old clouds left by black holes that have gone quiet.

## Introduction
When the jets of a galaxy stop, their light fades first at high frequencies, so LOFAR sees old lobes that other telescopes miss. Round glows around massive galaxies may be related to odd radio circles (Gupta et al. 2025, who call them GLAREs).

## Methods
We searched the LoTSS DR3 20 arcsec maps for faint patches and sorted about 6,300 of them by eye. We then measured each find in every separate LOFAR observation with public data and compared it with up to 200 circles at random places. Only finds shown in at least two observations are listed.

## Results
All 11 glows appear in every separate observation we could measure, 29 in all, at 4.8 sigma or more (chart). The likely hosts put most of them at 300 to 1,400 kpc across. The box-shaped J1145+0308 fills 87% of its tightest rectangle, while the best of 100 planted ovals reaches 81%.

| Glow | Size (arcmin) | 144 MHz (mJy) | Likely host |
|---|---|---|---|
| J0711+5010 | 16.1 | 465 ± 12 | NGC 2340, z = 0.0198 |
| J1314+7015 | 5.8 | 35 ± 2 | z about 0.27, from colors |
| J1226+8030 | 5.5 | 41 ± 2 | z about 0.23, from colors |
| J1145+0308 | 2.7 | 53 ± 3 | z = 0.1063 |
| J2151+0726 | 7.0 | 270 ± 4 | z = 0.0971 |

The other six are in the attached catalog.

## Discussion
Hosts are likely, not proven, and three glows have none with a known distance. The separate observations agree on what is there but not closely on how bright it is: J2151+0726 varies from 181 to 399 mJy, probably because the masking of its bright parts differs. The errors above cover noise only, and LOFAR's 6 arcsec maps give two to three times more light for some of these glows. We chose the finds on maps made from the same observations, so these tests show that the light is real, not that the shapes are rare. Deep images near 400 MHz and spectra of the hosts would settle what they are.
