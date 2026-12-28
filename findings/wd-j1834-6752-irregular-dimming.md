---
id: wd-j1834-6752-irregular-dimming
name: WD J1834-6752
short_description: A white dwarf appeared unusually faint on seven Gaia visits
claim: We identify the known variable WD J1834−6752 as a candidate irregular dimmer based on seven faint measurements in 151 Gaia visits. After excluding the day with a pointing warning, six of 148 visits remain below 90% of the median G flux, including one at 39.3%.
claim_type: candidate
kind: variable-star
uat:
- White dwarf stars
- Variable stars
- Photometry
moving: false
discoverer: Erich Hixson (@gostorm21)
discovered_date: '2026-12-23'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/wd-j1834-6752-irregular-dimming/dimming.webp
  figure_caption: The open circle marks the low Gaia visit with a pointing warning. The open square marks a flagged DECam measurement.
coords:
  ra_deg: 278.68638844822
  dec_deg: -67.8813219873384
  epoch_mjd: null
identifiers:
- Gaia DR4 6433161479496767488
- WDJ183444.82-675252.97
summary_rows:
- label: Deepest dip
  value: 39.3 ± 2.1% of the median
  dim: All eight usable Gaia detector readings were low on 26 August 2015.
- label: Pointing warning
  value: Six low visits remain out of 148
  dim: Gaia flagged three visits on 2 December 2015. One measured 73.3% of normal.
- label: Nearby stars
  value: The closest brighter neighbor stayed within 2% of its median
  dim: The 45 other field stars were all at least five times brighter than J1834.
- label: Survey comparison
  value: One of 4,669 other stars met both criteria
  dim: At least seven low visits and a minimum as deep. We chose these criteria after seeing J1834.
- label: DECam g
  value: 83.5% and 85.7% on successive nights
  dim: Both lows persist when we exclude the flagged middle exposure and use only the two 2017 reference frames.
- label: Period search
  value: No secure period
  dim: The strongest peak was at 120.05 minutes. In 31 of 99 scrambled trials, at least one peak passed the search threshold.
