---
id: dso1016-tilted-kuiper-belt-tno-2006-2008
name: DSO1016
short_description: 'Small Kuiper belt object: 36 to 45 au, tilt 17°, 257 years per lap, now 44.9 au away'
claim: 'Candidate Kuiper belt object DSO1016: a 40.48 au, e 0.117, i 17.09°, H_V about 8.1 (roughly 70-160 km), measured in 16 single archival exposures on 6 nights, 2006-05-26 to 2008-06-03 (2.0 years). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T06:51:54.566_0000CTSN), not yet designated.'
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
  ra_deg: 334.233452
  dec_deg: -0.818317
  epoch_mjd: 53881.59688
identifiers:
- DSO1016 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1016-tilted-kuiper-belt-tno-2006-2008/2006-05-26.webp
    label: CFHT r · 2006-05-26 · 7.2 arcsec wide
  - src: findings/assets/dso1016-tilted-kuiper-belt-tno-2006-2008/2006-08-19.webp
    label: CFHT g · 2006-08-19 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 40.48 au, e 0.117, i 17.09°
  dim: 35.7 to 45.2 au from the Sun, 257 years per lap, now 44.9 au
- label: size
  value: roughly 70-160 km
  dim: H_V about 8.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.6, r 24.2, i 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 16 single exposures on 6 nights, all sent to the MPC
  dim: 2006-05-26 to 2008-06-03 (2.0 years)
viewer_data:
  export_pill: DSO1016 · a 40.48 au, e 0.117, i 17.09°
  el:
    a: 40.477
    e: 0.11731
    i: 17.0947
    node: 302.7129
    peri: 255.581
    M0: 127.84849
    n: 0.0038272859
    epoch: 2453940.5
  obs_jd:
  - 2453882.09688
  - 2453882.10329
  - 2453892.06365
  - 2453892.07006
  - 2453892.07767
  - 2453940.03506
  - 2453940.04277
  - 2453940.05817
  - 2453964.9752
  - 2453964.98294
  - 2453965.02153
  - 2453966.91453
  - 2453966.92089
  - 2453966.93362
  - 2453966.93999
  - 2454621.05457
reproduce:
  command: null
  files:
  - path: findings/code/dso1016-tilted-kuiper-belt-tno-2006-2008/cfht2006_2008_dso1016_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, Wide field W4 (CFHT MegaPrime)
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
  result: No match.
reported_to: MPC, submission 2026-12-31T06:51:54.566_0000CTSN by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 160 km across. It moves between 35.7 and 45.2 au from the Sun, tilted 17°, in about 257 years. It was closest around 1915 and is 44.9 au away now, near its farthest point. Images from 2006 and 2008 fix the average distance to 0.03 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of August 2006, and its orbit led to images of May 2006 and June 2008. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Sixteen exposures on six nights fit one orbit with a typical miss of 0.05 arcsec. The average distance is 40.48 ± 0.03 au around the centre of mass of the Solar System. Orbit: a 40.48 au, e 0.117, i 17.09°. Brightness: g 24.6, r 24.2, i 24.0, which at this distance gives H_V about 8.1.

## Discussion
The year 2008 rests on one exposure. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-31T06:51:54.566_0000CTSN); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
