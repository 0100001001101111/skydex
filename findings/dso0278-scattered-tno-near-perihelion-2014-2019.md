---
id: dso0278-scattered-tno-near-perihelion-2014-2019
name: DSO0278
short_description: 'Small object just past its closest point: 36.8 to 87 au, tilt 15°, 485 years per lap; also listed by Huang'
claim: 'Candidate scattered trans-Neptunian object DSO0278: a 61.79 au, e 0.405, i 15.11°, H_V about 8.2 (roughly 70-150 km), measured in 15 single archival exposures on 6 nights, 2014-05-08 to 2019-05-15 (5.0 years). No match to a designated object as of 2026-12-30. Also candidate C619 of Huang’s public DECam list. Positions submitted to the MPC (2026-12-30T06:12:37.015_0000CT5z), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 237.969438
  dec_deg: -20.65288
  epoch_mjd: 56785.36021
identifiers:
- DSO0278 (MPC trkSub)
- C619 (Huang et al. DECam candidate list)
images:
  cutouts:
  - src: findings/assets/dso0278-scattered-tno-near-perihelion-2014-2019/2014-05-09.webp
    label: 'DECam i, circle: predicted place · 2014-05-09 · 8.7 arcsec wide'
  - src: findings/assets/dso0278-scattered-tno-near-perihelion-2014-2019/2018-04-27.webp
    label: 'DECam i, circle: predicted place · 2018-04-27 · 8.7 arcsec wide'
  - src: findings/assets/dso0278-scattered-tno-near-perihelion-2014-2019/2019-05-15.webp
    label: 'DECam i, circle: predicted place · 2019-05-15 · 8.7 arcsec wide'
summary_rows:
- label: orbit
  value: a 61.79 au, e 0.405, i 15.11°
  dim: 36.8 to 86.8 au from the Sun, 485 years per lap, now 36.8 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 23.6, i 23.3
  dim: median magnitudes in the archival images
- label: positions
  value: 15 single exposures on 6 nights, all sent to the MPC
  dim: 2014-05-08 to 2019-05-15 (5.0 years)
viewer_data:
  export_pill: DSO0278 · a 61.79 au, e 0.405, i 15.11°
  el:
    a: 61.7851
    e: 0.4052
    i: 15.1069
    node: 58.2429
    peri: 202.564
    M0: 352.66591
    n: 0.0020294483
    epoch: 2457196.5
  obs_jd:
  - 2456785.86021
  - 2456786.62919
  - 2456786.63037
  - 2457194.71786
  - 2457194.75234
  - 2457197.59187
  - 2457197.62638
  - 2458235.88173
  - 2458235.88417
  - 2458235.88659
  - 2458235.88901
  - 2458618.69924
  - 2458618.70165
  - 2458618.70406
  - 2458618.75411
reproduce:
  command: null
  files:
  - path: findings/code/dso0278-scattered-tno-near-perihelion-2014-2019/dso0278_2014_2019_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0035, 2015A-0610, 2018A-0059 and 2019A-0060 at CTIO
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
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The object is candidate C619 of Huang’s public DECam list, which does not mark it as reported to the MPC.
reported_to: MPC, submission 2026-12-30T06:12:37.015_0000CT5z by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 150 km across, on a long oval orbit. It moves between 36.8 and 86.8 au from the Sun, tilted 15°, in about 485 years. It was closest in 2025, so it is about as bright now as it ever gets. Zesen Huang’s public list of DECam candidates has the same object as C619, with images of 2019.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of June 2015, in a search that used no list. Huang’s positions of C619 then helped to find it in images of 2014, 2018 and 2019. All positions here are our own measurements. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fifteen exposures on six nights fit one orbit with a typical miss of 0.1 arcsec. The average distance is 61.79 ± 0.01 au around the centre of mass of the Solar System; the value sent to the MPC, 62.73 au, is measured from the Sun. Orbit: a 61.79 au, e 0.405, i 15.11°. Brightness: VR 23.6, i 23.3, which at this distance gives H_V about 8.2.

## Discussion
Huang’s list does not mark C619 as reported to the MPC. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:12:37.015_0000CT5z); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
