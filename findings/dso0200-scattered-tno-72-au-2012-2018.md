---
id: dso0200-scattered-tno-72-au-2012-2018
name: DSO0200
short_description: 'Small object on an oval orbit: 36 to 72 au, tilt 15°, 398 years per lap, now 40.6 au away'
claim: 'Candidate trans-Neptunian object on an oval orbit DSO0200: a 54.15 au, e 0.329, i 15.22°, H_V about 8.3 (roughly 70-150 km), measured in 17 single archival exposures on 10 nights, 2012-10-18 to 2018-09-09 (5.9 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:44:37.463_0000CT7t), not yet designated.'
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
  ra_deg: 19.014769
  dec_deg: -0.900151
  epoch_mjd: 56218.37967
identifiers:
- DSO0200 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0200-scattered-tno-72-au-2012-2018/2013-10-05.webp
    label: DECam r · 2013-10-05 · 10 arcsec wide
  - src: findings/assets/dso0200-scattered-tno-72-au-2012-2018/2013-10-06.webp
    label: DECam g · 2013-10-06 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 54.15 au, e 0.329, i 15.22°
  dim: 36.3 to 72.0 au from the Sun, 398 years per lap, now 40.6 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.1, r 23.7, i 23.3, z 23.2
  dim: median magnitudes in the archival images
- label: positions
  value: 17 single exposures on 10 nights, all sent to the MPC
  dim: 2012-10-18 to 2018-09-09 (5.9 years)
viewer_data:
  export_pill: DSO0200 · a 54.15 au, e 0.329, i 15.22°
  el:
    a: 54.1456
    e: 0.32919
    i: 15.2213
    node: 166.0325
    peri: 180.796
    M0: 16.26359
    n: 0.0024737698
    epoch: 2456570.5
  obs_jd:
  - 2456218.87967
  - 2456218.93769
  - 2456570.81716
  - 2456570.81983
  - 2456570.82248
  - 2456570.82512
  - 2456570.82776
  - 2456570.84438
  - 2456571.76379
  - 2456571.76643
  - 2456572.82854
  - 2456958.72661
  - 2456978.63912
  - 2457333.62959
  - 2457683.69972
  - 2458072.65507
  - 2458370.7704
reproduce:
  command: null
  files:
  - path: findings/code/dso0200-scattered-tno-72-au-2012-2018/dso0200_2012_2018_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2013B-0438 (SHELA) and Dark Energy Survey programme 2012B-0001 at CTIO; CFHT MegaPrime (run 12BF03)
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
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T07:44:37.463_0000CT7t by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 150 km across, on an oval orbit. It moves between 36.3 and 72.0 au from the Sun, tilted 15°, in about 398 years. It was closest in 1996 and is 40.6 au away now, moving outward. Images from 2012 to 2018 fix the average distance to 0.01 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of October 2013 and followed through Dark Energy Survey images to 2018. The orbit then led to two CFHT images of October 2012. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fifteen DECam and two CFHT exposures on ten nights fit one orbit. The orbit predicted the place of 2012 to 0.3 arcsec. The average distance is 54.15 ± 0.01 au around the centre of mass of the Solar System; the value sent to the MPC, 54.28 au, is measured from the Sun. Orbit: a 54.15 au, e 0.329, i 15.22°. Brightness: g 24.1, r 23.7, i 23.3, z 23.2, which at this distance gives H_V about 8.3.

## Discussion
The position of November 2015 lies on a faint fixed source and carries a larger error. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:44:37.463_0000CT7t); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
