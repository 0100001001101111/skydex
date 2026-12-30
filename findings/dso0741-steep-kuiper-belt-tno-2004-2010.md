---
id: dso0741-steep-kuiper-belt-tno-2004-2010
name: DSO0741
short_description: 'Small Kuiper belt object on a steep orbit: 37 to 46 au, tilt 25°, 271 years per lap, now at its farthest'
claim: 'Candidate high-inclination Kuiper belt object DSO0741: a 41.86 au, e 0.110, i 25.22°, H_V about 8.3 (roughly 70-150 km), measured in 30 single archival exposures on 12 nights, 2004-11-21 to 2010-02-15 (5.2 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:18:32.752_0000CT8o), not yet designated.'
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
  ra_deg: 150.240611
  dec_deg: 2.612801
  epoch_mjd: 53330.5997
identifiers:
- DSO0741 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0741-steep-kuiper-belt-tno-2004-2010/2004-12-10.webp
    label: CFHT i · 2004-12-10 · 7.2 arcsec wide
  - src: findings/assets/dso0741-steep-kuiper-belt-tno-2004-2010/2006-01-31.webp
    label: CFHT r · 2006-01-31 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 41.86 au, e 0.110, i 25.22°
  dim: 37.2 to 46.5 au from the Sun, 271 years per lap, now 46.5 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.1, r 24.5, i 24.4
  dim: median magnitudes in the archival images
- label: positions
  value: 30 single exposures on 12 nights, all sent to the MPC
  dim: 2004-11-21 to 2010-02-15 (5.2 years)
viewer_data:
  export_pill: DSO0741 · a 41.86 au, e 0.110, i 25.22°
  el:
    a: 41.8617
    e: 0.11047
    i: 25.2207
    node: 310.6202
    peri: 42.138
    M0: 154.50367
    n: 0.003638969
    epoch: 2453356.5
  obs_jd:
  - 2453331.0997
  - 2453331.13467
  - 2453350.06777
  - 2453350.08104
  - 2453350.08765
  - 2453350.09427
  - 2453350.10088
  - 2453350.11365
  - 2453353.08137
  - 2453356.08108
  - 2453376.08416
  - 2453376.08824
  - 2453376.09232
  - 2453376.09641
  - 2453386.04899
  - 2453386.06223
  - 2453386.08576
  - 2453386.08985
  - 2453390.94781
  - 2453766.90905
  - 2453766.93567
  - 2453766.94863
  - 2453766.95269
  - 2453766.96082
  - 2453766.96489
  - 2453769.86953
  - 2453772.95045
  - 2455240.85075
  - 2455242.85542
  - 2455242.85959
reproduce:
  command: null
  files:
  - path: findings/code/dso0741-steep-kuiper-belt-tno-2004-2010/cfhtls2004_dso0741_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime)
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
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T09:18:32.752_0000CT8o by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across, on a steep orbit. It moves between 37.2 and 46.5 au from the Sun, tilted 25°, in about 271 years. Of 3,105 known objects at Kuiper belt distances, 336 are tilted 25° or more. It is at its farthest point now, 46.5 au away, so it is as faint as it ever gets.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons. Kuiper belt distances means here an average distance of 39 to 48.5 au and a closest point beyond 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of January 2005 and followed from November 2004 to February 2006. The orbit then led to images of February 2010. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty exposures on 12 nights fit one orbit with a typical miss of 0.08 arcsec. The average distance is 41.861 ± 0.002 au around the centre of mass of the Solar System. Orbit: a 41.86 au, e 0.110, i 25.22°. Brightness: g 25.1, r 24.5, i 24.4, which at this distance gives H_V about 8.3.

## Discussion
The positions of 2010 fit less well than the others. The known object 2026 EZ178 was checked and is a different one. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:18:32.752_0000CT8o); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
