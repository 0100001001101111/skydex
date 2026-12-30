---
id: dso0718-long-orbit-tno-142-au-2006
name: DSO0718
short_description: 'Small object on a long orbit: closest point 35.7 au, average about 142 au, tilt 21°; seen for 47 days in 2006'
claim: 'Candidate scattered trans-Neptunian object DSO0718: a 142 au (136 to 151), e 0.75, i 21.0°, H_V about 8.9 (roughly 50-110 km), measured in 31 single archival exposures on 7 nights, 2006-08-28 to 2006-10-15 (48 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:03:03.849_0000CT5r), not yet designated.'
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
  ra_deg: 334.368911
  dec_deg: -17.365854
  epoch_mjd: 53975.38239
identifiers:
- DSO0718 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0718-long-orbit-tno-142-au-2006/2006-09-01.webp
    label: CFHT i · 2006-09-01 · 7.2 arcsec wide
  - src: findings/assets/dso0718-long-orbit-tno-142-au-2006/2006-09-18.webp
    label: CFHT i · 2006-09-18 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 142 au (136 to 151), e 0.75, i 21.0°
  dim: 35.7 to about 250 au from the Sun, about 1,700 years per lap; was 37 au away in 2006
- label: size
  value: roughly 50-110 km
  dim: H_V about 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.5, i 24.3
  dim: median magnitudes in the archival images
- label: positions
  value: 31 single exposures on 7 nights, all sent to the MPC
  dim: 2006-08-28 to 2006-10-15 (48 days)
viewer_data:
  export_pill: DSO0718 · a 142 au (136 to 151), e 0.75, i 21.0°
  el:
    a: 142.3071
    e: 0.74887
    i: 21.0095
    node: 346.3238
    peri: 319.91
    M0: 2.22803
    n: 0.0005805831
    epoch: 2453992.5
  obs_jd:
  - 2453975.88239
  - 2453975.89195
  - 2453975.90149
  - 2453975.90686
  - 2453975.91098
  - 2453975.91909
  - 2453975.92317
  - 2453979.84598
  - 2453979.85258
  - 2453979.85919
  - 2453979.87239
  - 2453979.87902
  - 2453979.90413
  - 2453979.90818
  - 2453992.82448
  - 2453992.85056
  - 2453992.8627
  - 2453996.84524
  - 2453996.8507
  - 2453996.85881
  - 2454000.77977
  - 2454000.79963
  - 2454019.75954
  - 2454019.76617
  - 2454019.77277
  - 2454019.7953
  - 2454023.71825
  - 2454023.73255
  - 2454023.73789
  - 2454023.74195
  - 2454023.75421
reproduce:
  command: null
  files:
  - path: findings/code/dso0718-long-orbit-tno-142-au-2006/cfhtls2006_dso0718_submit.psv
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
reported_to: MPC, submission 2026-12-30T06:03:03.849_0000CT5r by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 50 to 110 km across, on a long oval orbit. Its closest point is 35.7 au, its far end about 250 au, and its tilt 21°. One lap takes roughly 1,700 years. About 100 known objects that never come inside 30 au have an average distance beyond 120 au. Our images cover only 47 days of 2006, so the average distance could be anywhere from 136 to 151 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of August to October 2006. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty-one exposures on seven nights fit one orbit. The closest point is known to 0.3 au and the average distance to about 7 au. Orbit: a 142 au (136 to 151), e 0.75, i 21.0°. Brightness: r 24.5, i 24.3, which at this distance gives H_V about 8.9.

## Discussion
Most positions are weak: 22 of 31 are below 6 times the noise and none is above 8. The object shows in the usable images of all seven nights, and its places are empty on other nights. Images from another year would fix the lap time. F. Liao uploaded the positions to the MPC (2026-12-30T06:03:03.849_0000CT5r); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
