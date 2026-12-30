---
id: dso0660-kuiper-belt-tno-2019-2023
name: DSO0660
short_description: 'Small Kuiper belt object: about 39 to 53 au, tilt 11°, about 313 years per lap, now 39.7 au away'
claim: 'Candidate Kuiper belt object DSO0660: a 46.0 au, e 0.157, i 11.2°, H_V about 8.2 (roughly 70-150 km), measured in 11 single archival exposures on 7 nights, 2019-03-04 to 2023-02-26 (4.0 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T08:54:54.337_0000CT8a), not yet designated.'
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
  ra_deg: 144.14424
  dec_deg: 5.188722
  epoch_mjd: 58546.15639
identifiers:
- DSO0660 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0660-kuiper-belt-tno-2019-2023/2023-02-14.webp
    label: DECam i · 2023-02-14 · 8.7 arcsec wide
  - src: findings/assets/dso0660-kuiper-belt-tno-2019-2023/2023-02-17.webp
    label: DECam i · 2023-02-17 · 8.7 arcsec wide
summary_rows:
- label: orbit
  value: a 46.0 au, e 0.157, i 11.2°
  dim: about 39 to 53 au from the Sun, about 313 years per lap, now 39.7 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.7, VR 24.1, i 23.3
  dim: median magnitudes in the archival images
- label: positions
  value: 11 single exposures on 7 nights, all sent to the MPC
  dim: 2019-03-04 to 2023-02-26 (4.0 years)
viewer_data:
  export_pill: DSO0660 · a 46.0 au, e 0.157, i 11.2°
  el:
    a: 46.1144
    e: 0.15483
    i: 11.1812
    node: 193.275
    peri: 352.516
    M0: 334.08832
    n: 0.0031473843
    epoch: 2459992.5
  obs_jd:
  - 2458546.65639
  - 2458548.60469
  - 2459989.79514
  - 2459989.81197
  - 2459991.78642
  - 2459992.63898
  - 2459992.66444
  - 2459992.66603
  - 2459998.60564
  - 2459998.63106
  - 2460001.78325
reproduce:
  command: null
  files:
  - path: findings/code/dso0660-kuiper-belt-tno-2019-2023/decam2019_2023_dso0660_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2023A-716082, 2020B-0201 and 2019A-0332 at CTIO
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
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T08:54:54.337_0000CT8a by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across. It moves between about 39 and 53 au from the Sun, tilted 11°, in about 313 years. It is 39.7 au away now and still coming closer, until about 2045.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of the COSMOS field from February and March 2023. The orbit then gave a line of places for 2019, on which the object was found in one deep image on each of two nights. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eleven exposures on seven nights are reported; 45 fainter ones were used for the orbit, which has a typical miss of 0.11 arcsec. The average distance is 46.0 ± 0.1 au. Orbit: a 46.0 au, e 0.157, i 11.2°. Brightness: r 23.7, VR 24.1, i 23.3, which at this distance gives H_V about 8.2.

## Discussion
The link to 2019 rests on one image on each of two nights, 2019 March 4 and 6. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:54:54.337_0000CT8a); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
