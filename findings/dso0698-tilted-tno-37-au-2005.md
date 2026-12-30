---
id: dso0698-tilted-tno-37-au-2005
name: DSO0698
short_description: Small object beyond Neptune, 37 to 38 au from the Sun in 2005, tilt 18° to 20°; seen for 31 days
claim: 'Candidate trans-Neptunian object DSO0698: 37.1 to 37.7 au from the Sun in 2005, i 18° to 20°, H_V about 9.4 (roughly 40-90 km), measured in 10 single archival exposures on 3 nights, 2005-08-04 to 2005-09-04 (31 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:29:37.932_0000CTB2), not yet designated.'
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
  ra_deg: 334.331007
  dec_deg: -17.4498
  epoch_mjd: 53586.45651
identifiers:
- DSO0698 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0698-tilted-tno-37-au-2005/2005-09-04.webp
    label: CFHT r · 2005-09-04 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 37.1 to 37.7 au from the Sun in 2005, i 18° to 20°
  dim: a is 36 to 43 au; the shape of the orbit is open
- label: size
  value: roughly 40-90 km
  dim: H_V about 9.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.5, i 24.4
  dim: median magnitudes in the archival images
- label: positions
  value: 10 single exposures on 3 nights, all sent to the MPC
  dim: 2005-08-04 to 2005-09-04 (31 days)
viewer_data:
  export_pill: DSO0698 · 37.1 to 37.7 au from the Sun in 2005, i 18° to 20°
  el:
    a: 37.6195
    e: 0.00309
    i: 19.5091
    node: 131.5893
    peri: 253.194
    M0: 306.07645
    n: 0.0042715387
    epoch: 2453617.5
  obs_jd:
  - 2453586.95651
  - 2453609.86622
  - 2453609.88607
  - 2453609.90463
  - 2453617.85805
  - 2453617.87126
  - 2453617.87789
  - 2453617.88453
  - 2453617.90169
  - 2453617.90992
reproduce:
  command: null
  files:
  - path: findings/code/dso0698-tilted-tno-37-au-2005/cfhtls2005_dso0698_submit.psv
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
reported_to: MPC, submission 2026-12-30T10:29:37.932_0000CTB2 by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 40 to 90 km across. It was 37 to 38 au from the Sun in August 2005, on an orbit tilted 18° to 20°. The average distance is 36 to 43 au. We have images from three nights within 31 days only, so the shape of the orbit is open.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of August and September 2005. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Ten exposures on three nights fit one orbit with a typical miss of 0.09 arcsec. Orbit: 37.1 to 37.7 au from the Sun in 2005, i 18° to 20°. Brightness: r 24.5, i 24.4, which at this distance gives H_V about 9.4.

## Discussion
The object is faint: eight of the ten positions are below 6 times the noise near the object. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:29:37.932_0000CTB2); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
