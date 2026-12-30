---
id: dso0804-long-orbit-tno-124-au-2017-2022
name: DSO0804
short_description: 'Object on a 1,390-year orbit, now near its closest point: 34 to 215 au, average 124 au, tilt 17°'
claim: 'Candidate scattered trans-Neptunian object DSO0804: a 124.4 au, e 0.725, i 16.91°, H_V about 7.9 (roughly 80-170 km), measured in 36 single archival exposures on 6 nights, 2017-09-17 to 2022-07-29 (4.9 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:37:39.274_0000CT7m), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-27'
viewer: solar-orbit
coords:
  ra_deg: 348.174908
  dec_deg: -10.983746
  epoch_mjd: 58013.08468
identifiers:
- DSO0804 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0804-long-orbit-tno-124-au-2017-2022/2021-07-15.webp
    label: DECam g · 2021-07-15 · 10 arcsec wide
  - src: findings/assets/dso0804-long-orbit-tno-124-au-2017-2022/2021-08-12.webp
    label: DECam i · 2021-08-12 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 124.4 au, e 0.725, i 16.91°
  dim: 34.2 to 214.5 au from the Sun, about 1,390 years per lap, now 34.3 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.7, r 23.2, i 22.8
  dim: median magnitudes in the archival images
- label: positions
  value: 36 single exposures on 6 nights, all sent to the MPC
  dim: 2017-09-17 to 2022-07-29 (4.9 years)
viewer_data:
  export_pill: DSO0804 · a 124.4 au, e 0.725, i 16.91°
  el:
    a: 124.3541
    e: 0.72522
    i: 16.911
    node: 2.8373
    peri: 9.792
    M0: 357.78419
    n: 0.0007107449
    epoch: 2459410.5
  obs_jd:
  - 2458013.58468
  - 2458288.82312
  - 2459409.92455
  - 2459409.92662
  - 2459409.92869
  - 2459409.93076
  - 2459409.93284
  - 2459409.93491
  - 2459409.93697
  - 2459409.93903
  - 2459409.94111
  - 2459409.94319
  - 2459410.83871
  - 2459410.8417
  - 2459410.84469
  - 2459410.84768
  - 2459410.85068
  - 2459410.85367
  - 2459410.85666
  - 2459410.85967
  - 2459410.86266
  - 2459410.86565
  - 2459438.81457
  - 2459438.81662
  - 2459438.82286
  - 2459438.82494
  - 2459438.82703
  - 2459438.82909
  - 2459438.83116
  - 2459438.83324
  - 2459438.83531
  - 2459438.83738
  - 2459438.83946
  - 2459438.84152
  - 2459789.83951
  - 2459789.84334
reproduce:
  command: null
  files:
  - path: findings/code/dso0804-long-orbit-tno-124-au-2017-2022/dso0804_2017_2022_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2019A-0308, 2019A-0305 and 2014B-0404 (Legacy Survey) at CTIO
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
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T07:37:39.274_0000CT7m by F. Liao; not yet designated
---

## Plain-language summary
An object probably 80 to 170 km across on a long oval orbit. It moves between 34.2 and 214.5 au from the Sun, tilted 17°, in about 1,390 years. About 100 known objects that never come inside 30 au have an average distance beyond 120 au. It is 34.3 au away now and will be closest in 2030, so the next years are the best time to observe it.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of a galaxy cluster field from July and August 2021. The orbit then led to images of 2022, and to single survey images of 2017 and 2018. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty-six exposures on six nights fit one orbit with a typical miss of 0.06 arcsec. The average distance is 124.35 ± 0.04 au around the centre of mass of the Solar System; the value sent to the MPC, 128.48 au, is measured from the Sun. Orbit: a 124.4 au, e 0.725, i 16.91°. Brightness: g 23.7, r 23.2, i 22.8, which at this distance gives H_V about 7.9.

## Discussion
The years 2017 and 2018 rest on one weak image each, at places that the other nights predict to 0.2 arcsec. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:37:39.274_0000CT7m); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
