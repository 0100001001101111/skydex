---
id: dso0252-tno-milky-way-field-2018
name: DSO0252
short_description: Distant object seen on three nights of June 2018, 35 to 56 au from the Sun; the orbit is still open
claim: 'Candidate trans-Neptunian object DSO0252: 35 to 56 au from the Sun in 2018, H_V 6.6 to 8.5 (roughly 60-320 km), measured in 22 single archival exposures on 3 nights, 2018-06-16 to 2018-06-18 (2.1 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:46:27.491_0000CT7L), not yet designated.'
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
  ra_deg: 285.716963
  dec_deg: -21.4554
  epoch_mjd: 58285.29213
identifiers:
- DSO0252 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0252-tno-milky-way-field-2018/2018-06-17.webp
    label: DECam VR · 2018-06-17 · 10 arcsec wide, 3 exposures combined, other nights subtracted
  - src: findings/assets/dso0252-tno-milky-way-field-2018/2018-06-18.webp
    label: DECam VR · 2018-06-18 · 10 arcsec wide, 3 exposures combined, other nights subtracted
summary_rows:
- label: orbit
  value: 35 to 56 au from the Sun in 2018
  dim: from two days of images; tilt, length and shape of the orbit are open
- label: size
  value: roughly 60-320 km
  dim: H_V 6.6 to 8.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 22 single exposures on 3 nights, all sent to the MPC
  dim: 2018-06-16 to 2018-06-18 (2.1 days)
viewer_data:
  export_pill: DSO0252 · 35 to 56 au from the Sun in 2018
  el:
    a: 39.9658
    e: 0.0281
    i: 5.1905
    node: 271.2085
    peri: 31.005
    M0: 342.92356
    n: 0.0039009639
    epoch: 2458286.5
  obs_jd:
  - 2458285.79213
  - 2458285.79594
  - 2458285.87974
  - 2458285.88354
  - 2458285.88735
  - 2458286.65484
  - 2458286.65865
  - 2458286.66247
  - 2458286.73487
  - 2458286.73869
  - 2458286.7425
  - 2458286.82654
  - 2458286.83417
  - 2458286.92934
  - 2458286.93314
  - 2458287.68472
  - 2458287.68854
  - 2458287.69237
  - 2458287.76513
  - 2458287.76894
  - 2458287.77273
  - 2458287.85656
reproduce:
  command: null
  files:
  - path: findings/code/dso0252-tno-milky-way-field-2018/dso0252_2018_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2018A-0177 at CTIO (New Horizons fields)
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
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T06:46:27.491_0000CT7L by F. Liao; not yet designated
---

## Plain-language summary
A distant object that we have seen on three nights of June 2018 only. It was 35 to 56 au from the Sun, in or near the Kuiper belt. Two days are too short to say more about the orbit. Its size is probably between 60 and 320 km, but that depends on the distance. It lies in front of the crowded star fields of the Milky Way, where few searches have been made.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images taken in the direction of the New Horizons spacecraft. The stars were removed by subtracting images of other nights, and the moving dots left over were linked across the three nights. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-two exposures on three nights fit one orbit. Orbit: 35 to 56 au from the Sun in 2018. Brightness: VR 23.7, which at this distance gives H_V 6.6 to 8.5.

## Discussion
Images from another year are needed to fix the orbit. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:46:27.491_0000CT7L); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
