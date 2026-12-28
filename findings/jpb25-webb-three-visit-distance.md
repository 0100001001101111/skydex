---
id: jpb25-webb-three-visit-distance
name: Three Webb positions put a likely match to JPB25 near 45 au
short_description: The trans-Neptunian candidate’s six-day path bends more than expected at the published distances of 54.7–279.4 au.
claim: Three detections consistent with JPB25 favor a barycentric distance of 45.02 ± 0.17 au if they trace one object. Their identification still needs a direct comparison with the discovery astrometry.
claim_type: remeasurement
kind: trans-Neptunian-object-candidate
uat:
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-27'
viewer: data-plot
coords:
  ra_deg: 209.32639545
  dec_deg: -10.92747127
  epoch_mjd: 59979.130213
identifiers:
- JPB25
summary_rows:
- label: Conditional distance
  value: 45.02 ± 0.17 au
  dim: From the Solar System barycenter at MJD 59974 TDB, assuming zero radial velocity and 3.8 mas registration noise per axis
- label: Time between the last two visits
  value: 11 h 08 min
  dim: The two 4 February positions differ by 3.23″
- label: Prediction at 54.7 au
  value: 0.32″ from the middle detection
  dim: About ten short-wave NIRCam pixels, fitting the first and last positions
images:
  cutout: findings/assets/jpb25-webb-three-visit-distance/motion.webp
  cutout_label: Webb NIRCam F150W2, 4 February 2023. Each frame combines two exposures on the same sky grid. Gold marks the candidate. North points up and slightly right. NASA, ESA, CSA and the GO 1568 team.
  fov_arcsec: 4.62
  crosshair: false
  scale_label: 1″
  figure: findings/assets/jpb25-webb-three-visit-distance/distance.webp
  figure_caption: For each trial distance, a path through visits A and C predicts where to measure the light in B. The peak near 45 au uses the same data as the position fit. The blue band shows the interval reported by Eduardo et al.
credit:
  observed_by: NASA, ESA and CSA James Webb Space Telescope, NIRCam GO 1568, PI David Trilling. Data from MAST at STScI.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe remeasured public NIRCam images using JPL ephemerides.
  found_by: Marielle R. Eduardo et al. discovered and reported JPB25. Distance reanalysis by Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: JWST GO 1568
  release: Public NIRCam F150W2 imaging from January and February 2023. MAST dataset 10.17909/ekq3-rz42.
  usage_rules: Derived measurements and filtered cutouts from public NASA, ESA and CSA Webb observations. See README for STScI credits, data acknowledgments and processing details.
known_check:
  date: '2026-12-27'
  sources:
  - arXiv
  - MAST
  - DataCite
  result: The intended match is JPB25 from Eduardo et al. (2026), Table 1 and Appendix B. The timing and orbital constraints agree closely. We could verify the auxiliary dataset metadata but could not retrieve the original position table for comparison. No new body, priority or official orbit revision is claimed.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/jpb25-webb-three-visit-distance/replay.py
  data_inputs: Offline with NumPy, SciPy and pandas. The README gives optional MAST downloads, calibration and plotting commands.
  files:
  - path: findings/code/jpb25-webb-three-visit-distance/README.md
    label: README.md
  - path: findings/code/jpb25-webb-three-visit-distance/aperture.csv
    label: aperture.csv
  - path: findings/code/jpb25-webb-three-visit-distance/archive.py
    label: archive.py
  - path: findings/code/jpb25-webb-three-visit-distance/aux-exposures.csv
    label: aux-exposures.csv
  - path: findings/code/jpb25-webb-three-visit-distance/aux-products.csv
    label: aux-products.csv
  - path: findings/code/jpb25-webb-three-visit-distance/auxiliary.csv
    label: auxiliary.csv
  - path: findings/code/jpb25-webb-three-visit-distance/covariance.json
    label: covariance.json
  - path: findings/code/jpb25-webb-three-visit-distance/exposures.json
    label: exposures.json
  - path: findings/code/jpb25-webb-three-visit-distance/geometry.py
    label: geometry.py
  - path: findings/code/jpb25-webb-three-visit-distance/grid.csv
    label: grid.csv
  - path: findings/code/jpb25-webb-three-visit-distance/integrations.csv
    label: integrations.csv
  - path: findings/code/jpb25-webb-three-visit-distance/intervals.py
    label: intervals.py
  - path: findings/code/jpb25-webb-three-visit-distance/jan-check.csv
    label: jan-check.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-control--1.csv
    label: jan-control--1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-control-0.csv
    label: jan-control-0.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-control-1.csv
    label: jan-control-1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-fixed.csv
    label: jan-fixed.csv
  - path: findings/code/jpb25-webb-three-visit-distance/locus.csv
    label: locus.csv
  - path: findings/code/jpb25-webb-three-visit-distance/motion.csv
    label: motion.csv
  - path: findings/code/jpb25-webb-three-visit-distance/motion.py
    label: motion.py
  - path: findings/code/jpb25-webb-three-visit-distance/offsets.csv
    label: offsets.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pairs0.csv
    label: pairs0.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pairs1.csv
    label: pairs1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pairs2.csv
    label: pairs2.csv
  - path: findings/code/jpb25-webb-three-visit-distance/photometry.py
    label: photometry.py
  - path: findings/code/jpb25-webb-three-visit-distance/pixels0.csv
    label: pixels0.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels1.csv
    label: pixels1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels2.csv
    label: pixels2.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels3.csv
    label: pixels3.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels4.csv
    label: pixels4.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels5.csv
    label: pixels5.csv
  - path: findings/code/jpb25-webb-three-visit-distance/planets.csv
    label: planets.csv
  - path: findings/code/jpb25-webb-three-visit-distance/products.csv
    label: products.csv
  - path: findings/code/jpb25-webb-three-visit-distance/profiles.csv
    label: profiles.csv
  - path: findings/code/jpb25-webb-three-visit-distance/rates.csv
    label: rates.csv
  - path: findings/code/jpb25-webb-three-visit-distance/render.py
    label: render.py
  - path: findings/code/jpb25-webb-three-visit-distance/replay.py
    label: replay.py
  - path: findings/code/jpb25-webb-three-visit-distance/selection.py
    label: selection.py
  - path: findings/code/jpb25-webb-three-visit-distance/sensitivity.py
    label: sensitivity.py
  - path: findings/code/jpb25-webb-three-visit-distance/shifts.csv
    label: shifts.csv
  - path: findings/code/jpb25-webb-three-visit-distance/sky1.csv
    label: sky1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/sky2.csv
    label: sky2.csv
  - path: findings/code/jpb25-webb-three-visit-distance/triples.csv
    label: triples.csv
  - path: findings/code/jpb25-webb-three-visit-distance/variants.csv
    label: variants.csv
  - path: findings/code/jpb25-webb-three-visit-distance/visits.csv
    label: visits.csv
  - path: findings/code/jpb25-webb-three-visit-distance/webb.csv
    label: webb.csv
  - path: findings/code/jpb25-webb-three-visit-distance/within.csv
    label: within.csv
  - path: findings/assets/jpb25-webb-three-visit-distance/distance.webp
    label: distance.webp
  - path: findings/assets/jpb25-webb-three-visit-distance/motion.webp
    label: motion.webp
