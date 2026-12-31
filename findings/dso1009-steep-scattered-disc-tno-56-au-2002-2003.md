---
id: dso1009-steep-scattered-disc-tno-56-au-2002-2003
name: DSO1009
short_description: 'Small object on a very steep orbit: 39 to 73 au, tilt 44°, 419 years per lap, now 46 au away'
claim: 'Candidate high-inclination scattered disc object DSO1009: a 56.0 au, e 0.303, i 43.54°, H_V about 8.4 (roughly 60-140 km), measured in 48 single archival exposures on 10 nights, 2002-10-01 to 2003-08-30 (11 months). No match to a designated object as of 2026-12-31. Positions submitted to the MPC (2026-12-31T07:58:25.997_0000CTT2), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-30'
viewer: solar-orbit
coords:
  ra_deg: 34.770951
  dec_deg: -4.820687
  epoch_mjd: 52548.45572
identifiers:
- DSO1009 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1009-steep-scattered-disc-tno-56-au-2002-2003/2002-10-01.webp
    label: Subaru i · 2002-10-01
  - src: findings/assets/dso1009-steep-scattered-disc-tno-56-au-2002-2003/2002-11-03.webp
    label: Subaru i · 2002-11-03
summary_rows:
- label: orbit
  value: a 56.0 au, e 0.303, i 43.54°
  dim: 39.0 to 73 au from the Sun, 419 years per lap, now 45.9 au
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.9, r 24.3, i 23.9, z 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 48 single exposures on 10 nights, all sent to the MPC
  dim: 2002-10-01 to 2003-08-30 (11 months)
viewer_data:
  export_pill: DSO1009 · a 56.0 au, e 0.303, i 43.54°
  el:
    a: 55.9982
    e: 0.30285
    i: 43.5405
    node: 191.1488
    peri: 169.902
    M0: 18.78761
    n: 0.0023520293
    epoch: 2452581.5
  obs_jd:
  - 2452548.95572
  - 2452549.07156
  - 2452549.88609
  - 2452549.8923
  - 2452549.90473
  - 2452549.92337
  - 2452550.08686
  - 2452550.09308
  - 2452550.10556
  - 2452550.11888
  - 2452577.95488
  - 2452580.93666
  - 2452580.94478
  - 2452580.94823
  - 2452580.95166
  - 2452581.08764
  - 2452581.09593
  - 2452581.80724
  - 2452581.80998
  - 2452581.81547
  - 2452581.81822
  - 2452581.82668
  - 2452581.82943
  - 2452582.05123
  - 2452582.06988
  - 2452582.07609
  - 2452582.08869
  - 2452583.82379
  - 2452583.82653
  - 2452583.82928
  - 2452583.83202
  - 2452583.83757
  - 2452585.05843
  - 2452585.06461
  - 2452588.796
  - 2452588.79926
  - 2452588.81164
  - 2452588.96447
  - 2452881.08124
  - 2452881.08392
  - 2452881.08926
  - 2452881.09193
  - 2452881.98334
  - 2452881.98997
  - 2452882.00323
  - 2452882.02313
  - 2452882.03442
  - 2452882.03919
reproduce:
  command: null
  files:
  - path: findings/code/dso1009-steep-scattered-disc-tno-56-au-2002-2003/subaru_cfht2002_2003_dso1009_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: public Subaru archives; CADC archive; Gaia DR3
credit:
  observed_by: Subaru Suprime-Cam (programme o02152); CFHT Legacy Survey, Deep field D1 (CFHT MegaPrime)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Subaru (T09), CFHT (568)
  release: public Subaru archives; CADC archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match.
reported_to: MPC, submission 2026-12-31T07:58:25.997_0000CTT2 by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 60 to 140 km across, on a very steep orbit. It moves between 39.0 and 73 au from the Sun, tilted 44° like Eris, in about 419 years. Of about 1,000 known objects that average more than 50 au and never come inside 30 au, only 39 are tilted 40° or more. It was closest around 1981 and is 45.9 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in Subaru images of the Subaru/XMM-Newton Deep Field from October and November 2002, and its orbit led to CFHT images of August 2003. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty-eight exposures on ten nights fit one orbit with a typical miss of 0.07 arcsec. The average distance is 56.0 ± 0.2 au around the centre of mass of the Solar System. Orbit: a 56.0 au, e 0.303, i 43.54°. Brightness: g 24.9, r 24.3, i 23.9, z 23.7, which at this distance gives H_V about 8.4.

## Discussion
The images span 11 months. No image after 2003 has been measured. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-31T07:58:25.997_0000CTT2); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
