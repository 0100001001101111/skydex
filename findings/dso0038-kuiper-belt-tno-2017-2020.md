---
id: dso0038-kuiper-belt-tno-2017-2020
name: DSO0038
short_description: 'Small Kuiper belt object: about 33 to 52 au, tilt 6.8°, 277 years per lap, now 34.5 au away'
claim: 'Candidate Kuiper belt object DSO0038: a 42.5 au, e about 0.22, i 6.78°, H_V about 9.1 (roughly 40-100 km), measured in 17 single archival exposures on 8 nights, 2017-03-23 to 2020-01-26 (2.8 years). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T08:12:36.848_0000CT89), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-18'
viewer: solar-orbit
coords:
  ra_deg: 155.053201
  dec_deg: 5.513723
  epoch_mjd: 57835.1227
identifiers:
- DSO0038 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0038-kuiper-belt-tno-2017-2020/2017-03-23.webp
    label: DECam VR · 2017-03-23 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 42.5 au, e about 0.22, i 6.78°
  dim: about 33 to 52 au from the Sun, about 277 years per lap, now 34.5 au
- label: size
  value: roughly 40-100 km
  dim: H_V about 9.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.0, r 24.1, VR 24.7, i 23.4, z 23.2
  dim: median magnitudes in the archival images
- label: positions
  value: 17 single exposures on 8 nights, all sent to the MPC
  dim: 2017-03-23 to 2020-01-26 (2.8 years)
viewer_data:
  export_pill: DSO0038 · a 42.5 au, e about 0.22, i 6.78°
  el:
    a: 42.5082
    e: 0.21789
    i: 6.7805
    node: 196.0092
    peri: 301.056
    M0: 15.21251
    n: 0.0035562674
    epoch: 2458852.5
  obs_jd:
  - 2457835.6227
  - 2457835.62997
  - 2457835.68228
  - 2457835.68955
  - 2458849.16557
  - 2458850.00229
  - 2458851.055
  - 2458851.06767
  - 2458851.96461
  - 2458851.97716
  - 2458852.00023
  - 2458852.01911
  - 2458868.94726
  - 2458868.94949
  - 2458870.95454
  - 2458870.95738
  - 2458874.87607
reproduce:
  command: null
  files:
  - path: findings/code/dso0038-kuiper-belt-tno-2017-2020/dso0038_2017_2020_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; public Subaru archives; Gaia DR3
credit:
  observed_by: Subaru Hyper Suprime-Cam; DECam programme 2017A-0367 at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84), Subaru (T09)
  release: NOIRLab Astro Data Archive; public Subaru archives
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
reported_to: MPC, submission 2026-12-30T08:12:36.848_0000CT89 by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 40 to 100 km across. It moves between about 33 and 52 au from the Sun, tilted 6.8°, in about 277 years. It was closest around 2008 and is 34.5 au away now, which is why a body this small can be seen at all. Images from 2017 to 2020 fix the average distance to about 0.1 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in Subaru images of December 2019 and January 2020. A search along its possible orbits then led to four DECam images of 2017 March 23. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirteen Subaru and four DECam exposures on eight nights fit one orbit with a typical miss of 0.05 arcsec. The average distance is 42.5 ± 0.1 au around the centre of mass of the Solar System. Orbit: a 42.5 au, e about 0.22, i 6.78°. Brightness: g 25.0, r 24.1, VR 24.7, i 23.4, z 23.2, which at this distance gives H_V about 9.1.

## Discussion
The link to 2017 rests on one night, with four images. Three VST images of January 2019 show the object faintly where the orbit puts it; they are not reported. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T08:12:36.848_0000CT89); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
