---
id: dso0694-steep-scattered-tno-69-au-2005-2019
name: DSO0694
short_description: 'Small object on a tilted, oval orbit: 39 to 69 au, tilt 26°, 394 years per lap, now 44.5 au away'
claim: 'Candidate high-inclination trans-Neptunian object DSO0694: a 53.80 au, e 0.283, i 26.28°, H_V about 8.5 (roughly 60-130 km), measured in 36 single archival exposures on 11 nights, 2005-08-09 to 2019-09-24 (14.1 years). No match to a designated object as of 2026-12-30. The MPC marks the 32 CFHT positions as near-duplicates. Positions submitted to the MPC (2026-12-30T08:48:37.677_0000CT8W), not yet designated.'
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
  ra_deg: 334.34464
  dec_deg: -17.50144
  epoch_mjd: 53591.44212
identifiers:
- DSO0694 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0694-steep-scattered-tno-69-au-2005-2019/2005-08-27.webp
    label: CFHT i · 2005-08-27 · 7.2 arcsec wide
  - src: findings/assets/dso0694-steep-scattered-tno-69-au-2005-2019/2005-09-04.webp
    label: CFHT i · 2005-09-04 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 53.80 au, e 0.283, i 26.28°
  dim: 38.6 to 69.0 au from the Sun, 394 years per lap, now 44.5 au
- label: size
  value: roughly 60-130 km
  dim: H_V about 8.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.1, VR 24.5, i 23.9
  dim: median magnitudes in the archival images
- label: positions
  value: 36 single exposures on 11 nights, all sent to the MPC
  dim: 2005-08-09 to 2019-09-24 (14.1 years)
viewer_data:
  export_pill: DSO0694 · a 53.80 au, e 0.283, i 26.28°
  el:
    a: 53.8002
    e: 0.28341
    i: 26.2817
    node: 136.7499
    peri: 158.203
    M0: 19.9299
    n: 0.0024976341
    epoch: 2453615.5
  obs_jd:
  - 2453591.94212
  - 2453594.89743
  - 2453594.93848
  - 2453594.94661
  - 2453609.84632
  - 2453609.86622
  - 2453609.87284
  - 2453609.90463
  - 2453609.90871
  - 2453613.81729
  - 2453613.82203
  - 2453613.88109
  - 2453613.89614
  - 2453613.9002
  - 2453613.90425
  - 2453613.91235
  - 2453617.85137
  - 2453617.85805
  - 2453617.86466
  - 2453617.87126
  - 2453617.88453
  - 2453617.89121
  - 2453622.82348
  - 2453622.857
  - 2453624.83286
  - 2453624.86407
  - 2453624.87621
  - 2453639.84405
  - 2453639.84814
  - 2453642.74245
  - 2453642.75194
  - 2453642.78441
  - 2456922.59893
  - 2456922.66881
  - 2456922.74195
  - 2458750.74687
reproduce:
  command: null
  files:
  - path: findings/code/dso0694-steep-scattered-tno-69-au-2005-2019/dso0694_2005_2019_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime); DECam programmes at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), DECam (W84)
  release: CADC archive; NOIRLab Astro Data Archive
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
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match. The MPC marks the 32 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T08:48:37.677_0000CT8W by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 60 to 130 km across, on a tilted, oval orbit. It moves between 38.6 and 69.0 au from the Sun, tilted 26°, in about 394 years. It never comes near Neptune, which stays at 30 au. It was closest in 1984 and is 44.5 au away now, moving outward. Images from 2005 to 2019 fix the average distance to 0.005 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of August and September 2005. Its orbit then led to three deep DECam images of 2014 September 22, and the orbit of both years predicted one image of 2019 September 24. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty-two CFHT and four DECam exposures on 11 nights fit one orbit with a typical miss of 0.09 arcsec. Orbit: a 53.80 au, e 0.283, i 26.28°. Brightness: r 24.1, VR 24.5, i 23.9, which at this distance gives H_V about 8.5.

## Discussion
The link to 2014 rests on one night with three images, and 2019 on one image. Sixteen more survey images, added along the orbit, show the object at only 4.7 times the noise, about half of what was expected. The size is an estimate from brightness alone. The MPC marks the 32 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T08:48:37.677_0000CT8W); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
