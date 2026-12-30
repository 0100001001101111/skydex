---
id: dso0708-tilted-kuiper-belt-tno-2007
name: DSO0708
short_description: 'Small Kuiper belt object: about 37 to 49 au, tilt 19°, about 285 years per lap; seen for 37 days near its closest point'
claim: 'Candidate Kuiper belt object DSO0708: a 43.3 au, e 0.14, i 19.1°, H_V about 8.4 (roughly 60-140 km), measured in 43 single archival exposures on 6 nights, 2007-08-08 to 2007-09-14 (37 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:23:23.455_0000CTAc), not yet designated.'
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
  ra_deg: 334.147026
  dec_deg: -17.512991
  epoch_mjd: 54320.40893
identifiers:
- DSO0708 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0708-tilted-kuiper-belt-tno-2007/2007-09-05.webp
    label: CFHT r · 2007-09-05 · 7.2 arcsec wide
  - src: findings/assets/dso0708-tilted-kuiper-belt-tno-2007/2007-09-14.webp
    label: CFHT r · 2007-09-14 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 43.3 au, e 0.14, i 19.1°
  dim: about 37 to 49 au from the Sun, about 285 years per lap; 37.1 au in 2007
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 43 single exposures on 6 nights, all sent to the MPC
  dim: 2007-08-08 to 2007-09-14 (37 days)
viewer_data:
  export_pill: DSO0708 · a 43.3 au, e 0.14, i 19.1°
  el:
    a: 43.2596
    e: 0.14248
    i: 19.1155
    node: 131.1049
    peri: 192.06
    M0: 5.41404
    n: 0.0034640221
    epoch: 2454348.5
  obs_jd:
  - 2454320.90893
  - 2454320.91435
  - 2454320.92523
  - 2454320.93065
  - 2454320.93812
  - 2454320.94358
  - 2454323.91408
  - 2454323.91951
  - 2454323.92493
  - 2454323.93037
  - 2454323.93579
  - 2454323.94122
  - 2454323.94667
  - 2454326.85509
  - 2454326.86051
  - 2454326.86593
  - 2454326.87136
  - 2454326.87678
  - 2454326.8822
  - 2454326.88763
  - 2454348.81011
  - 2454348.81552
  - 2454348.82094
  - 2454348.82636
  - 2454348.83178
  - 2454348.83722
  - 2454348.84264
  - 2454352.80103
  - 2454352.80654
  - 2454352.8266
  - 2454352.89062
  - 2454352.89603
  - 2454352.90693
  - 2454352.9232
  - 2454357.85198
  - 2454357.8574
  - 2454357.86282
  - 2454357.86824
  - 2454357.87369
  - 2454357.87911
  - 2454357.88453
  - 2454357.88995
  - 2454357.89537
reproduce:
  command: null
  files:
  - path: findings/code/dso0708-tilted-kuiper-belt-tno-2007/cfhtls2007_dso0708_v2_submit.psv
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
reported_to: MPC, submission 2026-12-30T10:23:23.455_0000CTAc by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 60 to 140 km across. It moves between about 37 and 49 au from the Sun, tilted 19°, in about 285 years. In 2007 it was 37.1 au away, close to its nearest point. Of 3,105 known objects at Kuiper belt distances, 710 are tilted 18° or more. Our images cover only 37 days, so these numbers are still rough.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of August and September 2007. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty-three exposures on six nights fit one orbit with a typical miss of 0.06 arcsec. The average distance is 43.3 ± 0.4 au. Orbit: a 43.3 au, e 0.14, i 19.1°. Brightness: r 23.7, which at this distance gives H_V about 8.4.

## Discussion
The object has not been found in other years. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:23:23.455_0000CTAc); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
