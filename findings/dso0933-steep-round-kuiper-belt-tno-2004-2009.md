---
id: dso0933-steep-round-kuiper-belt-tno-2004-2009
name: DSO0933
short_description: 'Kuiper belt object on a steep but nearly circular orbit: tilt 28°, 44 to 48 au, 313 years per lap'
claim: 'Candidate high-inclination Kuiper belt object DSO0933: a 46.12 au, e 0.040, i 27.74°, H_V about 8.2 (roughly 70-150 km), measured in 39 single archival exposures on 16 nights, 2004-07-21 to 2009-11-20 (5.3 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T08:50:45.435_0000CT8Y), not yet designated.'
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
  ra_deg: 36.526352
  dec_deg: -4.940689
  epoch_mjd: 53207.59625
identifiers:
- DSO0933 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0933-steep-round-kuiper-belt-tno-2004-2009/2005-10-05.webp
    label: CFHT r · 2005-10-05 · 7.2 arcsec wide
  - src: findings/assets/dso0933-steep-round-kuiper-belt-tno-2004-2009/2005-10-27.webp
    label: CFHT r · 2005-10-27 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 46.12 au, e 0.040, i 27.74°
  dim: 44.3 to 47.9 au from the Sun, 313 years per lap, now 45.7 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.2, i 24.1
  dim: median magnitudes in the archival images
- label: positions
  value: 39 single exposures on 16 nights, all sent to the MPC
  dim: 2004-07-21 to 2009-11-20 (5.3 years)
viewer_data:
  export_pill: DSO0933 · a 46.12 au, e 0.040, i 27.74°
  el:
    a: 46.117
    e: 0.03966
    i: 27.7447
    node: 70.2741
    peri: 265.806
    M0: 49.53762
    n: 0.0031471189
    epoch: 2453669.5
  obs_jd:
  - 2453208.09625
  - 2453208.10071
  - 2453211.09993
  - 2453648.93689
  - 2453648.94723
  - 2453648.95128
  - 2453648.95533
  - 2453651.93371
  - 2453651.94189
  - 2453656.02513
  - 2453667.92793
  - 2453667.94855
  - 2453667.97187
  - 2453670.83744
  - 2453670.84567
  - 2453670.84986
  - 2453674.87466
  - 2453674.91042
  - 2453674.91781
  - 2453678.85845
  - 2453678.87223
  - 2453678.87629
  - 2453678.88035
  - 2454081.8201
  - 2454081.82669
  - 2454081.83328
  - 2454081.84624
  - 2454081.86248
  - 2454089.73648
  - 2454089.79794
  - 2454089.802
  - 2454089.80607
  - 2454092.79799
  - 2454095.75133
  - 2454420.76994
  - 2454420.9946
  - 2455150.94222
  - 2455150.94441
  - 2455155.91774
reproduce:
  command: null
  files:
  - path: findings/code/dso0933-steep-round-kuiper-belt-tno-2004-2009/dso0933_2004_2009_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; public Subaru archives; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D1 (CFHT MegaPrime) and CFHT programme 09BD91; Subaru Suprime-Cam (programme o07231)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), Subaru (T09)
  release: CADC archive; public Subaru archives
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
  result: No match.
reported_to: MPC, submission 2026-12-30T08:50:45.435_0000CT8Y by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 70 to 150 km across, on an orbit that is steep but nearly circular. It stays between 44.3 and 47.9 au from the Sun, tilted 28°, and takes about 313 years per lap. Of 3,105 known objects at Kuiper belt distances, 235 are tilted more than 27.5°, and only 17 of those have orbits this round (e below 0.05). It is 45.7 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of October and November 2005. Its orbit then led to images of 2006, 2004 and 2009, each step predicting the next. As a test, the CFHT orbit alone predicted two Subaru images of November 2007 to better than 0.1 arcsec. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty-seven CFHT and two Subaru exposures on 16 nights fit one orbit with a typical miss of 0.09 arcsec. The average distance is 46.117 ± 0.002 au around the centre of mass of the Solar System. Orbit: a 46.12 au, e 0.040, i 27.74°. Brightness: r 24.2, i 24.1, which at this distance gives H_V about 8.2.

## Discussion
Ten survey images of late 2013, added along the orbit, show the object at 7.2 times the noise; no single image after 2009 is reported. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:50:45.435_0000CT8Y); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
