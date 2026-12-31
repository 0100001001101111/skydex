---
id: dso1019-scattered-disc-tno-35-au-2010
name: DSO1019
short_description: Small object on a long, oval orbit, 35 au from the Sun in 2010, tilt 13°; seen for 30 days, orbit roughly known
claim: 'Candidate scattered disc object DSO1019: a 58 to 154 au, i 12.85°, H_V about 9.0 (roughly 50-110 km), measured in 10 single archival exposures on 4 nights, 2010-04-19 to 2010-05-19 (30 days). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T08:39:29.757_0000CTTj), not yet designated.'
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
  ra_deg: 192.206125
  dec_deg: 8.924529
  epoch_mjd: 55305.28595
identifiers:
- DSO1019 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1019-scattered-disc-tno-35-au-2010/2010-04-20.webp
    label: CFHT r · 2010-04-20 · 7.2 arcsec wide
  - src: findings/assets/dso1019-scattered-disc-tno-35-au-2010/2010-05-11.webp
    label: CFHT r · 2010-05-11 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 58 to 154 au, i 12.85°
  dim: 35.2 au from the Sun in 2010; average distance 58 to 154 au, e at least 0.39
- label: size
  value: roughly 50-110 km
  dim: H_V about 9.0; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.2, i 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 10 single exposures on 4 nights, all sent to the MPC
  dim: 2010-04-19 to 2010-05-19 (30 days)
viewer_data:
  export_pill: DSO1019 · a 58 to 154 au, i 12.85°
  el:
    a: 67.7551
    e: 0.51464
    i: 12.8463
    node: 88.9336
    peri: 135.128
    M0: 349.67943
    n: 0.0017672211
    epoch: 2455327.5
  obs_jd:
  - 2455305.78595
  - 2455305.79403
  - 2455306.77976
  - 2455306.80203
  - 2455327.74825
  - 2455327.76041
  - 2455335.81059
  - 2455335.82973
  - 2455335.84874
  - 2455335.85348
reproduce:
  command: null
  files:
  - path: findings/code/dso1019-scattered-disc-tno-35-au-2010/cfht2010_dso1019_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 10AT18)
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
reported_to: MPC, submission 2026-12-31T08:39:29.757_0000CTTj by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 50 to 110 km across. It was 35.2 au from the Sun in spring 2010, near its closest point, on an orbit tilted 13°. Our images cover 30 days. They show that the orbit is long and oval: the average distance is between 58 and 154 au. One lap takes at least 440 years.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of the field of the gamma-ray burst GRB 100414A from April and May 2010. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Ten exposures on four nights fit one orbit with a typical miss of 0.05 arcsec. The best fit has an average distance of 67 au. Orbit: a 58 to 154 au, i 12.85°. Brightness: r 24.2, i 23.7, which at this distance gives H_V about 9.0.

## Discussion
The object is faint, 4 to 7 times the noise in single images. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-31T08:39:29.757_0000CTTj); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
