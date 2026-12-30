---
id: dso1003-distant-object-27-37-au-2013
name: DSO1003
short_description: Small object near or beyond Neptune’s distance, 27 to 37 au from the Sun in 2013; orbit not known yet
claim: 'Candidate distant minor planet DSO1003: 27 to 37 au from the Sun in February 2013, H_V 8.8 to 10.1 (roughly 30-120 km), measured in 9 single archival exposures on 3 nights, 2013-02-08 to 2013-02-13 (5.0 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:38:06.296_0000CTBd), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-30'
viewer: solar-orbit
coords:
  ra_deg: 129.431007
  dec_deg: 28.567864
  epoch_mjd: 56331.37802
identifiers:
- DSO1003 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1003-distant-object-27-37-au-2013/2013-02-09.webp
    label: CFHT r · 2013-02-09 · 7.2 arcsec wide
  - src: findings/assets/dso1003-distant-object-27-37-au-2013/2013-02-13.webp
    label: CFHT r · 2013-02-13 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 27 to 37 au from the Sun in February 2013
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 30-120 km
  dim: H_V 8.8 to 10.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.7, r 24.2
  dim: median magnitudes in the archival images
- label: positions
  value: 9 single exposures on 3 nights, all sent to the MPC
  dim: 2013-02-08 to 2013-02-13 (5.0 days)
viewer_data:
  export_pill: DSO1003 · 27 to 37 au from the Sun in February 2013
  el:
    a: 30.7684
    e: 0.01274
    i: 20.7383
    node: 330.9632
    peri: 22.908
    M0: 128.41148
    n: 0.0057749427
    epoch: 2456332.5
  obs_jd:
  - 2456331.87802
  - 2456331.89051
  - 2456331.89593
  - 2456332.89856
  - 2456332.90398
  - 2456332.91482
  - 2456336.87824
  - 2456336.90202
  - 2456336.90745
reproduce:
  command: null
  files:
  - path: findings/code/dso1003-distant-object-27-37-au-2013/cfht2013_dso1003_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 13AK01)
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
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T10:38:06.296_0000CTBd by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 30 to 120 km across, near or beyond Neptune’s distance. It was 27 to 37 au from the Sun in February 2013, on an orbit tilted at least 13°. We have images from three nights within five days only, so its orbit is not known yet.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of the galaxy cluster Abell 690 from 2013 February 8, 9 and 13. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nine exposures on three nights fit one orbit with a typical miss of 0.05 arcsec. Orbit: 27 to 37 au from the Sun in February 2013. Brightness: g 24.7, r 24.2, which at this distance gives H_V 8.8 to 10.1.

## Discussion
The object is faint, 7 to 10 times the noise in each image. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:38:06.296_0000CTBd); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
