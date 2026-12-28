---
id: at-2023ljj-supernova-from-first-light
name: "AT 2023ljj (ASASSN-23eu): a supernova, probably Type Ia, that TESS was watching when its light began"
short_description: "TESS and ATLAS independently detected supernova AT 2023ljj, probably Type Ia; TESS was watching when its light began"
claim: "TESS was watching when the light of the known supernova AT 2023ljj (ASASSN-23eu) began, about 12 June 2023 (± 1.2 days, if it rose like others of its kind); from 15 June on, seven days before its discovery, it stands out without any model. ATLAS independently detected it from 18 June to mid-September. Its light curves fit a Type Ia far better than any of 66 core-collapse templates, so it is probably one, but we found no spectrum."
claim_type: characterization
kind: supernova, probably Type Ia
uat:
  - Type Ia supernovae
  - Supernovae
  - Light curves
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/at-2023ljj-supernova-from-first-light/light-curve.webp"
  figure_caption: "Top: all light of AT 2023ljj in TESS (half-day means) and ATLAS (nightly means), with a normal Type Ia template fitted to each colour. The TESS points from 1 July on are shifted to join the earlier ones: their zero level is uncertain by a fifth of the peak. 11 to 15 July is left out (stray light). Bottom: the start in TESS, with a smooth rise from 12 June fitted to these points; it stays below 1% of the peak until 13 June. Orange: the likely time of first light. Bars: 1 standard error."
coords:
  ra_deg: 302.81553
  dec_deg: -80.95707
  epoch_mjd: null
identifiers:
  - "AT 2023ljj"
  - "ASASSN-23eu"
summary_rows:
  - label: First light
    value: "12 June 2023, ± 1.2 days (TESS)"
    dim: "Assumes a rise as steep as in other Type Ia supernovae"
  - label: Clearly seen
    value: "from 15 June on (TESS)"
    dim: "Seven days before the discovery by ASAS-SN on 22 June"
  - label: Peak
    value: "27 June, TESS magnitude 16.1"
    dim: "Absolute magnitude about -19"
  - label: Type
    value: "probably Ia, by its light curve"
    dim: "No spectrum found; normal and 1991T-like kinds fit equally well"
  - label: Early bump
    value: "none"
    dim: "One of 1 to 3 days and 7% of the peak would have been found nine times in ten"
  - label: Host galaxy
    value: "ESO 025-G017, redshift 0.0186"
    dim: "260 to 295 million light-years"
reproduce:
  command: "python3 findings/code/at-2023ljj-supernova-from-first-light/verify.py"
  files:
    - path: findings/code/at-2023ljj-supernova-from-first-light/README.md
      label: "What each file is, and the limits of the data"
    - path: findings/code/at-2023ljj-supernova-from-first-light/tess_halfday.csv
      label: "TESS light curve from before first light to the peak, half-day steps"
    - path: findings/code/at-2023ljj-supernova-from-first-light/tess_2hour.csv
      label: "The same in two-hour steps"
    - path: findings/code/at-2023ljj-supernova-from-first-light/tess_sector67.csv
      label: "TESS light curve of the fading, half-day steps"
    - path: findings/code/at-2023ljj-supernova-from-first-light/atlas_nights.csv
      label: "ATLAS brightness, nightly means"
    - path: findings/code/at-2023ljj-supernova-from-first-light/atlas_exposures.csv
      label: "ATLAS brightness, single exposures"
    - path: findings/code/at-2023ljj-supernova-from-first-light/empty_places.csv
      label: "The same TESS measurement at 181 empty places"
    - path: findings/code/at-2023ljj-supernova-from-first-light/bump_test.csv
      label: "How often planted early bumps were found"
    - path: findings/code/at-2023ljj-supernova-from-first-light/template_fits.csv
      label: "Fits of 69 supernova templates"
    - path: findings/code/at-2023ljj-supernova-from-first-light/template_curves.csv
      label: "Normal Type Ia curves of the figure"
    - path: findings/code/at-2023ljj-supernova-from-first-light/results.json
      label: "The quoted numbers, and what is not recomputed here"
    - path: findings/code/at-2023ljj-supernova-from-first-light/verify.py
      label: "Recomputes the quoted numbers in a second (standard library)"
    - path: findings/code/at-2023ljj-supernova-from-first-light/extract_tess.py
      label: "From public TESS images to the light curve of the rise"
    - path: findings/code/at-2023ljj-supernova-from-first-light/extract_tess67.py
      label: "The same for the fading"
    - path: findings/code/at-2023ljj-supernova-from-first-light/extract_atlas.py
      label: "From public ATLAS images to the brightness"
    - path: findings/code/at-2023ljj-supernova-from-first-light/first_light.py
      label: "Date of first light and test for a bump"
    - path: findings/code/at-2023ljj-supernova-from-first-light/fit_types.py
      label: "Template fits"
    - path: findings/code/at-2023ljj-supernova-from-first-light/make_figure.py
      label: "Draws the figure"
    - path: findings/code/at-2023ljj-supernova-from-first-light/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 66, 67, 93 and 94 (MAST TESScut); ATLAS images from Chile and South Africa, May to October 2023 (NASA PDS Small Bodies Node); ATLAS-REFCAT2; TESS Input Catalog; supernova templates of the sncosmo library and by P. Nugent"
