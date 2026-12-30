---
id: dso0604-flat-tno-41-au-2019
name: DSO0604
short_description: Small Kuiper belt object on a flat orbit, 41.5 au from the Sun in 2019, tilt 2.5°; seen for two months
claim: 'Candidate Kuiper belt object DSO0604: 41.3 to 41.7 au from the Sun in 2019, i 2.5°, H_V about 8.4 (roughly 60-140 km), measured in 8 positions on 3 nights, 2019-07-06 to 2019-09-02 (58 days); all positions come from added images. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T05:44:19.676_0000CT5g), not yet designated.'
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
  ra_deg: 33.499452
  dec_deg: 12.282451
  epoch_mjd: 58670.42646
identifiers:
- DSO0604 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0604-flat-tno-41-au-2019/2019-07-06.webp
    label: DECam i, sum of 5 · 2019-07-06 · 17 arcsec wide
  - src: findings/assets/dso0604-flat-tno-41-au-2019/2019-09-01.webp
    label: DECam r, sum of 5 · 2019-09-01 · 17 arcsec wide
summary_rows:
- label: orbit
  value: 41.3 to 41.7 au from the Sun in 2019, i 2.5°
  dim: a is 46.5 au or more; the shape of the orbit is open
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.4, i 23.6
  dim: median magnitudes in the archival images
- label: positions
  value: 8 positions on 3 nights, all sent to the MPC
  dim: 2019-07-06 to 2019-09-02 (58 days); all positions come from added images
viewer_data:
  export_pill: DSO0604 · 41.3 to 41.7 au from the Sun in 2019, i 2.5°
  el:
    a: 46.7325
    e: 0.11611
    i: 2.5102
    node: 60.5507
    peri: 345.029
    M0: 351.13058
    n: 0.0030851486
    epoch: 2458727.5
  obs_jd:
  - 2458670.92646
  - 2458670.93509
  - 2458727.89389
  - 2458727.9025
  - 2458727.91112
  - 2458727.91972
  - 2458728.89184
  - 2458728.90043
reproduce:
  command: null
  files:
  - path: findings/code/dso0604-flat-tno-41-au-2019/uranus2019_c604_submit.psv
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
reported_to: MPC, submission 2026-12-30T05:44:19.676_0000CT5g by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 60 to 140 km across, on a flat orbit (tilt 2.5°). It was 41.3 to 41.7 au from the Sun in 2019. Its average distance is at least 46.5 au, so it was nearer to the Sun than usual. We have images from July and September 2019 only, so the far end of the orbit is open. Every position comes from several images added together.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of the sky around Uranus from September 2019. Its possible orbits were then followed back to images of early July. The object is too faint for a single two-minute image, so each position was measured on the sum of five consecutive images. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eight positions on three nights fit one orbit. Orbit: 41.3 to 41.7 au from the Sun in 2019, i 2.5°. Brightness: r 24.4, i 23.6, which at this distance gives H_V about 8.4.

## Discussion
The chance that the July source is another object is 2 to 4 percent. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T05:44:19.676_0000CT5g); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
