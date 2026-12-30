---
id: dso0707-kuiper-belt-tno-2007-2008
name: DSO0707
short_description: 'Small Kuiper belt object: 36 to 49 au, tilt 6.9°, about 275 years per lap, now about 40 au away'
claim: 'Candidate Kuiper belt object DSO0707: a 42.25 au, e 0.150, i 6.91°, H_V about 8.9 (roughly 50-110 km), measured in 18 single archival exposures on 7 nights, 2007-07-24 to 2008-08-31 (13 months). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:41:04.773_0000CT9l), not yet designated.'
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
  ra_deg: 333.82635
  dec_deg: -17.550271
  epoch_mjd: 54305.50515
identifiers:
- DSO0707 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0707-kuiper-belt-tno-2007-2008/2007-08-11.webp
    label: CFHT r · 2007-08-11 · 7.2 arcsec wide
  - src: findings/assets/dso0707-kuiper-belt-tno-2007-2008/2008-08-30.webp
    label: CFHT i · 2008-08-30 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 42.25 au, e 0.150, i 6.91°
  dim: about 36 to 49 au from the Sun, about 275 years per lap, now about 40 au
- label: size
  value: roughly 50-110 km
  dim: H_V about 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.8, i 24.3
  dim: median magnitudes in the archival images
- label: positions
  value: 18 single exposures on 7 nights, all sent to the MPC
  dim: 2007-07-24 to 2008-08-31 (13 months)
viewer_data:
  export_pill: DSO0707 · a 42.25 au, e 0.150, i 6.91°
  el:
    a: 42.2644
    e: 0.15082
    i: 6.9064
    node: 31.5812
    peri: 43.947
    M0: 270.1672
    n: 0.0035870893
    epoch: 2454320.5
  obs_jd:
  - 2454306.00515
  - 2454306.01056
  - 2454306.01598
  - 2454308.02433
  - 2454320.93065
  - 2454320.93812
  - 2454323.91408
  - 2454323.91951
  - 2454323.93037
  - 2454323.94122
  - 2454323.94667
  - 2454707.84993
  - 2454707.85942
  - 2454708.91324
  - 2454708.91796
  - 2454708.92742
  - 2454708.94635
  - 2454709.85782
reproduce:
  command: null
  files:
  - path: findings/code/dso0707-kuiper-belt-tno-2007-2008/cfhtls2007_dso0707_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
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
  result: No match.
reported_to: MPC, submission 2026-12-30T09:41:04.773_0000CT9l by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 50 to 110 km across. It moves between about 36 and 49 au from the Sun, tilted 6.9°, in about 275 years. It is about 40 au away now and still coming closer, until about 2076, so it will slowly get easier to see.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2008 August 29 to 31. Its possible orbits led to images of autumn 2008 and then of summer 2007. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eighteen exposures on seven nights fit one orbit with a typical miss of 0.08 arcsec. With 27 fainter ones added, the average distance is 42.25 ± 0.02 au around the centre of mass of the Solar System; the 18 alone give 42.3 ± 0.4 au. Orbit: a 42.25 au, e 0.150, i 6.91°. Brightness: r 24.8, i 24.3, which at this distance gives H_V about 8.9.

## Discussion
The object is faint. We put the chance that 2007 and 2008 were linked wrongly at about 0.2 percent. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:41:04.773_0000CT9l); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
