---
id: dso0422-steep-round-orbit-tno-2014-2024
name: DSO0422
short_description: 'Kuiper belt object on a steep but nearly round orbit: 39.8 to 41.0 au, tilt 26°, 257 years per lap'
claim: 'Candidate high-inclination Kuiper belt object DSO0422: a 40.38 au, e 0.015, i 26.28°, H_V about 7.4 (roughly 100-220 km), measured in 30 single archival exposures on 12 nights, 2014-11-12 to 2024-09-04 (9.8 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:00:22.257_0000CT5p), not yet designated.'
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
  ra_deg: 330.626277
  dec_deg: -33.472096
  epoch_mjd: 56973.05545
identifiers:
- DSO0422 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0422-steep-round-orbit-tno-2014-2024/2018-08-13.webp
    label: DECam i · 2018-08-13 · 10 arcsec wide
  - src: findings/assets/dso0422-steep-round-orbit-tno-2014-2024/2018-08-14.webp
    label: DECam r · 2018-08-14 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 40.38 au, e 0.015, i 26.28°
  dim: 39.8 to 41.0 au from the Sun, 257 years per lap, now 41.0 au
- label: size
  value: roughly 100-220 km
  dim: H_V about 7.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.8, r 23.2, i 22.7, z 22.5
  dim: median magnitudes in the archival images
- label: positions
  value: 30 single exposures on 12 nights, all sent to the MPC
  dim: 2014-11-12 to 2024-09-04 (9.8 years)
viewer_data:
  export_pill: DSO0422 · a 40.38 au, e 0.015, i 26.28°
  el:
    a: 40.3823
    e: 0.01472
    i: 26.2784
    node: 9.8686
    peri: 141.242
    M0: 179.96721
    n: 0.003840766
    epoch: 2460183.5
  obs_jd:
  - 2456973.55545
  - 2456973.56481
  - 2456973.56948
  - 2456973.57418
  - 2457908.80275
  - 2457936.76033
  - 2458343.8641
  - 2458343.8679
  - 2458343.87553
  - 2458343.87933
  - 2458344.66242
  - 2458344.66506
  - 2458344.67095
  - 2458344.67476
  - 2458344.6786
  - 2458344.68621
  - 2458344.69003
  - 2458344.69384
  - 2458344.69764
  - 2458344.70144
  - 2458344.70527
  - 2458637.91376
  - 2458703.72012
  - 2459418.83581
  - 2460138.9018
  - 2460183.87899
  - 2460183.881
  - 2460183.88303
  - 2460221.62548
  - 2460557.59611
reproduce:
  command: null
  files:
  - path: findings/code/dso0422-steep-round-orbit-tno-2014-2024/dso0422_2014_2024_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: ESO archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes at CTIO; VST OmegaCAM (KiDS survey) at Paranal (ESO)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: VST (309), DECam (W84)
  release: ESO archive; NOIRLab Astro Data Archive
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
  result: No match.
reported_to: MPC, submission 2026-12-30T06:00:22.257_0000CT5p by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 100 to 220 km across, on an orbit that is steep but nearly round. It stays between 39.8 and 41.0 au from the Sun, tilted 26°, and takes about 257 years per lap. Only nine known objects that average 40 to 42 au have an orbit this round. Images from 2014 to 2024 fix the average distance to 0.002 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in DECam images of 2018 August 13 and 14. Its orbit then led to DECam and VST images of other years. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-six DECam and four VST exposures on 12 nights fit one orbit with a typical miss of 0.11 arcsec. The average distance is 40.38 au around the centre of mass of the Solar System; the value sent to the MPC, 40.50 au, is measured from the Sun. Orbit: a 40.38 au, e 0.015, i 26.28°. Brightness: g 23.8, r 23.2, i 22.7, z 22.5, which at this distance gives H_V about 7.4.

## Discussion
The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:00:22.257_0000CT5p); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
