---
id: dso0709-tilted-tno-near-3-2-resonance-2007-2008
name: DSO0709
short_description: 'Small object near Pluto’s average distance: 35 to 44 au, tilt 20°, 247 years per lap'
claim: 'Candidate trans-Neptunian object DSO0709: a 39.35 au, e 0.115, i 20.2°, H_V about 8.4 (roughly 60-140 km), measured in 31 single archival exposures on 9 nights, 2007-07-24 to 2008-09-24 (14 months). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:36:58.498_0000CT9i), not yet designated.'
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
  ra_deg: 334.204804
  dec_deg: -17.889053
  epoch_mjd: 54305.4834
identifiers:
- DSO0709 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0709-tilted-tno-near-3-2-resonance-2007-2008/2007-07-24.webp
    label: CFHT r · 2007-07-24 · 7.2 arcsec wide
  - src: findings/assets/dso0709-tilted-tno-near-3-2-resonance-2007-2008/2007-08-11.webp
    label: CFHT r · 2007-08-11 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 39.35 au, e 0.115, i 20.2°
  dim: about 35 to 44 au from the Sun, about 247 years per lap, now about 44 au
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.1, r 24.4
  dim: median magnitudes in the archival images
- label: positions
  value: 31 single exposures on 9 nights, all sent to the MPC
  dim: 2007-07-24 to 2008-09-24 (14 months)
viewer_data:
  export_pill: DSO0709 · a 39.35 au, e 0.115, i 20.2°
  el:
    a: 39.4086
    e: 0.12081
    i: 20.1985
    node: 347.2774
    peri: 193.501
    M0: 139.03934
    n: 0.0039839789
    epoch: 2454323.5
  obs_jd:
  - 2454305.9834
  - 2454305.98882
  - 2454305.99431
  - 2454305.99973
  - 2454306.00515
  - 2454306.01056
  - 2454306.01598
  - 2454308.01891
  - 2454308.02433
  - 2454320.91978
  - 2454320.93812
  - 2454320.94358
  - 2454323.91408
  - 2454323.91951
  - 2454323.93037
  - 2454323.93579
  - 2454323.94122
  - 2454326.86051
  - 2454331.85281
  - 2454331.85823
  - 2454331.86364
  - 2454331.86911
  - 2454331.87995
  - 2454331.88537
  - 2454348.81011
  - 2454348.81552
  - 2454348.82094
  - 2454348.83722
  - 2454348.84264
  - 2454729.81605
  - 2454733.7677
reproduce:
  command: null
  files:
  - path: findings/code/dso0709-tilted-tno-near-3-2-resonance-2007-2008/cfhtls2007_dso0709_v3_submit.psv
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
reported_to: MPC, submission 2026-12-30T09:36:58.498_0000CT9i by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 60 to 140 km across, on a tilted orbit. It moves between about 35 and 44 au from the Sun, tilted 20°, in about 247 years. Its lap is close to three halves of Neptune’s, like Pluto’s, so it may be locked in the 3:2 resonance. We have not tested that. It is about 44 au away now, near its farthest point.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of July to September 2007. The orbit then gave a line of places for September 2008, on which it was found in short exposures. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty-one exposures on nine nights fit one orbit with a typical miss of 0.08 arcsec. With 12 fainter ones added, the average distance is 39.35 ± 0.02 au around the centre of mass of the Solar System. Orbit: a 39.35 au, e 0.115, i 20.2°. Brightness: g 25.1, r 24.4, which at this distance gives H_V about 8.4.

## Discussion
The link to 2008 rests on two single images of 120 seconds. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:36:58.498_0000CT9i); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
