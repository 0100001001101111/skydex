---
id: dso0801-kuiper-belt-tno-2016-2020
name: DSO0801
short_description: 'Kuiper belt object coming closer until 2061: 38 to 57 au, tilt 11.7°, 327 years per lap'
claim: 'Candidate Kuiper belt object DSO0801: a 47.52 au, e 0.192, i 11.65°, H_V about 7.7 (roughly 90-190 km), measured in 11 single archival exposures on 5 nights, 2016-08-25 to 2020-11-10 (4.2 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:33:36.282_0000CT6X), not yet designated.'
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
  ra_deg: 329.858695
  dec_deg: -1.279363
  epoch_mjd: 57625.2358
identifiers:
- DSO0801 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0801-kuiper-belt-tno-2016-2020/2018-09-17.webp
    label: DECam r · 2018-09-17 · 10 arcsec wide
  - src: findings/assets/dso0801-kuiper-belt-tno-2016-2020/2020-11-10.webp
    label: DECam g · 2020-11-10 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 47.52 au, e 0.192, i 11.65°
  dim: 38.4 to 56.6 au from the Sun, 327 years per lap, now 41.1 au
- label: size
  value: roughly 90-190 km
  dim: H_V about 7.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.3, r 23.4, i 23.2, z 22.9
  dim: median magnitudes in the archival images
- label: positions
  value: 11 single exposures on 5 nights, all sent to the MPC
  dim: 2016-08-25 to 2020-11-10 (4.2 years)
viewer_data:
  export_pill: DSO0801 · a 47.52 au, e 0.192, i 11.65°
  el:
    a: 47.5153
    e: 0.19163
    i: 11.6511
    node: 211.0729
    peri: 187.946
    M0: 315.83235
    n: 0.0030092207
    epoch: 2459163.5
  obs_jd:
  - 2457625.7358
  - 2458037.60521
  - 2458378.71714
  - 2458378.71852
  - 2458378.71989
  - 2459162.555
  - 2459162.56228
  - 2459162.56956
  - 2459163.54397
  - 2459163.55124
  - 2459163.55851
reproduce:
  command: null
  files:
  - path: findings/code/dso0801-kuiper-belt-tno-2016-2020/dso0801_2016_2020_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2020B-0909 and Dark Energy Survey programme 2012B-0001 at CTIO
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
reported_to: MPC, submission 2026-12-30T06:33:36.282_0000CT6X by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 190 km across. It moves between 38.4 and 56.6 au from the Sun, tilted 11.7°, in about 327 years. It is 41 au away now and coming slowly closer, until about 2061. Images from 2016 to 2020 fix the average distance to 0.014 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2020 November 9 and 10. Its possible orbits then led to Dark Energy Survey images of 2016, 2017 and 2018. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eleven exposures on five nights fit one orbit with a typical miss of 0.09 arcsec. In 16 more survey images, added along this orbit, the object shows at 14 times the noise. The average distance is 47.52 ± 0.01 au around the centre of mass of the Solar System; the value sent to the MPC, 47.92 au, is measured from the Sun. Orbit: a 47.52 au, e 0.192, i 11.65°. Brightness: g 24.3, r 23.4, i 23.2, z 22.9, which at this distance gives H_V about 7.7.

## Discussion
In the added images the object is only 0.6 times as bright as expected, so its brightness may change. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:33:36.282_0000CT6X); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
