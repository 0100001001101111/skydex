---
id: dso0969-extreme-orbit-tno-625-au-2007-2023
name: DSO0969
short_description: 'Object on a 15,600-year orbit, now near its closest point: 39.1 to 1,211 au, average 625 au, tilt 7°'
claim: 'Candidate extreme trans-Neptunian object DSO0969: a 625 au, e 0.9374, i 7.06°, H_V about 7.7 (roughly 90-190 km), measured in 40 single archival exposures on 17 nights, 2007-02-19 to 2023-06-18 (16.3 years). No match to a designated object as of 2026-12-30. Also candidate C760 of Huang’s public DECam list. Positions submitted to the MPC (2026-12-30T04:15:14.823_0000CT4n), not yet designated.'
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
  ra_deg: 206.84826
  dec_deg: -10.671838
  epoch_mjd: 54150.59994
identifiers:
- DSO0969 (MPC trkSub)
- C760 (Huang et al. DECam candidate list)
images:
  cutouts:
  - src: findings/assets/dso0969-extreme-orbit-tno-625-au-2007-2023/2007-02-19.webp
    label: Subaru r · 2007-02-19 · 10 arcsec wide
  - src: findings/assets/dso0969-extreme-orbit-tno-625-au-2007-2023/2011-04-27.webp
    label: CFHT g · 2011-04-27 · 7.2 arcsec wide
  - src: findings/assets/dso0969-extreme-orbit-tno-625-au-2007-2023/2013-05-12.webp
    label: CFHT r · 2013-05-12 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 625 au, e 0.9374, i 7.06°
  dim: 39.1 to about 1,211 au from the Sun, about 15,600 years per lap, now 39.4 au
- label: size
  value: roughly 90-190 km
  dim: H_V about 7.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.4, r 23.9, i 23.1
  dim: median magnitudes in the archival images
- label: positions
  value: 40 single exposures on 17 nights, all sent to the MPC
  dim: 2007-02-19 to 2023-06-18 (16.3 years)
viewer_data:
  export_pill: DSO0969 · a 625 au, e 0.9374, i 7.06°
  el:
    a: 625.1339
    e: 0.93745
    i: 7.0596
    node: 204.6449
    peri: 48.089
    M0: 359.57905
    n: 6.30586e-05
    epoch: 2456390.5
  obs_jd:
  - 2454151.09994
  - 2454151.10296
  - 2454151.106
  - 2454151.10903
  - 2454151.11205
  - 2454151.11508
  - 2455678.93823
  - 2455678.9472
  - 2455678.95609
  - 2455678.96501
  - 2455679.86471
  - 2455679.87375
  - 2455679.88267
  - 2455679.89157
  - 2455680.01921
  - 2455680.02818
  - 2455680.03712
  - 2455680.04601
  - 2455682.02566
  - 2455682.03411
  - 2455682.04261
  - 2455682.05107
  - 2455682.05949
  - 2456359.05454
  - 2456359.11163
  - 2456389.91577
  - 2456389.95953
  - 2456390.94815
  - 2456390.99334
  - 2456391.89477
  - 2456391.98137
  - 2456423.98295
  - 2456424.9852
  - 2456455.92587
  - 2456802.65553
  - 2457188.48183
  - 2458617.63512
  - 2458891.85229
  - 2460111.61658
  - 2460113.54571
reproduce:
  command: null
  files:
  - path: findings/code/dso0969-extreme-orbit-tno-625-au-2007-2023/dso0969_2007_2023_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; public Subaru archives; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: Subaru Suprime-Cam; CFHT MegaPrime; DECam survey programmes at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), Subaru (T09), DECam (W84)
  release: CADC archive; public Subaru archives; NOIRLab Astro Data Archive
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
  result: No match to a designated object. The object is candidate C760 of Huang’s public DECam list, which does not mark it as reported to the MPC.
reported_to: MPC, submission 2026-12-30T04:15:14.823_0000CT4n by F. Liao; not yet designated
---

## Plain-language summary
An object probably 90 to 190 km across on one of the longest orbits known. Its average distance from the Sun is 625 au. Only eight known objects that never come inside 30 au have a larger one. It moves between 39.1 and about 1,211 au, tilted 7°, in about 15,600 years. It is 39.4 au away now and will be closest in 2031. Zesen Huang’s public list of DECam candidates has it too, as C760.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Objects with average distances of hundreds of au are used to test how the outer Solar System formed and whether an unseen planet shapes their orbits. Very few have well-measured orbits.

## Methods
The object was found in a search of CFHT images of April 2011 that used no list. Huang’s positions of C760 (2014 and 2015) then helped to find it in images of other years. None of his positions is repeated here. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty positions from Subaru (2007), CFHT (2011 and 2013) and DECam (2014 to 2023) fit one orbit. The average distance is 625.1 ± 0.5 au around the centre of mass of the Solar System. Orbit: a 625 au, e 0.9374, i 7.06°. Brightness: g 24.4, r 23.9, i 23.1, which at this distance gives H_V about 7.7.

## Discussion
The arc of 16 years fixes the orbit well. The size is an estimate from brightness alone. Huang’s list does not mark C760 as reported to the MPC. F. Liao uploaded the positions to the MPC (2026-12-30T04:15:14.823_0000CT4n); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
