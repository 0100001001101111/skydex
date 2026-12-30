---
id: dso0181-kuiper-belt-tno-2014-2024
name: DSO0181
short_description: 'Small Kuiper belt object with images over 10 years: 40 to 51 au, tilt 4.9°, 308 years per lap'
claim: 'Candidate Kuiper belt object DSO0181: a 45.63 au, e 0.124, i 4.94°, H_V about 8.3 (roughly 70-150 km), measured in 28 single archival exposures on 7 nights, 2014-02-28 to 2024-02-17 (10.0 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet H293666 (2017, reported by others) seems to be the same object. Positions submitted to the MPC (2026-12-30T08:52:45.211_0000CT8Z), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-23'
viewer: solar-orbit
coords:
  ra_deg: 182.969971
  dec_deg: 4.200032
  epoch_mjd: 56716.57545
identifiers:
- DSO0181 (MPC trkSub)
- H293666 (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0181-kuiper-belt-tno-2014-2024/2020-02-27.webp
    label: DECam r · 2020-02-27 · 10 arcsec wide
  - src: findings/assets/dso0181-kuiper-belt-tno-2014-2024/2024-02-17.webp
    label: DECam r · 2024-02-17 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 45.63 au, e 0.124, i 4.94°
  dim: 40.0 to 51.3 au from the Sun, 308 years per lap, now 40.2 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.7, r 24.0, i 23.4
  dim: median magnitudes in the archival images
- label: positions
  value: 28 single exposures on 7 nights, all sent to the MPC
  dim: 2014-02-28 to 2024-02-17 (10.0 years)
viewer_data:
  export_pill: DSO0181 · a 45.63 au, e 0.124, i 4.94°
  el:
    a: 45.6253
    e: 0.12378
    i: 4.9432
    node: 96.3492
    peri: 86.733
    M0: 5.05384
    n: 0.003198125
    epoch: 2458906.5
  obs_jd:
  - 2456717.07545
  - 2456717.09316
  - 2456717.11752
  - 2457480.59392
  - 2457480.60494
  - 2457480.61049
  - 2457480.62833
  - 2458899.88846
  - 2458906.70004
  - 2458906.71497
  - 2458906.74983
  - 2458906.81458
  - 2458906.84947
  - 2458907.85958
  - 2458912.80336
  - 2460357.82458
  - 2460357.82994
  - 2460357.83796
  - 2460357.84062
  - 2460357.84328
  - 2460357.84864
  - 2460357.85131
  - 2460357.85398
  - 2460357.85666
  - 2460357.86473
  - 2460357.87276
  - 2460357.87542
  - 2460357.87811
reproduce:
  command: null
  files:
  - path: findings/code/dso0181-kuiper-belt-tno-2014-2024/dso0181_2014_2024_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: public Subaru archives; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes at CTIO; Subaru Suprime-Cam
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Subaru (T09), DECam (W84)
  release: public Subaru archives; NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-30'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklet H293666 (T09, 2017-04-02), reported by others, seems to be the same object.
reported_to: MPC, submission 2026-12-30T08:52:45.211_0000CT8Z by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across. It moves between 40.0 and 51.3 au from the Sun, tilted 4.9°, in about 308 years. It was closest in 2015 and is 40.2 au away now, so it is near its brightest. Images from 2014 to 2024 fix the average distance to 0.007 au. Others reported it in 2017 as the one-night track H293666.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2020 and followed to 2016 and 2024. Its orbit then gave its place in Subaru images of 2014 February 28 to about 1 arcsec. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-five DECam and three Subaru exposures on seven nights fit one orbit with a typical miss of 0.09 arcsec. The average distance is 45.63 ± 0.01 au around the centre of mass of the Solar System; the value sent to the MPC, 45.37 au, is measured from the Sun. Orbit: a 45.63 au, e 0.124, i 4.94°. Brightness: g 24.7, r 24.0, i 23.4, which at this distance gives H_V about 8.3.

## Discussion
The four positions of April 2016 are weak, taken in poor seeing. The first report may be credited to the observers of H293666. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:52:45.211_0000CT8Z); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
