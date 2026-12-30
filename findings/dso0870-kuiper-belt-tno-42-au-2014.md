---
id: dso0870-kuiper-belt-tno-42-au-2014
name: DSO0870
short_description: Kuiper belt object 42 au from the Sun in 2014, tilt 11.5°; seen for one month, the rest of the orbit is open
claim: 'Candidate Kuiper belt object DSO0870: 42.0 to 42.7 au from the Sun in 2014, i 11.5°, H_V about 8.0 (roughly 70-170 km), measured in 8 positions on 4 nights, 2014-03-21 to 2014-04-21 (31 days); all eight positions come from added images. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T05:38:59.362_0000CT5X), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-27'
viewer: solar-orbit
coords:
  ra_deg: 131.98475
  dec_deg: 12.856541
  epoch_mjd: 56737.00309
identifiers:
- DSO0870 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0870-kuiper-belt-tno-42-au-2014/2014-03-22.webp
    label: DECam i, sum of 3 · 2014-03-22 · 30 arcsec wide
  - src: findings/assets/dso0870-kuiper-belt-tno-42-au-2014/2014-04-21.webp
    label: DECam i, sum of 3 · 2014-04-21 · 30 arcsec wide
summary_rows:
- label: orbit
  value: 42.0 to 42.7 au from the Sun in 2014, i 11.5°
  dim: a is 37.7 au or more; the shape of the orbit is open
- label: size
  value: roughly 70-170 km
  dim: H_V about 8.0; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.4, r 24.0, i 23.6, z 23.4
  dim: median magnitudes in the archival images
- label: positions
  value: 8 positions on 4 nights, all sent to the MPC
  dim: 2014-03-21 to 2014-04-21 (31 days); all eight positions come from added images
viewer_data:
  export_pill: DSO0870 · 42.0 to 42.7 au from the Sun in 2014, i 11.5°
  el:
    a: 38.2604
    e: 0.1042
    i: 11.4814
    node: 287.758
    peri: 33.451
    M0: 169.15116
    n: 0.00416466
    epoch: 2456739.5
  obs_jd:
  - 2456737.50309
  - 2456737.58021
  - 2456738.57292
  - 2456738.59481
  - 2456739.49823
  - 2456768.49934
  - 2456768.506
  - 2456768.51384
reproduce:
  command: null
  files:
  - path: findings/code/dso0870-kuiper-belt-tno-42-au-2014/decam2014_dso0870_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0339 and 2014A-0306 at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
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
reported_to: MPC, submission 2026-12-30T05:38:59.362_0000CT5X by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 70 to 170 km across. We have images from March and April 2014 only. They show that it was 42.0 to 42.7 au from the Sun on an orbit tilted 11.5°. One month is too short to tell how long or how oval the orbit is. The April images show the object only after several of them are added together.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing public images of several nights with each other, removing everything that stays in place and linking what is left into tracks. The orbit from March then led to it in added images of April. Positions were measured against Gaia DR3 stars; all eight positions come from added images. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eight positions on four nights fit one orbit. The chance that the April source is another object is about 1 in 500 or less. Orbit: 42.0 to 42.7 au from the Sun in 2014, i 11.5°. Brightness: g 24.4, r 24.0, i 23.6, z 23.4, which at this distance gives H_V about 8.0.

## Discussion
Images from another year would settle the orbit. A search of images of 2015 to 2018 found nothing certain. F. Liao uploaded the positions to the MPC (2026-12-30T05:38:59.362_0000CT5X); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
