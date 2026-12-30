---
id: dso0984-steep-tno-43-au-2015
name: DSO0984
short_description: Small object beyond Neptune on a steep orbit, tilt 33° to 38°, 42 to 43 au from the Sun in 2015; seen for 38 days
claim: 'Candidate trans-Neptunian object DSO0984: 42.2 to 43.2 au from the Sun in 2015, i 33° to 38°, H_V about 8.2 (roughly 70-150 km), measured in 18 single archival exposures on 3 nights, 2015-01-16 to 2015-02-23 (38 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:56:40.077_0000CT9s), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-29'
viewer: solar-orbit
coords:
  ra_deg: 162.568057
  dec_deg: 13.459213
  epoch_mjd: 57038.60703
identifiers:
- DSO0984 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0984-steep-tno-43-au-2015/2015-01-17.webp
    label: CFHT g · 2015-01-17 · 7.2 arcsec wide
  - src: findings/assets/dso0984-steep-tno-43-au-2015/2015-02-23.webp
    label: CFHT g · 2015-02-23 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 42.2 to 43.2 au from the Sun in 2015, i 33° to 38°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.6, r 24.1
  dim: median magnitudes in the archival images
- label: positions
  value: 18 single exposures on 3 nights, all sent to the MPC
  dim: 2015-01-16 to 2015-02-23 (38 days)
viewer_data:
  export_pill: DSO0984 · 42.2 to 43.2 au from the Sun in 2015, i 33° to 38°
  el:
    a: 42.5752
    e: 0.01358
    i: 35.1443
    node: 150.0214
    peri: 105.473
    M0: 265.68279
    n: 0.0035478823
    epoch: 2457040.5
  obs_jd:
  - 2457039.10703
  - 2457039.11161
  - 2457039.12086
  - 2457039.12716
  - 2457039.13176
  - 2457039.13637
  - 2457040.09126
  - 2457040.09586
  - 2457040.10047
  - 2457040.10972
  - 2457040.11433
  - 2457040.11894
  - 2457076.87642
  - 2457076.88568
  - 2457076.89033
  - 2457076.89496
  - 2457076.89962
  - 2457076.90434
reproduce:
  command: null
  files:
  - path: findings/code/dso0984-steep-tno-43-au-2015/cfht2015_dso0984_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programmes 14BP07 and 15AP08)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-30'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T09:56:40.077_0000CT9s by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 70 to 150 km across, on a steep orbit tilted 33° to 38°. It was 42 to 43 au from the Sun in early 2015. We have images from three nights within 38 days only, so we do not know yet how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of January and February 2015, by joining the tracks of three nights that fit one orbit. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eighteen exposures on three nights fit one orbit with a typical miss of 0.03 arcsec. Orbit: 42.2 to 43.2 au from the Sun in 2015, i 33° to 38°. Brightness: g 24.6, r 24.1, which at this distance gives H_V about 8.2.

## Discussion
The object has not been looked for in other years. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T09:56:40.077_0000CT9s); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
