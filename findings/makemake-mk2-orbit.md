---
id: makemake-mk2-orbit
name: Hubble measurements favor an 18.04-day orbital period for Makemake’s moon MK2
short_description: The best circular orbit makes a crossing of Makemake’s disk unlikely as seen from Earth in 2023–27.
claim: Eleven Hubble recoveries of the known moon MK2 favor a candidate 18.04318 ± 0.00025 day orbit. Its minimum projected separation exceeds 3,000 km at sampled Earth viewpoints in 2023–27 under a fixed circular model.
claim_type: recovery
kind: natural-satellite-orbit
uat: [Trans-Neptunian objects, Natural satellite dynamics, Orbit determination, Astrometry]
moving: true
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
viewer: data-plot
coords: {ra_deg: 202.277854, dec_deg: 20.122011, epoch_mjd: 61037.015499}
identifiers: ['(136472) Makemake', 'S/2015 (136472) 1', 'MK2']
summary_rows:
- label: Orbital period
  value: 18.04318 ± 0.00025 days
  dim: Conditional on a fixed plane and circular motion
- label: Relative semimajor axis
  value: 23,084 ± 88 km
  dim: 11 Hubble positions in 2018–26
- label: Four later visits
  value: 4.7–10.0 milliarcseconds
  dim: Prediction errors from the seven older positions
images:
  cutout: findings/assets/makemake-mk2-orbit/blink.webp
  cutout_label: HST F350LP, Dec 2025 to Apr 2026. Gold brackets mark MK2. The bright primary uses a separate stretch inside the glare subtraction.
  fov_arcsec: 1.92
  crosshair: false
  figure: findings/assets/makemake-mk2-orbit/orbit.webp
  figure_caption: Four tests of the two early fits. Below, the projected minor radius of the fitted orbit. The 900 km overlap scale is illustrative.
credit:
  observed_by: NASA/ESA HST programs 13668 (Marc Buie), 15207 and 15500 (Alex Parker), 18006 (Benjamin Proudfoot), and NASA/ESA/CSA JWST programs 1254 (Alex Parker) and 9453 (Silvia Protopapa).
  measured_by: Wentao Li, archival reductions. Parker et al. discovered the moon in Hubble images. Bamberger published a preliminary orbit.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Hubble WFC3/UVIS, JWST NIRSpec and JPL Horizons
  release: Public MAST FLC and S3D products. HST program 18006 released by October 2026. See Proudfoot, HST Observations of Makemake, doi 10.17909/j49g-w384.
  usage_rules: Public archive data. Only derived tables and processed views are distributed.