viewer_data:
  # graph drawn from findings/code/jpb25-webb-three-visit-distance/locus.csv
  plot:
    mode: "scatter"
    x_label: "Trial distance (au)"
    y_label: "Signal-to-noise at the predicted place"
    x_log: true
    series:
    - label: "Second visit"
      color: "#1d4ed8"
      style: "line"
      points: [[40.0, 0.835355], [40.179965, 0.847702], [40.361557, 0.720454], [40.544798, 0.666783], [40.72971, 0.605938], [40.916316, 0.284791], [41.10464, -0.458793], [41.294706, -1.09731], [41.486538, -1.48767], [41.68016, -1.52817], [41.875598, -1.71426], [42.072878, -1.68188], [42.272025, -1.53931], [42.473066, -1.20754], [42.676029, -0.875165], [42.880941, -0.126271], [43.08783, 0.49989], [43.296725, 1.26613], [43.507656, 2.20845], [43.720651, 3.38159], [43.935743, 4.77159], [44.152961, 6.62725], [44.372338, 8.41214], [44.593906, 10.1897], [44.817698, 11.6553], [45.0174, 12.06], [45.043747, 12.0235], [45.272088, 11.5813], [45.502756, 10.4064], [45.735786, 8.88617], [45.971215, 6.97054], [46.209081, 5.17873], [46.449422, 3.41016], [46.692275, 2.06651], [46.937681, 0.971746], [47.18568, 0.294752], [47.436314, 0.243855], [47.689625, 0.133811], [47.945656, 0.0920391], [48.20445, 0.178316], [48.466054, 0.107842], [48.730512, -0.0688978], [48.997873, -0.506189], [49.268183, -0.765582], [49.541492, -0.766044], [49.817851, -0.866552], [50.09731, -0.725761], [50.379922, -0.782333], [50.66574, -0.465193], [50.954821, 0.0137577], [51.247219, 0.556895], [51.542992, 1.03211], [51.842199, 1.23251], [52.1449, 1.28058], [52.451157, 1.36771], [52.761032, 1.25777], [53.074591, 1.17891], [53.391898, 0.89861], [53.713023, 0.629371], [54.038034, 0.688854], [54.367002, 0.745147], [54.7, 0.555415], [55.057082, 0.251188], [55.418857, 0.0333267], [55.785418, -0.23695], [56.15686, -0.583133], [56.533282, -0.687602], [56.914784, -0.920658], [57.30147, -0.979001], [57.693446, -0.701129], [58.090822, -0.501955], [58.49371, -0.144859], [58.902226, 0.18339], [59.316487, 0.688048], [59.736617, 1.13838], [60.162741, 1.32724], [60.594988, 1.21253], [61.033491, 0.876775], [61.478387, 0.825726], [61.929817, 0.752126], [62.387925, 0.414263], [62.852861, -0.036598], [63.324779, -0.710854], [63.803837, -1.26023], [64.290198, -1.38824], [64.784032, -1.16798], [65.28551, -0.873696], [65.794813, -0.758115], [66.312125, -0.722994], [66.837636, -0.575292], [67.371542, -0.0937267], [67.914047, 0.131002], [68.46536, 0.0362319], [69.025697, -0.153908], [69.595282, -0.228724], [70.174345, -0.368448], [70.763125, -0.504723], [71.361868, -0.586254], [71.970831, -0.139137], [72.590275, 0.309363], [73.220476, 0.402922], [73.861714, 0.134046], [74.514283, 0.120051], [75.178486, 0.210312], [75.854637, 0.166481], [76.54306, -0.135899], [77.244094, -0.333561], [77.958087, -0.392786], [78.685403, -0.661081], [79.426417, -0.935799], [80.181522, -0.983486], [80.951121, -1.17723], [81.735638, -1.01261], [82.535509, -1.3056], [83.351189, -1.56731], [84.183154, -1.58186], [85.031894, -1.33867], [85.897922, -1.01983], [86.781773, -0.838244], [87.684001, -0.499453], [88.605187, 0.181125], [89.545934, 0.825762], [90.506871, 1.50496], [91.488656, 1.53804], [92.491975, 1.50234], [93.517544, 1.44989], [94.566111, 1.56351], [95.638459, 1.55619], [96.735406, 1.17408], [97.857809, 0.470671], [99.006563, -0.344449], [100.18261, -0.857652], [101.38693, -1.33512], [102.62056, -1.54617], [103.88457, -1.74247], [105.18012, -1.64158], [106.50838, -1.76453], [107.87063, -1.7469], [109.26817, -1.77449], [110.7024, -1.54691], [112.17478, -1.18427], [113.68685, -0.691661], [115.24025, -0.354497], [116.83668, -0.152128], [118.47797, -0.203676], [120.16602, -0.13557], [121.90288, -0.0769057], [123.69068, -0.103296], [125.53169, -0.270057], [127.42834, -0.322078], [129.38318, -0.352582], [131.39894, 0.0929345], [133.47849, 0.341683], [135.62493, 0.64034], [137.84153, 0.444908], [140.13179, 0.423792], [142.49944, 0.54689], [144.94847, 0.803865], [147.48316, 0.633097], [150.10806, 0.358741], [152.8281, 0.0758607], [155.64854, 0.136523], [158.57503, 0.00733483], [161.61368, -0.217297], [164.77106, -0.635216], [168.05426, -0.960961], [171.47097, -1.32146], [175.02949, -1.46781], [178.73884, -1.59249], [182.60882, -1.51512], [186.65009, -1.00382], [190.87427, -0.74684], [195.29409, -0.693959], [199.92345, -0.552802], [204.7776, -0.402925], [209.87334, -0.390762], [215.22916, -0.0673881], [220.8655, 0.0706726], [226.80497, 0.195735], [233.07272, 0.521772], [239.69674, 0.838785], [246.70828, 1.21598], [254.14238, 1.0211], [262.03843, 0.668162], [270.44086, 0.476698], [279.4, 0.292081]]
