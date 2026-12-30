---
id: dso0971-tilted-round-orbit-tno-2014-2022
name: DSO0971
short_description: 'Kuiper belt object on a tilted, nearly round orbit: 39.9 to 42.1 au, tilt 21°, 262 years per lap'
claim: 'Candidate high-inclination Kuiper belt object DSO0971: a 41.01 au, e 0.027, i 21.20°, H_V about 7.6 (roughly 90-200 km), measured in 38 single archival exposures on 13 nights, 2014-12-29 to 2022-03-03 (7.2 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:36:21.317_0000CT6y), not yet designated.'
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
  ra_deg: 133.230028
  dec_deg: 20.530437
  epoch_mjd: 57020.30255
identifiers:
- DSO0971 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0971-tilted-round-orbit-tno-2014-2022/2015-12-07.webp
    label: CFHT r · 2015-12-07 · 7.2 arcsec wide
  - src: findings/assets/dso0971-tilted-round-orbit-tno-2014-2022/2016-01-01.webp
    label: CFHT i · 2016-01-01 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 41.01 au, e 0.027, i 21.20°
  dim: 39.9 to 42.1 au from the Sun, 262 years per lap, now 41.5 au
- label: size
  value: roughly 90-200 km
  dim: H_V about 7.6; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.7, r 23.4, i 23.2
  dim: median magnitudes in the archival images
- label: positions
  value: 38 single exposures on 13 nights, all sent to the MPC
  dim: 2014-12-29 to 2022-03-03 (7.2 years)
viewer_data:
  export_pill: DSO0971 · a 41.01 au, e 0.027, i 21.20°
  el:
    a: 41.0086
    e: 0.02654
    i: 21.1975
    node: 121.9005
    peri: 266.25
    M0: 99.89292
    n: 0.0037531174
    epoch: 2457364.5
  obs_jd:
  - 2457020.80255
  - 2457363.04817
  - 2457363.05459
  - 2457363.06099
  - 2457363.06745
  - 2457363.07384
  - 2457363.09319
  - 2457363.0996
  - 2457363.10606
  - 2457364.03702
  - 2457364.073
  - 2457364.07872
  - 2457364.08447
  - 2457364.09021
  - 2457364.09592
  - 2457364.1016
  - 2457364.10726
  - 2457389.02856
  - 2457389.04129
  - 2457389.04765
  - 2457389.05404
  - 2457389.0604
  - 2457389.94228
  - 2457389.94791
  - 2457389.95918
  - 2457389.97044
  - 2457400.771
  - 2457400.7728
  - 2457813.57078
  - 2457814.60002
  - 2457830.63231
  - 2458144.72628
  - 2458144.72702
  - 2458144.72848
  - 2458168.69004
  - 2459237.7573
  - 2459237.75903
  - 2459641.60054
reproduce:
  command: null
  files:
  - path: findings/code/dso0971-tilted-round-orbit-tno-2014-2022/dso0971_2014_2022_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (run 15BF08); DECam survey programmes at CTIO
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
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T06:36:21.317_0000CT6y by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 200 km across, on a nearly round orbit tilted 21°. It stays between 39.9 and 42.1 au from the Sun and takes about 262 years per lap. It is 41.5 au away now. Images from 2014 to 2022 fix the average distance to 0.001 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of the galaxy cluster field Z2089 from December 2015 and January 2016. Its orbit then led to DECam survey images of 2014 to 2022. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-five CFHT and 13 DECam exposures on 13 nights fit one orbit. The orbit from the earlier years predicted the places of 2021 and 2022 to within an arcsecond. Orbit: a 41.01 au, e 0.027, i 21.20°. Brightness: g 23.7, r 23.4, i 23.2, which at this distance gives H_V about 7.6.

## Discussion
The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:36:21.317_0000CT6y); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
