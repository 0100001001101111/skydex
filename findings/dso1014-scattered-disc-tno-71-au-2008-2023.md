---
id: dso1014-scattered-disc-tno-71-au-2008-2023
name: DSO1014
short_description: 'Object on a long, oval orbit: 34 to 109 au, tilt 18°, 604 years per lap, images over 15 years'
claim: 'Candidate scattered disc object DSO1014: a 71.5 au, e 0.520, i 17.95°, H_V about 7.9 (roughly 80-170 km), measured in 29 single archival exposures on 7 nights, 2008-11-25 to 2023-11-04 (14.9 years). No match to a designated object as of 2026-12-31. Three unidentified MPC tracklets reported by others (ALA08d of 2008, S031869 of 2013, x502213 of 2024) are the same object. The MPC marks the 15 CFHT positions as near-duplicates. Positions submitted to the MPC (2026-12-31T05:09:36.130_0000CTOj), not yet designated.'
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
  ra_deg: 26.261157
  dec_deg: -1.004695
  epoch_mjd: 54795.29648
identifiers:
- DSO1014 (MPC trkSub)
- ALA08d, S031869, x502213 (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso1014-scattered-disc-tno-71-au-2008-2023/2008-11-25.webp
    label: CFHT r · 2008-11-25 · 7.2 arcsec wide
  - src: findings/assets/dso1014-scattered-disc-tno-71-au-2008-2023/2010-11-02.webp
    label: Subaru z · 2010-11-02
  - src: findings/assets/dso1014-scattered-disc-tno-71-au-2008-2023/2023-11-04.webp
    label: DECam i · 2023-11-04 · 16 arcsec wide
summary_rows:
- label: orbit
  value: a 71.5 au, e 0.520, i 17.95°
  dim: 34.3 to 109 au from the Sun, 604 years per lap, now 36.5 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.5, r 23.0, i 22.5, z 22.6
  dim: median magnitudes in the archival images
- label: positions
  value: 29 single exposures on 7 nights, all sent to the MPC
  dim: 2008-11-25 to 2023-11-04 (14.9 years)
viewer_data:
  export_pill: DSO1014 · a 71.5 au, e 0.520, i 17.95°
  el:
    a: 71.4945
    e: 0.52011
    i: 17.9509
    node: 61.232
    peri: 326.306
    M0: 358.9628
    n: 0.0016304048
    epoch: 2454797.5
  obs_jd:
  - 2454795.79648
  - 2454795.80283
  - 2454795.80919
  - 2454795.81563
  - 2454796.7654
  - 2454796.92088
  - 2454796.92961
  - 2454797.83765
  - 2454797.846
  - 2454797.85435
  - 2454798.83469
  - 2454798.84304
  - 2454798.86053
  - 2454798.86894
  - 2454799.83856
  - 2455502.94418
  - 2455502.94554
  - 2455502.94693
  - 2455502.94983
  - 2455502.95136
  - 2455503.00841
  - 2455503.01294
  - 2455503.01755
  - 2455503.02217
  - 2455503.02674
  - 2455503.03337
  - 2455503.03883
  - 2455503.04439
  - 2460252.77759
reproduce:
  command: null
  files:
  - path: findings/code/dso1014-scattered-disc-tno-71-au-2008-2023/cfht2008_subaru2010_dso1014_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; public Subaru archives; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 08BO03); Subaru Suprime-Cam (programme o10011); DECam at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), Subaru (T09), DECam (W84)
  release: CADC archive; public Subaru archives; NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: 'No match to a designated object. Three unidentified MPC tracklets reported by others are the same object: ALA08d (568, 2008-11-26), S031869 (W84, 2013-11-05) and x502213 (T09, 2024-12-03). The MPC marks the 15 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.'
reported_to: MPC, submission 2026-12-31T05:09:36.130_0000CTOj by F. Liao; not yet designated
---

## Plain-language summary
An object, probably 80 to 170 km across, on a long, oval orbit. It moves between 34.3 and 109 au from the Sun, tilted 18°, in about 604 years. It was closest in 2010 and is 36.5 au away now, moving outward. Images from 2008, 2010 and 2023 fix its average distance to 0.05 au. Others reported it in 2008, 2013 and 2024 as one-night tracks that were not linked.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2008 November 25 and 26 and followed through the next three nights. With the tracklet S031869 of others, the orbit led to Subaru images of November 2010 and one DECam image of November 2023. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-nine exposures on seven nights fit one orbit with a typical miss of 0.07 arcsec. The average distance is 71.50 ± 0.05 au around the centre of mass of the Solar System. The three tracklets of others lie within about 0.1 arcsec of this orbit. Orbit: a 71.5 au, e 0.520, i 17.95°. Brightness: g 23.5, r 23.0, i 22.5, z 22.6, which at this distance gives H_V about 7.9.

## Discussion
The first report may be credited to the observers of these tracklets. The year 2023 rests on one exposure. The lap time is close to 11 thirds of Neptune’s; we have not tested whether the two are locked. The size is an estimate from brightness alone. The MPC marks the 15 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-31T05:09:36.130_0000CTOj); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
