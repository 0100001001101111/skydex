---
id: dso0703-tilted-kuiper-belt-tno-2007-2008
name: DSO0703
short_description: 'Small Kuiper belt object on a tilted orbit: 36 to 49 au, tilt 22°, about 276 years per lap'
claim: 'Candidate high-inclination Kuiper belt object DSO0703: a 42.4 au, e 0.154, i 21.96°, H_V about 8.4 (roughly 60-140 km), measured in 85 single archival exposures on 11 nights, 2007-06-11 to 2008-08-30 (15 months). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:12:23.005_0000CT8l), not yet designated.'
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
  ra_deg: 333.893648
  dec_deg: -18.049735
  epoch_mjd: 54262.55554
identifiers:
- DSO0703 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0703-tilted-kuiper-belt-tno-2007-2008/2007-06-13.webp
    label: CFHT i · 2007-06-13 · 7.2 arcsec wide
  - src: findings/assets/dso0703-tilted-kuiper-belt-tno-2007-2008/2008-08-27.webp
    label: CFHT i · 2008-08-27 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 42.4 au, e 0.154, i 21.96°
  dim: about 36 to 49 au from the Sun, about 276 years per lap, now 42.1 au
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.0, i 23.6
  dim: median magnitudes in the archival images
- label: positions
  value: 85 single exposures on 11 nights, all sent to the MPC
  dim: 2007-06-11 to 2008-08-30 (15 months)
viewer_data:
  export_pill: DSO0703 · a 42.4 au, e 0.154, i 21.96°
  el:
    a: 42.4297
    e: 0.15425
    i: 21.9573
    node: 344.8553
    peri: 272.972
    M0: 54.57723
    n: 0.003566152
    epoch: 2454685.5
  obs_jd:
  - 2454263.05554
  - 2454263.0596
  - 2454263.06959
  - 2454263.07904
  - 2454264.0442
  - 2454264.04823
  - 2454264.05226
  - 2454264.05629
  - 2454264.06558
  - 2454264.0703
  - 2454264.08448
  - 2454265.08181
  - 2454265.08654
  - 2454682.90057
  - 2454682.90529
  - 2454682.91003
  - 2454682.91476
  - 2454682.91949
  - 2454682.92422
  - 2454682.92895
  - 2454682.93368
  - 2454682.94795
  - 2454682.95267
  - 2454682.9574
  - 2454682.96214
  - 2454683.8897
  - 2454683.89443
  - 2454683.89918
  - 2454683.90526
  - 2454683.91001
  - 2454683.91474
  - 2454683.91948
  - 2454683.9242
  - 2454683.92893
  - 2454683.93366
  - 2454683.93843
  - 2454683.94315
  - 2454683.94787
  - 2454684.8909
  - 2454684.89661
  - 2454684.90182
  - 2454684.90665
  - 2454684.91138
  - 2454684.91612
  - 2454684.93518
  - 2454684.99133
  - 2454684.99605
  - 2454685.00083
  - 2454685.00555
  - 2454685.01034
  - 2454685.01506
  - 2454685.0198
  - 2454685.02452
  - 2454685.03458
  - 2454686.89727
  - 2454686.90198
  - 2454686.90676
  - 2454686.91148
  - 2454686.91623
  - 2454686.92095
  - 2454686.9257
  - 2454686.93042
  - 2454686.93515
  - 2454686.93988
  - 2454705.84508
  - 2454705.8498
  - 2454705.85453
  - 2454705.87345
  - 2454705.87818
  - 2454705.88291
  - 2454705.89709
  - 2454705.90191
  - 2454705.90663
  - 2454706.83628
  - 2454706.84106
  - 2454706.85997
  - 2454706.8647
  - 2454706.86951
  - 2454707.8452
  - 2454707.86887
  - 2454707.89253
  - 2454708.91796
  - 2454708.92269
  - 2454708.94162
  - 2454708.94635
reproduce:
  command: null
  files:
  - path: findings/code/dso0703-tilted-kuiper-belt-tno-2007-2008/cfhtls2007_dso0703_submit.psv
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
reported_to: MPC, submission 2026-12-30T09:12:23.005_0000CT8l by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 60 to 140 km across, on a tilted orbit. It moves between about 36 and 49 au from the Sun, tilted 22°, in about 276 years. Of 3,105 known objects at Kuiper belt distances, 589 are tilted 20° or more. It was closest around 1967 and is 42.1 au away now, moving outward.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2008 August 4 and followed through that month. The orbit then led to images of June 2007. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eighty-five exposures on 11 nights fit one orbit with a typical miss of 0.10 arcsec. The average distance is 42.43 ± 0.07 au around the centre of mass of the Solar System. Orbit: a 42.4 au, e 0.154, i 21.96°. Brightness: r 24.0, i 23.6, which at this distance gives H_V about 8.4.

## Discussion
Nine positions are weak, below 4.6 times the noise. No image outside 2007 and 2008 has been measured. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:12:23.005_0000CT8l); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
