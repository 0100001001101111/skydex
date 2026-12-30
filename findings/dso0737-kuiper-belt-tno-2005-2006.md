---
id: dso0737-kuiper-belt-tno-2005-2006
name: DSO0737
short_description: 'Small Kuiper belt object: 42 to 52 au, tilt 9.0°, 321 years per lap, now near its closest point'
claim: 'Candidate Kuiper belt object DSO0737: a 46.91 au, e 0.105, i 8.99°, H_V about 8.4 (roughly 60-140 km), measured in 75 single archival exposures on 10 nights, 2005-01-05 to 2006-05-03 (16 months). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:10:27.663_0000CT8k), not yet designated.'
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
  ra_deg: 150.36572
  dec_deg: 2.415129
  epoch_mjd: 53375.58416
identifiers:
- DSO0737 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0737-kuiper-belt-tno-2005-2006/2005-02-10.webp
    label: CFHT i · 2005-02-10 · 7.2 arcsec wide
  - src: findings/assets/dso0737-kuiper-belt-tno-2005-2006/2006-05-01.webp
    label: CFHT i · 2006-05-01 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 46.91 au, e 0.105, i 8.99°
  dim: 42.0 to 51.8 au from the Sun, 321 years per lap, now 42.2 au
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.4, i 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 75 single exposures on 10 nights, all sent to the MPC
  dim: 2005-01-05 to 2006-05-03 (16 months)
viewer_data:
  export_pill: DSO0737 · a 46.91 au, e 0.105, i 8.99°
  el:
    a: 46.9159
    e: 0.105
    i: 8.9906
    node: 234.21
    peri: 290.437
    M0: 350.07192
    n: 0.0030670742
    epoch: 2453856.5
  obs_jd:
  - 2453376.08416
  - 2453376.08824
  - 2453376.09232
  - 2453376.09641
  - 2453386.03577
  - 2453386.05561
  - 2453386.06223
  - 2453408.92117
  - 2453408.92781
  - 2453408.93443
  - 2453408.94102
  - 2453408.94761
  - 2453408.9542
  - 2453408.96081
  - 2453408.96698
  - 2453408.97106
  - 2453408.97514
  - 2453408.9792
  - 2453408.98328
  - 2453411.96347
  - 2453411.97012
  - 2453411.97673
  - 2453411.98332
  - 2453411.98991
  - 2453411.99649
  - 2453412.00308
  - 2453416.93855
  - 2453416.94807
  - 2453416.95283
  - 2453418.85271
  - 2453418.92126
  - 2453418.93443
  - 2453419.00734
  - 2453848.75927
  - 2453848.76586
  - 2453848.77248
  - 2453848.77908
  - 2453848.78569
  - 2453848.79229
  - 2453848.79932
  - 2453848.80336
  - 2453848.80741
  - 2453848.81146
  - 2453848.81555
  - 2453853.75395
  - 2453853.75878
  - 2453853.78416
  - 2453853.82665
  - 2453853.84105
  - 2453853.84582
  - 2453853.85069
  - 2453853.85546
  - 2453853.86026
  - 2453856.74458
  - 2453856.75781
  - 2453856.76444
  - 2453856.77106
  - 2453856.77768
  - 2453856.7843
  - 2453856.79065
  - 2453856.79876
  - 2453856.80282
  - 2453856.80688
  - 2453856.81145
  - 2453856.81553
  - 2453858.74503
  - 2453858.75164
  - 2453858.75824
  - 2453858.76485
  - 2453858.7715
  - 2453858.77811
  - 2453858.79106
  - 2453858.79512
  - 2453858.80328
  - 2453858.80734
reproduce:
  command: null
  files:
  - path: findings/code/dso0737-kuiper-belt-tno-2005-2006/cfhtls2005_dso0737_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime)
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
reported_to: MPC, submission 2026-12-30T09:10:27.663_0000CT8k by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 60 to 140 km across. It moves between 42.0 and 51.8 au from the Sun, tilted 9.0°, in about 321 years. It was closest around 2015 and is 42.2 au away now. Images from 2005 and 2006 fix the average distance to 0.01 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of January and February 2005. The orbit gave a line of places for spring 2006, on which it was found again on four nights. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Seventy-five exposures on ten nights fit one orbit with a typical miss of 0.07 arcsec. The average distance is 46.91 ± 0.01 au around the centre of mass of the Solar System. As a test, 28 survey images of 2014 to 2021 were added along the orbit: they show the object at 11 times the noise. Orbit: a 46.91 au, e 0.105, i 8.99°. Brightness: r 24.4, i 24.0, which at this distance gives H_V about 8.4.

## Discussion
Seven of the positions are weak. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:10:27.663_0000CT8k); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
