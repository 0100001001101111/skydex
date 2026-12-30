---
id: dso0711-tilted-tno-35-au-2007
name: DSO0711
short_description: 'Small object beyond Neptune: about 34 to 47 au, tilt 17°, about 257 years per lap; seen for 28 days'
claim: 'Candidate trans-Neptunian object DSO0711: a 40.4 au, e 0.16, i 16.7°, H_V about 9.0 (roughly 50-110 km), measured in 18 single archival exposures on 4 nights, 2007-08-08 to 2007-09-05 (28 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:25:24.401_0000CTAk), not yet designated.'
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
  ra_deg: 334.105909
  dec_deg: -17.282801
  epoch_mjd: 54320.40893
identifiers:
- DSO0711 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0711-tilted-tno-35-au-2007/2007-08-08.webp
    label: CFHT r · 2007-08-08 · 7.2 arcsec wide
  - src: findings/assets/dso0711-tilted-tno-35-au-2007/2007-09-05.webp
    label: CFHT r · 2007-09-05 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 40.4 au, e 0.16, i 16.7°
  dim: about 34 to 47 au from the Sun, about 257 years per lap; 34.9 au in 2007
- label: size
  value: roughly 50-110 km
  dim: H_V about 9.0; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.1
  dim: median magnitudes in the archival images
- label: positions
  value: 18 single exposures on 4 nights, all sent to the MPC
  dim: 2007-08-08 to 2007-09-05 (28 days)
viewer_data:
  export_pill: DSO0711 · a 40.4 au, e 0.16, i 16.7°
  el:
    a: 40.2346
    e: 0.15005
    i: 16.7596
    node: 349.6127
    peri: 12.043
    M0: 335.47744
    n: 0.0038619299
    epoch: 2454329.5
  obs_jd:
  - 2454320.90893
  - 2454320.91435
  - 2454320.92523
  - 2454320.93065
  - 2454320.93812
  - 2454320.94358
  - 2454326.85509
  - 2454326.87678
  - 2454326.8822
  - 2454331.85281
  - 2454331.85823
  - 2454331.86364
  - 2454331.86911
  - 2454331.87995
  - 2454348.82094
  - 2454348.83178
  - 2454348.83722
  - 2454348.84264
reproduce:
  command: null
  files:
  - path: findings/code/dso0711-tilted-tno-35-au-2007/cfhtls2007_dso0711_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime)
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
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T10:25:24.401_0000CTAk by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 50 to 110 km across. It moves between about 34 and 47 au from the Sun, tilted 17°, in about 257 years. In 2007 it was 34.9 au away, close to its nearest point, which is why a body this small shows up in these images. They cover only 28 days, so the numbers are still rough.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of August and September 2007. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eighteen exposures on four nights fit one orbit with a typical miss of 0.08 arcsec. The average distance is 40.4 ± 1.0 au. Orbit: a 40.4 au, e 0.16, i 16.7°. Brightness: r 24.1, which at this distance gives H_V about 9.0.

## Discussion
The three positions of August 14 are faint, 4 to 5 times the noise. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-30T10:25:24.401_0000CTAk); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
