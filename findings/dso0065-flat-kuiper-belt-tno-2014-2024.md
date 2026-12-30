---
id: dso0065-flat-kuiper-belt-tno-2014-2024
name: DSO0065
short_description: 'Small Kuiper belt object on a flat, nearly circular orbit: 41 to 44 au, tilt 5.5°, 277 years per lap'
claim: 'Candidate Kuiper belt object DSO0065: a 42.55 au, e 0.044, i 5.52°, H_V about 8.2 (roughly 70-150 km), measured in 41 single archival exposures on 7 nights, 2014-02-23 to 2024-02-17 (10.0 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet H292808 (2017, reported by others) is the same object. Positions submitted to the MPC (2026-12-30T08:57:05.691_0000CT8b), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-19'
viewer: solar-orbit
coords:
  ra_deg: 184.501245
  dec_deg: 4.133248
  epoch_mjd: 56711.27272
identifiers:
- DSO0065 (MPC trkSub)
- H292808 (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0065-flat-kuiper-belt-tno-2014-2024/2014-02-24.webp
    label: DECam i · 2014-02-24 · 10 arcsec wide
  - src: findings/assets/dso0065-flat-kuiper-belt-tno-2014-2024/2024-02-17.webp
    label: DECam r · 2024-02-17 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 42.55 au, e 0.044, i 5.52°
  dim: 40.7 to 44.4 au from the Sun, 277 years per lap, now 40.7 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.9, r 24.1, i 23.6
  dim: median magnitudes in the archival images
- label: positions
  value: 41 single exposures on 7 nights, all sent to the MPC
  dim: 2014-02-23 to 2024-02-17 (10.0 years)
viewer_data:
  export_pill: DSO0065 · a 42.55 au, e 0.044, i 5.52°
  el:
    a: 42.5455
    e: 0.04436
    i: 5.5165
    node: 99.9024
    peri: 107.078
    M0: 336.98
    n: 0.0035515958
    epoch: 2456711.5
  obs_jd:
  - 2456711.77272
  - 2456711.77596
  - 2456711.77918
  - 2456711.7824
  - 2456711.78885
  - 2456711.79208
  - 2456711.79854
  - 2456711.80499
  - 2456711.80823
  - 2456711.81146
  - 2456711.81469
  - 2456711.81793
  - 2456711.82441
  - 2456711.82764
  - 2456711.83093
  - 2456711.83415
  - 2456712.79309
  - 2456712.79631
  - 2456712.79953
  - 2456717.07863
  - 2456717.09643
  - 2456717.12076
  - 2456717.13794
  - 2457790.76766
  - 2457790.77234
  - 2457790.77703
  - 2457790.78171
  - 2457790.7864
  - 2458576.93465
  - 2458576.95888
  - 2458611.92196
  - 2458611.95448
  - 2458612.01078
  - 2460357.83262
  - 2460357.83529
  - 2460357.83796
  - 2460357.84596
  - 2460357.84864
  - 2460357.85398
  - 2460357.85666
  - 2460357.86205
reproduce:
  command: null
  files:
  - path: findings/code/dso0065-flat-kuiper-belt-tno-2014-2024/dso0065_2014_2024_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; public Subaru archives; ESO archive; Gaia DR3
credit:
  observed_by: DECam programmes at CTIO; Subaru Hyper Suprime-Cam and Suprime-Cam; VST OmegaCAM (ESO)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84), Subaru (T09), VST (309)
  release: NOIRLab Astro Data Archive; public Subaru archives; ESO archive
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
  result: No match to a designated object. The unidentified MPC tracklet H292808 (T09, 2017-04-02), reported by others, is the same object.
reported_to: MPC, submission 2026-12-30T08:57:05.691_0000CT8b by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across, on a nearly circular orbit. It stays between 40.7 and 44.4 au from the Sun, tilted 5.5°, and takes about 277 years per lap. It is 40.7 au away now, close to its nearest point. Images from 2014 to 2024 fix the average distance to 0.002 au. Others reported it in 2017 as the one-night track H292808.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2014 February 23 and 24 and then in Subaru images of 2019. That orbit led to five VST images of 2017 and to images of 2024. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty-one exposures from three telescopes on seven nights fit one orbit with a typical miss of 0.09 arcsec. The average distance is 42.546 ± 0.002 au around the centre of mass of the Solar System; the value sent to the MPC, 42.70 au, is measured from the Sun. Orbit: a 42.55 au, e 0.044, i 5.52°. Brightness: g 24.9, r 24.1, i 23.6, which at this distance gives H_V about 8.2.

## Discussion
The first report may be credited to the observers of H292808, whose five positions lie on this orbit to 0.2 arcsec. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:57:05.691_0000CT8b); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
