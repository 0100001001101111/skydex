---
id: dso0602-scattered-tno-131-au-2005-2019
name: DSO0602
short_description: 'Small object on a long flat orbit, now near its closest point: 34 to 131 au, tilt 3.0°, 748 years per lap'
claim: 'Candidate scattered trans-Neptunian object DSO0602: a 82.40 au, e 0.585, i 3.02°, H_V about 8.3 (roughly 70-150 km), measured in 28 single archival exposures on 7 nights, 2005-10-10 to 2019-09-01 (13.9 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:40:15.329_0000CT7o), not yet designated.'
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
  ra_deg: 8.096892
  dec_deg: 4.838616
  epoch_mjd: 53653.36462
identifiers:
- DSO0602 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0602-scattered-tno-131-au-2005-2019/2017-11-11.webp
    label: DECam r · 2017-11-11 · 10 arcsec wide
  - src: findings/assets/dso0602-scattered-tno-131-au-2005-2019/2019-09-01.webp
    label: DECam r · 2019-09-01 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 82.40 au, e 0.585, i 3.02°
  dim: 34.2 to 130.6 au from the Sun, 748 years per lap, now 34.6 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.0, r 23.6, i 23.3, z 22.8
  dim: median magnitudes in the archival images
- label: positions
  value: 28 single exposures on 7 nights, all sent to the MPC
  dim: 2005-10-10 to 2019-09-01 (13.9 years)
viewer_data:
  export_pill: DSO0602 · a 82.40 au, e 0.585, i 3.02°
  el:
    a: 82.4009
    e: 0.58469
    i: 3.0164
    node: 213.0666
    peri: 212.112
    M0: 353.31425
    n: 0.0013176691
    epoch: 2458727.5
  obs_jd:
  - 2453653.86462
  - 2453653.87052
  - 2458012.89855
  - 2458051.73753
  - 2458068.65734
  - 2458068.6586
  - 2458398.66086
  - 2458670.92302
  - 2458670.92817
  - 2458670.9316
  - 2458670.93334
  - 2458670.93511
  - 2458670.93683
  - 2458670.93854
  - 2458727.89044
  - 2458727.89215
  - 2458727.89388
  - 2458727.8956
  - 2458727.89734
  - 2458727.89905
  - 2458727.90078
  - 2458727.9025
  - 2458727.90422
  - 2458727.90594
  - 2458727.90766
  - 2458727.90939
  - 2458727.91112
  - 2458727.91284
reproduce:
  command: null
  files:
  - path: findings/code/dso0602-scattered-tno-131-au-2005-2019/dso0602_2005_2019_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2019A-0915, 2019B-1010 and 2014B-0404 (Legacy Survey) at CTIO; CFHT MegaPrime (run 05BC15)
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
reported_to: MPC, submission 2026-12-30T07:40:15.329_0000CT7o by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 150 km across, on a long oval orbit. It moves between 34.2 and 130.6 au from the Sun in about 748 years, and its orbit is tilted only 3.0°. About 320 known objects average more than 70 au and never come inside 34 au. It is 34.6 au away now and will be closest in 2033. Images from 2005 to 2019 fix the average distance to 0.04 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of the sky around Uranus from July and September 2019. Its possible orbits were followed back through survey images of 2018 and 2017, and then to CFHT images of October 2005. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-six DECam and two CFHT exposures on seven nights fit one orbit. The average distance is 82.40 ± 0.04 au around the centre of mass of the Solar System; the value sent to the MPC, 81.85 au, is measured from the Sun. Orbit: a 82.40 au, e 0.585, i 3.02°. Brightness: g 25.0, r 23.6, i 23.3, z 22.8, which at this distance gives H_V about 8.3.

## Discussion
The year 2005 rests on two images taken eight minutes apart, one clear and one weaker. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:40:15.329_0000CT7o); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
