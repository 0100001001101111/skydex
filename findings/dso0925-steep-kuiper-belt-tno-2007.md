---
id: dso0925-steep-kuiper-belt-tno-2007
name: DSO0925
short_description: 'Small Kuiper belt object on a steep orbit: tilt 31°, about 36 to 55 au, about 309 years per lap; seen for 39 days'
claim: 'Candidate high-inclination Kuiper belt object DSO0925: a 45.7 au, e 0.21, i 30.7°, H_V about 8.7 (roughly 50-120 km), measured in 13 single archival exposures on 6 nights, 2007-02-09 to 2007-03-20 (39 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:18:39.618_0000CTAE), not yet designated.'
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
  ra_deg: 150.47474
  dec_deg: 2.016123
  epoch_mjd: 54140.40683
identifiers:
- DSO0925 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0925-steep-kuiper-belt-tno-2007/2007-02-13.webp
    label: CFHT r · 2007-02-13 · 7.2 arcsec wide
  - src: findings/assets/dso0925-steep-kuiper-belt-tno-2007/2007-02-22.webp
    label: CFHT i · 2007-02-22 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 45.7 au, e 0.21, i 30.7°
  dim: about 36 to 55 au from the Sun, about 309 years per lap; 41.3 au in 2007
- label: size
  value: roughly 50-120 km
  dim: H_V about 8.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.5, i 24.3
  dim: median magnitudes in the archival images
- label: positions
  value: 13 single exposures on 6 nights, all sent to the MPC
  dim: 2007-02-09 to 2007-03-20 (39 days)
viewer_data:
  export_pill: DSO0925 · a 45.7 au, e 0.21, i 30.7°
  el:
    a: 45.9702
    e: 0.21664
    i: 30.6793
    node: 167.3752
    peri: 55.807
    M0: 308.65859
    n: 0.003162196
    epoch: 2454153.5
  obs_jd:
  - 2454140.90683
  - 2454140.91089
  - 2454144.90449
  - 2454144.91257
  - 2454151.90165
  - 2454153.9383
  - 2454153.94456
  - 2454153.95264
  - 2454153.95669
  - 2454153.96075
  - 2454172.79179
  - 2454179.78035
  - 2454179.78846
reproduce:
  command: null
  files:
  - path: findings/code/dso0925-steep-kuiper-belt-tno-2007/cfhtls2007_dso0925_submit.psv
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
reported_to: MPC, submission 2026-12-30T10:18:39.618_0000CTAE by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 50 to 120 km across, on a steep orbit tilted 31°. It moves between about 36 and 55 au from the Sun in about 309 years, and it was 41.3 au away in 2007. Of 3,105 known objects at Kuiper belt distances, 235 are tilted more than 27.5°. Our images cover only 39 days, so these numbers are still rough.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of February and March 2007. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirteen exposures on six nights are reported; with 50 fainter ones added, the average distance is 45.7 ± 0.5 au and e is 0.21 ± 0.02. Orbit: a 45.7 au, e 0.21, i 30.7°. Brightness: r 24.5, i 24.3, which at this distance gives H_V about 8.7.

## Discussion
The object is faint and known from one season. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:18:39.618_0000CTAE); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