credit:
  observed_by: "NASA TESS; ATLAS (Rio Hurtado, Chile, and Sutherland, South Africa)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images"
  found_by: "Supernova: ASAS-SN, 22 June 2023. Host redshift: 6dF Galaxy Survey. TESS and ATLAS light curves, first light and type by light curve: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; ATLAS"
  release: "TESS sectors 66, 67, 93 and 94; ATLAS images in the NASA Planetary Data System"
  usage_rules: "Public data. Cite NASA/MIT/TESS and MAST, ATLAS and the NASA PDS Small Bodies Node, ATLAS-REFCAT2 (arXiv:1809.09157), the 6dF Galaxy Survey, and for the templates Hsiao et al. 2007 and Vincenzi et al. 2019"
known_check:
  date: "2026-12-23"
  sources: ["MIT list of TESS transients", "ASAS-SN", "Latest Supernovae (Rochester)", "BLAST", "WISeREP", "ESO archive", "Las Cumbres Observatory archive", "arXiv", "Zenodo", "Skydex"]
  result: "Known: the supernova (ASAS-SN, 22 June 2023), its host and redshift, and that it lay in TESS's view: the MIT list of TESS transients names it for sector 66, unclassified, but offers no light curve of it. We found no earlier type, spectrum, TESS light curve or date of first light. The Rochester list and BLAST give no type; WISeREP has no entry; the ESO and Las Cumbres archives hold no spectrum of it. arXiv titles and abstracts, Zenodo and Crossref do not name it, nor does the text of two papers that could: 307 Type Ia supernovae in TESS (arXiv:2307.11815, ends with sector 50) and the ASAS-SN Type Ia sample of 2014 to 2024 (arXiv:2602.00223, lists only those with a spectrum). Not on Skydex. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD. Not checked: TNS itself (its entry is quoted by the lists above), the SALT archive, ATel, AstroNotes. Full log: findings/code/at-2023ljj-supernova-from-first-light/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/at-2023ljj-supernova-from-first-light/atlas_nights.csv
  plot:
    mode: "timeseries"
    x_label: "Date (MJD)"
    y_label: "Flux (µJy)"
    series:
    - label: "o"
      color: "#1d4ed8"
      style: "points"
      points: [[60067.106, 14.2], [60070.078, 27.2], [60071.358, 12.6], [60073.132, -18.9], [60077.348, -21.8], [60083.377, 13.2], [60106.042, -2.3], [60118.084, 805.2, 0.02], [60125.331, 921.9, 0.03], [60127.059, 946.2, 0.02], [60130.022, 873.5, 0.06], [60131.255, 702.9, 0.09], [60136.025, 520.5, 0.02], [60155.238, 379.7, 0.07], [60157.095, 302.7, 0.08], [60161.199, 255.0, 0.04], [60163.092, 194.5, 0.12], [60166.034, 197.0, 0.1], [60171.916, 82.0], [60175.116, 104.5, 0.27], [60179.129, 113.5, 0.09], [60180.906, 79.4], [60183.876, 83.0, 0.31], [60191.144, 99.4, 0.15], [60203.123, 54.0, 0.25], [60209.033, 147.9], [60215.126, 25.4], [60219.82, 22.8], [60227.1, 6.4]]
    - label: "c"
      color: "#c83232"
      style: "points"
      points: [[60065.411, -14.1], [60085.128, -20.7], [60091.06, -16.4], [60113.363, 262.3, 0.09], [60139.022, 473.2, 0.01], [60141.987, 387.9, 0.02], [60147.997, 279.2, 0.05], [60167.154, 111.6, 0.07], [60179.208, 69.5, 0.19], [60201.877, 32.1, 0.24], [60204.871, 31.3, 0.24], [60221.088, 7.0]]
