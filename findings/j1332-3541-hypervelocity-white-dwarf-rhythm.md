---
id: j1332-3541-hypervelocity-white-dwarf-rhythm
name: "J1332-3541: the light of a hypervelocity white dwarf repeats every 21 hours (Gaia DR4 6164642052589392512)"
short_description: "Gaia and TESS independently detected a known runaway white dwarf brightening every 21 hours, probably as it spins"
claim: "Gaia shows the light of the known hypervelocity white dwarf J1332-3541 rising and falling by 8.5 ± 0.3% every 21.03 hours, a frequency that Gaia DR4's own tables already list, and TESS independently detects the same signal at Gaia's period and phase (9.0 ± 1.5%, 6 sigma). The likeliest reading, not proven, is a spotted star turning once in 21 hours: the third spin we could find from the light of a probable white-dwarf supernova survivor, and about 200 times slower or more than if it had kept a spin in step with its former orbit."
claim_type: characterization
kind: hypervelocity-white-dwarf
uat:
  - Hypervelocity stars
  - White dwarf stars
  - Stellar rotation
  - Type Ia supernovae
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/j1332-3541-hypervelocity-white-dwarf-rhythm/light-curve.webp"
  figure_caption: "The light of J1332-3541 over one 21.03-hour cycle. Blue: 71 Gaia visits. Orange: TESS, tested at Gaia's period and phase and averaged in twelfths of the cycle. Grey: fit to Gaia alone, repeated unchanged on TESS. Bars: 1 sigma."
coords:
  ra_deg: 203.2415
  dec_deg: -35.686271
  epoch_mjd: 57936.375
identifiers:
  - "Gaia DR4 6164642052589392512"
  - "Gaia DR3 6164642052589392512"
  - "TIC 1055163801"
  - "J1332-3541"
summary_rows:
  - label: Period
    value: "21.0313 ± 0.0002 hours (Gaia)"
    dim: "20.96 hours in the star's own frame, because it recedes at 1,090 km/s"
  - label: Wave in Gaia
    value: "8.48 ± 0.27%"
    dim: "Either side of average, 31 sigma"
  - label: Wave in TESS
    value: "9.0 ± 1.5%"
    dim: "At Gaia's period and phase, 6 sigma. Second method: 9.2 ± 1.8%, 5 sigma"
  - label: Other places in the TESS pictures
    value: "0 of 188 as strong"
    dim: "At Gaia's frequency"
  - label: Likeliest reading
    value: "a spotted star turning once in 21 hours"
    dim: "Not proven"
  - label: Origin
    value: "probably thrown out by a supernova"
    dim: "From its speed, arXiv:2306.03914"
reproduce:
  command: "python3 findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/verify.py"
  files:
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/README.md
      label: "What each file is"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/verify.py
      label: "Recomputes the quoted numbers in a few seconds (standard library)"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/gaia_points.csv
      label: "Gaia DR4 light, with times and phases"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/gaia_comparison.csv
      label: "The same wave fitted to 59 similar stars and 17 neighbours"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/tess_points.csv
      label: "TESS light, one-hour averages, four sectors"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/tess_sectors.csv
      label: "Size of the wave in each TESS sector, second method"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/tess_places.csv
      label: "The same TESS search at 188 other places"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/tess_false_periods.csv
      label: "The 200 other periods that set the TESS errors"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/ground_points.csv
      label: "Dark Energy Camera and SkyMapper catalogue points"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/tess_extract.py
      label: "Makes the TESS tables from public MAST files"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/results.json
      label: "The quoted numbers, and what is not recomputed here"
    - path: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 epoch photometry (ESA Gaia archive); TESS full-frame images, sectors 11, 37, 64 and 102 (MAST TESScut); NOIRLab Source Catalog DR2; SkyMapper DR4"
