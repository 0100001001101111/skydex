---
id: dso0601-flat-tno-49-au-2019
name: DSO0601
short_description: Kuiper belt object 49 au from the Sun in 2019 on a flat orbit, tilt 3.0°; seen for two months
claim: 'Candidate Kuiper belt object DSO0601: 48.7 to 49.3 au from the Sun in 2019, i 2.95°, H_V about 7.6 (roughly 90-200 km), measured in 8 positions on 3 nights, 2019-07-06 to 2019-09-02 (58 days); all positions come from added images. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:57:09.907_0000CT7R), not yet designated.'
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
  ra_deg: 33.336864
  dec_deg: 13.063107
  epoch_mjd: 58670.41804
identifiers:
- DSO0601 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0601-flat-tno-49-au-2019/2019-07-06.webp
    label: DECam i, sum of 5 · 2019-07-06 · 17 arcsec wide
  - src: findings/assets/dso0601-flat-tno-49-au-2019/2019-09-01.webp
    label: DECam r, sum of 5 · 2019-09-01 · 17 arcsec wide
summary_rows:
- label: orbit
  value: 48.7 to 49.3 au from the Sun in 2019, i 2.95°
  dim: a is 45.8 au or more; the shape of the orbit is open
- label: size
  value: roughly 90-200 km
  dim: H_V about 7.6; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.3, i 23.9
  dim: median magnitudes in the archival images
- label: positions
  value: 8 positions on 3 nights, all sent to the MPC
  dim: 2019-07-06 to 2019-09-02 (58 days); all positions come from added images
viewer_data:
  export_pill: DSO0601 · 48.7 to 49.3 au from the Sun in 2019, i 2.95°
  el:
    a: 46.8047
    e: 0.05347
    i: 2.9534
    node: 40.6822
    peri: 156.19
    M0: 199.65014
    n: 0.003078012
    epoch: 2458727.5
  obs_jd:
  - 2458670.91804
  - 2458670.92646
  - 2458670.93509
  - 2458727.89389
  - 2458727.9025
  - 2458727.91112
  - 2458728.90043
  - 2458728.90903
reproduce:
  command: null
  files:
  - path: findings/code/dso0601-flat-tno-49-au-2019/uranus2019_c601_submit.psv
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
reported_to: MPC, submission 2026-12-30T06:57:09.907_0000CT7R by F. Liao; not yet designated
---

## Plain-language summary
An object probably 90 to 200 km across, on a flat orbit (tilt 3.0°). It was 48.7 to 49.3 au from the Sun in 2019, near the outer edge of the main Kuiper belt. We have images from July and September 2019 only, so the length and shape of the orbit are open. Every position comes from several images added together.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of the sky around Uranus from September 2019. Its possible orbits were then followed back to images of early July. The object is too faint for a single two-minute image, so each position was measured on the sum of four or five consecutive images. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eight positions on three nights fit one orbit. Orbit: 48.7 to 49.3 au from the Sun in 2019, i 2.95°. Brightness: r 24.3, i 23.9, which at this distance gives H_V about 7.6.

## Discussion
The chance that the July source is another object is 1 to 3 percent. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T06:57:09.907_0000CT7R); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
