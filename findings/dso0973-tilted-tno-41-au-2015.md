---
id: dso0973-tilted-tno-41-au-2015
name: DSO0973
short_description: Small object beyond Neptune, 41.5 au from the Sun in 2015, tilt 19°; seen for 27 days
claim: 'Candidate trans-Neptunian object DSO0973: 41.5 au from the Sun in 2015, i 19°, H_V about 8.8 (roughly 50-120 km), measured in 22 single archival exposures on 5 nights, 2015-12-06 to 2016-01-02 (27 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:52:34.514_0000CT9p), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-28'
viewer: solar-orbit
coords:
  ra_deg: 135.284268
  dec_deg: 20.785288
  epoch_mjd: 57362.56666
identifiers:
- DSO0973 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0973-tilted-tno-41-au-2015/2015-12-07.webp
    label: CFHT r · 2015-12-07 · 7.2 arcsec wide
  - src: findings/assets/dso0973-tilted-tno-41-au-2015/2016-01-02.webp
    label: CFHT r · 2016-01-02 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 41.5 au from the Sun in 2015, i 19°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 50-120 km
  dim: H_V about 8.8; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.6, i 24.4
  dim: median magnitudes in the archival images
- label: positions
  value: 22 single exposures on 5 nights, all sent to the MPC
  dim: 2015-12-06 to 2016-01-02 (27 days)
viewer_data:
  export_pill: DSO0973 · 41.5 au from the Sun in 2015, i 19°
  el:
    a: 45.1602
    e: 0.09348
    i: 18.6728
    node: 119.7935
    peri: 42.551
    M0: 334.07625
    n: 0.0032476624
    epoch: 2457372.5
  obs_jd:
  - 2457363.06666
  - 2457364.03623
  - 2457364.07221
  - 2457364.07793
  - 2457364.08368
  - 2457364.08942
  - 2457364.09513
  - 2457364.10081
  - 2457364.10647
  - 2457372.09296
  - 2457372.1039
  - 2457372.11472
  - 2457372.11715
  - 2457372.11958
  - 2457372.13221
  - 2457389.01505
  - 2457389.02141
  - 2457389.05961
  - 2457389.94712
  - 2457389.95839
  - 2457389.96402
  - 2457389.96965
reproduce:
  command: null
  files:
  - path: findings/code/dso0973-tilted-tno-41-au-2015/cfht2015_subaru_dso0973_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; public Subaru archives; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 15BF08); Subaru Suprime-Cam
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), Subaru (T09)
  release: CADC archive; public Subaru archives
  usage_rules: Public archival data
known_check:
  date: '2026-12-30'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T09:52:34.514_0000CT9p by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 50 to 120 km across. It was 41.5 au from the Sun in December 2015, on an orbit tilted 19°. We have images from two telescopes, but only within 27 days, so we do not know yet how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2016 January 1 and 2, then in those of 2015 December 6 and 7. These four nights predicted its place in Subaru images of December 15 to 0.4 arcsec. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Sixteen CFHT and six Subaru exposures on five nights fit one orbit with a typical miss of 0.06 arcsec. Orbit: 41.5 au from the Sun in 2015, i 19°. Brightness: r 24.6, i 24.4, which at this distance gives H_V about 8.8.

## Discussion
One of the CFHT positions lies close to bad pixels, but it fits the orbit. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T09:52:34.514_0000CT9p); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