known_check:
  date: '2026-12-25'
  sources: [Skydex, MAST, STScI, arXiv, OpenAlex, Crossref, DataCite, Zenodo, JPL Horizons]
  result: Parker et al. discovered MK2 and reported characterization in 2018. Bamberger fit observations through 2019. HST program 18006 expressly targeted this orbit. The search found the program and data DOI but could not comprehensively check conference abstracts or ADS. No claim of priority.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/makemake-mk2-orbit/replay.py
  data_inputs: Offline with NumPy, SciPy and pandas. The README gives full HST and JWST reconstruction steps and public product IDs.
  files:
    - path: findings/code/makemake-mk2-orbit/README.md
      label: Data, methods, limitations and archive instructions
    - path: findings/code/makemake-mk2-orbit/aliases.csv
      label: Local fits for 60 starts
    - path: findings/code/makemake-mk2-orbit/art.py
      label: art.py
    - path: findings/code/makemake-mk2-orbit/audit.py
      label: audit.py
    - path: findings/code/makemake-mk2-orbit/control.py
      label: control.py
    - path: findings/code/makemake-mk2-orbit/controls.csv
      label: controls.csv
    - path: findings/code/makemake-mk2-orbit/crossing.csv
      label: crossing.csv
    - path: findings/code/makemake-mk2-orbit/crossing.py
      label: Constrained geometry stress test
    - path: findings/code/makemake-mk2-orbit/discovery.csv
      label: discovery.csv
    - path: findings/code/makemake-mk2-orbit/discovery.py
      label: discovery.py
    - path: findings/code/makemake-mk2-orbit/drift.csv
      label: drift.csv
    - path: findings/code/makemake-mk2-orbit/drift.py
      label: drift.py
    - path: findings/code/makemake-mk2-orbit/export.py
      label: export.py
    - path: findings/code/makemake-mk2-orbit/exposures.csv
      label: Hubble manifest and image metadata
    - path: findings/code/makemake-mk2-orbit/find.py
      label: find.py
    - path: findings/code/makemake-mk2-orbit/gather.py
      label: gather.py
    - path: findings/code/makemake-mk2-orbit/halves.csv
      label: halves.csv
    - path: findings/code/makemake-mk2-orbit/hashes.py
      label: hashes.py
    - path: findings/code/makemake-mk2-orbit/heldout.csv
      label: heldout.csv
    - path: findings/code/makemake-mk2-orbit/heldout.py
      label: heldout.py
    - path: findings/code/makemake-mk2-orbit/horizon.py
      label: horizon.py
    - path: findings/code/makemake-mk2-orbit/inject.py
      label: Plant artificial sources in unregistered images
    - path: findings/code/makemake-mk2-orbit/injections.csv
      label: injections.csv
    - path: findings/code/makemake-mk2-orbit/jw_hashes.csv
      label: jw_hashes.csv
    - path: findings/code/makemake-mk2-orbit/jwcheck.py
      label: jwcheck.py
    - path: findings/code/makemake-mk2-orbit/jwforecast.csv
      label: jwforecast.csv
    - path: findings/code/makemake-mk2-orbit/jwread.py
      label: jwread.py
    - path: findings/code/makemake-mk2-orbit/jwtest.py
      label: jwtest.py
    - path: findings/code/makemake-mk2-orbit/leaveout.csv
      label: leaveout.csv
    - path: findings/code/makemake-mk2-orbit/old.py
      label: old.py
    - path: findings/code/makemake-mk2-orbit/old_test.csv
      label: old_test.csv
    - path: findings/code/makemake-mk2-orbit/orbit.py
      label: Inertial orbit and observer projection
    - path: findings/code/makemake-mk2-orbit/other.csv
      label: other.csv
    - path: findings/code/makemake-mk2-orbit/parameters.csv
      label: Fitted orbital parameters and covariance
    - path: findings/code/makemake-mk2-orbit/peaks.csv
      label: Split-stack peaks and measured offsets
    - path: findings/code/makemake-mk2-orbit/planted.csv
      label: End-to-end recovery measurements
    - path: findings/code/makemake-mk2-orbit/predictions.py
      label: predictions.py
    - path: findings/code/makemake-mk2-orbit/relative.csv
      label: HST relative astrometry, uncertainties and residuals
    - path: findings/code/makemake-mk2-orbit/replay.py
      label: Offline orbit fits and tests
    - path: findings/code/makemake-mk2-orbit/robustness.py
      label: robustness.py
    - path: findings/code/makemake-mk2-orbit/search-plan.md
      label: Initial search plan
    - path: findings/code/makemake-mk2-orbit/separate.csv
      label: separate.csv
    - path: findings/code/makemake-mk2-orbit/stack.py
      label: stack.py
    - path: findings/code/makemake-mk2-orbit/stamps.csv
      label: Four residuals and primary cores
    - path: findings/code/makemake-mk2-orbit/stamps.py
      label: stamps.py
    - path: findings/code/makemake-mk2-orbit/v2015.csv
      label: v2015.csv
    - path: findings/code/makemake-mk2-orbit/vectors48.csv
      label: vectors48.csv
    - path: findings/code/makemake-mk2-orbit/vectors99.csv
      label: vectors99.csv
    - path: findings/code/makemake-mk2-orbit/view.csv
      label: view.csv
    - path: findings/code/makemake-mk2-orbit/webb.csv
      label: webb.csv
    - path: findings/code/makemake-mk2-orbit/wings.csv
      label: wings.csv
