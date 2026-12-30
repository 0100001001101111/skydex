---
id: dso0996-tilted-tno-near-2-1-resonance-2015-2018
name: DSO0996
short_description: 'Object on an oval, tilted orbit: 38 to 58 au, tilt 20°, 333 years per lap, now 41.6 au away'
claim: 'Candidate high-inclination trans-Neptunian object DSO0996: a 48.05 au, e 0.217, i 20.38°, H_V about 7.8 (roughly 80-180 km), measured in 21 single archival exposures on 6 nights, 2015-01-24 to 2018-02-08 (3.0 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T08:41:36.138_0000CT8Q), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-30'
viewer: solar-orbit
coords:
  ra_deg: 145.650832
  dec_deg: -3.390494
  epoch_mjd: 57046.4131
identifiers:
- DSO0996 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0996-tilted-tno-near-2-1-resonance-2015-2018/2015-01-24.webp
    label: CFHT r · 2015-01-24 · 7.2 arcsec wide
  - src: findings/assets/dso0996-tilted-tno-near-2-1-resonance-2015-2018/2015-01-26.webp
    label: CFHT r · 2015-01-26 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 48.05 au, e 0.217, i 20.38°
  dim: 37.6 to 58.5 au from the Sun, 333 years per lap, now 41.6 au
- label: size
  value: roughly 80-180 km
  dim: H_V about 7.8; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.1, r 23.5
  dim: median magnitudes in the archival images
- label: positions
  value: 21 single exposures on 6 nights, all sent to the MPC
  dim: 2015-01-24 to 2018-02-08 (3.0 years)
viewer_data:
  export_pill: DSO0996 · a 48.05 au, e 0.217, i 20.38°
  el:
    a: 48.0477
    e: 0.21719
    i: 20.3829
    node: 198.081
    peri: 263.741
    M0: 29.18539
    n: 0.0029593442
    epoch: 2457046.5
  obs_jd:
  - 2457046.9131
  - 2457046.9178
  - 2457046.9224
  - 2457046.93163
  - 2457046.93624
  - 2457046.9464
  - 2457046.951
  - 2457046.96021
  - 2457046.96487
  - 2457046.96946
  - 2457048.93014
  - 2457048.93476
  - 2457048.93937
  - 2457048.94398
  - 2457048.97741
  - 2457048.98209
  - 2457072.6929
  - 2457072.76163
  - 2457095.65967
  - 2457403.76859
  - 2458157.82615
reproduce:
  command: null
  files:
  - path: findings/code/dso0996-tilted-tno-near-2-1-resonance-2015-2018/dso0996_2015_2018_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime; DECam survey programmes at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), DECam (W84)
  release: CADC archive; NOIRLab Astro Data Archive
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
  result: No match.
reported_to: MPC, submission 2026-12-30T08:41:36.138_0000CT8Q by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 80 to 180 km across. It moves between 37.6 and 58.5 au from the Sun, tilted 20°, in about 333 years. It was closest in 1988 and is 41.6 au away now, moving outward. Its lap is close to twice Neptune’s, so it may be locked in the 2:1 resonance. We have not tested that.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2015 January 24 and 26. An automatic search of survey images then found it on four nights from February 2015 to February 2018. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Sixteen CFHT and five DECam exposures on six nights fit one orbit with a typical miss of 0.07 arcsec. The average distance is 48.05 ± 0.01 au around the centre of mass of the Solar System. As a test, seven more survey images were added along the orbit: they show the object at 9.9 times the noise. Orbit: a 48.05 au, e 0.217, i 20.38°. Brightness: g 24.1, r 23.5, which at this distance gives H_V about 7.8.

## Discussion
The five DECam positions are weak, 5 to 6 times the noise. They stand because one orbit fits them all. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:41:36.138_0000CT8Q); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
