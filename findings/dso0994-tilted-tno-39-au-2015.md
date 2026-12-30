---
id: dso0994-tilted-tno-39-au-2015
name: DSO0994
short_description: Small object beyond Neptune on a steep orbit, tilt about 35°, 38 to 39 au from the Sun in 2015; seen for 22 days
claim: 'Candidate trans-Neptunian object DSO0994: 38 to 39 au from the Sun in 2015, i about 35°, H_V about 8.2 (roughly 70-150 km), measured in 14 single archival exposures on 3 nights, 2015-01-25 to 2015-02-16 (22 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:04:01.373_0000CT8h), not yet designated.'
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
  ra_deg: 159.155661
  dec_deg: 21.921378
  epoch_mjd: 57047.42544
identifiers:
- DSO0994 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0994-tilted-tno-39-au-2015/2015-01-25.webp
    label: CFHT r · 2015-01-25 · 7.2 arcsec wide
  - src: findings/assets/dso0994-tilted-tno-39-au-2015/2015-02-16.webp
    label: CFHT g · 2015-02-16 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 38 to 39 au from the Sun in 2015, i about 35°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.3, r 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 14 single exposures on 3 nights, all sent to the MPC
  dim: 2015-01-25 to 2015-02-16 (22 days)
viewer_data:
  export_pill: DSO0994 · 38 to 39 au from the Sun in 2015, i about 35°
  el:
    a: 42.5001
    e: 0.0813
    i: 36.6808
    node: 348.2813
    peri: 164.58
    M0: 355.92856
    n: 0.0035572846
    epoch: 2457049.5
  obs_jd:
  - 2457047.92544
  - 2457047.93004
  - 2457047.93465
  - 2457047.93926
  - 2457047.95306
  - 2457049.93061
  - 2457049.93521
  - 2457049.93984
  - 2457049.94442
  - 2457049.94903
  - 2457049.95366
  - 2457049.95826
  - 2457069.92476
  - 2457069.92937
reproduce:
  command: null
  files:
  - path: findings/code/dso0994-tilted-tno-39-au-2015/cfht2015_dso0994_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programmes 14BP08 and 15AP07)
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
reported_to: MPC, submission 2026-12-30T09:04:01.373_0000CT8h by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 70 to 150 km across, on an orbit tilted about 35°. It was 38 to 39 au from the Sun in early 2015. We have images from three nights within 22 days only, so we do not know yet how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of 2015 January 25 and 27, and again on February 16 at the place these nights allow. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fourteen exposures on three nights fit one orbit with a typical miss of 0.04 arcsec. Orbit: 38 to 39 au from the Sun in 2015, i about 35°. Brightness: g 24.3, r 23.7, which at this distance gives H_V about 8.2.

## Discussion
The tilt is known to about 3°. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T09:04:01.373_0000CT8h); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
