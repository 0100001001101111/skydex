---
id: dso0920-classical-tno-2007-2021
name: DSO0920
short_description: 'Kuiper belt object with images over 13 years: 40 to 46 au, tilt 9.2°, 279 years per lap'
claim: 'Candidate classical Kuiper belt object DSO0920: a 42.70 au, e 0.069, i 9.15°, H_V about 7.9 (roughly 80-170 km), measured in 85 single archival exposures on 17 nights, 2007-11-13 to 2021-03-04 (13.3 years). No match to a designated object as of 2026-12-30. The MPC marks the 70 CFHT positions as near-duplicates. Positions submitted to the MPC (2026-12-30T06:05:53.149_0000CT5u), not yet designated.'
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
  ra_deg: 150.447819
  dec_deg: 2.453926
  epoch_mjd: 54417.59466
identifiers:
- DSO0920 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0920-classical-tno-2007-2021/2008-01-03.webp
    label: CFHT i · 2008-01-03 · 7.2 arcsec wide
  - src: findings/assets/dso0920-classical-tno-2007-2021/2008-01-10.webp
    label: CFHT i · 2008-01-10 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 42.70 au, e 0.069, i 9.15°
  dim: 39.8 to 45.6 au from the Sun, 279 years per lap, now 40.6 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.1, r 23.6, i 23.2, z 22.8
  dim: median magnitudes in the archival images
- label: positions
  value: 85 single exposures on 17 nights, all sent to the MPC
  dim: 2007-11-13 to 2021-03-04 (13.3 years)
viewer_data:
  export_pill: DSO0920 · a 42.70 au, e 0.069, i 9.15°
  el:
    a: 42.7002
    e: 0.06855
    i: 9.152
    node: 231.8525
    peri: 259.498
    M0: 16.53539
    n: 0.0035323187
    epoch: 2454468.5
  obs_jd:
  - 2454418.09466
  - 2454418.10124
  - 2454418.13042
  - 2454420.07589
  - 2454420.08061
  - 2454420.0901
  - 2454420.09486
  - 2454420.10024
  - 2454420.10426
  - 2454420.11239
  - 2454420.11642
  - 2454445.13027
  - 2454445.1343
  - 2454445.13833
  - 2454445.14639
  - 2454448.00948
  - 2454448.01606
  - 2454448.02264
  - 2454448.03579
  - 2454448.04239
  - 2454448.04896
  - 2454452.07387
  - 2454452.08044
  - 2454452.08702
  - 2454452.0936
  - 2454452.10018
  - 2454452.10675
  - 2454452.11338
  - 2454452.14669
  - 2454452.15073
  - 2454452.15476
  - 2454452.15879
  - 2454468.96929
  - 2454468.97587
  - 2454468.98245
  - 2454468.98902
  - 2454468.9956
  - 2454469.00218
  - 2454469.00875
  - 2454469.01494
  - 2454469.01897
  - 2454469.02703
  - 2454469.03106
  - 2454472.02498
  - 2454472.02901
  - 2454472.03304
  - 2454472.03707
  - 2454472.0411
  - 2454472.07617
  - 2454472.08089
  - 2454472.08562
  - 2454472.09034
  - 2454472.09513
  - 2454475.96747
  - 2454475.97405
  - 2454475.98063
  - 2454475.99378
  - 2454476.00042
  - 2454476.01062
  - 2454476.01465
  - 2454476.01868
  - 2454481.91931
  - 2454481.92588
  - 2454481.93247
  - 2454481.93909
  - 2454481.9453
  - 2454481.94933
  - 2454481.95336
  - 2454481.95739
  - 2454481.96143
  - 2457100.62421
  - 2457100.63182
  - 2457100.63418
  - 2457100.63768
  - 2457100.64379
  - 2457100.64992
  - 2457100.65603
  - 2457100.66216
  - 2457398.846
  - 2457446.745
  - 2457816.67371
  - 2458467.77012
  - 2458468.80504
  - 2459276.76416
  - 2459277.61763
reproduce:
  command: null
  files:
  - path: findings/code/dso0920-classical-tno-2007-2021/dso0920_2007_2021_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime); DECam survey programmes at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), DECam (W84)
  release: CADC archive; NOIRLab Astro Data Archive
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
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match. The MPC marks the 70 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T06:05:53.149_0000CT5u by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 170 km across. It moves between 39.8 and 45.6 au from the Sun, tilted 9.2°, in about 279 years. It was closest in 1995 and is 40.6 au away now. We have 85 positions from 2007 to 2021, which fix the average distance to 0.002 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of January 2008 and followed back to November 2007. The orbit then led to DECam survey images of 2015 to 2021. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Seventy CFHT and 15 DECam exposures on 17 nights fit one orbit with a typical miss of 0.06 arcsec. The orbit from 2007 to 2015 predicts the places of 2016 to 2021, and the DECam images alone predict those of 2007. Orbit: a 42.70 au, e 0.069, i 9.15°. Brightness: g 24.1, r 23.6, i 23.2, z 22.8, which at this distance gives H_V about 7.9.

## Discussion
The size is an estimate from brightness alone. The MPC marks the 70 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T06:05:53.149_0000CT5u); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
