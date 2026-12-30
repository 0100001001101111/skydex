---
id: dso0765-steep-kuiper-belt-tno-2014-2017
name: DSO0765
short_description: 'Small Kuiper belt object on a steep orbit: tilt 31°, 38 to 49 au, 291 years per lap'
claim: 'Candidate high-inclination Kuiper belt object DSO0765: a 43.89 au, e 0.124, i 30.96°, H_V about 7.7 (roughly 90-190 km), measured in 11 single archival exposures on 8 nights, 2014-09-17 to 2017-12-23 (3.3 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T07:50:22.205_0000CT7x), not yet designated.'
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
  ra_deg: 20.259649
  dec_deg: -17.64196
  epoch_mjd: 56917.29163
identifiers:
- DSO0765 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0765-steep-kuiper-belt-tno-2014-2017/2014-09-17.webp
    label: DECam VR · 2014-09-17 · 10 arcsec wide
  - src: findings/assets/dso0765-steep-kuiper-belt-tno-2014-2017/2016-12-05.webp
    label: DECam r · 2016-12-05 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 43.89 au, e 0.124, i 30.96°
  dim: 38.5 to 49.3 au from the Sun, 291 years per lap, now 46.5 au
- label: size
  value: roughly 90-190 km
  dim: H_V about 7.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.1, r 24.1, VR 24.3, i 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 11 single exposures on 8 nights, all sent to the MPC
  dim: 2014-09-17 to 2017-12-23 (3.3 years)
viewer_data:
  export_pill: DSO0765 · a 43.89 au, e 0.124, i 30.96°
  el:
    a: 43.8858
    e: 0.12382
    i: 30.9607
    node: 144.1785
    peri: 120.18
    M0: 97.43719
    n: 0.0033901486
    epoch: 2456918.5
  obs_jd:
  - 2456917.79163
  - 2456917.86725
  - 2456918.8815
  - 2456921.8069
  - 2456922.89682
  - 2457332.61551
  - 2457332.6169
  - 2457333.64373
  - 2457727.66362
  - 2457727.66498
  - 2458110.62509
reproduce:
  command: null
  files:
  - path: findings/code/dso0765-steep-kuiper-belt-tno-2014-2017/decam2014_2017_dso0765_submit.psv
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
reported_to: MPC, submission 2026-12-30T07:50:22.205_0000CT7x by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 90 to 190 km across, on an orbit tilted 31°. Of 3,105 known objects at Kuiper belt distances, only 131 are tilted more than 30°. It moves between 38.5 and 49.3 au from the Sun in about 291 years. It was closest around 1936 and is 46.5 au away now. This is one of our weaker cases: the images after 2014 show it only faintly, and its brightness may change.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found by comparing public images of several nights with each other, removing everything that stays in place and linking what is left into tracks. All orbits that fit September 2014 were then followed through Dark Energy Survey images of the next years. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eleven exposures on eight nights fit one orbit with a typical miss of 0.14 arcsec. The average distance is 43.89 ± 0.01 au around the centre of mass of the Solar System. Orbit: a 43.89 au, e 0.124, i 30.96°. Brightness: g 24.1, r 24.1, VR 24.3, i 23.7, which at this distance gives H_V about 7.7.

## Discussion
In 29 more survey images, added along this orbit, the object shows at 7 times the noise, less than half of what its brightness in the single images predicts. It may vary in brightness. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:50:22.205_0000CT7x); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
