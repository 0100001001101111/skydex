---
id: dso0616-detached-region-tno-2003-2020
name: DSO0616
short_description: 'Object that never comes closer than 44 au: 44 to 61 au, tilt 21°, 384 years per lap, images over 17 years'
claim: 'Candidate distant Kuiper belt object DSO0616: a 52.86 au, e 0.163, i 20.56°, H_V about 7.3 (roughly 100-230 km), measured in 11 single archival exposures on 7 nights, 2003-08-22 to 2020-11-12 (17.2 years). No match to a designated object as of 2026-12-30. The MPC marks the 8 DECam positions as near-duplicates. Positions submitted to the MPC (2026-12-30T04:40:57.051_0000CT55), not yet designated.'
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
  ra_deg: 341.450725
  dec_deg: -16.159066
  epoch_mjd: 52873.38122
identifiers:
- DSO0616 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0616-detached-region-tno-2003-2020/2003-08-22.webp
    label: Subaru r, first 60 s exposure · 2003-08-22
  - src: findings/assets/dso0616-detached-region-tno-2003-2020/2003-08-22b.webp
    label: Subaru r, later 60 s exposure · 2003-08-22
summary_rows:
- label: orbit
  value: a 52.86 au, e 0.163, i 20.56°
  dim: 44.2 to 61.5 au from the Sun, 384 years per lap, now 44.8 au
- label: size
  value: roughly 100-230 km
  dim: H_V about 7.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.1, r 23.5, z 22.8
  dim: median magnitudes in the archival images
- label: positions
  value: 11 single exposures on 7 nights, all sent to the MPC
  dim: 2003-08-22 to 2020-11-12 (17.2 years)
viewer_data:
  export_pill: DSO0616 · a 52.86 au, e 0.163, i 20.56°
  el:
    a: 52.8584
    e: 0.16324
    i: 20.5638
    node: 357.1624
    peri: 344.388
    M0: 8.61818
    n: 0.0025646793
    epoch: 2457960.5
  obs_jd:
  - 2452873.88122
  - 2452873.9045
  - 2452873.91536
  - 2457956.73347
  - 2457964.67305
  - 2458366.74037
  - 2458369.67795
  - 2459164.60047
  - 2459164.60778
  - 2459165.55569
  - 2459165.56296
reproduce:
  command: null
  files:
  - path: findings/code/dso0616-detached-region-tno-2003-2020/dso0616_2003_2020_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: public Subaru archives; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2020B-0909 and Legacy Survey programme 2014B-0404 at CTIO; Subaru Suprime-Cam programme o99005
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Subaru (T09), DECam (W84)
  release: public Subaru archives; NOIRLab Astro Data Archive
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
  result: No match. The MPC marks the 8 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T04:40:57.051_0000CT55 by F. Liao; not yet designated
---

## Plain-language summary
An object probably 100 to 230 km across that never comes closer to the Sun than 44.2 au. Only 49 known objects stay beyond 44 au and average more than 50 au. It moves out to 61.5 au, tilted 21°, in about 384 years. It was closest in 2008 and is 44.8 au away now. The orbit rests on images from 2003 to 2020.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of November 2020. Its possible orbits led to survey images of 2017 and 2018, and the better orbit to three Subaru images of August 2003. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eleven exposures on seven nights fit one orbit. The object stood 15 arcsec from the predicted place in 2003, within the expected error, in all three images. The average distance is 52.86 ± 0.01 au around the centre of mass of the Solar System; the value sent to the MPC, 53.26 au, is measured from the Sun. Orbit: a 52.86 au, e 0.163, i 20.56°. Brightness: g 24.1, r 23.5, z 22.8, which at this distance gives H_V about 7.3.

## Discussion
The lap is close to seven thirds of Neptune’s. Whether the two are linked was not tested. The size is an estimate from brightness alone. The MPC marks the 8 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T04:40:57.051_0000CT55); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
