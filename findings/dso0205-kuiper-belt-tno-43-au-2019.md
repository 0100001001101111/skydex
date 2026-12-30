---
id: dso0205-kuiper-belt-tno-43-au-2019
name: DSO0205
short_description: Object beyond Neptune, 43 au from the Sun in 2019, tilt 6.2°; seen for 26 days
claim: 'Candidate trans-Neptunian object DSO0205: 43 au from the Sun in 2019, i 6.2°, H_V about 7.9 (roughly 80-170 km), measured in 9 single archival exposures on 5 nights, 2019-02-09 to 2019-03-07 (26 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:44:12.624_0000CTBq), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 149.960954
  dec_deg: 6.381594
  epoch_mjd: 58523.27651
identifiers:
- DSO0205 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0205-kuiper-belt-tno-43-au-2019/2019-02-26.webp
    label: DECam i · 2019-02-26 · 10 arcsec wide
  - src: findings/assets/dso0205-kuiper-belt-tno-43-au-2019/2019-03-07.webp
    label: DECam VR · 2019-03-07 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 43 au from the Sun in 2019, i 6.2°
  dim: a is 44 au with an error of 4.5 au; the shape of the orbit is open
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.5, VR 24.1, i 23.4
  dim: median magnitudes in the archival images
- label: positions
  value: 9 single exposures on 5 nights, all sent to the MPC
  dim: 2019-02-09 to 2019-03-07 (26 days)
viewer_data:
  export_pill: DSO0205 · 43 au from the Sun in 2019, i 6.2°
  el:
    a: 44.1093
    e: 0.08245
    i: 6.2429
    node: 208.9735
    peri: 18.307
    M0: 291.25163
    n: 0.0033644097
    epoch: 2458524.5
  obs_jd:
  - 2458523.77651
  - 2458524.7166
  - 2458524.72042
  - 2458524.72421
  - 2458524.73561
  - 2458524.73941
  - 2458530.73831
  - 2458540.71743
  - 2458549.60957
reproduce:
  command: null
  files:
  - path: findings/code/dso0205-kuiper-belt-tno-43-au-2019/dso0205_2019_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2019A-0305 and 2019A-0332 at CTIO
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
reported_to: MPC, submission 2026-12-30T10:44:12.624_0000CTBq by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 80 to 170 km across. It was 43 au from the Sun in February 2019, on an orbit tilted 6.2°. The average distance is probably 40 to 49 au, but our images cover only 26 days, so the length and shape of the orbit are not settled.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2019 February 9 and 10 and followed to February 16 and 26. The orbit then predicted its place on March 7 to 0.1 arcsec. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nine exposures on five nights fit one orbit with a typical miss of 0.05 arcsec. The average distance is 44.1 ± 4.5 au and e is 0.08 ± 0.18. Orbit: 43 au from the Sun in 2019, i 6.2°. Brightness: g 24.5, VR 24.1, i 23.4, which at this distance gives H_V about 7.9.

## Discussion
Four of the five nights have a single image each. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:44:12.624_0000CTBq); no designation yet. The orbit drawn in the viewer is one of many that fit.

## Corrections
