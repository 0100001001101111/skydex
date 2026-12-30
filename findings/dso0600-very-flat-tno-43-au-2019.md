---
id: dso0600-very-flat-tno-43-au-2019
name: DSO0600
short_description: Kuiper belt object 43 au from the Sun in 2019 on a very flat orbit, tilt 1.0°; seen for two months
claim: 'Candidate Kuiper belt object DSO0600: 42.8 to 43.1 au from the Sun in 2019, i 0.97°, H_V about 8.0 (roughly 70-170 km), measured in 11 positions on 4 nights, 2019-07-05 to 2019-09-02 (59 days); all positions come from added images. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:59:14.454_0000CT7T), not yet designated.'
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
  ra_deg: 34.171134
  dec_deg: 12.852293
  epoch_mjd: 58669.42539
identifiers:
- DSO0600 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0600-very-flat-tno-43-au-2019/2019-07-06.webp
    label: DECam i, sum of 5 · 2019-07-06 · 17 arcsec wide
  - src: findings/assets/dso0600-very-flat-tno-43-au-2019/2019-09-01.webp
    label: DECam r, sum of 5 · 2019-09-01 · 17 arcsec wide
summary_rows:
- label: orbit
  value: 42.8 to 43.1 au from the Sun in 2019, i 0.97°
  dim: a is 42.9 au or more; the shape of the orbit is open
- label: size
  value: roughly 70-170 km
  dim: H_V about 8.0; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.0, i 23.9
  dim: median magnitudes in the archival images
- label: positions
  value: 11 positions on 4 nights, all sent to the MPC
  dim: 2019-07-05 to 2019-09-02 (59 days); all positions come from added images
viewer_data:
  export_pill: DSO0600 · 42.8 to 43.1 au from the Sun in 2019, i 0.97°
  el:
    a: 43.017
    e: 0.0202
    i: 0.9664
    node: 159.7158
    peri: 316.139
    M0: 281.61675
    n: 0.0034933591
    epoch: 2458727.5
  obs_jd:
  - 2458669.92539
  - 2458669.93441
  - 2458670.93509
  - 2458727.89389
  - 2458727.9025
  - 2458727.91112
  - 2458727.91972
  - 2458728.89184
  - 2458728.90043
  - 2458728.90903
  - 2458728.91765
reproduce:
  command: null
  files:
  - path: findings/code/dso0600-very-flat-tno-43-au-2019/uranus2019_c600_submit.psv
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
reported_to: MPC, submission 2026-12-30T06:59:14.454_0000CT7T by F. Liao; not yet designated
---

## Plain-language summary
An object probably 70 to 170 km across, on a very flat orbit (tilt 1.0°). It was 42.8 to 43.1 au from the Sun in 2019. It may belong to the “cold classical” group, whose flat, nearly round orbits have changed little since the Solar System formed. We have images from July and September 2019 only, too short to tell how round this orbit is. Every position comes from several images added together.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of the sky around Uranus from September 2019. Its possible orbits were then followed back to images of early July. The object is too faint for a single two-minute image, so each position was measured on the sum of five consecutive images. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eleven positions on four nights fit one orbit. Orbit: 42.8 to 43.1 au from the Sun in 2019, i 0.97°. Brightness: r 24.0, i 23.9, which at this distance gives H_V about 8.0.

## Discussion
The chance that the July source is another object is 1 to 2 percent, or about 0.1 percent if both July nights are used. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T06:59:14.454_0000CT7T); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
