---
id: dso0525-flat-kuiper-belt-tno-2016-2020
name: DSO0525
short_description: 'Kuiper belt object at its closest point: 38 to 46 au, tilt 3.0°, 274 years per lap'
claim: 'Candidate low-inclination Kuiper belt object DSO0525: a 42.22 au, e 0.099, i 2.97°, H_V about 7.9 (roughly 80-170 km), measured in 6 single archival exposures on 5 nights, 2016-04-08 to 2020-02-15 (3.9 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet GqrM1JC (2017, reported by others) is the same object. The MPC marks all 6 positions as near-duplicates. Positions submitted to the MPC (2026-12-30T07:35:15.633_0000CT7l), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-25'
viewer: solar-orbit
coords:
  ra_deg: 168.454997
  dec_deg: 3.751092
  epoch_mjd: 57486.10972
identifiers:
- DSO0525 (MPC trkSub)
- GqrM1JC (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0525-flat-kuiper-belt-tno-2016-2020/2016-04-08.webp
    label: DECam r · 2016-04-08
  - src: findings/assets/dso0525-flat-kuiper-belt-tno-2016-2020/2020-02-15.webp
    label: DECam i · 2020-02-15
summary_rows:
- label: orbit
  value: a 42.22 au, e 0.099, i 2.97°
  dim: 38.0 to 46.4 au from the Sun, 274 years per lap, now 38.0 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.0, r 23.4, VR 23.4, i 22.9
  dim: median magnitudes in the archival images
- label: positions
  value: 6 single exposures on 5 nights, all sent to the MPC
  dim: 2016-04-08 to 2020-02-15 (3.9 years)
viewer_data:
  export_pill: DSO0525 · a 42.22 au, e 0.099, i 2.97°
  el:
    a: 42.2163
    e: 0.09911
    i: 2.9703
    node: 327.2162
    peri: 218.113
    M0: 347.66203
    n: 0.0035932228
    epoch: 2457835.5
  obs_jd:
  - 2457486.60972
  - 2457835.65091
  - 2457835.71773
  - 2457836.65496
  - 2458251.53015
  - 2458894.8729
reproduce:
  command: null
  files:
  - path: findings/code/dso0525-flat-kuiper-belt-tno-2016-2020/dso0525_2016_2020_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2017A-0367, 2014B-0404 (Legacy Survey) and 2020A-0399 at CTIO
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
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklet GqrM1JC (W84, 2017-03-23), reported by others, is the same object in two of the same images. The MPC marks all 6 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T07:35:15.633_0000CT7l by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 170 km across, on a flat orbit (tilt 3.0°). It moves between 38.0 and 46.4 au from the Sun in about 274 years. It is at its closest point now, so it is as bright as it ever gets. Only six images over four years were good enough to use. Others reported two of them as the one-night track GqrM1JC.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in deep DECam images of March 2017. Its possible orbits were then followed through survey images of other years, and the best link was tested on images that had not been used. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Six exposures on five nights fit one orbit with a typical miss of 0.06 arcsec. Four more, weaker readings lie on the same orbit. The average distance is 42.22 ± 0.01 au around the centre of mass of the Solar System; the value sent to the MPC, 42.51 au, is measured from the Sun. Orbit: a 42.22 au, e 0.099, i 2.97°. Brightness: g 24.0, r 23.4, VR 23.4, i 22.9, which at this distance gives H_V about 7.9.

## Discussion
The first report may be credited to the observers of GqrM1JC. The years 2016, 2018 and 2020 rest on one image each. The lap is close to five thirds of Neptune’s; whether the two are linked was not tested. The size is an estimate from brightness alone. The MPC marks all 6 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T07:35:15.633_0000CT7l); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