viewer_data:
  # graph drawn from findings/code/wd-j1834-6752-irregular-dimming/wd_j1834-6752_brightness.csv
  plot:
    mode: "timeseries"
    x_label: "Date (MJD)"
    y_label: "Brightness relative to the median"
    y_min: 0
    series:
    - label: "Normal visits"
      color: "#1d4ed8"
      style: "points"
      points: [[56903.691, 1.038, 0.026], [56979.774, 0.978, 0.019], [56979.848, 1.017, 0.032], [56990.778, 1.005, 0.021], [56990.852, 1.031, 0.026], [57036.706, 0.973, 0.021], [57036.78, 0.978, 0.031], [57036.956, 0.993, 0.037], [57044.534, 0.998, 0.035], [57085.737, 0.956, 0.019], [57111.906, 0.977, 0.016], [57111.98, 1.008, 0.025], [57201.145, 1.039, 0.023], [57201.395, 1.016, 0.027], [57201.645, 0.977, 0.025], [57260.386, 1.009, 0.022], [57290.624, 1.033, 0.02], [57358.136, 1.034, 0.017], [57358.312, 1.024, 0.027], [57365.316, 1.022, 0.021], [57365.39, 0.982, 0.039], [57411.244, 1.019, 0.021], [57411.318, 0.98, 0.029], [57422.999, 0.958, 0.017], [57423.073, 1.01, 0.018], [57461.709, 0.992, 0.025], [57491.699, 0.965, 0.017], [57518.199, 1.005, 0.028], [57518.273, 0.987, 0.021], [57578.194, 1.008, 0.027], [57578.268, 0.997, 0.021], [57578.445, 1.012, 0.024], [57578.519, 0.99, 0.026], [57578.695, 1.003, 0.021], [57578.769, 1.015, 0.021], [57578.945, 0.981, 0.019], [57579.019, 1.0, 0.017], [57589.775, 1.029, 0.014], [57589.951, 0.946, 0.033], [57590.025, 1.008, 0.018], [57590.201, 0.991, 0.015], [57590.275, 0.976, 0.024], [57590.451, 1.013, 0.023], [57590.525, 0.991, 0.013], [57590.701, 1.01, 0.036], [57669.913, 0.984, 0.015], [57691.909, 1.033, 0.02], [57691.983, 0.977, 0.016], [57736.424, 0.974, 0.023], [57736.6, 1.001, 0.013], [57736.674, 0.943, 0.019], [57736.85, 1.016, 0.019], [57736.924, 1.014, 0.031], [57737.1, 0.99, 0.021], [57737.174, 0.966, 0.024], [57737.35, 0.962, 0.038], [57737.601, 0.989, 0.14], [57738.601, 1.034, 0.027], [57738.851, 1.03, 0.025], [57739.102, 1.228, 0.502], [57739.176, 1.033, 0.041], [57739.352, 0.982, 0.021], [57739.426, 1.017, 0.013], [57739.602, 1.139, 0.172], [57739.676, 1.033, 0.027], [57739.926, 0.986, 0.027], [57786.035, 0.979, 0.017], [57786.109, 0.968, 0.021], [57801.346, 1.008, 0.022], [57837.814, 1.034, 0.027], [57837.888, 1.027, 0.025], [57872.301, 1.009, 0.021], [57872.375, 0.964, 0.016], [57895.13, 1.014, 0.021], [57895.307, 1.03, 0.019], [57955.551, 0.947, 0.022], [57955.625, 0.993, 0.019], [57974.632, 0.973, 0.017], [57974.808, 1.011, 0.024], [58067.259, 0.986, 0.021], [58067.333, 0.984, 0.03], [58254.098, 1.015, 0.042], [58254.348, 1.009, 0.015], [58254.422, 1.007, 0.02], [58272.106, 0.998, 0.018], [58272.18, 0.991, 0.018], [58272.356, 0.989, 0.023], [58272.43, 0.987, 0.028], [58332.6, 0.997, 0.033], [58332.674, 1.131, 0.112], [58356.427, 0.96, 0.049], [58356.603, 0.994, 0.026], [58390.409, 1.013, 0.022], [58427.548, 1.003, 0.021], [58427.622, 0.986, 0.021], [58442.374, 0.993, 0.034], [58488.555, 0.949, 0.023], [58488.731, 1.014, 0.019], [58488.805, 1.133, 0.096], [58488.981, 1.005, 0.016], [58492.233, 1.025, 0.021], [58492.307, 1.017, 0.03], [58492.483, 1.015, 0.018], [58492.557, 0.961, 0.022], [58536.429, 0.981, 0.02], [58536.503, 1.002, 0.021], [58559.0, 0.996, 0.015], [58590.736, 1.005, 0.02], [58590.912, 1.019, 0.03], [58638.899, 1.024, 0.018], [58639.15, 0.971, 0.017], [58639.224, 0.967, 0.037], [58639.474, 0.995, 0.015], [58639.65, 0.979, 0.019], [58639.724, 0.975, 0.018], [58639.974, 0.995, 0.014], [58648.479, 1.004, 0.014], [58648.656, 1.011, 0.023], [58648.73, 0.976, 0.022], [58648.906, 0.981, 0.018], [58648.98, 1.022, 0.022], [58649.156, 0.971, 0.02], [58649.406, 0.982, 0.028], [58649.48, 1.007, 0.019], [58722.824, 1.015, 0.03], [58722.898, 0.994, 0.018], [58746.357, 1.024, 0.022], [58777.987, 1.034, 0.026], [58825.062, 1.015, 0.018], [58825.238, 0.985, 0.017], [58825.312, 1.002, 0.026], [58825.488, 1.008, 0.02], [58825.562, 1.038, 0.029], [58825.738, 0.949, 0.028], [58825.812, 1.009, 0.03], [58825.989, 1.058, 0.023], [58833.244, 1.018, 0.02], [58833.318, 0.987, 0.03], [58833.494, 1.0, 0.018], [58833.568, 0.973, 0.028], [58833.744, 1.019, 0.025], [58833.994, 0.995, 0.019], [58834.068, 1.013, 0.027], [58834.244, 1.013, 0.015]]
    - label: "Faint visits"
      color: "#c83232"
      style: "points"
      points: [[57260.46, 0.393, 0.021], [57358.386, 0.733, 0.023], [57491.773, 0.758, 0.025], [57801.42, 0.84, 0.018], [57955.875, 0.794, 0.019], [58254.172, 0.858, 0.022], [58491.983, 0.795, 0.022]]
