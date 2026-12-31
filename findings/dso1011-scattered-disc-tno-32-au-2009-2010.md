---
id: dso1011-scattered-disc-tno-32-au-2009-2010
name: DSO1011
short_description: Small object on a long, oval orbit, 32 au from the Sun in late 2009, tilt 12°; seen for 30 days, orbit roughly known
claim: 'Candidate scattered disc object DSO1011: a 53 to 81 au, i 11.6°, H_V about 8.4 (roughly 60-140 km), measured in 48 single archival exposures on 6 nights, 2009-12-13 to 2010-01-12 (30 days). No match to a designated object as of 2026-12-31. The MPC marks all 48 positions as near-duplicates. Positions submitted to the MPC (2026-12-31T09:56:10.633_0000CTV9), not yet designated.'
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
  ra_deg: 29.813386
  dec_deg: 16.902836
  epoch_mjd: 55178.27017
identifiers:
- DSO1011 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1011-scattered-disc-tno-32-au-2009-2010/2009-12-13.webp
    label: CFHT r · 2009-12-13 · 7.2 arcsec wide
  - src: findings/assets/dso1011-scattered-disc-tno-32-au-2009-2010/2010-01-08.webp
    label: CFHT r · 2010-01-08 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 53 to 81 au, i 11.6°
  dim: 32.0 au from the Sun in December 2009; closest point 28 to 31 au, e about 0.5
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.1, z 22.5
  dim: median magnitudes in the archival images
- label: positions
  value: 48 single exposures on 6 nights, all sent to the MPC
  dim: 2009-12-13 to 2010-01-12 (30 days)
viewer_data:
  export_pill: DSO1011 · a 53 to 81 au, i 11.6°
  el:
    a: 60.2579
    e: 0.51263
    i: 11.6363
    node: 236.6372
    peri: 198.731
    M0: 348.0727
    n: 0.0021070888
    epoch: 2455204.5
  obs_jd:
  - 2455178.77017
  - 2455178.77281
  - 2455178.77548
  - 2455178.77814
  - 2455178.78079
  - 2455179.72324
  - 2455179.72588
  - 2455179.72853
  - 2455179.73118
  - 2455179.7339
  - 2455184.72931
  - 2455184.73334
  - 2455184.73738
  - 2455184.74142
  - 2455184.74545
  - 2455184.74951
  - 2455184.75354
  - 2455184.75758
  - 2455184.76251
  - 2455184.76655
  - 2455204.72963
  - 2455204.73882
  - 2455204.74481
  - 2455204.75017
  - 2455204.75455
  - 2455204.75955
  - 2455204.76426
  - 2455204.76896
  - 2455204.77309
  - 2455204.77722
  - 2455204.78125
  - 2455204.78541
  - 2455205.70529
  - 2455205.70985
  - 2455205.71388
  - 2455205.71798
  - 2455205.72204
  - 2455208.75069
  - 2455208.75472
  - 2455208.7588
  - 2455208.7669
  - 2455208.77093
  - 2455208.77499
  - 2455208.77902
  - 2455208.7831
  - 2455208.78713
  - 2455208.79117
  - 2455208.79523
reproduce:
  command: null
  files:
  - path: findings/code/dso1011-scattered-disc-tno-32-au-2009-2010/cfht2009_2010_dso1011_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programme 09BT04)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match. The MPC marks all 48 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-31T09:56:10.633_0000CTV9 by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 60 to 140 km across, on a long, oval orbit. It was 32.0 au from the Sun in December 2009, tilted 12°. Its average distance is 53 to 81 au and its closest point 28 to 31 au, close to Neptune’s distance. Our images cover 30 days, so these numbers are still rough.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of the field of the gamma-ray burst GRB 091208B from December 2009 and January 2010. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Forty-eight exposures on six nights fit one orbit with a typical miss of 0.03 arcsec. All positions together give an average distance of about 58 au (53 to 71); the r-band images alone give 81 au. Orbit: a 53 to 81 au, i 11.6°. Brightness: r 23.1, z 22.5, which at this distance gives H_V about 8.4.

## Discussion
The object is bright enough to be seen again in later images. Images from another year would settle the orbit. The MPC marks all 48 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-31T09:56:10.633_0000CTV9); no designation yet. The orbit drawn in the viewer is a simplified fit to the reported positions; the true one can differ within the errors given here.

## Corrections
