---
id: dso0605-very-steep-tno-42-au-2019
name: DSO0605
short_description: 'Small Kuiper belt object on a very steep orbit: tilt 38°, 42 au from the Sun in 2019; seen for two months'
claim: 'Candidate Kuiper belt object DSO0605: 41.6 to 41.9 au from the Sun in 2019, i 38.2°, H_V about 8.2 (roughly 70-150 km), measured in 10 positions on 3 nights, 2019-07-06 to 2019-09-02 (58 days); all positions come from added images. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:54:50.759_0000CT7Q), not yet designated.'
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
  ra_deg: 33.761888
  dec_deg: 12.686449
  epoch_mjd: 58670.41804
identifiers:
- DSO0605 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0605-very-steep-tno-42-au-2019/2019-07-06.webp
    label: DECam i, sum of 5 · 2019-07-06 · 17 arcsec wide
  - src: findings/assets/dso0605-very-steep-tno-42-au-2019/2019-09-01.webp
    label: DECam r, sum of 5 · 2019-09-01 · 17 arcsec wide
summary_rows:
- label: orbit
  value: 41.6 to 41.9 au from the Sun in 2019, i 38.2°
  dim: a is 38.6 au or more; the shape of the orbit is open
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.2, i 24.1
  dim: median magnitudes in the archival images
- label: positions
  value: 10 positions on 3 nights, all sent to the MPC
  dim: 2019-07-06 to 2019-09-02 (58 days); all positions come from added images
viewer_data:
  export_pill: DSO0605 · 41.6 to 41.9 au from the Sun in 2019, i 38.2°
  el:
    a: 39.2279
    e: 0.06934
    i: 38.1897
    node: 213.4711
    peri: 349.079
    M0: 194.24938
    n: 0.0040115408
    epoch: 2458727.5
  obs_jd:
  - 2458670.91804
  - 2458670.92646
  - 2458670.93509
  - 2458727.89389
  - 2458727.9025
  - 2458727.91112
  - 2458727.91972
  - 2458728.89184
  - 2458728.90043
  - 2458728.90903
reproduce:
  command: null
  files:
  - path: findings/code/dso0605-very-steep-tno-42-au-2019/uranus2019_c605_submit.psv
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
reported_to: MPC, submission 2026-12-30T06:54:50.759_0000CT7Q by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 150 km across, on an orbit tilted 38°. Of 3,105 known objects at Kuiper belt distances, only 26 are tilted that much. It was 41.6 to 41.9 au from the Sun in 2019. We have images from July and September 2019 only, so the length and shape of the orbit are open. Every position comes from several images added together.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in DECam images of the sky around Uranus from September 2019. Its possible orbits were then followed back to images of early July. The object is too faint for a single two-minute image, so each position was measured on the sum of four or five consecutive images. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Ten positions on three nights fit one orbit. Orbit: 41.6 to 41.9 au from the Sun in 2019, i 38.2°. Brightness: r 24.2, i 24.1, which at this distance gives H_V about 8.2.

## Discussion
The chance that the July source is another object is 2 to 4 percent. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T06:54:50.759_0000CT7Q); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
