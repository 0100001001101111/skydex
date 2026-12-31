---
id: dso1006-tilted-tno-37-43-au-2008
name: DSO1006
short_description: Small object beyond Neptune, 37 to 43 au from the Sun in 2008, tilt 19° or more; seen on three nights, orbit not known
claim: 'Candidate trans-Neptunian object DSO1006: 37 to 43 au from the Sun in March 2008, i 19 to 48°, H_V 9.0 to 9.6 (roughly 40-110 km), measured in 12 single archival exposures on 3 nights, 2008-03-03 to 2008-03-06 (3.0 days). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T09:11:18.906_0000CTU9), not yet designated.'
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
  ra_deg: 188.548249
  dec_deg: 12.164776
  epoch_mjd: 54528.43491
identifiers:
- DSO1006 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1006-tilted-tno-37-43-au-2008/2008-03-03.webp
    label: CFHT i · 2008-03-03 · 7.2 arcsec wide
  - src: findings/assets/dso1006-tilted-tno-37-43-au-2008/2008-03-05.webp
    label: CFHT r · 2008-03-05 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: 37 to 43 au from the Sun in March 2008, i 19 to 48°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 40-110 km
  dim: H_V 9.0 to 9.6; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.6, r 24.8, i 24.2
  dim: median magnitudes in the archival images
- label: positions
  value: 12 single exposures on 3 nights, all sent to the MPC
  dim: 2008-03-03 to 2008-03-06 (3.0 days)
viewer_data:
  export_pill: DSO1006 · 37 to 43 au from the Sun in March 2008, i 19 to 48°
  el:
    a: 40.3884
    e: 0.0318
    i: 24.4326
    node: 148.5654
    peri: 53.807
    M0: 343.6497
    n: 0.0038398935
    epoch: 2454531.5
  obs_jd:
  - 2454528.93491
  - 2454528.94554
  - 2454528.95086
  - 2454531.0319
  - 2454531.04895
  - 2454531.05746
  - 2454531.066
  - 2454531.07451
  - 2454531.91609
  - 2454531.92401
  - 2454531.93191
  - 2454531.93981
reproduce:
  command: null
  files:
  - path: findings/code/dso1006-tilted-tno-37-43-au-2008/cfht2008_dso1006_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 08AC16)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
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
reported_to: MPC, submission 2026-12-31T09:11:18.906_0000CTU9 by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 40 to 110 km across. It was 37 to 43 au from the Sun in March 2008, on an orbit tilted 19 to 48°. We have images from three nights within four days only, so its orbit is not known yet.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of the field of the galaxy M87 from 2008 March 3, 5 and 6. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twelve exposures on three nights fit one orbit with a typical miss of 0.06 arcsec. Orbit: 37 to 43 au from the Sun in March 2008, i 19 to 48°. Brightness: g 25.6, r 24.8, i 24.2, which at this distance gives H_V 9.0 to 9.6.

## Discussion
The arc is three days long. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-31T09:11:18.906_0000CTU9); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
