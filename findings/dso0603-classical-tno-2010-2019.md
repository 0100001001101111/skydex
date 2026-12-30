---
id: dso0603-classical-tno-2010-2019
name: DSO0603
short_description: 'Kuiper belt object near its closest point: 39.7 to 49.7 au, tilt 6.4°, 298 years per lap'
claim: 'Candidate classical Kuiper belt object DSO0603: a 44.68 au, e 0.112, i 6.38°, H_V about 7.9 (roughly 80-170 km), measured in 17 single archival exposures on 5 nights, 2010-10-01 to 2019-09-02 (8.9 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:42:23.849_0000CT7p), not yet designated.'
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
  ra_deg: 20.1762
  dec_deg: 8.712477
  epoch_mjd: 55470.38308
identifiers:
- DSO0603 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0603-classical-tno-2010-2019/2019-07-06.webp
    label: DECam i · 2019-07-06 · 10 arcsec wide
  - src: findings/assets/dso0603-classical-tno-2010-2019/2019-09-02.webp
    label: DECam i · 2019-09-02 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 44.68 au, e 0.112, i 6.38°
  dim: 39.7 to 49.7 au from the Sun, 298 years per lap, now 39.8 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.8, r 23.6, i 23.2
  dim: median magnitudes in the archival images
- label: positions
  value: 17 single exposures on 5 nights, all sent to the MPC
  dim: 2010-10-01 to 2019-09-02 (8.9 years)
viewer_data:
  export_pill: DSO0603 · a 44.68 au, e 0.112, i 6.38°
  el:
    a: 44.6762
    e: 0.11194
    i: 6.383
    node: 203.2406
    peri: 186.28
    M0: 4.4296
    n: 0.0033005729
    epoch: 2458728.5
  obs_jd:
  - 2455470.88308
  - 2455470.88764
  - 2455470.9159
  - 2455470.92045
  - 2458051.73858
  - 2458339.86844
  - 2458670.92062
  - 2458670.93334
  - 2458670.93511
  - 2458728.89011
  - 2458728.89183
  - 2458728.89528
  - 2458728.89699
  - 2458728.90729
  - 2458728.91074
  - 2458728.91246
  - 2458728.91592
reproduce:
  command: null
  files:
  - path: findings/code/dso0603-classical-tno-2010-2019/dso0603_2010_2019_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2019A-0915, 2019B-1010 and 2014B-0404 (Legacy Survey) at CTIO; CFHT MegaPrime (run 10BF11, MATLAS)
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
reported_to: MPC, submission 2026-12-30T07:42:23.849_0000CT7p by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 170 km across. It moves between 39.7 and 49.7 au from the Sun, tilted 6.4°, in about 298 years. It was closest in 2016 and is 39.8 au away now, so it is about as bright as it ever gets. Images from 2010 to 2019 fix the average distance to 0.012 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of the sky around Uranus from July and September 2019. Its possible orbits were followed back through survey images of 2018 and 2017, and then to CFHT images of October 2010. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirteen DECam and four CFHT exposures on five nights fit one orbit. The average distance is 44.68 ± 0.01 au around the centre of mass of the Solar System; the value sent to the MPC, 44.58 au, is measured from the Sun. Orbit: a 44.68 au, e 0.112, i 6.38°. Brightness: g 24.8, r 23.6, i 23.2, which at this distance gives H_V about 7.9.

## Discussion
The years 2017 and 2018 rest on one image each. Seven more survey images of 2015 to 2018, added together, show the object at 7.3 times the noise. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:42:23.849_0000CT7p); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
