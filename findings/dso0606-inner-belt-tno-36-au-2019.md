---
id: dso0606-inner-belt-tno-36-au-2019
name: DSO0606
short_description: Small object 36 au from the Sun in 2019, tilt 6.7°; one of our weaker cases, seen for two months
claim: 'Candidate Kuiper belt object DSO0606: 35.9 to 36.6 au from the Sun in 2019, i 6.65°, H_V about 8.9 (roughly 50-110 km), measured in 6 positions on 3 nights, 2019-07-06 to 2019-09-02 (58 days); all positions come from added images. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:01:47.130_0000CT7W), not yet designated.'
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
  ra_deg: 33.744688
  dec_deg: 12.965335
  epoch_mjd: 58670.43077
identifiers:
- DSO0606 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0606-inner-belt-tno-36-au-2019/2019-07-06.webp
    label: DECam i, sum of 10 · 2019-07-06 · 17 arcsec wide
  - src: findings/assets/dso0606-inner-belt-tno-36-au-2019/2019-09-01.webp
    label: DECam r, sum of 5 · 2019-09-01 · 17 arcsec wide
summary_rows:
- label: orbit
  value: 35.9 to 36.6 au from the Sun in 2019, i 6.65°
  dim: a is 36.7 au or more; the shape of the orbit is open
- label: size
  value: roughly 50-110 km
  dim: H_V about 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.4, i 24.5
  dim: median magnitudes in the archival images
- label: positions
  value: 6 positions on 3 nights, all sent to the MPC
  dim: 2019-07-06 to 2019-09-02 (58 days); all positions come from added images
viewer_data:
  export_pill: DSO0606 · 35.9 to 36.6 au from the Sun in 2019, i 6.65°
  el:
    a: 36.8598
    e: 0.03284
    i: 6.6517
    node: 39.0927
    peri: 42.239
    M0: 315.9737
    n: 0.0044042734
    epoch: 2458727.5
  obs_jd:
  - 2458670.93077
  - 2458727.89389
  - 2458727.9025
  - 2458727.91112
  - 2458727.91972
  - 2458728.90474
reproduce:
  command: null
  files:
  - path: findings/code/dso0606-inner-belt-tno-36-au-2019/uranus2019_c606_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2019A-0915 and 2019B-1010 at CTIO (fields around Uranus)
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
reported_to: MPC, submission 2026-12-30T07:01:47.130_0000CT7W by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 50 to 110 km across. It was 35.9 to 36.6 au from the Sun in 2019, tilted 6.7°. This is one of our weaker cases. July has a single position, and there is a 5 to 9 percent chance that it shows another object. Without it the orbit is much less certain. Every position comes from 5 to 20 images added together.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of the sky around Uranus from September 2019. Its possible orbits were then followed back to images of early July. The object is too faint for a single two-minute image, so each position was measured on the sum of 5 to 20 consecutive images. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Six positions on three nights fit one orbit. Orbit: 35.9 to 36.6 au from the Sun in 2019, i 6.65°. Brightness: r 24.4, i 24.5, which at this distance gives H_V about 8.9.

## Discussion
The chance that the July source is another object is 5 to 9 percent. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T07:01:47.130_0000CT7W); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