reproduce:
  command: python3 findings/code/wd-j1834-6752-irregular-dimming/reproduce.py
  files:
  - path: findings/code/wd-j1834-6752-irregular-dimming/catalog.csv
    label: Gaia DR4 position, identifiers, variability flag and counts for WD J1834−6752
  - path: findings/code/wd-j1834-6752-irregular-dimming/README.md
    label: Methods, checks, prior reports, data credits and instructions for repeating the analysis
  - path: findings/code/wd-j1834-6752-irregular-dimming/reproduce.py
    label: Repeat the Gaia quality checks, neighbor and survey comparisons, both DECam reductions and TESS trial counts offline
  - path: findings/code/wd-j1834-6752-irregular-dimming/plot.py
    label: Recreate the main figure from the attached measurements
  - path: findings/code/wd-j1834-6752-irregular-dimming/prior_checks.csv
    label: Catalog checks, search dates, earlier reports and nearby sources
  - path: findings/code/wd-j1834-6752-irregular-dimming/simbad_refs.csv
    label: References from the SIMBAD IDIA mirror on 24 December 2026
  - path: findings/code/wd-j1834-6752-irregular-dimming/gaia_classifier.csv
    label: Gaia DR4 variability classifier frequencies in cycles per day
  - path: findings/code/wd-j1834-6752-irregular-dimming/refresh.py
    label: Repeat a subset of the catalog and literature queries in a new directory
  - path: findings/code/wd-j1834-6752-irregular-dimming/wd_j1834-6752_brightness.csv
    label: Gaia and DECam relative brightness for the irregular dimming candidate
  - path: findings/code/wd-j1834-6752-irregular-dimming/gaia_epochs.csv
    label: 151 Gaia visits with G, BP and RP fluxes, errors and transit identifiers
  - path: findings/code/wd-j1834-6752-irregular-dimming/first_pass.csv
    label: The six visits passing the stricter G test and their color-screen outcomes
  - path: findings/code/wd-j1834-6752-irregular-dimming/j1834_gaia_field.csv
    label: Gaia detector summaries for J1834 and 45 comparison stars
  - path: findings/code/wd-j1834-6752-irregular-dimming/gaia_visit_audit.csv
    label: All 151 Gaia visits with dates, astrometry flags, detector counts and neighbor fluxes
  - path: findings/code/wd-j1834-6752-irregular-dimming/gaia_pair.csv
    label: Detector summaries for J1834 and the brighter neighbor 5.92 arcseconds away
  - path: findings/code/wd-j1834-6752-irregular-dimming/build_audit.py
    label: Optionally rebuild the audit and neighbor tables from ESA and Gaia@AIP data
  - path: findings/code/wd-j1834-6752-irregular-dimming/gaia_comparison_sample.csv
    label: J1834 and 4,669 other stars of similar brightness and sampling across the Gaia survey
  - path: findings/code/wd-j1834-6752-irregular-dimming/compare_sample.py
    label: Optionally rebuild the comparison sample from the original Gaia survey batches
  - path: findings/code/wd-j1834-6752-irregular-dimming/decam.csv
    label: DECam measurements and quality flags from NOIRLab Source Catalog DR2
  - path: findings/code/wd-j1834-6752-irregular-dimming/j1834_decam_field.csv
    label: Five DECam g exposures of the J1834 field with photometry and quality flags
  - path: findings/code/wd-j1834-6752-irregular-dimming/blind.py
    label: Search the 1–24 hour period range in real and shifted TESS light curves
  - path: findings/code/wd-j1834-6752-irregular-dimming/blind_manifest.csv
    label: Seven TESS sectors and cutout coordinates for WD J1834−6752
  - path: findings/code/wd-j1834-6752-irregular-dimming/blind_trials.csv
    label: Measured period search and 99 scrambled trials for WD J1834−6752
  repo: null
  data_inputs: Gaia DR4 epoch astrometry, visit and detector photometry, a brightness-matched Gaia comparison sample, NOIRLab Source Catalog DR2 DECam measurements and NASA TESS SPOC full-frame images via MAST TESScut
