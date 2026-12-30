---
id: dso0654-kuiper-belt-tno-38-au-2018-2019
name: DSO0654
short_description: Kuiper belt object 38 au from the Sun in 2019, tilt 6.5°; the length of its orbit is still open
claim: 'Candidate Kuiper belt object DSO0654: 38.1 au from the Sun in 2018, i 6.51°, H_V about 7.6 (roughly 90-200 km), measured in 13 single archival exposures on 3 nights, 2018-04-27 to 2019-05-16 (13 months). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:16:29.695_0000CT7b), not yet designated.'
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
  ra_deg: 246.251288
  dec_deg: -22.563421
  epoch_mjd: 58235.13057
identifiers:
- DSO0654 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0654-kuiper-belt-tno-38-au-2018-2019/2018-04-27.webp
    label: DECam i · 2018-04-27 · 10 arcsec wide
  - src: findings/assets/dso0654-kuiper-belt-tno-38-au-2018-2019/2019-05-15.webp
    label: DECam i · 2019-05-15 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 38.1 au from the Sun in 2018, i 6.51°
  dim: a is 36.5 au or more; the shape of the orbit is open
- label: size
  value: roughly 90-200 km
  dim: H_V about 7.6; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: i 22.7, z 22.5
  dim: median magnitudes in the archival images
- label: positions
  value: 13 single exposures on 3 nights, all sent to the MPC
  dim: 2018-04-27 to 2019-05-16 (13 months)
viewer_data:
  export_pill: DSO0654 · 38.1 au from the Sun in 2018, i 6.51°
  el:
    a: 39.0485
    e: 0.26522
    i: 6.5078
    node: 255.1557
    peri: 253.326
    M0: 69.77394
    n: 0.0040392221
    epoch: 2458619.5
  obs_jd:
  - 2458235.63057
  - 2458235.85668
  - 2458235.88417
  - 2458235.91634
  - 2458618.72925
  - 2458618.73166
  - 2458618.73891
  - 2458618.74134
  - 2458619.84608
  - 2458619.8485
  - 2458619.85094
  - 2458619.85336
  - 2458619.85577
reproduce:
  command: null
  files:
  - path: findings/code/dso0654-kuiper-belt-tno-38-au-2018-2019/decam2018_2019_dso0654_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2018A-0059 and 2019A-0060 at CTIO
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
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T07:16:29.695_0000CT7b by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 200 km across. It was 38.1 au from the Sun in 2018 and 2019, on an orbit tilted 6.5°. Our three nights over 13 months do not fix the length of the orbit: the average distance could be 36.5 au or much more. There is a 1 to 3 percent chance that the night of 2018 shows a different object.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2019 May 15 and 16. The orbits allowed by those two nights left a narrow line of possible places in images of April 2018, and the object was found on it. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirteen exposures on three nights fit one orbit with a typical miss of 0.05 arcsec. In 2018 it has the right motion and the same brightness. Orbit: 38.1 au from the Sun in 2018, i 6.51°. Brightness: i 22.7, z 22.5, which at this distance gives H_V about 7.6.

## Discussion
Images from a third year would fix the orbit. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:16:29.695_0000CT7b); no designation yet. The orbit drawn in the viewer is the best fit, but many others fit almost as well.

## Corrections
