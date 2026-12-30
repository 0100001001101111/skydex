---
id: dso0706-tno-in-3-2-resonance-2007-2019
name: DSO0706
short_description: 'Object near Pluto’s average distance: 34.5 to 44 au, tilt 7.8°, 247 years per lap, images over 12 years'
claim: 'Candidate trans-Neptunian object DSO0706: a 39.41 au, e 0.124, i 7.78°, H_V about 7.9 (roughly 80-170 km), measured in 72 single archival exposures on 21 nights, 2007-06-11 to 2019-09-26 (12.3 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet RL025Qn (2025, reported by others) is the same object. Positions submitted to the MPC (2026-12-30T09:45:00.433_0000CT9m), not yet designated.'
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
  ra_deg: 334.381062
  dec_deg: -17.776806
  epoch_mjd: 54262.54748
identifiers:
- DSO0706 (MPC trkSub)
- RL025Qn (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0706-tno-in-3-2-resonance-2007-2019/2007-08-11.webp
    label: CFHT r · 2007-08-11 · 7.2 arcsec wide
  - src: findings/assets/dso0706-tno-in-3-2-resonance-2007-2019/2008-08-30.webp
    label: CFHT i · 2008-08-30 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 39.41 au, e 0.124, i 7.78°
  dim: 34.5 to 44.3 au from the Sun, 247 years per lap, now 42.4 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.6, r 24.0, VR 23.9, i 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 72 single exposures on 21 nights, all sent to the MPC
  dim: 2007-06-11 to 2019-09-26 (12.3 years)
viewer_data:
  export_pill: DSO0706 · a 39.41 au, e 0.124, i 7.78°
  el:
    a: 39.4061
    e: 0.12385
    i: 7.7814
    node: 26.7923
    peri: 98.156
    M0: 209.77566
    n: 0.0039843635
    epoch: 2454320.5
  obs_jd:
  - 2454263.04748
  - 2454263.05554
  - 2454263.0596
  - 2454263.09322
  - 2454264.04017
  - 2454264.04823
  - 2454264.05226
  - 2454264.05629
  - 2454264.06033
  - 2454264.06558
  - 2454264.0703
  - 2454264.08448
  - 2454264.0892
  - 2454307.99171
  - 2454307.99713
  - 2454308.00254
  - 2454308.00801
  - 2454308.01343
  - 2454308.01891
  - 2454308.02433
  - 2454320.90893
  - 2454320.91435
  - 2454320.91978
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
  - 2454331.85281
  - 2454331.86364
  - 2454331.86911
  - 2454331.87453
  - 2454331.87995
  - 2454331.88537
  - 2454708.91324
  - 2454708.91796
  - 2454708.92269
  - 2454708.92742
  - 2454708.93691
  - 2454708.94162
  - 2454708.94635
  - 2454708.95107
  - 2454708.95582
  - 2454709.84781
  - 2454709.85254
  - 2454709.85782
  - 2454709.86254
  - 2454709.86727
  - 2454729.81605
  - 2454731.8187
  - 2454732.77985
  - 2454738.83585
  - 2454744.78419
  - 2454745.74876
  - 2454760.7411
  - 2454771.70377
  - 2454773.7009
  - 2458750.72752
  - 2458751.65899
  - 2458752.7061
reproduce:
  command: null
  files:
  - path: findings/code/dso0706-tno-in-3-2-resonance-2007-2019/cfhtls2007_dso0706_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime); DECam programmes at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), DECam (W84)
  release: CADC archive; NOIRLab Astro Data Archive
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
  result: No match to a designated object. The unidentified MPC tracklet RL025Qn (X05, 2025-07-01 and 22), reported by others, is the same object.
reported_to: MPC, submission 2026-12-30T09:45:00.433_0000CT9m by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 80 to 170 km across. It moves between 34.5 and 44.3 au from the Sun, tilted 7.8°, in about 247 years. Its lap is close to three halves of Neptune’s, like Pluto’s, so it is probably locked in the 3:2 resonance. Images from 2007 to 2019 fix the average distance to 0.001 au. Others reported it in July 2025 as the track RL025Qn.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2008 August 30 and 31. Its orbit led to images of autumn 2008 and summer 2007. The orbit of these two years gave its place for September 2019 within about 9 arcsec along a line, and three DECam images show it there. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Sixty-nine CFHT and three DECam exposures on 21 nights fit one orbit with a typical miss of 0.09 arcsec. This orbit predicts the track RL025Qn to 0.8 arcsec. Orbit: a 39.41 au, e 0.124, i 7.78°. Brightness: g 24.6, r 24.0, VR 23.9, i 23.7, which at this distance gives H_V about 7.9.

## Discussion
The first report may be credited to the observers of RL025Qn. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:45:00.433_0000CT9m); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
