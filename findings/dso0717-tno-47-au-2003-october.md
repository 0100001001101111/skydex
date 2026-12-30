---
id: dso0717-tno-47-au-2003-october
name: DSO0717
short_description: Object beyond Neptune, 46.7 au from the Sun in 2003, tilt 7.2°; seen for 29 days
claim: 'Candidate trans-Neptunian object DSO0717: 46.7 au from the Sun in 2003, i 7.24°, H_V about 7.9 (roughly 80-170 km), measured in 41 single archival exposures on 7 nights, 2003-10-01 to 2003-10-30 (29 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:12:47.676_0000CTA1), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-26'
viewer: solar-orbit
coords:
  ra_deg: 334.350357
  dec_deg: -17.895701
  epoch_mjd: 52913.25103
identifiers:
- DSO0717 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0717-tno-47-au-2003-october/2003-10-22.webp
    label: CFHT i · 2003-10-22 · 7.2 arcsec wide
  - src: findings/assets/dso0717-tno-47-au-2003-october/2003-10-27.webp
    label: CFHT r · 2003-10-27 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 46.7 au from the Sun in 2003, i 7.24°
  dim: a is more than about 44 au; the shape of the orbit is open
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.2, i 24.1
  dim: median magnitudes in the archival images
- label: positions
  value: 41 single exposures on 7 nights, all sent to the MPC
  dim: 2003-10-01 to 2003-10-30 (29 days)
viewer_data:
  export_pill: DSO0717 · 46.7 au from the Sun in 2003, i 7.24°
  el:
    a: 44.441
    e: 0.05079
    i: 7.2263
    node: 83.3524
    peri: 83.226
    M0: 162.51398
    n: 0.0033268075
    epoch: 2452934.5
  obs_jd:
  - 2452913.75103
  - 2452913.81858
  - 2452913.83585
  - 2452913.84246
  - 2452913.8493
  - 2452913.85593
  - 2452913.86267
  - 2452916.75113
  - 2452916.75594
  - 2452916.76071
  - 2452916.76549
  - 2452930.75581
  - 2452934.80283
  - 2452934.80944
  - 2452934.81604
  - 2452934.82265
  - 2452934.82926
  - 2452934.83575
  - 2452934.84774
  - 2452934.8525
  - 2452934.85726
  - 2452934.86201
  - 2452934.86676
  - 2452938.74038
  - 2452938.74698
  - 2452938.75358
  - 2452938.76019
  - 2452938.7668
  - 2452938.77339
  - 2452938.78
  - 2452938.85655
  - 2452939.75074
  - 2452939.76173
  - 2452939.76648
  - 2452939.77125
  - 2452942.70826
  - 2452942.72146
  - 2452942.73467
  - 2452942.74127
  - 2452942.77489
  - 2452942.78439
reproduce:
  command: null
  files:
  - path: findings/code/dso0717-tno-47-au-2003-october/cfhtls2003_dso0717_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime)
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
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T10:12:47.676_0000CTA1 by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 80 to 170 km across. It was 46.7 au from the Sun in October 2003, on an orbit tilted 7.2°. Its average distance is more than about 44 au. We have images from 29 days only, so we do not know yet how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of October 2003. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty-one exposures on seven nights fit one orbit with a typical miss of 0.10 arcsec. Orbit: 46.7 au from the Sun in 2003, i 7.24°. Brightness: r 24.2, i 24.1, which at this distance gives H_V about 7.9.

## Discussion
Many of the positions are weak, 4 to 6 times the noise. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:12:47.676_0000CTA1); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
