---
id: dso0701-tno-near-aphelion-56-au-2003-2019
name: DSO0701
short_description: 'Object found near the far end of its orbit, 56 au out: 37 to 56 au, tilt 8.3°, 317 years per lap'
claim: 'Candidate Kuiper belt object on an oval orbit DSO0701: a 46.52 au, e 0.206, i 8.28°, H_V about 7.4 (roughly 100-220 km), measured in 34 single archival exposures on 20 nights, 2003-07-22 to 2019-09-26 (16.2 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:07:45.829_0000CT7Y), not yet designated.'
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
  ra_deg: 334.387208
  dec_deg: -17.41435
  epoch_mjd: 52842.49314
identifiers:
- DSO0701 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0701-tno-near-aphelion-56-au-2003-2019/2003-08-22.webp
    label: CFHT r · 2003-08-22 · 7.2 arcsec wide
  - src: findings/assets/dso0701-tno-near-aphelion-56-au-2003-2019/2004-09-22.webp
    label: CFHT i · 2004-09-22 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 46.52 au, e 0.206, i 8.28°
  dim: 36.9 to 56.1 au from the Sun, 317 years per lap, now 53.6 au
- label: size
  value: roughly 100-220 km
  dim: H_V about 7.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.6, VR 24.6, i 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 34 single exposures on 20 nights, all sent to the MPC
  dim: 2003-07-22 to 2019-09-26 (16.2 years)
viewer_data:
  export_pill: DSO0701 · a 46.52 au, e 0.206, i 8.28°
  el:
    a: 46.5169
    e: 0.20636
    i: 8.2789
    node: 18.1845
    peri: 114.608
    M0: 204.24054
    n: 0.0031066145
    epoch: 2452880.5
  obs_jd:
  - 2452842.99314
  - 2452843.01451
  - 2452843.05901
  - 2452872.93376
  - 2452872.98668
  - 2452873.9199
  - 2452873.94264
  - 2452876.94362
  - 2452876.95487
  - 2452880.87184
  - 2452880.9419
  - 2452880.94667
  - 2452880.95144
  - 2452880.9562
  - 2452880.96096
  - 2452881.85888
  - 2452881.87215
  - 2452885.94578
  - 2452900.86026
  - 2452908.77809
  - 2453258.89392
  - 2453262.84634
  - 2453266.8273
  - 2453293.72409
  - 2453293.73071
  - 2453293.7804
  - 2453296.71298
  - 2453297.72859
  - 2453317.70519
  - 2453321.75942
  - 2453331.7041
  - 2453331.7107
  - 2458750.72832
  - 2458752.7069
reproduce:
  command: null
  files:
  - path: findings/code/dso0701-tno-near-aphelion-56-au-2003-2019/cfhtls2003_dso0701_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime); DECam at CTIO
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
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T07:07:45.829_0000CT7Y by F. Liao; not yet designated
---

## Plain-language summary
An object probably 100 to 220 km across that we caught near the far end of its orbit. It moves between 36.9 and 56.1 au from the Sun, tilted 8.3°, in about 317 years. It was 55.5 au away in 2003 and is 53.6 au away now. Most objects like it are found when they are close, because they are brighter then. It will be closest around 2141.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of July 2003 to November 2004. The orbit then led to DECam images of September 2019. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty-two CFHT and two DECam exposures on 20 nights fit one orbit. The average distance is 46.52 au around the centre of mass of the Solar System, known to 0.003 au. Orbit: a 46.52 au, e 0.206, i 8.28°. Brightness: r 24.6, VR 24.6, i 24.0, which at this distance gives H_V about 7.4.

## Discussion
The CFHT positions are weak, 3.5 to 10 times the noise, but there are many of them and their places are empty on other nights. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:07:45.829_0000CT7Y); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
