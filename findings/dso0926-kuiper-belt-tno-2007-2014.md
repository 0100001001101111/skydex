---
id: dso0926-kuiper-belt-tno-2007-2014
name: DSO0926
short_description: 'Small Kuiper belt object: 37.5 to 47.5 au, tilt 13°, 277 years per lap, now 37.7 au away'
claim: 'Candidate Kuiper belt object DSO0926: a 42.51 au, e 0.118, i 12.96°, H_V about 8.8 (roughly 50-120 km), measured in 22 single archival exposures on 6 nights, 2007-01-20 to 2014-03-24 (7.2 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T08:43:45.781_0000CT8R), not yet designated.'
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
  ra_deg: 150.287153
  dec_deg: 1.712251
  epoch_mjd: 54120.46736
identifiers:
- DSO0926 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0926-kuiper-belt-tno-2007-2014/2007-02-13.webp
    label: CFHT r · 2007-02-13 · 7.2 arcsec wide
  - src: findings/assets/dso0926-kuiper-belt-tno-2007-2014/2007-02-22.webp
    label: CFHT i · 2007-02-22 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 42.51 au, e 0.118, i 12.96°
  dim: 37.5 to 47.5 au from the Sun, 277 years per lap, now 37.7 au
- label: size
  value: roughly 50-120 km
  dim: H_V about 8.8; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.3, VR 24.4, i 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 22 single exposures on 6 nights, all sent to the MPC
  dim: 2007-01-20 to 2014-03-24 (7.2 years)
viewer_data:
  export_pill: DSO0926 · a 42.51 au, e 0.118, i 12.96°
  el:
    a: 42.5084
    e: 0.1182
    i: 12.9563
    node: 283.9196
    peri: 279.669
    M0: 318.2894
    n: 0.0035562462
    epoch: 2454144.5
  obs_jd:
  - 2454120.96736
  - 2454122.0081
  - 2454122.01214
  - 2454122.01619
  - 2454144.87186
  - 2454144.87662
  - 2454144.88617
  - 2454144.90042
  - 2454144.90449
  - 2454144.90853
  - 2454144.91257
  - 2454151.9102
  - 2454151.91698
  - 2454151.99939
  - 2454153.90526
  - 2454153.92507
  - 2454153.93167
  - 2454153.9486
  - 2454153.96075
  - 2456740.53142
  - 2456740.59163
  - 2456740.65128
reproduce:
  command: null
  files:
  - path: findings/code/dso0926-kuiper-belt-tno-2007-2014/dso0926_2007_2014_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime); DECam programmes at CTIO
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
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T08:43:45.781_0000CT8R by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 50 to 120 km across. It moves between 37.5 and 47.5 au from the Sun, tilted 13°, in about 277 years. It is 37.7 au away now and still coming closer, until about 2039. Images from 2007 and 2014 fix the average distance to 0.015 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of January and February 2007. Its orbit then led to three deep DECam images of 2014 March 24. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nineteen CFHT and three DECam exposures on six nights fit one orbit with a typical miss of 0.06 arcsec. As a test, 17 survey images of 2014 to 2019 were added along the orbit: they show the object at 6.7 times the noise. Orbit: a 42.51 au, e 0.118, i 12.96°. Brightness: r 24.3, VR 24.4, i 24.0, which at this distance gives H_V about 8.8.

## Discussion
The link over seven years rests on one night of 2014, with three images. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:43:45.781_0000CT8R); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
