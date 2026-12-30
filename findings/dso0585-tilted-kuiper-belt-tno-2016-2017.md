---
id: dso0585-tilted-kuiper-belt-tno-2016-2017
name: DSO0585
short_description: 'Small Kuiper belt object: about 37 to 55 au, tilt 21°, about 315 years per lap'
claim: 'Candidate high-inclination Kuiper belt object DSO0585: a 46.4 au, e about 0.2, i 20.6°, H_V 8.6 to 8.9 (roughly 50-130 km), measured in 8 single archival exposures on 5 nights, 2016-10-08 to 2017-12-25 (15 months). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet H447605 (2015, reported by others) is the same object. Positions submitted to the MPC (2026-12-30T07:53:29.451_0000CT83), not yet designated.'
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
  ra_deg: 37.064685
  dec_deg: -5.113273
  epoch_mjd: 57669.14181
identifiers:
- DSO0585 (MPC trkSub)
- H447605 (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0585-tilted-kuiper-belt-tno-2016-2017/2016-11-17.webp
    label: DECam r · 2016-11-17 · 8.7 arcsec wide
  - src: findings/assets/dso0585-tilted-kuiper-belt-tno-2016-2017/2017-12-25.webp
    label: DECam r · 2017-12-25 · 8.7 arcsec wide
summary_rows:
- label: orbit
  value: a 46.4 au, e about 0.2, i 20.6°
  dim: about 37 to 55 au from the Sun, about 315 years per lap, now 38.7 au
- label: size
  value: roughly 50-130 km
  dim: H_V 8.6 to 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.3, i 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 8 single exposures on 5 nights, all sent to the MPC
  dim: 2016-10-08 to 2017-12-25 (15 months)
viewer_data:
  export_pill: DSO0585 · a 46.4 au, e about 0.2, i 20.6°
  el:
    a: 46.3546
    e: 0.19428
    i: 20.5715
    node: 94.025
    peri: 351.023
    M0: 322.5303
    n: 0.0031229518
    epoch: 2457701.5
  obs_jd:
  - 2457669.64181
  - 2457694.58421
  - 2457701.60858
  - 2457701.61757
  - 2457709.55999
  - 2457709.56495
  - 2458112.56148
  - 2458112.57141
reproduce:
  command: null
  files:
  - path: findings/code/dso0585-tilted-kuiper-belt-tno-2016-2017/decam2016_dso0585_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: Dark Energy Survey programme 2012B-0001 (DECam at CTIO)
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
  - MPChecker
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklet H447605 (T09, 2015-10-14), reported by others, is the same object.
reported_to: MPC, submission 2026-12-30T07:53:29.451_0000CT83 by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 50 to 130 km across. It moves between about 37 and 55 au from the Sun, tilted 21°, in about 315 years. It is 38.7 au away now and still coming closer. Our eight positions cover 15 months, so the near and far limits can still change by about 1 au. Others reported it in 2015 as the one-night track H447605.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by adding the repeated Dark Energy Survey images of one supernova field, visit by visit, along possible motions. Each reported position was then measured on a single image. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eight exposures on five nights fit one orbit: an average distance of 46.4 ± 0.4 au around the centre of mass of the Solar System. They predict the place of H447605, one year earlier, to 0.4 arcsec. Orbit: a 46.4 au, e about 0.2, i 20.6°. Brightness: r 24.3, i 23.7, which at this distance gives H_V 8.6 to 8.9.

## Discussion
The first report may be credited to the observers of H447605. The Dark Energy Survey team searches the same images and may know this object without having published it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:53:29.451_0000CT83); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
