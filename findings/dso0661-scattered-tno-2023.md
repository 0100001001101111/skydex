---
id: dso0661-scattered-tno-2023
name: DSO0661
short_description: 'Small object at its closest point, 39 au from the Sun: tilt 12.5°, 417 to 465 years per lap; also listed by Huang'
claim: 'Candidate trans-Neptunian object on an oval orbit DSO0661: a 56 to 60 au, e about 0.3, i 12.45°, H_V about 8.1 (roughly 70-160 km), measured in 24 single archival exposures on 11 nights, 2023-02-02 to 2023-03-04 (30 days). No match to a designated object as of 2026-12-30. Also candidate C147 of Huang’s public DECam list. Positions submitted to the MPC (2026-12-30T05:56:35.454_0000CT5n), not yet designated.'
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
  ra_deg: 149.915639
  dec_deg: 3.479069
  epoch_mjd: 59977.28189
identifiers:
- DSO0661 (MPC trkSub)
- C147 (Huang et al. DECam candidate list)
images:
  cutouts:
  - src: findings/assets/dso0661-scattered-tno-2023/2023-02-19.webp
    label: DECam N673 · 2023-02-19 · 8.7 arcsec wide
  - src: findings/assets/dso0661-scattered-tno-2023/2023-02-23.webp
    label: DECam i · 2023-02-23 · 8.7 arcsec wide
summary_rows:
- label: orbit
  value: a 56 to 60 au, e about 0.3, i 12.45°
  dim: 39.1 au from the Sun at its closest, out to 72 to 81 au; now 39.2 au
- label: size
  value: roughly 70-160 km
  dim: H_V about 8.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.4, i 23.2
  dim: median magnitudes in the archival images
- label: positions
  value: 24 single exposures on 11 nights, all sent to the MPC
  dim: 2023-02-02 to 2023-03-04 (30 days)
viewer_data:
  export_pill: DSO0661 · a 56 to 60 au, e about 0.3, i 12.45°
  el:
    a: 55.8242
    e: 0.29883
    i: 12.4463
    node: 190.142
    peri: 320.617
    M0: 359.48373
    n: 0.0023630369
    epoch: 2459998.5
  obs_jd:
  - 2459977.78189
  - 2459977.79605
  - 2459989.79434
  - 2459989.81277
  - 2459990.7436
  - 2459993.7985
  - 2459994.6538
  - 2459994.725
  - 2459995.62489
  - 2459996.70527
  - 2459998.61328
  - 2459998.61491
  - 2459998.62335
  - 2459998.63028
  - 2459998.63186
  - 2460001.75858
  - 2460001.77395
  - 2460001.77555
  - 2460001.79109
  - 2460004.6217
  - 2460004.64544
  - 2460004.64716
  - 2460004.6727
  - 2460007.64483
reproduce:
  command: null
  files:
  - path: findings/code/dso0661-scattered-tno-2023/dso0661_2023_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2020B-0201 (narrow band) and 2023A-716082 at CTIO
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
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The object is candidate C147 of Huang’s public DECam list, which does not mark it as reported to the MPC.
reported_to: MPC, submission 2026-12-30T05:56:35.454_0000CT5n by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 160 km across. It was closest to the Sun, 39.1 au, in about 2023 and moves out to 72 to 81 au, tilted 12.5°. One lap takes roughly 420 to 465 years. Our images cover only February and March 2023. Zesen Huang’s public list of DECam candidates has the same object as C147. With his positions the average distance is 60.0 au, without them 56 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in narrow-band DECam images of February 2023, in a search that used no list. The orbit then predicted it in images of a second programme, where the positions were measured. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-four exposures on 11 nights fit one orbit. Alone they give an average distance of 55.8 ± 1.8 au. With Huang’s positions it is 60.0 ± 0.2 au. Orbit: a 56 to 60 au, e about 0.3, i 12.45°. Brightness: r 23.4, i 23.2, which at this distance gives H_V about 8.1.

## Discussion
Eighteen of our 24 exposures are also used in Huang’s list, so the two sets are not independent there. That list does not mark C147 as reported to the MPC. Images from another year would fix the lap time. F. Liao uploaded the positions to the MPC (2026-12-30T05:56:35.454_0000CT5n); no designation yet. The orbit drawn in the viewer is fitted to our positions alone.

## Corrections
