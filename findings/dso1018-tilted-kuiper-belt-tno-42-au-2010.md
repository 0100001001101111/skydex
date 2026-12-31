---
id: dso1018-tilted-kuiper-belt-tno-42-au-2010
name: DSO1018
short_description: Small object in the Kuiper belt, 41.6 au from the Sun in 2010, tilt 18°; seen for 30 days, orbit roughly known
claim: 'Candidate Kuiper belt object DSO1018: a about 41 au, i 18.3°, H_V about 8.1 (roughly 70-160 km), measured in 24 single archival exposures on 4 nights, 2010-04-19 to 2010-05-19 (30 days). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T08:07:43.266_0000CTTA), not yet designated.'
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
  ra_deg: 192.231547
  dec_deg: 8.74647
  epoch_mjd: 55305.27384
identifiers:
- DSO1018 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1018-tilted-kuiper-belt-tno-42-au-2010/2010-04-20.webp
    label: CFHT i · 2010-04-20 · 7.2 arcsec wide
  - src: findings/assets/dso1018-tilted-kuiper-belt-tno-42-au-2010/2010-05-11.webp
    label: CFHT r · 2010-05-11 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a about 41 au, i 18.3°
  dim: 41.6 au from the Sun in 2010; average distance 40.6 ± 1.7 au, e 0.12 ± 0.09
- label: size
  value: roughly 70-160 km
  dim: H_V about 8.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.3, r 23.8, i 23.4
  dim: median magnitudes in the archival images
- label: positions
  value: 24 single exposures on 4 nights, all sent to the MPC
  dim: 2010-04-19 to 2010-05-19 (30 days)
viewer_data:
  export_pill: DSO1018 · a about 41 au, i 18.3°
  el:
    a: 40.5038
    e: 0.11083
    i: 18.2774
    node: 145.7411
    peri: 293.957
    M0: 97.83998
    n: 0.0038234907
    epoch: 2455317.5
  obs_jd:
  - 2455305.77384
  - 2455305.77787
  - 2455305.78191
  - 2455305.78999
  - 2455305.79403
  - 2455306.76268
  - 2455306.77078
  - 2455306.7757
  - 2455306.77976
  - 2455306.78384
  - 2455306.78883
  - 2455306.79692
  - 2455327.74422
  - 2455327.74825
  - 2455327.7523
  - 2455327.75634
  - 2455327.76041
  - 2455327.76455
  - 2455335.81059
  - 2455335.81547
  - 2455335.825
  - 2455335.83449
  - 2455335.83922
  - 2455335.84874
reproduce:
  command: null
  files:
  - path: findings/code/dso1018-tilted-kuiper-belt-tno-42-au-2010/cfht2010_dso1018_submit.psv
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
reported_to: MPC, submission 2026-12-31T08:07:43.266_0000CTTA by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 160 km across, in the Kuiper belt. It was 41.6 au from the Sun in spring 2010, on an orbit tilted 18°. Our images cover 30 days, enough for a rough orbit: the average distance is about 41 au, good to 2 au. The shape of the orbit is still uncertain.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of the field of the gamma-ray burst GRB 100414A from April and May 2010. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-four exposures on four nights fit one orbit with a typical miss of 0.06 arcsec. The first three nights gave the place on the fourth, May 19, to 0.3 arcsec. Orbit: a about 41 au, i 18.3°. Brightness: g 24.3, r 23.8, i 23.4, which at this distance gives H_V about 8.1.

## Discussion
Images from another year would settle the orbit. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-31T08:07:43.266_0000CTTA); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
