---
id: dso0995-tno-near-3-2-resonance-2010-2013
name: DSO0995
short_description: 'Small object near Pluto’s average distance: 37 to 42 au, tilt 4.5°, 248 years per lap'
claim: 'Candidate trans-Neptunian object DSO0995: a 39.54 au, e 0.070, i 4.52°, H_V about 8.3 (roughly 70-150 km), measured in 30 single archival exposures on 4 nights, 2010-09-09 to 2013-09-30 (3.1 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklets 4FA3702 and 8AF66B0 (2010, reported by others) are the same object. The MPC marks the 27 CFHT positions as near-duplicates. Positions submitted to the MPC (2026-12-30T08:38:28.520_0000CT8O), not yet designated.'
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
  ra_deg: 349.949855
  dec_deg: 0.29027
  epoch_mjd: 55448.29114
identifiers:
- DSO0995 (MPC trkSub)
- 4FA3702, 8AF66B0 (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso0995-tno-near-3-2-resonance-2010-2013/2010-09-09.webp
    label: CFHT i · 2010-09-09 · 7.2 arcsec wide
  - src: findings/assets/dso0995-tno-near-3-2-resonance-2010-2013/2010-09-12.webp
    label: CFHT i · 2010-09-12 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 39.54 au, e 0.070, i 4.52°
  dim: 36.8 to 42.3 au from the Sun, 248 years per lap, now 37.7 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.2, i 23.4
  dim: median magnitudes in the archival images
- label: positions
  value: 30 single exposures on 4 nights, all sent to the MPC
  dim: 2010-09-09 to 2013-09-30 (3.1 years)
viewer_data:
  export_pill: DSO0995 · a 39.54 au, e 0.070, i 4.52°
  el:
    a: 39.5431
    e: 0.06994
    i: 4.5219
    node: 284.7465
    peri: 42.372
    M0: 20.63085
    n: 0.0039636783
    epoch: 2455448.5
  obs_jd:
  - 2455448.79114
  - 2455448.79514
  - 2455448.79913
  - 2455448.80319
  - 2455448.8072
  - 2455448.81119
  - 2455448.81519
  - 2455448.81925
  - 2455448.82327
  - 2455448.83133
  - 2455448.83629
  - 2455448.83966
  - 2455448.843
  - 2455448.8464
  - 2455448.84974
  - 2455448.85307
  - 2455451.80468
  - 2455451.80871
  - 2455451.81273
  - 2455451.81672
  - 2455451.82072
  - 2455451.82472
  - 2455451.82872
  - 2455451.83272
  - 2455451.83671
  - 2455451.84073
  - 2455451.84884
  - 2456545.78278
  - 2456565.60394
  - 2456565.62961
reproduce:
  command: null
  files:
  - path: findings/code/dso0995-tno-near-3-2-resonance-2010-2013/dso0995_2010_2013_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime; DECam survey programmes at CTIO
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
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklets 4FA3702 and 8AF66B0 (CFHT, September 2010), reported by others in 2021, are the same object in the same images. The MPC marks the 27 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T08:38:28.520_0000CT8O by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 150 km across. It moves between 36.8 and 42.3 au from the Sun, tilted 4.5°, in about 248 years. Its lap is close to three halves of Neptune’s, like Pluto’s, so it may be locked in the 3:2 resonance. We have not tested that. Others reported it in 2021 as two short tracks from the CFHT images of 2010. We found its orbit.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2010 September 9 and 12. An automatic search of later survey images then found it in three images of September 2013. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-seven CFHT and three DECam exposures on four nights fit one orbit with a typical miss of 0.03 arcsec. The average distance is 39.54 ± 0.01 au around the centre of mass of the Solar System. As a test, eight survey images of 2017 and 2018 were added along the orbit: they show the object at 6.7 times the noise, and 3.7 at most at 120 shifted places. Orbit: a 39.54 au, e 0.070, i 4.52°. Brightness: g 24.2, i 23.4, which at this distance gives H_V about 8.3.

## Discussion
The first report may be credited to the observers of 4FA3702 and 8AF66B0. The added images show the object fainter than expected; the reason is not known. The size is an estimate from brightness alone. The MPC marks the 27 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T08:38:28.520_0000CT8O); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
