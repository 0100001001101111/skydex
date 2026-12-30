---
id: dso0722-very-steep-tno-2017
name: DSO0722
short_description: 'Small object beyond Neptune on a very steep orbit: tilt 36°, about 36 to 51 au; seen for 36 days'
claim: 'Candidate high-inclination trans-Neptunian object DSO0722: a about 43 au, e about 0.17, i 35.9°, H_V about 9.4 (roughly 40-90 km), measured in 7 single archival exposures on 5 nights, 2017-02-17 to 2017-03-25 (36 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:46:02.728_0000CTBr), not yet designated.'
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
  ra_deg: 152.435011
  dec_deg: -6.368812
  epoch_mjd: 57801.30844
identifiers:
- DSO0722 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0722-very-steep-tno-2017/2017-02-17.webp
    label: DECam r · 2017-02-17 · 10 arcsec wide
  - src: findings/assets/dso0722-very-steep-tno-2017/2017-02-19.webp
    label: DECam r · 2017-02-19 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a about 43 au, e about 0.17, i 35.9°
  dim: a is 42 to 47 au; closest point about 36 au
- label: size
  value: roughly 40-90 km
  dim: H_V about 9.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.1, VR 24.7
  dim: median magnitudes in the archival images
- label: positions
  value: 7 single exposures on 5 nights, all sent to the MPC
  dim: 2017-02-17 to 2017-03-25 (36 days)
viewer_data:
  export_pill: DSO0722 · a about 43 au, e about 0.17, i 35.9°
  el:
    a: 43.0561
    e: 0.17036
    i: 36.0331
    node: 179.9167
    peri: 341.83
    M0: 353.04608
    n: 0.0034886085
    epoch: 2457803.5
  obs_jd:
  - 2457801.80844
  - 2457801.81604
  - 2457803.81684
  - 2457803.82674
  - 2457835.54367
  - 2457836.53749
  - 2457837.53192
reproduce:
  command: null
  files:
  - path: findings/code/dso0722-very-steep-tno-2017/dso0722_2017_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes at CTIO, among them 2017A-0911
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
  - MPChecker
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T10:46:02.728_0000CTBr by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 40 to 90 km across, on a very steep orbit tilted 36°. It was about 36 au from the Sun in early 2017, close to its nearest point. Its average distance is 42 to 47 au. The images cover only 36 days, so the length and shape of the orbit are still rough.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
A faint track in three DECam images of 2017 March 23 to 25 was too weak to report. Eighty-six images of February, added along its possible orbits, showed the object at 26 times the noise, and it was then measured in single images. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Seven exposures on five nights fit one orbit with a typical miss of 0.11 arcsec. The sum of 48 images of 2017 April 24 also shows the object, at 13 times the noise. Orbit: a about 43 au, e about 0.17, i 35.9°. Brightness: r 24.1, VR 24.7, which at this distance gives H_V about 9.4.

## Discussion
Two of the seven positions are weak, about 5 times the noise. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:46:02.728_0000CTBr); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
