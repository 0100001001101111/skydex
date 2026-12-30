---
id: dso0990-round-tilted-kuiper-belt-tno-2010-2017
name: DSO0990
short_description: 'Kuiper belt object on a nearly circular orbit: 40 to 42 au, tilt 14.5°, 262 years per lap'
claim: 'Candidate Kuiper belt object DSO0990: a 40.93 au, e 0.017, i 14.53°, H_V about 7.1 (roughly 110-250 km), measured in 18 single archival exposures on 8 nights, 2010-10-04 to 2017-11-11 (7.1 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklets 5C7DDD4 and C907259 (2010, reported by others) are the same object. The MPC marks the 11 CFHT positions as near-duplicates. Positions submitted to the MPC (2026-12-30T08:30:28.479_0000CT8I), not yet designated.'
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
  ra_deg: 348.695602
  dec_deg: 7.716141
  epoch_mjd: 55473.27795
identifiers:
- DSO0990 (MPC trkSub)
- 5C7DDD4, C907259 (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso0990-round-tilted-kuiper-belt-tno-2010-2017/2010-10-05.webp
    label: CFHT r · 2010-10-05 · 7.2 arcsec wide
  - src: findings/assets/dso0990-round-tilted-kuiper-belt-tno-2010-2017/2010-10-06.webp
    label: CFHT r · 2010-10-06 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 40.93 au, e 0.017, i 14.53°
  dim: 40.2 to 41.6 au from the Sun, 262 years per lap, now 41.2 au
- label: size
  value: roughly 110-250 km
  dim: H_V about 7.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.5, r 22.8
  dim: median magnitudes in the archival images
- label: positions
  value: 18 single exposures on 8 nights, all sent to the MPC
  dim: 2010-10-04 to 2017-11-11 (7.1 years)
viewer_data:
  export_pill: DSO0990 · a 40.93 au, e 0.017, i 14.53°
  el:
    a: 40.9294
    e: 0.0171
    i: 14.5266
    node: 223.5705
    peri: 35.114
    M0: 100.93992
    n: 0.0037640135
    epoch: 2457960.5
  obs_jd:
  - 2455473.77795
  - 2455473.78941
  - 2455473.80099
  - 2455473.81371
  - 2455474.79736
  - 2455474.80882
  - 2455474.82031
  - 2455475.78557
  - 2455475.79701
  - 2455475.80848
  - 2455475.81993
  - 2457955.8419
  - 2457956.85656
  - 2457956.85822
  - 2457960.81959
  - 2457964.82619
  - 2458068.57345
  - 2458068.57472
reproduce:
  command: null
  files:
  - path: findings/code/dso0990-round-tilted-kuiper-belt-tno-2010-2017/dso0990_2010_2017_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 10BH96); DECam survey programmes at CTIO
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
  result: No match to a designated object. The unidentified MPC tracklets 5C7DDD4 and C907259 (CFHT, October 2010), reported by others in 2021, are the same object in the same images. The MPC marks the 11 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T08:30:28.479_0000CT8I by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 110 to 250 km across, on a nearly circular orbit. It stays between 40.2 and 41.6 au from the Sun, tilted 14.5°, and takes about 262 years per lap. Of 3,105 known objects at Kuiper belt distances, 110 have orbits this round (e below 0.02), and only 14 of those are tilted more than 10°. Others reported it in 2021 as two short tracks from the CFHT images of 2010. We found its orbit.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2010 October 4 to 6. An automatic search of 539 later survey images then found it on five nights of 2017. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eleven CFHT and seven DECam exposures on eight nights fit one orbit with a typical miss of 0.04 arcsec. The average distance is 40.93 ± 0.01 au around the centre of mass of the Solar System. Orbit: a 40.93 au, e 0.017, i 14.53°. Brightness: g 23.5, r 22.8, which at this distance gives H_V about 7.1.

## Discussion
The first report may be credited to the observers of 5C7DDD4 and C907259. The size is an estimate from brightness alone. The MPC marks the 11 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T08:30:28.479_0000CT8I); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