credit:
  observed_by: "ESA Gaia; NASA TESS; NOIRLab Dark Energy Camera; SkyMapper"
  measured_by: "Gaia DPAC (fluxes, variability flag, frequency); Josh Ludan with AI agents (TESS confirmation, tests, reading as a spin)"
  found_by: "Star and its speed: El-Badry et al. 2023. Frequency: Gaia DR4. TESS confirmation and reading as a spin: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; TESS sectors 11 to 102"
  usage_rules: "Public data; cite ESA/Gaia/DPAC, NASA/MIT/TESS and the discovery paper (arXiv:2306.03914)"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR4", "SIMBAD", "NASA ADS", "arXiv", "Zenodo and DataCite", "GitHub", "Skydex", "TESS guest investigator target lists", "VSX", "MAST, ESO, Gemini and Keck archives"]
  result: "The star and the frequency were known; apart from Gaia's tables we found no published period, spin or TESS light curve of it. Gaia DR4 flags the star VARIABLE, and lists 1.1411448 per day (21.03 h) in vari_classifier_feature, with 0.0943 ± 0.0054 mag, and in spurious_signal. The star is from El-Badry et al. 2023 (arXiv:2306.03914); its spectrum was analysed in Werner et al. 2024 (arXiv:2311.13388). ADS lists 6 papers that name it, none with a period; SIMBAD lists 9, none about a period by title. It is in none of the 379 TESS guest investigator target lists of cycles 1 to 9. Skydex names it only as a known fast star. Not reached: OpenAlex and Semantic Scholar (rate limits). Not checked: Transient Name Server, target lists of TESS programmes not yet published, conference programmes and theses beyond ADS and DataCite. Full log: findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/j1332-3541-hypervelocity-white-dwarf-rhythm/gaia_points.csv
  plot:
    mode: "phase"
    x_label: "Phase (21.03-hour cycle)"
    y_label: "Gaia G flux (electrons/s)"
    series:
    - label: "Gaia G"
      color: "#1d4ed8"
      style: "points"
      points: [[0.0137, 309.668, 14.5], [0.0194, 317.921, 2.01], [0.0295, 318.908, 5.88], [0.043, 319.156, 3.58], [0.0505, 308.91, 4.65], [0.0506, 314.935, 10.7], [0.0626, 315.379, 7.24], [0.0997, 317.384, 7.46], [0.1038, 307.445, 5.47], [0.1139, 309.372, 2.74], [0.1274, 310.493, 3.03], [0.135, 306.437, 6.63], [0.1557, 309.452, 2.63], [0.158, 299.006, 9.45], [0.1646, 301.124, 4.24], [0.2516, 288.475, 6.25], [0.2797, 279.525, 11.9], [0.2992, 271.069, 11.2], [0.3048, 289.636, 4.58], [0.3369, 282.25, 4.58], [0.3373, 280.494, 10.1], [0.3836, 281.361, 8.41], [0.3851, 277.114, 5.1], [0.3893, 274.653, 9.06], [0.4274, 269.72, 3.11], [0.4382, 269.995, 3.66], [0.4412, 264.906, 9.21], [0.4427, 270.174, 7.8], [0.462, 272.273, 2.65], [0.4694, 267.141, 13.4], [0.4696, 267.884, 3.82], [0.4787, 265.481, 3.36], [0.4879, 262.142, 4.13], [0.5219, 232.249, 12.5], [0.528, 267.214, 6.62], [0.5342, 279.315, 2.85], [0.5613, 265.959, 8.25], [0.5847, 276.992, 5.75], [0.592, 265.27, 2.72], [0.6064, 275.562, 7.96], [0.6137, 284.731, 6.48], [0.626, 278.932, 4.77], [0.6393, 277.144, 8.32], [0.6691, 281.942, 4.63], [0.6889, 287.493, 4.61], [0.6981, 275.777, 11.2], [0.7116, 285.839, 5.31], [0.7282, 287.426, 7.6], [0.729, 284.65, 4.47], [0.7323, 290.243, 2.13], [0.7414, 296.012, 5.43], [0.7692, 296.705, 3.48], [0.7785, 288.322, 3.33], [0.7913, 301.276, 6.03], [0.7916, 310.927, 6.28], [0.7962, 288.284, 6.2], [0.8168, 301.442, 3.48], [0.8183, 301.838, 7.86], [0.8197, 305.062, 5.32], [0.8537, 311.13, 4.55], [0.8629, 315.518, 4.55], [0.8702, 309.439, 2.91], [0.8758, 312.718, 3.33], [0.8783, 309.636, 6.07], [0.8981, 319.793, 8.14], [0.8992, 315.319, 3.78], [0.9546, 331.71, 9.78], [0.9628, 315.706, 6.06], [0.9662, 324.349, 5.34], [0.9825, 329.712, 5.78], [0.9836, 317.486, 4.55]]
