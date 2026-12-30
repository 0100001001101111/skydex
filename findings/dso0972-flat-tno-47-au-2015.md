---
id: dso0972-flat-tno-47-au-2015
name: DSO0972
short_description: Small Kuiper belt object, 47.4 au from the Sun in 2015, tilt 3.9°; seen for 27 days
claim: 'Candidate Kuiper belt object DSO0972: 47.4 au from the Sun in 2015, i 3.9°, H_V about 8.4 (roughly 60-140 km), measured in 25 single archival exposures on 5 nights, 2015-12-06 to 2016-01-02 (27 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:50:09.530_0000CT9o), not yet designated.'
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
  ra_deg: 135.030234
  dec_deg: 20.863938
  epoch_mjd: 57362.56666
identifiers:
- DSO0972 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0972-flat-tno-47-au-2015/2015-12-07.webp
    label: CFHT r · 2015-12-07 · 7.2 arcsec wide
  - src: findings/assets/dso0972-flat-tno-47-au-2015/2016-01-01.webp
    label: CFHT i · 2016-01-01 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 47.4 au from the Sun in 2015, i 3.9°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.7, i 24.2
  dim: median magnitudes in the archival images
- label: positions
  value: 25 single exposures on 5 nights, all sent to the MPC
  dim: 2015-12-06 to 2016-01-02 (27 days)
viewer_data:
  export_pill: DSO0972 · 47.4 au from the Sun in 2015, i 3.9°
  el:
    a: 46.1516
    e: 0.0327
    i: 3.9099
    node: 18.716
    peri: 264.461
    M0: 209.03781
    n: 0.0031435758
    epoch: 2457372.5
  obs_jd:
  - 2457363.06666
  - 2457363.07305
  - 2457364.03623
  - 2457364.07221
  - 2457364.07793
  - 2457364.08368
  - 2457364.08942
  - 2457364.09513
  - 2457364.10081
  - 2457364.10647
  - 2457372.11715
  - 2457372.11958
  - 2457372.12979
  - 2457372.13221
  - 2457372.13464
  - 2457372.1371
  - 2457389.02778
  - 2457389.03414
  - 2457389.0405
  - 2457389.04686
  - 2457389.05325
  - 2457389.05961
  - 2457389.95276
  - 2457389.95839
  - 2457389.97529
reproduce:
  command: null
  files:
  - path: findings/code/dso0972-flat-tno-47-au-2015/cfht2015_subaru_dso0972_v2_submit.psv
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
reported_to: MPC, submission 2026-12-30T09:50:09.530_0000CT9o by F. Liao; not yet designated
---

## Plain-language summary
A small object in the outer part of the Kuiper belt, probably 60 to 140 km across. It was 47.4 au from the Sun in December 2015, on a flat orbit tilted 3.9°. We have images from two telescopes, but only within 27 days, so we do not know yet how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2016 January 1 and 2, then in those of 2015 December 6 and 7. These four nights predicted its place in Subaru images of December 15 to 0.2 arcsec. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nineteen CFHT and six Subaru exposures on five nights fit one orbit with a typical miss of 0.07 arcsec. Orbit: 47.4 au from the Sun in 2015, i 3.9°. Brightness: r 24.7, i 24.2, which at this distance gives H_V about 8.4.

## Discussion
The Subaru positions are good to about 0.2 arcsec only. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T09:50:09.530_0000CT9o); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
