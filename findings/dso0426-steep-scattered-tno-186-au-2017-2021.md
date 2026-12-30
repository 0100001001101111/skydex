---
id: dso0426-steep-scattered-tno-186-au-2017-2021
name: DSO0426
short_description: 'Small object on a long, steep orbit: 30 to 186 au, tilt 36°, about 1,120 years per lap, now 31.9 au away'
claim: 'Candidate high-inclination scattered disc object DSO0426: a 107.7 au, e 0.724, i 36.49°, H_V about 9.3 (roughly 40-90 km), measured in 19 single archival exposures on 8 nights, 2017-09-07 to 2021-08-30 (4.0 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T08:19:55.839_0000CT8D), not yet designated.'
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
  ra_deg: 308.172957
  dec_deg: -57.455809
  epoch_mjd: 58003.99402
identifiers:
- DSO0426 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0426-steep-scattered-tno-186-au-2017-2021/2021-07-19.webp
    label: DECam i · 2021-07-19 · 10 arcsec wide
  - src: findings/assets/dso0426-steep-scattered-tno-186-au-2017-2021/2021-07-21.webp
    label: DECam g · 2021-07-21 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 107.7 au, e 0.724, i 36.49°
  dim: 29.8 to 186 au from the Sun, about 1,120 years per lap, now 31.9 au
- label: size
  value: roughly 40-90 km
  dim: H_V about 9.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.6, r 23.6, i 23.3
  dim: median magnitudes in the archival images
- label: positions
  value: 19 single exposures on 8 nights, all sent to the MPC
  dim: 2017-09-07 to 2021-08-30 (4.0 years)
viewer_data:
  export_pill: DSO0426 · a 107.7 au, e 0.724, i 36.49°
  el:
    a: 107.7175
    e: 0.7236
    i: 36.4907
    node: 26.5619
    peri: 262.754
    M0: 2.04717
    n: 0.0008816058
    epoch: 2459414.5
  obs_jd:
  - 2458004.49402
  - 2458022.52962
  - 2458430.53368
  - 2458430.55733
  - 2458431.53749
  - 2459366.77505
  - 2459366.77886
  - 2459366.78267
  - 2459414.69417
  - 2459414.69808
  - 2459414.70191
  - 2459414.70952
  - 2459414.71334
  - 2459416.91024
  - 2459416.91404
  - 2459416.91784
  - 2459416.92164
  - 2459416.92544
  - 2459456.72207
reproduce:
  command: null
  files:
  - path: findings/code/dso0426-steep-scattered-tno-186-au-2017-2021/dso0426_2017_2021_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes at CTIO, among them Dark Energy Survey programme 2012B-0001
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
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T08:19:55.839_0000CT8D by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 40 to 90 km across, on a long and steep orbit. It moves between 29.8 and 186 au from the Sun, tilted 36°, in about 1,120 years. Of 204 known objects that average more than 100 au, 42 are tilted more than 35°, and none of those has its closest point between 25 and 32 au. This one was closest in 2015 and is 31.9 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found twice, in DECam images of 2021 June 1 and 2021 July 19. Dark Energy Survey images of 2017 and 2018 were then added along the orbits that 2021 allows, and the object was measured in five of them. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nineteen exposures on eight nights fit one orbit with a typical miss of 0.11 arcsec. The average distance is 107.72 ± 0.02 au around the centre of mass of the Solar System; the value sent to the MPC, 111.57 au, is measured from the Sun. Orbit: a 107.7 au, e 0.724, i 36.49°. Brightness: g 24.6, r 23.6, i 23.3, which at this distance gives H_V about 9.3.

## Discussion
The five positions of 2017 and 2018 are faint, 4 to 6 times the noise. Alone they would not count; they stand because one orbit fits them all. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:19:55.839_0000CT8D); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
