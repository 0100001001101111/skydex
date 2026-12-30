---
id: dso0699-kuiper-belt-tno-2003-2004
name: DSO0699
short_description: 'Small Kuiper belt object: 38 to 47 au, tilt 7.2°, 278 years per lap, now 46.2 au away'
claim: 'Candidate Kuiper belt object DSO0699: a 42.61 au, e 0.107, i 7.20°, H_V about 8.4 (roughly 60-140 km), measured in 58 single archival exposures on 14 nights, 2003-07-31 to 2004-11-12 (15 months). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:20:42.184_0000CT8p), not yet designated.'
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
  ra_deg: 334.294983
  dec_deg: -17.962745
  epoch_mjd: 52851.5621
identifiers:
- DSO0699 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0699-kuiper-belt-tno-2003-2004/2003-08-21.webp
    label: CFHT i · 2003-08-21 · 7.2 arcsec wide
  - src: findings/assets/dso0699-kuiper-belt-tno-2003-2004/2004-11-12.webp
    label: CFHT i · 2004-11-12 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 42.61 au, e 0.107, i 7.20°
  dim: 38 to 47 au from the Sun, 278 years per lap, now 46.2 au
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.2, i 23.9
  dim: median magnitudes in the archival images
- label: positions
  value: 58 single exposures on 14 nights, all sent to the MPC
  dim: 2003-07-31 to 2004-11-12 (15 months)
viewer_data:
  export_pill: DSO0699 · a 42.61 au, e 0.107, i 7.20°
  el:
    a: 42.6337
    e: 0.10981
    i: 7.1986
    node: 37.175
    peri: 175.386
    M0: 104.89947
    n: 0.0035405781
    epoch: 2452880.5
  obs_jd:
  - 2452852.0621
  - 2452872.93302
  - 2452872.96355
  - 2452872.97823
  - 2452872.99499
  - 2452873.91916
  - 2452873.93041
  - 2452873.93618
  - 2452876.93163
  - 2452876.93723
  - 2452876.94288
  - 2452876.96431
  - 2452876.97182
  - 2452877.009
  - 2452880.8711
  - 2452880.88211
  - 2452880.88876
  - 2452880.94593
  - 2452880.9507
  - 2452880.95546
  - 2452880.96022
  - 2452881.8515
  - 2452881.85814
  - 2452881.86477
  - 2452881.87804
  - 2452881.89943
  - 2452881.90604
  - 2452885.95829
  - 2452885.96492
  - 2452885.97156
  - 2452885.97818
  - 2452885.98482
  - 2452885.99576
  - 2452886.00054
  - 2452886.00532
  - 2452886.01011
  - 2452886.87645
  - 2453283.79857
  - 2453287.7869
  - 2453287.79225
  - 2453287.79749
  - 2453287.80274
  - 2453287.82163
  - 2453293.72997
  - 2453293.75576
  - 2453293.78373
  - 2453293.79184
  - 2453297.7197
  - 2453297.72784
  - 2453297.73192
  - 2453312.70613
  - 2453312.73442
  - 2453312.80476
  - 2453321.70577
  - 2453321.71261
  - 2453321.7201
  - 2453321.72676
  - 2453321.77293
reproduce:
  command: null
  files:
  - path: findings/code/dso0699-kuiper-belt-tno-2003-2004/cfhtls2003_dso0699_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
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
reported_to: MPC, submission 2026-12-30T09:20:42.184_0000CT8p by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 60 to 140 km across. It moves between 38 and 47 au from the Sun, tilted 7.2°, in about 278 years. It was closest around 1923 and is 46.2 au away now, still moving outward. Images from two seasons, 2003 and 2004, fix the average distance to about 0.02 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of August 2003, and its orbit led to images of autumn 2004. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fifty-eight exposures on 14 nights fit one orbit with a typical miss of 0.07 arcsec. Orbit: a 42.61 au, e 0.107, i 7.20°. Brightness: r 24.2, i 23.9, which at this distance gives H_V about 8.4.

## Discussion
Nineteen of the positions are weak, and no image after 2004 has been measured. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:20:42.184_0000CT8p); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
