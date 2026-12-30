---
id: dso0877-kuiper-belt-tno-2014-2023
name: DSO0877
short_description: 'Kuiper belt object with images over 9 years: 36 to 49 au, tilt 7.4°, 275 years per lap'
claim: 'Candidate Kuiper belt object DSO0877: a 42.32 au, e 0.152, i 7.35°, H_V about 7.4 (roughly 100-220 km), measured in 15 single archival exposures on 6 nights, 2014-03-22 to 2023-05-09 (9.1 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:31:40.909_0000CT6H), not yet designated.'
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
  ra_deg: 133.217148
  dec_deg: 11.701552
  epoch_mjd: 56738.00462
identifiers:
- DSO0877 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0877-kuiper-belt-tno-2014-2023/2014-03-23.webp
    label: DECam i · 2014-03-23 · 10 arcsec wide
  - src: findings/assets/dso0877-kuiper-belt-tno-2014-2023/2021-02-03.webp
    label: DECam i · 2021-02-03 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 42.32 au, e 0.152, i 7.35°
  dim: 35.9 to 48.8 au from the Sun, 275 years per lap, now 42.9 au
- label: size
  value: roughly 100-220 km
  dim: H_V about 7.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.2, i 22.8, z 22.5
  dim: median magnitudes in the archival images
- label: positions
  value: 15 single exposures on 6 nights, all sent to the MPC
  dim: 2014-03-22 to 2023-05-09 (9.1 years)
viewer_data:
  export_pill: DSO0877 · a 42.32 au, e 0.152, i 7.35°
  el:
    a: 42.3248
    e: 0.15191
    i: 7.3521
    node: 181.9291
    peri: 224.04
    M0: 69.98094
    n: 0.0035794154
    epoch: 2456738.5
  obs_jd:
  - 2456738.50462
  - 2456738.50944
  - 2456738.61405
  - 2456738.61647
  - 2456738.61889
  - 2456739.50268
  - 2456739.5051
  - 2456739.50751
  - 2458173.6718
  - 2458173.72837
  - 2459247.78506
  - 2459247.78774
  - 2459248.77492
  - 2459248.78181
  - 2460073.54373
reproduce:
  command: null
  files:
  - path: findings/code/dso0877-kuiper-belt-tno-2014-2023/dso0877_2014_2023_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0339, 2014B-0404 (Legacy Survey), 2021A-0149 and 2019A-0305 at CTIO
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
reported_to: MPC, submission 2026-12-30T06:31:40.909_0000CT6H by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 100 to 220 km across. It moves between 35.9 and 48.8 au from the Sun, tilted 7.4°, in about 275 years. It was closest around 1961 and is 42.9 au away now, moving outward. Images from 2014 to 2023 fix the average distance to 0.007 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2014 March 22 and 23. Its possible orbits then led to survey images of 2018, 2021 and 2023. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fifteen exposures on six nights fit one orbit with a typical miss of 0.10 arcsec. The average distance is 42.32 au around the centre of mass of the Solar System; the value sent to the MPC, 42.61 au, is measured from the Sun. Orbit: a 42.32 au, e 0.152, i 7.35°. Brightness: r 23.2, i 22.8, z 22.5, which at this distance gives H_V about 7.4.

## Discussion
The lap is close to five thirds of Neptune’s; whether the two are linked was not tested. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:31:40.909_0000CT6H); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
