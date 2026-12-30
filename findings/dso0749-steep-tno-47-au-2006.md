---
id: dso0749-steep-tno-47-au-2006
name: DSO0749
short_description: Kuiper belt object on a steep orbit, tilt 27°, 47.5 au from the Sun in 2006; seen for 37 days
claim: 'Candidate high-inclination trans-Neptunian object DSO0749: a about 45 au, i 26.9°, 47.5 au from the Sun in 2006, H_V about 7.8 (roughly 80-180 km), measured in 21 single archival exposures on 5 nights, 2005-12-31 to 2006-02-06 (37 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:07:23.224_0000CT9z), not yet designated.'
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
  ra_deg: 150.266628
  dec_deg: 1.709965
  epoch_mjd: 53735.4998
identifiers:
- DSO0749 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0749-steep-tno-47-au-2006/2006-01-05.webp
    label: CFHT r · 2006-01-05 · 7.2 arcsec wide
  - src: findings/assets/dso0749-steep-tno-47-au-2006/2006-01-31.webp
    label: CFHT i · 2006-01-31 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a about 45 au, i 26.9°, 47.5 au from the Sun in 2006
  dim: a is known to about 3 au, e is 0.15 with an error of 0.11
- label: size
  value: roughly 80-180 km
  dim: H_V about 7.8; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.3, i 24.1
  dim: median magnitudes in the archival images
- label: positions
  value: 21 single exposures on 5 nights, all sent to the MPC
  dim: 2005-12-31 to 2006-02-06 (37 days)
viewer_data:
  export_pill: DSO0749 · a about 45 au, i 26.9°, 47.5 au from the Sun in 2006
  el:
    a: 44.9244
    e: 0.14624
    i: 26.9267
    node: 170.3439
    peri: 98.591
    M0: 255.04509
    n: 0.0032732609
    epoch: 2453766.5
  obs_jd:
  - 2453735.9998
  - 2453740.95262
  - 2453740.95673
  - 2453740.96085
  - 2453740.96496
  - 2453742.96876
  - 2453742.975
  - 2453742.97906
  - 2453742.98318
  - 2453742.98729
  - 2453766.91572
  - 2453766.92238
  - 2453766.92902
  - 2453766.94863
  - 2453766.95269
  - 2453766.95676
  - 2453766.96082
  - 2453766.96489
  - 2453772.92389
  - 2453772.93724
  - 2453772.95045
reproduce:
  command: null
  files:
  - path: findings/code/dso0749-steep-tno-47-au-2006/cfhtls2006_dso0749_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime)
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
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T10:07:23.224_0000CT9z by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 180 km across, on a steep orbit tilted 27°. It was 47.5 au from the Sun in early 2006. Its average distance is about 45 au. Of 3,105 known objects at Kuiper belt distances, 336 are tilted 25° or more. We have images from 37 days only, so the length and shape of the orbit are still rough.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of January and February 2006. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-one exposures on five nights fit one orbit with a typical miss of 0.05 arcsec. The average distance is 45 ± 3 au and e is 0.15 ± 0.11. Orbit: a about 45 au, i 26.9°, 47.5 au from the Sun in 2006. Brightness: r 24.3, i 24.1, which at this distance gives H_V about 7.8.

## Discussion
The object has not been found in another year. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:07:23.224_0000CT9z); no designation yet. The orbit drawn in the viewer is one of many that fit.

## Corrections