credit:
  observed_by: ESA Gaia, NASA TESS and the Dark Energy Camera
  measured_by: Gaia DPAC and the NOIRLab Source Catalog provided astrometry and photometry. We measured TESS images, compared field stars and checked Gaia processing flags.
  found_by: Erich Hixson (@gostorm21) used Claude (Anthropic) for the initial search and Codex (OpenAI) for comparison-star, timing and catalog checks.
data:
  survey: Gaia, Dark Energy Camera, TESS
  release: Gaia DR4, NOIRLab Source Catalog DR2, TESS SPOC
  usage_rules: Public data. This work has made use of data from the ESA mission Gaia, processed by the Gaia Data Processing and Analysis Consortium, with access via ESA and Gaia@AIP.
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries, follow-ups and pull requests
  - Gaia DR4 variability and orbit tables
  - TESS eclipsing binary catalog
  - NED and ALeRCE
  - NASA Exoplanet Archive and ExoFOP
  - OpenAlex, arXiv, Zenodo and DataCite
  - partial VizieR coverage
  - the 18 October 2026 VSX snapshot via Harvard VizieR
  - archived VSX and SIMBAD IDIA checks from 24 December
  result: Gaia DR4 already identifies this star as variable. We found no earlier description of these seven dips in the sources checked. Live SIMBAD and VSX queries failed on 27 December. Harvard’s 18 October VSX snapshot returned no match within 30 arcseconds. Coverage remains incomplete.
reported_to: not yet
---

## Plain-language summary

On 26 August 2015, Gaia saw WD J1834−6752 at just 39% of its usual brightness. Gaia also recorded six shallower dips, one on a day when the spacecraft had trouble tracking its orientation.

## Introduction

Gaia DR4 already flags this white dwarf (source 6433161479496767488) as variable. We asked whether the dimming appeared in nearby stars, whether a second telescope saw it and how often other stars showed the same pattern.

## Methods

We selected the seven Gaia G visits below 90% of the star’s median after seeing a gap between 85.8% and 94.3%. We checked nearby stars within 90 seconds of each visit and separately compared 4,669 stars across the survey with similar brightness and visit counts. We also compared five Dark Energy Camera (DECam) g exposures with stars of similar brightness and repeated the blind TESS period search on 99 scrambled light curves.

## Results

All three visits on 2 December 2015 carry an [astrometric attitude flag](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html), including the 73.3% measurement with unusually high red flux. Excluding that day and recalculating the median leaves six low visits out of 148, including the 39.3% minimum. Among the 4,669 other stars, 20 had at least seven low visits, four dipped at least as deeply and one met both conditions.

| Observation | Brightness relative to baseline | Quality check |
|:--|--:|:--|
| Gaia G, 26 Aug 2015 | 39.3 ± 2.1% | All eight usable detectors recorded low flux. |
| Gaia G, 2 Dec 2015 | 73.3 ± 2.3% | Pointing warning. Red flux reached 14 times its median. |
| Five other low Gaia visits | 75.8–85.8% | The same astrometry flag was absent. |
| DECam g, 28 and 29 June 2016 | 83.5 ± 1.3% and 85.7 ± 1.0% | Both lows persist after removing the flagged exposure between them. |

## Discussion

The 45 field stars were all at least five times brighter than J1834, so their steady light argues against a field-wide loss but leaves open errors affecting faint sources. The brighter neighbor 5.92 arcseconds away stayed within 2% of its own median during all seven dips. We find no secure period and recommend rapid imaging in several filters to separate the pair and measure how long J1834 stays faint.
