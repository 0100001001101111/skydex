---
id: dso0672-tilted-tno-63-au-2014
name: DSO0672
short_description: 'Small object on an oval orbit: 35 to 63 au, tilt 21°, about 345 years per lap; seen for 56 days near its closest point'
claim: 'Candidate trans-Neptunian object DSO0672: a 49.2 au, e 0.28, i 20.6°, H_V about 9.0 (roughly 50-110 km), measured in 13 single archival exposures on 3 nights, 2014-07-28 to 2014-09-22 (56 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:47:45.055_0000CTBu), not yet designated.'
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
  ra_deg: 338.234088
  dec_deg: -27.448435
  epoch_mjd: 56866.30305
identifiers:
- DSO0672 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0672-tilted-tno-63-au-2014/2014-08-05.webp
    label: DECam i · 2014-08-05 · 8.7 arcsec wide
  - src: findings/assets/dso0672-tilted-tno-63-au-2014/2014-09-22.webp
    label: DECam VR · 2014-09-22 · 8.7 arcsec wide
summary_rows:
- label: orbit
  value: a 49.2 au, e 0.28, i 20.6°
  dim: about 35 to 63 au from the Sun, about 345 years per lap; 35.5 au in 2014
- label: size
  value: roughly 50-110 km
  dim: H_V about 9.0; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.1, VR 24.4, i 23.8
  dim: median magnitudes in the archival images
- label: positions
  value: 13 single exposures on 3 nights, all sent to the MPC
  dim: 2014-07-28 to 2014-09-22 (56 days)
viewer_data:
  export_pill: DSO0672 · a 49.2 au, e 0.28, i 20.6°
  el:
    a: 50.1188
    e: 0.29398
    i: 20.54
    node: 21.2322
    peri: 314.739
    M0: 355.33298
    n: 0.0027778123
    epoch: 2456874.5
  obs_jd:
  - 2456866.80305
  - 2456866.8199
  - 2456874.77764
  - 2456874.78087
  - 2456874.8057
  - 2456874.81856
  - 2456874.825
  - 2456874.82822
  - 2456874.83145
  - 2456874.85076
  - 2456922.55419
  - 2456922.62366
  - 2456922.71572
reproduce:
  command: null
  files:
  - path: findings/code/dso0672-tilted-tno-63-au-2014/decam2014_dso0672_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0415, 2014B-0244 and 2014B-0303 at CTIO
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
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T10:47:45.055_0000CTBu by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 50 to 110 km across, on an oval orbit. It moves between about 35 and 63 au from the Sun, tilted 21°, in about 345 years. In 2014 it was 35.5 au away, at its closest point. Along most of its orbit a body this small would be too faint for these images.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by adding DECam images of July and August 2014 along slow motions, and its orbit led to images of September. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirteen exposures on three nights are reported. With fainter ones of July 26 added, the average distance is 49.2 ± 0.2 au; the 13 alone give 49.9 ± 0.4 au. Orbit: a 49.2 au, e 0.28, i 20.6°. Brightness: r 24.1, VR 24.4, i 23.8, which at this distance gives H_V about 9.0.

## Discussion
The known object 2014 SD350 is close by in the same images and is a different one. The first July position and the last September one are weak. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:47:45.055_0000CTBu); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
