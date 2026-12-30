---
id: dso0982-classical-tno-2015-2021
name: DSO0982
short_description: 'Kuiper belt object at the near end of its orbit: 41 to 47 au, tilt 5.7°, 293 years per lap'
claim: 'Candidate classical Kuiper belt object DSO0982: a 44.14 au, e 0.072, i 5.66°, H_V about 7.5 (roughly 90-210 km), measured in 26 single archival exposures on 10 nights, 2015-01-16 to 2021-02-23 (6.1 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T04:56:46.501_0000CT5D), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-29'
viewer: solar-orbit
coords:
  ra_deg: 162.271522
  dec_deg: 13.629087
  epoch_mjd: 57038.60781
identifiers:
- DSO0982 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0982-classical-tno-2015-2021/2015-01-16.webp
    label: CFHT r · 2015-01-16 · 7.2 arcsec wide
  - src: findings/assets/dso0982-classical-tno-2015-2021/2015-02-23.webp
    label: CFHT g · 2015-02-23 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 44.14 au, e 0.072, i 5.66°
  dim: 40.9 to 47.3 au from the Sun, 293 years per lap, now 41.0 au
- label: size
  value: roughly 90-210 km
  dim: H_V about 7.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.2, r 23.4, i 22.9
  dim: median magnitudes in the archival images
- label: positions
  value: 26 single exposures on 10 nights, all sent to the MPC
  dim: 2015-01-16 to 2021-02-23 (6.1 years)
viewer_data:
  export_pill: DSO0982 · a 44.14 au, e 0.072, i 5.66°
  el:
    a: 44.1398
    e: 0.07241
    i: 5.663
    node: 56.134
    peri: 131.086
    M0: 334.2235
    n: 0.0033609185
    epoch: 2457047.5
  obs_jd:
  - 2457039.10781
  - 2457039.12793
  - 2457039.13254
  - 2457039.13715
  - 2457040.11049
  - 2457040.11511
  - 2457040.11972
  - 2457047.03728
  - 2457047.0419
  - 2457047.0465
  - 2457047.0939
  - 2457047.09849
  - 2457047.1031
  - 2457047.10772
  - 2457076.8772
  - 2457076.88184
  - 2457076.89574
  - 2457076.90512
  - 2457782.7469
  - 2457782.74794
  - 2458154.81995
  - 2458194.69504
  - 2458511.79939
  - 2458511.80203
  - 2458548.72276
  - 2459268.74004
reproduce:
  command: null
  files:
  - path: findings/code/dso0982-classical-tno-2015-2021/dso0982_2015_2021_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (runs 14BP07, 15AP08); DECam survey programmes at CTIO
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
  - SkyBoT
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T04:56:46.501_0000CT5D by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 210 km across. It moves between 40.9 and 47.3 au from the Sun, tilted 5.7°, in about 293 years. It is 41 au away now and will be closest in 2036, so this is a good time to observe it. Images from 2015 to 2021 fix the average distance to 0.003 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of January and February 2015. Its orbit then led to DECam survey images of 2017 to 2021. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eighteen CFHT and eight DECam exposures on ten nights fit one orbit. The orbit from the other rows predicted the place of January 2019 to 0.3 arcsec. Orbit: a 44.14 au, e 0.072, i 5.66°. Brightness: g 24.2, r 23.4, i 22.9, which at this distance gives H_V about 7.5.

## Discussion
Five of the eight DECam positions are weak, about 5 times the noise. They lie on the orbit of the strong ones. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T04:56:46.501_0000CT5D); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
