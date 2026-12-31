---
id: dso1023-tilted-kuiper-belt-tno-36-au-2017
name: DSO1023
short_description: Small object beyond Neptune, 36 au from the Sun in 2017, tilt 19°; seen for 20 days, orbit roughly known
claim: 'Candidate Kuiper belt object DSO1023: a about 41 au, i 18.60°, H_V 9.1 to 9.2 (roughly 40-100 km), measured in 21 single archival exposures on 3 nights, 2017-05-04 to 2017-05-24 (20 days). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T09:14:27.596_0000CTUB), not yet designated.'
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
  ra_deg: 230.076141
  dec_deg: 1.411818
  epoch_mjd: 57877.48657
identifiers:
- DSO1023 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1023-tilted-kuiper-belt-tno-36-au-2017/2017-05-04.webp
    label: CFHT r · 2017-05-04 · 7.2 arcsec wide
  - src: findings/assets/dso1023-tilted-kuiper-belt-tno-36-au-2017/2017-05-21.webp
    label: CFHT r · 2017-05-21 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a about 41 au, i 18.60°
  dim: 36.0 au from the Sun in 2017; average distance 38 to 49 au, best fit 40.7 au, e 0.14
- label: size
  value: roughly 40-100 km
  dim: H_V 9.1 to 9.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.0, r 24.5
  dim: median magnitudes in the archival images
- label: positions
  value: 21 single exposures on 3 nights, all sent to the MPC
  dim: 2017-05-04 to 2017-05-24 (20 days)
viewer_data:
  export_pill: DSO1023 · a about 41 au, i 18.60°
  el:
    a: 40.5364
    e: 0.11534
    i: 18.599
    node: 137.1816
    peri: 74.457
    M0: 12.30428
    n: 0.0038188874
    epoch: 2457894.5
  obs_jd:
  - 2457877.98657
  - 2457877.9916
  - 2457877.9956
  - 2457877.9996
  - 2457894.87593
  - 2457894.88016
  - 2457894.88439
  - 2457894.88861
  - 2457894.89284
  - 2457894.89707
  - 2457894.9022
  - 2457894.9062
  - 2457894.9102
  - 2457894.91419
  - 2457894.91818
  - 2457897.97711
  - 2457897.98134
  - 2457897.98557
  - 2457897.99059
  - 2457897.99459
  - 2457897.99858
reproduce:
  command: null
  files:
  - path: findings/code/dso1023-tilted-kuiper-belt-tno-36-au-2017/cfht2017_dso1023_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 17AF20)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match.
reported_to: MPC, submission 2026-12-31T09:14:27.596_0000CTUB by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 40 to 100 km across. It was 36.0 au from the Sun in May 2017, on an orbit tilted 19°. Our images cover 20 days, enough for a rough orbit: the average distance is 38 to 49 au, most likely about 41 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2017 May 4, 21 and 24. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-one exposures on three nights fit one orbit with a typical miss of 0.05 arcsec. Orbit: a about 41 au, i 18.60°. Brightness: g 25.0, r 24.5, which at this distance gives H_V 9.1 to 9.2.

## Discussion
The known object 2026 GK133 is in the same images and is a different one. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-31T09:14:27.596_0000CTUB); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
