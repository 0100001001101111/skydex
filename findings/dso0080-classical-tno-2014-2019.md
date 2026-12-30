---
id: dso0080-classical-tno-2014-2019
name: DSO0080
short_description: 'Small Kuiper belt object near the inner end of its orbit: 42 to 49 au, tilt 10.7°, 308 years per lap'
claim: 'Candidate Kuiper belt object DSO0080: a 45.61 au, e 0.076, i 10.73°, H_V about 8.3 (roughly 70-150 km), measured in 15 single archival exposures on 7 nights, 2014-02-23 to 2019-05-08 (5.2 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet H293771 (2017, reported by others) is the same object. Positions submitted to the MPC (2026-12-30T07:04:56.813_0000CT7X), not yet designated.'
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
  ra_deg: 184.541708
  dec_deg: 2.759464
  epoch_mjd: 56711.2864
identifiers:
- DSO0080 (MPC trkSub)
- H293771 (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0080-classical-tno-2014-2019/2014-02-23.webp
    label: DECam i · 2014-02-23 · 10 arcsec wide
  - src: findings/assets/dso0080-classical-tno-2014-2019/2014-02-24.webp
    label: DECam i · 2014-02-24 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 45.61 au, e 0.076, i 10.73°
  dim: 42.2 to 49.1 au from the Sun, 308 years per lap, now 42.6 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.5, i 23.7, z 23.9
  dim: median magnitudes in the archival images
- label: positions
  value: 15 single exposures on 7 nights, all sent to the MPC
  dim: 2014-02-23 to 2019-05-08 (5.2 years)
viewer_data:
  export_pill: DSO0080 · a 45.61 au, e 0.076, i 10.73°
  el:
    a: 45.6112
    e: 0.07565
    i: 10.7251
    node: 159.3377
    peri: 8.259
    M0: 16.48884
    n: 0.0031996059
    epoch: 2457787.5
  obs_jd:
  - 2456711.7864
  - 2456711.79286
  - 2456711.7961
  - 2456711.80576
  - 2456711.80901
  - 2456712.78741
  - 2456712.80031
  - 2457784.14108
  - 2457784.14376
  - 2457787.12567
  - 2457787.13413
  - 2457808.08758
  - 2458576.95969
  - 2458611.92276
  - 2458612.01158
reproduce:
  command: null
  files:
  - path: findings/code/dso0080-classical-tno-2014-2019/dso0080_2014_2019_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: public Subaru archives; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2014A-0415 at CTIO; Subaru Hyper Suprime-Cam (HSC-SSP survey)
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
  - MPChecker
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklet H293771 (T09, 2017-04-02), reported by others, is the same object.
reported_to: MPC, submission 2026-12-30T07:04:56.813_0000CT7X by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across. It moves between 42.2 and 49.1 au from the Sun, tilted 10.7°, in about 308 years. It was closest in 2003 and is 42.6 au away now. Others reported it in 2017 as the one-night track H293771, so the first report may be credited to them. We found its orbit.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2014 February 23 and 24. Together with the unidentified track H293771 of 2017, its orbit led to Subaru images of 2017 and 2019. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Seven DECam and eight Subaru exposures on seven nights fit one orbit. This orbit, made without H293771, passes its four positions within 0.25 arcsec. The average distance is 45.61 au around the centre of mass of the Solar System; the value sent to the MPC, 45.79 au, is measured from the Sun. Orbit: a 45.61 au, e 0.076, i 10.73°. Brightness: r 24.5, i 23.7, z 23.9, which at this distance gives H_V about 8.3.

## Discussion
The positions of H293771 are not in our file. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:04:56.813_0000CT7X); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
