---
id: dso0986-tilted-tno-40-au-2015
name: DSO0986
short_description: Small object beyond Neptune, 40 to 41 au from the Sun in 2015, tilt 14° to 16°; seen for 38 days
claim: 'Candidate trans-Neptunian object DSO0986: 39.7 to 40.7 au from the Sun in 2015, i 14° to 16°, H_V about 8.9 (roughly 50-110 km), measured in 16 single archival exposures on 3 nights, 2015-01-16 to 2015-02-23 (38 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:04:55.021_0000CT9y), not yet designated.'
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
  ra_deg: 162.88837
  dec_deg: 13.489649
  epoch_mjd: 57038.61161
identifiers:
- DSO0986 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0986-tilted-tno-40-au-2015/2015-01-17.webp
    label: CFHT g · 2015-01-17 · 7.2 arcsec wide
  - src: findings/assets/dso0986-tilted-tno-40-au-2015/2015-02-23.webp
    label: CFHT g · 2015-02-23 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 39.7 to 40.7 au from the Sun in 2015, i 14° to 16°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 50-110 km
  dim: H_V about 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.1, r 24.6
  dim: median magnitudes in the archival images
- label: positions
  value: 16 single exposures on 3 nights, all sent to the MPC
  dim: 2015-01-16 to 2015-02-23 (38 days)
viewer_data:
  export_pill: DSO0986 · 39.7 to 40.7 au from the Sun in 2015, i 14° to 16°
  el:
    a: 40.5804
    e: 0.01739
    i: 14.7774
    node: 136.0966
    peri: 92.495
    M0: 292.07051
    n: 0.0038126701
    epoch: 2457040.5
  obs_jd:
  - 2457039.11161
  - 2457039.11624
  - 2457039.12086
  - 2457039.12716
  - 2457039.13637
  - 2457040.09126
  - 2457040.09586
  - 2457040.10047
  - 2457040.10972
  - 2457040.11894
  - 2457076.87642
  - 2457076.88106
  - 2457076.88568
  - 2457076.89033
  - 2457076.89496
  - 2457076.90434
reproduce:
  command: null
  files:
  - path: findings/code/dso0986-tilted-tno-40-au-2015/cfht2015_dso0986_submit.psv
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
reported_to: MPC, submission 2026-12-30T10:04:55.021_0000CT9y by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 50 to 110 km across. It was 40 to 41 au from the Sun in early 2015, on an orbit tilted 14° to 16°. We have images from three nights within 38 days only, so we do not know yet how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of January and February 2015, by joining the tracks of three nights that fit one orbit. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Sixteen exposures on three nights fit one orbit with a typical miss of 0.05 arcsec. Orbit: 39.7 to 40.7 au from the Sun in 2015, i 14° to 16°. Brightness: g 25.1, r 24.6, which at this distance gives H_V about 8.9.

## Discussion
The object has not been looked for in other years. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:04:55.021_0000CT9y); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
