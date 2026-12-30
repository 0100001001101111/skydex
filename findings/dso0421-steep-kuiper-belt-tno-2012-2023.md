---
id: dso0421-steep-kuiper-belt-tno-2012-2023
name: DSO0421
short_description: 'Kuiper belt object on a steep orbit: 37 to 57 au, tilt 24°, 320 years per lap, images over 11 years'
claim: 'Candidate high-inclination Kuiper belt object DSO0421: a 46.80 au, e 0.215, i 24.42°, H_V about 7.3 (roughly 100-230 km), measured in 29 single archival exposures on 10 nights, 2012-05-08 to 2023-07-31 (11.2 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T05:51:06.859_0000CT5i), not yet designated.'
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
  ra_deg: 345.061659
  dec_deg: -32.774282
  epoch_mjd: 56055.36168
identifiers:
- DSO0421 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0421-steep-kuiper-belt-tno-2012-2023/2018-08-14.webp
    label: DECam r · 2018-08-14 · 10 arcsec wide
  - src: findings/assets/dso0421-steep-kuiper-belt-tno-2012-2023/2021-08-17.webp
    label: DECam i · 2021-08-17 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 46.80 au, e 0.215, i 24.42°
  dim: 36.7 to 56.9 au from the Sun, 320 years per lap, now 39.1 au
- label: size
  value: roughly 100-230 km
  dim: H_V about 7.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.4, r 22.8, i 22.4, z 22.4
  dim: median magnitudes in the archival images
- label: positions
  value: 29 single exposures on 10 nights, all sent to the MPC
  dim: 2012-05-08 to 2023-07-31 (11.2 years)
viewer_data:
  export_pill: DSO0421 · a 46.80 au, e 0.215, i 24.42°
  el:
    a: 46.7961
    e: 0.21547
    i: 24.4197
    node: 58.3149
    peri: 247.896
    M0: 22.89381
    n: 0.0030788556
    epoch: 2458344.5
  obs_jd:
  - 2456055.86168
  - 2456055.86498
  - 2456055.86825
  - 2456055.87154
  - 2456055.87479
  - 2457990.75735
  - 2457990.76064
  - 2457990.76393
  - 2457990.76722
  - 2458343.88362
  - 2458343.88741
  - 2458343.89122
  - 2458343.89881
  - 2458344.71598
  - 2458344.72464
  - 2458344.73225
  - 2458344.73987
  - 2458344.74368
  - 2458344.7513
  - 2458344.75511
  - 2458344.75892
  - 2458447.60353
  - 2458447.61341
  - 2458644.8394
  - 2459155.63587
  - 2459416.84044
  - 2459443.92301
  - 2460156.80515
  - 2460156.8865
reproduce:
  command: null
  files:
  - path: findings/code/dso0421-steep-kuiper-belt-tno-2012-2023/dso0421_2012_2023_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: ESO archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes at CTIO; VST OmegaCAM at Paranal (ESO)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: VST (309), DECam (W84)
  release: ESO archive; NOIRLab Astro Data Archive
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
reported_to: MPC, submission 2026-12-30T05:51:06.859_0000CT5i by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 100 to 230 km across, on an orbit tilted 24°. About 12 percent of the known objects at similar average distances are tilted that much. It moves between 36.7 and 56.9 au from the Sun in about 320 years. It was closest in 1998 and is 39.1 au away now. Images from 2012 to 2023 fix the orbit well.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in DECam images of 2018 August 13 and 14. Its orbit then led to DECam and VST images of other years. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eighteen DECam and 11 VST exposures on ten nights fit one orbit with a typical miss of 0.06 arcsec. The average distance is 46.80 au around the centre of mass of the Solar System; the value sent to the MPC, 46.90 au, is measured from the Sun. Orbit: a 46.80 au, e 0.215, i 24.42°. Brightness: g 23.4, r 22.8, i 22.4, z 22.4, which at this distance gives H_V about 7.3.

## Discussion
The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T05:51:06.859_0000CT5i); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
