---
id: dso0674-steep-inner-belt-tno-2014-2018
name: DSO0674
short_description: 'Small inner Kuiper belt object on a steep orbit: 35 to 41 au, tilt 25°, 234 years per lap'
claim: 'Candidate inner Kuiper belt object DSO0674: a 37.95 au, e 0.076, i 25.13°, H_V about 8.9 (roughly 50-110 km), measured in 19 positions on 10 nights, 2014-02-03 to 2018-01-18 (4.0 years); 15 of the 19 positions come from added images (2014 and 2015); the four of 2018 come from single exposures. No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T04:27:49.392_0000CT4u), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-28'
viewer: solar-orbit
coords:
  ra_deg: 136.359296
  dec_deg: -4.639169
  epoch_mjd: 56691.23849
identifiers:
- DSO0674 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0674-steep-inner-belt-tno-2014-2018/2014-02-05.webp
    label: DECam g, sum of one night · 2014-02-05
  - src: findings/assets/dso0674-steep-inner-belt-tno-2014-2018/2018-01-18.webp
    label: DECam r, single exposure · 2018-01-18
summary_rows:
- label: orbit
  value: a 37.95 au, e 0.076, i 25.13°
  dim: 35.1 to 40.8 au from the Sun, 234 years per lap, now 35.2 au
- label: size
  value: roughly 50-110 km
  dim: H_V about 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.7, r 24.2
  dim: median magnitudes in the archival images
- label: positions
  value: 19 positions on 10 nights, all sent to the MPC
  dim: 2014-02-03 to 2018-01-18 (4.0 years); 15 of the 19 positions come from added images (2014 and 2015); the four of 2018 come from single exposures
viewer_data:
  export_pill: DSO0674 · a 37.95 au, e 0.076, i 25.13°
  el:
    a: 37.9489
    e: 0.07574
    i: 25.1338
    node: 190.2626
    peri: 344.867
    M0: 327.31097
    n: 0.0042160517
    epoch: 2456694.5
  obs_jd:
  - 2456691.73849
  - 2456691.79645
  - 2456692.7333
  - 2456692.77816
  - 2456693.74015
  - 2456693.79619
  - 2456694.73225
  - 2456694.77609
  - 2456695.7345
  - 2456695.78309
  - 2456696.73373
  - 2456696.78632
  - 2457071.67762
  - 2457072.67691
  - 2457075.66476
  - 2458136.74495
  - 2458136.74761
  - 2458136.75291
  - 2458136.75556
reproduce:
  command: null
  files:
  - path: findings/code/dso0674-steep-inner-belt-tno-2014-2018/decam2014_2018_dso0674_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0073, 2015A-0608 (HiTS) and 2017B-0103 at CTIO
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
reported_to: MPC, submission 2026-12-30T04:27:49.392_0000CT4u by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 50 to 110 km across, in the inner part of the Kuiper belt. It moves between 35.1 and 40.8 au from the Sun, tilted 25°, in about 234 years. Only 93 known objects average 37 to 39 au and stay beyond 34 au, and 35 of them are tilted this much or more. It is 35 au away now and will be closest around 2035.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by adding many short DECam images of February 2014 along possible motions. The orbit from that week led to images of February 2015 and January 2018. Positions were measured against Gaia DR3 stars; 15 of the 19 positions come from added images (2014 and 2015); the four of 2018 come from single exposures. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nineteen positions on ten nights fit one orbit. The average distance is 37.95 ± 0.02 au around the centre of mass of the Solar System; the value sent to the MPC, 38.18 au, is measured from the Sun. Orbit: a 37.95 au, e 0.076, i 25.13°. Brightness: g 24.7, r 24.2, which at this distance gives H_V about 8.9.

## Discussion
The object is too faint for a single short image of 2014, so those positions depend on adding images correctly. The single images of 2018 lie on the same orbit. F. Liao uploaded the positions to the MPC (2026-12-30T04:27:49.392_0000CT4u); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
