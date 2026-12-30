---
id: dso0692-steep-kuiper-belt-tno-2004
name: DSO0692
short_description: 'Small Kuiper belt object on a steep orbit: tilt 30°, average distance 47.8 au, about 330 years per lap; seen for 39 days'
claim: 'Candidate high-inclination Kuiper belt object DSO0692: a 47.8 au, e 0.10, i 29.8°, H_V about 8.3 (roughly 70-150 km), measured in 19 single archival exposures on 7 nights, 2004-08-14 to 2004-09-22 (39 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:15:22.648_0000CTA4), not yet designated.'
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
  ra_deg: 334.147209
  dec_deg: -17.331201
  epoch_mjd: 53231.5093
identifiers:
- DSO0692 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0692-steep-kuiper-belt-tno-2004/2004-08-17.webp
    label: CFHT i · 2004-08-17 · 7.2 arcsec wide
  - src: findings/assets/dso0692-steep-kuiper-belt-tno-2004/2004-09-14.webp
    label: CFHT r · 2004-09-14 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 47.8 au, e 0.10, i 29.8°
  dim: about 43 to 53 au from the Sun, about 330 years per lap; 43.2 au in 2004
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.4, i 24.3
  dim: median magnitudes in the archival images
- label: positions
  value: 19 single exposures on 7 nights, all sent to the MPC
  dim: 2004-08-14 to 2004-09-22 (39 days)
viewer_data:
  export_pill: DSO0692 · a 47.8 au, e 0.10, i 29.8°
  el:
    a: 48.3141
    e: 0.14281
    i: 29.7353
    node: 138.9204
    peri: 145.078
    M0: 36.02205
    n: 0.0029348985
    epoch: 2453235.5
  obs_jd:
  - 2453232.0093
  - 2453234.95631
  - 2453234.96294
  - 2453234.96958
  - 2453234.97622
  - 2453234.98944
  - 2453234.99605
  - 2453235.00221
  - 2453235.00633
  - 2453235.02323
  - 2453239.95317
  - 2453253.90201
  - 2453253.91523
  - 2453253.9406
  - 2453262.8456
  - 2453266.79804
  - 2453266.82656
  - 2453270.82086
  - 2453270.85194
reproduce:
  command: null
  files:
  - path: findings/code/dso0692-steep-kuiper-belt-tno-2004/cfhtls2004_dso0692_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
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
reported_to: MPC, submission 2026-12-30T10:15:22.648_0000CTA4 by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across, on a steep orbit tilted 30°. It moves between about 43 and 53 au from the Sun and was near its closest point in 2004. One lap takes about 330 years. Of 3,105 known objects at Kuiper belt distances, 235 are tilted more than 27.5°. Our images cover only 39 days, so these numbers are still rough.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of August and September 2004. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nineteen exposures on seven nights are reported; with 25 fainter ones added, the average distance is 47.8 ± 0.5 au and e is 0.10 ± 0.02. The 19 alone give 48.0 ± 0.8 au. Orbit: a 47.8 au, e 0.10, i 29.8°. Brightness: r 24.4, i 24.3, which at this distance gives H_V about 8.3.

## Discussion
It was looked for in images of 2005 and not found, so it is known from one season. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:15:22.648_0000CTA4); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
