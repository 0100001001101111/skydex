---
id: dso0261-tno-milky-way-field-2018
name: DSO0261
short_description: Distant object seen on three nights of June 2018, 36 to 57 au from the Sun; the orbit is still open
claim: 'Candidate trans-Neptunian object DSO0261: 36 to 57 au from the Sun in 2018, H_V 6.9 to 8.9 (roughly 50-280 km), measured in 9 single archival exposures on 3 nights, 2018-06-16 to 2018-06-18 (2.1 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T06:48:46.403_0000CT7N), not yet designated.'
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
  ra_deg: 287.459779
  dec_deg: -19.693181
  epoch_mjd: 58285.31116
identifiers:
- DSO0261 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0261-tno-milky-way-field-2018/2018-06-16.webp
    label: DECam VR · 2018-06-16 · 10 arcsec wide, 2 exposures combined, other nights subtracted
  - src: findings/assets/dso0261-tno-milky-way-field-2018/2018-06-17.webp
    label: DECam VR · 2018-06-17 · 10 arcsec wide, 3 exposures combined, other nights subtracted
summary_rows:
- label: orbit
  value: 36 to 57 au from the Sun in 2018
  dim: from two days of images; tilt, length and shape of the orbit are open
- label: size
  value: roughly 50-280 km
  dim: H_V 6.9 to 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.1
  dim: median magnitudes in the archival images
- label: positions
  value: 9 single exposures on 3 nights, all sent to the MPC
  dim: 2018-06-16 to 2018-06-18 (2.1 days)
viewer_data:
  export_pill: DSO0261 · 36 to 57 au from the Sun in 2018
  el:
    a: 38.168
    e: 0.03891
    i: 2.9024
    node: 173.8382
    peri: 279.095
    M0: 193.96389
    n: 0.0041797919
    epoch: 2458286.5
  obs_jd:
  - 2458285.81116
  - 2458285.81876
  - 2458286.85704
  - 2458286.9103
  - 2458286.9141
  - 2458287.66188
  - 2458287.66568
  - 2458287.66949
  - 2458287.88703
reproduce:
  command: null
  files:
  - path: findings/code/dso0261-tno-milky-way-field-2018/nh2018_dso0261_submit.psv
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
  - MPChecker
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T06:48:46.403_0000CT7N by F. Liao; not yet designated
---

## Plain-language summary
A distant object that we have seen on three nights of June 2018 only. It was 36 to 57 au from the Sun, in or near the Kuiper belt. Two days are too short to say more about the orbit. Its size is probably between 50 and 280 km, but that depends on the distance. It lies in front of the crowded star fields of the Milky Way, where few searches have been made.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images taken in the direction of the New Horizons spacecraft. The stars were removed by subtracting images of other nights, and the moving dots left over were linked across the three nights. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nine exposures on three nights fit one orbit. The typical miss is 0.12 arcsec. Orbit: 36 to 57 au from the Sun in 2018. Brightness: VR 24.1, which at this distance gives H_V 6.9 to 8.9.

## Discussion
Images from another year are needed to fix the orbit. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T06:48:46.403_0000CT7N); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