---

## Plain-language summary

J1332-3541 is a known star: a very hot white dwarf that moves at more than 1,000 km/s, probably because a partner star exploded and let it go. Its light rises and falls every 21 hours, most likely because it turns with a brighter or darker patch, far more slowly than the simplest version of that story predicts.

## Introduction

A survivor's spin is a clue to how it was launched. As far as we could find, J1332-3541 is the third white dwarf thought to have survived a supernova whose light shows a likely rotation period, after LP 40-365 (8.9 hours, arXiv:2105.06480) and LP 398-9 (15.4 hours, arXiv:2110.06935), and unlike them it is not swollen. US 708 and possibly J0546+0836 have rotation speeds from spectra (arXiv:1503.01650, arXiv:2306.03914).

## Methods

We searched 71 Gaia DR4 visits (2014 to 2020) for periods from 2 hours to 200 days, then tested four TESS sectors (2019 to 2026) at Gaia's period and phase, with two separate methods. Controls were shuffled Gaia fluxes, 59 similar stars, 17 neighbours, and other periods and places in the TESS pictures.

## Results

**Gaia** shows one smooth wave, 8.48 ± 0.27% either side of average; none of 1,000 shuffles comes close. The frequency is Gaia's: DR4 flags the star as variable and lists 1.1411448 per day in two tables (vari_classifier_feature and spurious_signal). The comparison stars are quiet.

**TESS** independently detects the same signal at Gaia's period and phase, at 6.0 and 5.0 sigma with the two methods. None of 188 other places is as strong at that frequency. TESS alone would not have settled the period: its highest peak falls there too, but 87 of those places have one as high between 0.4 and 6 per day.

Catalogue points from the Dark Energy Camera (7.7 ± 1.4%) and SkyMapper (5.8 ± 1.5%) agree in phase: support, not detections.

| Quantity | Value | Basis |
|---|---|---|
| Period | 21.0313 ± 0.0002 h | Gaia |
| Period in the star's own frame | 20.96 h | for 1,090 km/s |
| Wave, Gaia | 8.48 ± 0.27% | measured |
| Wave, TESS | 9.0 ± 1.5% | measured; scale from Gaia's brightness |
| Wave, TESS, second method | 9.2 ± 1.8% | measured |
| TESS brightest before Gaia's time | 1.1 ± 0.5 h | 2 sigma |

## Discussion

A spin with spots is the likeliest reading, not proven. Most of the few hot white dwarfs known with odd helium lines, a trait this star may share, vary every 0.2 to 3 days, perhaps because of spots or gas around them (arXiv:2102.04504). Pulsations should take less than about three hours (same paper). A companion could keep a 21-hour clock, but heated by the star it would, by our estimate, make the wave two to four times larger in TESS than in Gaia; we measure 1.06 ± 0.18.

If the star turned in step with the orbit before the explosion and kept that spin, models that match its brightness and speed, but not its published mass, expect 3 to 7 minutes (Wong & Bildsten 2025, arXiv:2508.12529), about 200 times faster or more. Bhat et al. 2026 (arXiv:2510.12197) expect almost no rotation after a violent merger, but model other stars and say a double detonation may explain this one. The supernova origin is probable, not proven: it rests on the speed (El-Badry et al. 2023, arXiv:2306.03914); the spectrum looks like an ordinary hot white dwarf's.

Blue spectra through one cycle on an 8-metre telescope could decide: spots change the lines, a companion shifts them.