---

## Plain-language summary

A faint source appears to speed up against the background stars as the James Webb Space Telescope changes its viewpoint. If three detections belong together, that change places the object about 45 times as far from the Solar System’s center of mass as Earth is from the Sun.

## Introduction

[Eduardo et al. (2026)](https://arxiv.org/abs/2609.09044) reported JPB25 as a possible trans-Neptunian object at 54.7–279.4 astronomical units (au) and questioned the link between detections. Their Table 1 lists two survey epochs but three observation times, including two visits 11 hours apart on 4 February 2023.

## Methods

We searched [Webb program 1568](https://doi.org/10.17909/ekq3-rz42) at those times and fitted a moving point source to six integrations per visit. We used Webb’s position and light travel time to predict the middle position B from the first and last positions A and C at each trial distance. B also helped select the candidate, so this test reuses the discovery data.

## Results

The 6.09-day observation arc gives **45.02 ± 0.17 au** from the Solar System barycenter, assuming zero radial velocity and 3.8 milliarcseconds of registration uncertainty per coordinate. A 30-milliarcsecond assumption raises the distance error to 1.02 au. At 54.7 au even the closest prediction across the sampled bound radial speeds misses B by 0.32″.

| Visit | UTC midpoint | Detector | Signal-to-noise |
| --- | --- | --- | ---: |
| A | 29 Jan 12:08 | B1 | 7.3 |
| B | 4 Feb 03:07 | B2 | 12.4 |
| C | 4 Feb 14:15 | B1 | 9.0 |

## Discussion

A and C closely reproduce the orbital limits in Table 1, although 28 of 256 shifted catalogs give comparably ranked links. The source moves within B and C. Within A a stationary source fits just as well, and the north component of the measured motion differs from the prediction by 3.1 formal standard errors. We excluded 24 January, when a separate search found no signal at the fixed prediction and an ambiguous nearby peak. A direct comparison with the [discovery team’s astrometry](https://doi.org/10.11570/26.0008) is needed before assigning this distance to JPB25.
