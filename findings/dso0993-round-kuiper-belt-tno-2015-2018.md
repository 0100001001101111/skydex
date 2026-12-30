---
id: dso0993-round-kuiper-belt-tno-2015-2018
name: DSO0993
short_description: 'Kuiper belt object on a flat, nearly circular orbit: 42 to 44 au, tilt 2.7°, 281 years per lap'
claim: 'Candidate Kuiper belt object DSO0993: a 42.87 au, e 0.024, i 2.69°, H_V about 7.4 (roughly 100-220 km), measured in 15 single archival exposures on 6 nights, 2015-01-26 to 2018-02-14 (3.1 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T08:33:05.458_0000CT8J), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-29'
viewer: solar-orbit
coords:
  ra_deg: 164.386146
  dec_deg: 8.919172
  epoch_mjd: 57048.52665
identifiers:
- DSO0993 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0993-round-kuiper-belt-tno-2015-2018/2015-01-26.webp
    label: CFHT r · 2015-01-26 · 7.2 arcsec wide
  - src: findings/assets/dso0993-round-kuiper-belt-tno-2015-2018/2015-01-27.webp
    label: CFHT g · 2015-01-27 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 42.87 au, e 0.024, i 2.69°
  dim: 41.9 to 43.9 au from the Sun, 281 years per lap, now 41.9 au
- label: size
  value: roughly 100-220 km
  dim: H_V about 7.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.0, r 23.2, i 22.9
  dim: median magnitudes in the archival images
- label: positions
  value: 15 single exposures on 6 nights, all sent to the MPC
  dim: 2015-01-26 to 2018-02-14 (3.1 years)
viewer_data:
  export_pill: DSO0993 · a 42.87 au, e 0.024, i 2.69°
  el:
    a: 42.8728
    e: 0.02358
    i: 2.6882
    node: 111.7018
    peri: 47.728
    M0: 5.78924
    n: 0.0035110069
    epoch: 2458154.5
  obs_jd:
  - 2457049.02665
  - 2457049.03123
  - 2457049.04506
  - 2457049.04965
  - 2457049.05425
  - 2457049.986
  - 2457049.99989
  - 2457050.00912
  - 2457050.0183
  - 2457403.8444
  - 2457403.84529
  - 2457842.60877
  - 2458154.84115
  - 2458154.87171
  - 2458163.7297
reproduce:
  command: null
  files:
  - path: findings/code/dso0993-round-kuiper-belt-tno-2015-2018/dso0993_2015_2018_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 14BP08); DECam survey programmes at CTIO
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
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T08:33:05.458_0000CT8J by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 100 to 220 km across, on a flat and nearly circular orbit. It stays between 41.9 and 43.9 au from the Sun, tilted 2.7°, and takes about 281 years per lap. Such orbits are typical of the so-called cold belt, whose objects are thought to have formed about where they are now. It is 41.9 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2015 January 26 and 27. An automatic search of 153 survey images of later years then found it on four nights from 2016 to 2018. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nine CFHT and six DECam exposures on six nights fit one orbit with a typical miss of 0.04 arcsec. The average distance is 42.873 ± 0.004 au around the centre of mass of the Solar System. Orbit: a 42.87 au, e 0.024, i 2.69°. Brightness: g 24.0, r 23.2, i 22.9, which at this distance gives H_V about 7.4.

## Discussion
Two of the DECam positions are weak, about 5 times the noise. The orbit up to 2017 allowed a line 10.6 arcsec long for 2018; three images found the object on it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:33:05.458_0000CT8J); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
