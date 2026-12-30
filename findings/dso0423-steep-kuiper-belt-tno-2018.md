---
id: dso0423-steep-kuiper-belt-tno-2018
name: DSO0423
short_description: 'Small Kuiper belt object on a steep orbit: tilt 31°, 42 au from the Sun in 2018; seen for 106 days'
claim: 'Candidate high-inclination Kuiper belt object DSO0423: a 40 au (39 to 54), i 31.29°, H_V about 8.1 (roughly 70-160 km), measured in 13 positions on 4 nights, 2018-08-13 to 2018-11-27 (106 days); 11 positions come from single exposures and the two VST positions of November from added images. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:39:35.771_0000CT7F), not yet designated.'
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
  ra_deg: 355.887648
  dec_deg: -29.636521
  epoch_mjd: 58343.39502
identifiers:
- DSO0423 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0423-steep-kuiper-belt-tno-2018/2018-08-13.webp
    label: DECam i · 2018-08-13 · 10 arcsec wide
  - src: findings/assets/dso0423-steep-kuiper-belt-tno-2018/2018-08-14.webp
    label: DECam r · 2018-08-14 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 40 au (39 to 54), i 31.29°
  dim: 42.2 au from the Sun in 2018; the shape of the orbit is open
- label: size
  value: roughly 70-160 km
  dim: H_V about 8.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.1, i 23.6
  dim: median magnitudes in the archival images
- label: positions
  value: 13 positions on 4 nights, all sent to the MPC
  dim: 2018-08-13 to 2018-11-27 (106 days); 11 positions come from single exposures and the two VST positions of November from added images
viewer_data:
  export_pill: DSO0423 · a 40 au (39 to 54), i 31.29°
  el:
    a: 40.2238
    e: 0.07861
    i: 31.289
    node: 113.4253
    peri: 6.394
    M0: 234.56738
    n: 0.0038634901
    epoch: 2458344.5
  obs_jd:
  - 2458343.89502
  - 2458343.89881
  - 2458344.72464
  - 2458344.72845
  - 2458344.73607
  - 2458344.73987
  - 2458344.74368
  - 2458344.74749
  - 2458344.7513
  - 2458344.75511
  - 2458344.75892
  - 2458447.54219
  - 2458449.59022
reproduce:
  command: null
  files:
  - path: findings/code/dso0423-steep-kuiper-belt-tno-2018/dso0423_2018_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: ESO archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam at CTIO; VST OmegaCAM at Paranal (ESO)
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
reported_to: MPC, submission 2026-12-30T06:39:35.771_0000CT7F by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 160 km across, on an orbit tilted 31°. Of 3,105 known objects at Kuiper belt distances, 131 are tilted more than 30°. It was 42.2 au from the Sun in 2018. Our images cover 106 days, which fix the distance and the tilt but not the length of the orbit: the average distance could be anywhere from 39 to 54 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in DECam images of 2018 August 13 and 14 and then in VST images of November. Positions were measured against Gaia DR3 stars; 11 positions come from single exposures and the two VST positions of November from added images. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirteen positions on four nights fit one orbit with a typical miss of 0.08 arcsec. Orbit: a 40 au (39 to 54), i 31.29°. Brightness: r 24.1, i 23.6, which at this distance gives H_V about 8.1.

## Discussion
Images from another year would fix the orbit. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:39:35.771_0000CT7F); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
