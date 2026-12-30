---
id: dso0922-scattered-tno-85-au-2007-2020
name: DSO0922
short_description: 'Small object on a long orbit: 34 to 85 au, tilt 9.7°, 458 years per lap, now 36.1 au away'
claim: 'Candidate scattered disc object DSO0922: a 59.41 au, e 0.434, i 9.67°, H_V about 9.4 (roughly 40-90 km), measured in 49 single archival exposures on 9 nights, 2007-11-15 to 2020-02-25 (12.3 years). No match to a designated object as of 2026-12-30. The MPC marks the 46 CFHT positions as near-duplicates. Positions submitted to the MPC (2026-12-30T08:24:58.198_0000CT8F), not yet designated.'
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
  ra_deg: 150.09308
  dec_deg: 2.008465
  epoch_mjd: 54419.57986
identifiers:
- DSO0922 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0922-scattered-tno-85-au-2007-2020/2008-01-03.webp
    label: CFHT i · 2008-01-03 · 7.2 arcsec wide
  - src: findings/assets/dso0922-scattered-tno-85-au-2007-2020/2008-01-06.webp
    label: CFHT r · 2008-01-06 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 59.41 au, e 0.434, i 9.67°
  dim: 33.7 to 85.2 au from the Sun, 458 years per lap, now 36.1 au
- label: size
  value: roughly 40-90 km
  dim: H_V about 9.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.3, VR 24.3, i 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 49 single exposures on 9 nights, all sent to the MPC
  dim: 2007-11-15 to 2020-02-25 (12.3 years)
viewer_data:
  export_pill: DSO0922 · a 59.41 au, e 0.434, i 9.67°
  el:
    a: 59.4134
    e: 0.43356
    i: 9.6734
    node: 247.0727
    peri: 264.249
    M0: 359.59611
    n: 0.002152175
    epoch: 2454472.5
  obs_jd:
  - 2454420.07986
  - 2454420.08462
  - 2454420.09948
  - 2454452.07311
  - 2454468.96854
  - 2454468.97512
  - 2454468.98169
  - 2454468.98827
  - 2454468.99485
  - 2454469.00143
  - 2454469.008
  - 2454469.01419
  - 2454469.01822
  - 2454469.02225
  - 2454469.02628
  - 2454469.03031
  - 2454472.02422
  - 2454472.02825
  - 2454472.03228
  - 2454472.03631
  - 2454472.04035
  - 2454472.07542
  - 2454472.08014
  - 2454472.08486
  - 2454472.08959
  - 2454472.09437
  - 2454475.96672
  - 2454475.97329
  - 2454475.97987
  - 2454475.98645
  - 2454475.99302
  - 2454475.99966
  - 2454476.00584
  - 2454476.00986
  - 2454476.01793
  - 2454476.02195
  - 2454479.01739
  - 2454479.02264
  - 2454479.02667
  - 2454479.0307
  - 2454479.03473
  - 2454479.03876
  - 2454481.89816
  - 2454481.91855
  - 2454481.92513
  - 2454481.94858
  - 2458578.59898
  - 2458904.78539
  - 2458904.81094
reproduce:
  command: null
  files:
  - path: findings/code/dso0922-scattered-tno-85-au-2007-2020/dso0922_2007_2020_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime); DECam programmes at CTIO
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
  result: No match. The MPC marks the 46 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T08:24:58.198_0000CT8F by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 40 to 90 km across, on a long orbit. It moves between 33.7 and 85.2 au from the Sun, tilted 9.7°, in about 458 years. It was closest in 2008, just when the first images were taken, and is 36.1 au away now. A body this small would be too faint for these images along most of its orbit.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of November 2007 to January 2008. Survey images of 2014 and 2020, added along its possible orbits, gave the orbit for later years, which led to single DECam images of 2019 and 2020. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty-six CFHT and three DECam exposures on nine nights fit one orbit with a typical miss of 0.06 arcsec. The average distance is 59.41 ± 0.01 au around the centre of mass of the Solar System. Orbit: a 59.41 au, e 0.434, i 9.67°. Brightness: r 24.3, VR 24.3, i 24.0, which at this distance gives H_V about 9.4.

## Discussion
One of the two positions of February 2020 is weak, 4 to 5 times the noise. The size is an estimate from brightness alone. The MPC marks the 46 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T08:24:58.198_0000CT8F); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