---

## Plain-language summary

ASAS-SN discovered the supernova AT 2023ljj on 22 June 2023 in the spiral galaxy ESO 025-G017. The space telescope TESS was already watching: its images cover the days around 12 June when the light began, and show the supernova clearly from 15 June on.

## Introduction

The first days of a supernova hold clues to what exploded: a brief extra glow, for example, if the blast hits a companion star. Few are watched that early. In 50 sectors of TESS data, Fausnaugh et al. (2023, arXiv:2307.11815) gathered 307 Type Ia supernovae seen rising, 74 of them with noise below 10% of the peak in half-hour steps. Here it is below 3% in quiet sky. An [MIT list](https://tess.mit.edu/public/tesstransients/lc_bulk/count_transients.txt) already names AT 2023ljj among the transients in TESS's view, without a type.

## Methods

We measured the supernova in TESS images of June and July 2023 and in public ATLAS images from Chile and South Africa. Strong stray light covered 9 to 16 June, just when the rise began, so our errors come from the same measurement at 181 empty places nearby. We compared the light curves with templates of three kinds of Type Ia and of 66 core-collapse supernovae.

## Results

**First light (TESS alone)** came about 12 June, give or take 1.2 days, if the supernova rose as others of its kind do. Stray light causes most of this range. With any steepness allowed, 8 to 12 June is likely. Without any model, it outshines all 181 empty places from 15 June on, seven days before its discovery.

**ATLAS independently** shows nothing on 11 June and the supernova on 18 June. Its brightest night is 2 July, but it has no images from 24 to 29 June, when a Type Ia would peak in orange light. In TESS, the light falls after the peak, then stays level for a week: the shoulder typical of Type Ia in red light.

| Event | Date in 2023 | Brightness |
|---|---|---|
| Not yet seen, ATLAS | 11.0 June | fainter than o = 20.1 |
| First light, TESS | 12.0 June (+0.9, −1.2 days) | |
| Above all empty places, TESS | from 15.0 June | 9% of the peak |
| First detection, ATLAS | 18.4 June | c = 17.85 ± 0.09 |
| Discovery, ASAS-SN | 22.05 June | |
| Peak, TESS | 27.0 June ± 0.4 days | T = 16.1 ± 0.1 |
| Brightest night, ATLAS | 2.1 July | o = 16.46 ± 0.05 |
| Level part, TESS | 15 to 22 July | roughly two thirds of the peak |

At 80 to 90 megaparsecs the peak has an absolute TESS magnitude of −18.8 to −19.1 (dust in its own galaxy not counted), normal for a Type Ia.

**No early bump:** we planted artificial ones in the days of stray light. Those lasting 1 to 3 days and reaching 7% of the peak were found more than nine times in ten.

## Discussion

**Probably a Type Ia.** A normal one fits well (chi-square 76 for 73 points), the best core-collapse template much worse (282). The late light decides: up to 11 July, 17 core-collapse templates fit at least as well. A slightly overluminous, 1991T-like Type Ia fits equally well (77). Rarer kinds were not tested.

**The missing bump** says little about a companion star. In red light its glow could blend into the rise, and stray light covered the first days.

**For others:** the complete TESS and ATLAS light curves are in the tables here, ready for samples of early supernovae. The supernova has faded, so only a spectrum taken in 2023 and still lying in an observatory's archive could settle its type.
