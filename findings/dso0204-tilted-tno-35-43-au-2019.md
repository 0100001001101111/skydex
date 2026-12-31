---
id: dso0204-tilted-tno-35-43-au-2019
name: DSO0204
short_description: Small object beyond Neptune, 35 to 43 au from the Sun in 2019, tilt 22° or more; seen for 17 days, orbit not known yet
claim: 'Candidate trans-Neptunian object DSO0204: 35 to 43 au from the Sun in February 2019, i 22 to 63°, H_V 8.0 to 8.8 (roughly 50-170 km), measured in 10 single archival exposures on 3 nights, 2019-02-08 to 2019-02-25 (17 days). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T10:04:57.681_0000CTVQ), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 151.558006
  dec_deg: 6.016881
  epoch_mjd: 58522.23896
identifiers:
- DSO0204 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0204-tilted-tno-35-43-au-2019/2019-02-08.webp
    label: DECam g · 2019-02-08 · 10 arcsec wide
  - src: findings/assets/dso0204-tilted-tno-35-43-au-2019/2019-02-25.webp
    label: DECam i · 2019-02-25 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 35 to 43 au from the Sun in February 2019, i 22 to 63°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 50-170 km
  dim: H_V 8.0 to 8.8; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.6, i 23.8
  dim: median magnitudes in the archival images
- label: positions
  value: 10 single exposures on 3 nights, all sent to the MPC
  dim: 2019-02-08 to 2019-02-25 (17 days)
viewer_data:
  export_pill: DSO0204 · 35 to 43 au from the Sun in February 2019, i 22 to 63°
  el:
    a: 55.7869
    e: 0.3419
    i: 30.7418
    node: 159.8211
    peri: 18.876
    M0: 346.33917
    n: 0.0023654034
    epoch: 2458523.5
  obs_jd:
  - 2458522.73896
  - 2458522.75413
  - 2458522.75793
  - 2458522.76175
  - 2458523.75071
  - 2458523.7659
  - 2458539.7118
  - 2458539.71564
  - 2458539.72323
  - 2458539.72704
reproduce:
  command: null
  files:
  - path: findings/code/dso0204-tilted-tno-35-43-au-2019/delve2019_c204_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2019A-0305 at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match.
reported_to: MPC, submission 2026-12-31T10:04:57.681_0000CTVQ by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 50 to 170 km across. It was 35 to 43 au from the Sun in February 2019, on an orbit tilted at least 22°. We have images from three nights within 17 days only, so its orbit is not known yet.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found by comparing DECam images of a field in Sextans from 2019 February 8, 9 and 25. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Ten exposures on three nights fit one orbit with a typical miss of 0.08 arcsec. Orbit: 35 to 43 au from the Sun in February 2019, i 22 to 63°. Brightness: g 24.6, i 23.8, which at this distance gives H_V 8.0 to 8.8.

## Discussion
The positions are 6 to 8 times the noise. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-31T10:04:57.681_0000CTVQ); no designation yet. The orbit drawn in the viewer is only one of many that fit.

## Corrections
