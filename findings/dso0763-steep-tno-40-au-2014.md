---
id: dso0763-steep-tno-40-au-2014
name: DSO0763
short_description: Small Kuiper belt object, 39 to 42 au from the Sun in 2014, tilt 25 to 30°; seen for eight days
claim: 'Candidate high-inclination Kuiper belt object DSO0763: 39 to 42 au from the Sun in 2014, i 25 to 30°, H_V 8.0 to 8.3 (roughly 70-170 km), measured in 6 single archival exposures on 4 nights, 2014-09-17 to 2014-09-25 (8.0 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:42:19.478_0000CT7I), not yet designated.'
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
  ra_deg: 19.20127
  dec_deg: -15.784353
  epoch_mjd: 56917.20728
identifiers:
- DSO0763 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0763-steep-tno-40-au-2014/2014-09-17.webp
    label: DECam VR · 2014-09-17 · 10 arcsec wide
  - src: findings/assets/dso0763-steep-tno-40-au-2014/2014-09-22.webp
    label: DECam VR · 2014-09-22 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 39 to 42 au from the Sun in 2014, i 25 to 30°
  dim: from eight days of images; the length and shape of the orbit are open
- label: size
  value: roughly 70-170 km
  dim: H_V 8.0 to 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.7, VR 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 6 single exposures on 4 nights, all sent to the MPC
  dim: 2014-09-17 to 2014-09-25 (8.0 days)
viewer_data:
  export_pill: DSO0763 · 39 to 42 au from the Sun in 2014, i 25 to 30°
  el:
    a: 41.1928
    e: 0.0041
    i: 27.9042
    node: 59.1115
    peri: 58.602
    M0: 250.13239
    n: 0.0037279715
    epoch: 2456918.5
  obs_jd:
  - 2456917.70728
  - 2456917.78378
  - 2456917.85881
  - 2456918.86309
  - 2456922.82312
  - 2456925.74309
reproduce:
  command: null
  files:
  - path: findings/code/dso0763-steep-tno-40-au-2014/decam2014_dso0763_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2014B-0303 and Dark Energy Survey programme 2012B-0001 at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-30'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T06:42:19.478_0000CT7I by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 170 km across. Our images cover eight days of September 2014. They show that it was 39 to 42 au from the Sun, on a steep orbit tilted 25 to 30°. About 12 percent of the known objects at Kuiper belt distances are tilted more than 24°. Eight days are too short to tell how long or how oval the orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found by comparing public images of several nights with each other, removing everything that stays in place and linking what is left into tracks. The orbits allowed by the first three nights then led to it in a survey image of a fourth. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Six exposures on four nights fit one orbit. One more image that was not used shows the object at 19 times the noise at the predicted place. Orbit: 39 to 42 au from the Sun in 2014, i 25 to 30°. Brightness: r 23.7, VR 24.0, which at this distance gives H_V 8.0 to 8.3.

## Discussion
Images from another year would fix the orbit. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:42:19.478_0000CT7I); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
