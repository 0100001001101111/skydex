---
id: dso0712-tilted-tno-38-au-2008
name: DSO0712
short_description: Small object beyond Neptune, 38 to 39 au from the Sun in 2008, tilt 17°; seen for 26 days
claim: 'Candidate trans-Neptunian object DSO0712: 38.2 to 38.9 au from the Sun in 2008, i 17.2°, H_V about 8.7 (roughly 50-120 km), measured in 48 single archival exposures on 8 nights, 2008-08-27 to 2008-09-22 (26 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:21:06.477_0000CTAQ), not yet designated.'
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
  ra_deg: 333.898437
  dec_deg: -17.345454
  epoch_mjd: 54705.3498
identifiers:
- DSO0712 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0712-tilted-tno-38-au-2008/2008-08-28.webp
    label: CFHT i · 2008-08-28 · 7.2 arcsec wide
  - src: findings/assets/dso0712-tilted-tno-38-au-2008/2008-08-30.webp
    label: CFHT i · 2008-08-30 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 38.2 to 38.9 au from the Sun in 2008, i 17.2°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 50-120 km
  dim: H_V about 8.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.8, r 24.2, i 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 48 single exposures on 8 nights, all sent to the MPC
  dim: 2008-08-27 to 2008-09-22 (26 days)
viewer_data:
  export_pill: DSO0712 · 38.2 to 38.9 au from the Sun in 2008, i 17.2°
  el:
    a: 42.2407
    e: 0.07946
    i: 17.9036
    node: 130.8426
    peri: 198.132
    M0: 1.35966
    n: 0.0035901104
    epoch: 2454707.5
  obs_jd:
  - 2454705.8498
  - 2454705.88764
  - 2454705.89236
  - 2454705.89709
  - 2454705.90663
  - 2454705.91135
  - 2454705.91608
  - 2454706.83628
  - 2454706.84106
  - 2454706.84578
  - 2454706.85051
  - 2454706.85524
  - 2454706.85997
  - 2454706.8647
  - 2454706.86951
  - 2454706.87423
  - 2454706.87896
  - 2454707.84047
  - 2454707.8452
  - 2454707.84993
  - 2454707.85942
  - 2454707.86414
  - 2454707.86887
  - 2454707.8736
  - 2454707.87834
  - 2454707.88307
  - 2454707.8878
  - 2454707.89253
  - 2454707.89726
  - 2454707.90198
  - 2454707.90671
  - 2454708.91324
  - 2454708.91796
  - 2454708.92269
  - 2454708.92742
  - 2454708.93214
  - 2454708.93691
  - 2454708.94162
  - 2454708.94635
  - 2454708.95107
  - 2454708.95582
  - 2454709.84781
  - 2454709.85254
  - 2454709.85782
  - 2454709.86254
  - 2454729.81605
  - 2454730.75573
  - 2454731.8187
reproduce:
  command: null
  files:
  - path: findings/code/dso0712-tilted-tno-38-au-2008/cfhtls2008_dso0712_v2_submit.psv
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
reported_to: MPC, submission 2026-12-30T10:21:06.477_0000CTAQ by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 50 to 120 km across. It was 38 to 39 au from the Sun in September 2008, on an orbit tilted 17°. We have 48 images on eight nights, but only within 26 days, so we do not know yet how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of late August 2008 and followed into September. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty-eight exposures on eight nights fit one orbit with a typical miss of 0.07 arcsec. Orbit: 38.2 to 38.9 au from the Sun in 2008, i 17.2°. Brightness: g 24.8, r 24.2, i 24.0, which at this distance gives H_V about 8.7.

## Discussion
The September images were short exposures and show the object only weakly, about 4 times the noise. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:21:06.477_0000CTAQ); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
