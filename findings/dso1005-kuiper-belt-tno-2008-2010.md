---
id: dso1005-kuiper-belt-tno-2008-2010
name: DSO1005
short_description: 'Kuiper belt object near its farthest point: 39 to 48 au, tilt 14°, 285 years per lap, now 47.3 au away'
claim: 'Candidate Kuiper belt object DSO1005: a 43.30 au, e 0.102, i 13.82°, H_V about 7.5 (roughly 90-210 km), measured in 30 single archival exposures on 7 nights, 2008-03-03 to 2010-01-10 (22 months). No match to a designated object as of 2026-12-31. The unidentified MPC tracklet K806404 (2016, reported by others) fits the same orbit. Positions submitted to the MPC (2026-12-31T06:48:24.679_0000CTSL), not yet designated.'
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
  ra_deg: 188.549764
  dec_deg: 11.665682
  epoch_mjd: 54528.44554
identifiers:
- DSO1005 (MPC trkSub)
- K806404 (MPC isolated tracklet, fits the orbit)
images:
  cutouts:
  - src: findings/assets/dso1005-kuiper-belt-tno-2008-2010/2008-03-03.webp
    label: CFHT i · 2008-03-03 · 7.2 arcsec wide
  - src: findings/assets/dso1005-kuiper-belt-tno-2008-2010/2010-01-09.webp
    label: CFHT i · 2010-01-09 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 43.30 au, e 0.102, i 13.82°
  dim: 38.9 to 47.7 au from the Sun, 285 years per lap, now 47.3 au
- label: size
  value: roughly 90-210 km
  dim: H_V about 7.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.6, r 24.0, i 23.5
  dim: median magnitudes in the archival images
- label: positions
  value: 30 single exposures on 7 nights, all sent to the MPC
  dim: 2008-03-03 to 2010-01-10 (22 months)
viewer_data:
  export_pill: DSO1005 · a 43.30 au, e 0.102, i 13.82°
  el:
    a: 43.2988
    e: 0.10168
    i: 13.8185
    node: 93.7625
    peri: 267.099
    M0: 182.30894
    n: 0.0034593144
    epoch: 2454531.5
  obs_jd:
  - 2454528.94554
  - 2454528.95086
  - 2454531.0319
  - 2454531.04041
  - 2454531.04895
  - 2454531.066
  - 2454531.07451
  - 2454531.91609
  - 2454531.92401
  - 2454531.93191
  - 2454531.93981
  - 2454531.94772
  - 2454531.95561
  - 2454539.85485
  - 2454539.86344
  - 2454618.80319
  - 2454618.81172
  - 2454618.82022
  - 2454618.82876
  - 2454618.83726
  - 2454618.84582
  - 2454618.85434
  - 2455206.0339
  - 2455206.07229
  - 2455206.11074
  - 2455206.14978
  - 2455206.15509
  - 2455206.16605
  - 2455207.06878
  - 2455207.10749
reproduce:
  command: null
  files:
  - path: findings/code/dso1005-kuiper-belt-tno-2008-2010/cfht2008_2010_dso1005_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programmes 08AC16, 08AF20 and 10AP03)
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
  result: No match to a designated object. The unidentified MPC tracklet K806404 (T09, 2016-04-10), reported by others, fits the same orbit.
reported_to: MPC, submission 2026-12-31T06:48:24.679_0000CTSL by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 210 km across. It moves between 38.9 and 47.7 au from the Sun, tilted 14°, in about 285 years. It was at its farthest point when the images were taken in 2008 and is 47.3 au away now. Images from 2008 to 2010 fix the average distance to 0.01 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of the field of the galaxy M87 from March 2008, and its orbit led to images of January 2010. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty exposures on seven nights fit one orbit with a typical miss of 0.03 arcsec. The average distance is 43.30 ± 0.01 au around the centre of mass of the Solar System. As a test, nine DECam survey images of 2017 and 2018 were added along the orbit: they show the object at 12 times the noise. Orbit: a 43.30 au, e 0.102, i 13.82°. Brightness: g 24.6, r 24.0, i 23.5, which at this distance gives H_V about 7.5.

## Discussion
The unidentified tracklet K806404 (Subaru, April 2016), reported by others, lies on the same orbit. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-31T06:48:24.679_0000CTSL); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
