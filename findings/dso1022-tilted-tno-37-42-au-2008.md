---
id: dso1022-tilted-tno-37-42-au-2008
name: DSO1022
short_description: Small object beyond Neptune, 37 to 42 au from the Sun in 2008, tilt 20 to 33°; seen for a week, orbit not known yet
claim: 'Candidate trans-Neptunian object DSO1022: 37 to 42 au from the Sun in late 2008, i 20 to 33°, H_V 8.9 to 9.4 (roughly 40-110 km), measured in 14 single archival exposures on 3 nights, 2008-11-28 to 2008-12-04 (6.1 days). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T09:00:44.611_0000CTU1), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-30'
viewer: solar-orbit
coords:
  ra_deg: 34.149437
  dec_deg: -5.143081
  epoch_mjd: 54798.30614
identifiers:
- DSO1022 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1022-tilted-tno-37-42-au-2008/2008-12-03.webp
    label: Subaru z · 2008-12-03
  - src: findings/assets/dso1022-tilted-tno-37-42-au-2008/2008-12-04.webp
    label: Subaru z · 2008-12-04
summary_rows:
- label: orbit
  value: 37 to 42 au from the Sun in late 2008, i 20 to 33°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 40-110 km
  dim: H_V 8.9 to 9.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: z 24.3
  dim: median magnitudes in the archival images
- label: positions
  value: 14 single exposures on 3 nights, all sent to the MPC
  dim: 2008-11-28 to 2008-12-04 (6.1 days)
viewer_data:
  export_pill: DSO1022 · 37 to 42 au from the Sun in late 2008, i 20 to 33°
  el:
    a: 78.0269
    e: 0.48398
    i: 25.7198
    node: 71.5047
    peri: 313.485
    M0: 0.91695
    n: 0.0014300041
    epoch: 2454803.5
  obs_jd:
  - 2454798.80614
  - 2454798.83709
  - 2454798.84725
  - 2454798.8644
  - 2454803.72834
  - 2454803.73321
  - 2454803.73806
  - 2454803.76885
  - 2454803.77511
  - 2454803.85185
  - 2454803.8769
  - 2454803.90191
  - 2454804.89969
  - 2454804.93871
reproduce:
  command: null
  files:
  - path: findings/code/dso1022-tilted-tno-37-42-au-2008/subaru2008_dso1022_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: public Subaru archives; Gaia DR3
credit:
  observed_by: Subaru Suprime-Cam (programme o08168)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Subaru (T09)
  release: public Subaru archives
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match.
reported_to: MPC, submission 2026-12-31T09:00:44.611_0000CTU1 by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 40 to 110 km across. It was 37 to 42 au from the Sun in late 2008, on an orbit tilted 20 to 33°. We have images from three nights within a week only, so its orbit is not known yet. The images favour an average distance above 48 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in Subaru images of the Subaru/XMM-Newton Deep Field from 2008 November 28, December 3 and December 4. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fourteen exposures on three nights fit one orbit with a typical miss of 0.07 arcsec. Orbit: 37 to 42 au from the Sun in late 2008, i 20 to 33°. Brightness: z 24.3, which at this distance gives H_V 8.9 to 9.4.

## Discussion
The preference for a long orbit is only as good as the assumed position errors. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-31T09:00:44.611_0000CTU1); no designation yet. The orbit drawn in the viewer is only one of many that fit.

## Corrections