viewer_data:
  # graph drawn from findings/code/makemake-mk2-orbit/aliases.csv
  plot:
    mode: "timeseries"
    x_label: "Trial orbital period (days)"
    y_label: "Misfit of a circular orbit (chi-square)"
    y_log: true
    x_ref: 18.04318
    series:
    - label: "Trial orbits"
      color: "#1d4ed8"
      style: "points"
      points: [[16.522747, 42079.7], [16.524198, 40868.1], [16.580155, 29153.1], [16.58146, 28243.8], [16.679929, 18762.4], [16.681224, 17876.4], [16.780152, 14774.7], [16.781438, 13982.4], [16.877434, 12498.8], [16.878761, 11769.7], [16.976697, 8828.47], [16.978131, 8113.9], [17.081348, 7885.37], [17.08283, 7213.03], [17.188564, 11228.0], [17.190015, 10655.4], [17.295565, 18011.9], [17.296963, 17580.5], [17.379809, 22507.9], [17.381513, 22545.0], [17.485354, 12236.2], [17.486618, 12442.7], [17.594648, 4626.35], [17.59619, 4880.38], [17.705112, 1078.73], [17.706999, 1416.12], [17.818941, 849.828], [17.820454, 1215.88], [17.928632, 884.432], [17.929917, 1161.9], [18.043181, 3.34627], [18.044568, 297.497], [18.162879, 1764.55], [18.164294, 2097.63], [18.283887, 8721.93], [18.285323, 9060.9], [18.402738, 21157.2], [18.404081, 21478.3], [18.487672, 12673.4], [18.489614, 13683.7], [18.612989, 4928.81], [18.614777, 5861.22], [18.742434, 3485.08], [18.743977, 4296.21], [18.871926, 7176.34], [18.873078, 7899.91], [18.983096, 10280.0], [18.985154, 11059.3], [19.113501, 11914.9], [19.115291, 12810.2], [19.250358, 20851.8], [19.251998, 21943.9], [19.387505, 39059.0], [19.389028, 40240.8], [19.513442, 58400.0], [19.515142, 59182.7], [19.626503, 62079.2], [19.629248, 63215.6], [19.763592, 62810.9], [19.765147, 64032.9]]
---

## Plain-language summary

The dwarf planet Makemake has a known moon, MK2. Four recent Hubble visits help distinguish two possible paths for the moon and suggest that observers on Earth are unlikely to see the two disks cross during 2023–27.

## Introduction

[Parker et al.](https://doi.org/10.3847/2041-8205/825/1/L9) discovered MK2 in 2015 images and discussed its orbit in 2018. Using observations through 2019, [Bamberger](https://arxiv.org/abs/2509.05880v3) reported an 18.023 ± 0.017 day period and raised the possibility of mutual events around 2025.

## Methods

I searched 15 Hubble visits from 2018 to 2026 without supplying a moon position, subtracting Makemake’s glare with images from other visits. Eleven peaks passed the split-exposure tests from 0.21″ to 3″, all consistent with MK2, and none passed in sign-reversed images. To test the two possible tilts, I rebuilt separate early and late reference images, fitted seven early positions and predicted four later ones from [Proudfoot’s Hubble program](https://www.stsci.edu/hst-program-info/program/?program=18006).

## Results

The preferred early orbit missed the four measurements by 4.7–10.0 milliarcseconds, compared with 26–103 for the reflected solution. The joint circular fit gives a period of 18.04318 ± 0.00025 days and a relative semimajor axis of 23,084 ± 88 km, implying a system mass of (2.994 ± 0.034) × 10²¹ kg. On a ten-day grid through 2023–27, the projected orbital radius at closest alignment stays above 3,000 km, far beyond even a 900 km combined radius.

## Discussion

The formal uncertainties assume independent errors and a fixed orbit. Allowing rapid orbital tilt changes weakens the choice of pole while still disfavoring disk crossings in the best fits. Saturated pixels affect 47 of the 48 recent images near Makemake, though emphasizing the outer light shifts the positions by at most 3.3 milliarcseconds. The fit also predicts the April 27, 2015 discovery position to 10.6 milliarcseconds, while glare prevents a reliable April 29 recovery and seven Webb cubes remain inconclusive. A new resolved position near conjunction could test for orbital precession. This calculation addresses disk crossings seen from Earth, leaving solar shadows and fainter moons open.

## Corrections

2026-12-26 — Distinguished the fitted orbital period from the interval tested for possible disk crossings.
