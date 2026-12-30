---
id: dso0259-nearly-round-orbit-tno-2005-2019
name: DSO0259
short_description: 'Kuiper belt object on a flat, almost perfectly round orbit: 42.6 to 43.4 au, tilt 4.3°, 281 years per lap'
claim: 'Candidate cold classical Kuiper belt object candidate DSO0259: a 42.96 au, e 0.009, i 4.33°, H_V about 7.7 (roughly 90-190 km), measured in 22 single archival exposures on 10 nights, 2005-05-08 to 2019-05-15 (14.0 years). No match to a designated object as of 2026-12-30. The MPC marks the 16 DECam positions as near-duplicates. Positions submitted to the MPC (2026-12-30T07:23:51.142_0000CT7d), not yet designated.'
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
  ra_deg: 225.662649
  dec_deg: -16.393931
  epoch_mjd: 53498.41767
identifiers:
- DSO0259 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0259-nearly-round-orbit-tno-2005-2019/2005-05-10.webp
    label: CFHT r · 2005-05-10 · 10 arcsec wide
  - src: findings/assets/dso0259-nearly-round-orbit-tno-2005-2019/2014-05-09.webp
    label: DECam i · 2014-05-09 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 42.96 au, e 0.009, i 4.33°
  dim: 42.6 to 43.4 au from the Sun, 281 years per lap, now 42.6 au
- label: size
  value: roughly 90-190 km
  dim: H_V about 7.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.3, VR 23.5, i 22.9
  dim: median magnitudes in the archival images
- label: positions
  value: 22 single exposures on 10 nights, all sent to the MPC
  dim: 2005-05-08 to 2019-05-15 (14.0 years)
viewer_data:
  export_pill: DSO0259 · a 42.96 au, e 0.009, i 4.33°
  el:
    a: 42.9614
    e: 0.00931
    i: 4.334
    node: 58.2765
    peri: 215.522
    M0: 316.19881
    n: 0.0035001514
    epoch: 2453889.5
  obs_jd:
  - 2453498.91767
  - 2453498.94961
  - 2453500.97433
  - 2453889.90913
  - 2453889.92562
  - 2453916.81304
  - 2456786.6269
  - 2456786.63037
  - 2456786.63152
  - 2456786.63527
  - 2457194.67954
  - 2457194.71405
  - 2457194.74853
  - 2457197.58808
  - 2457197.62257
  - 2457453.88677
  - 2457453.88885
  - 2457874.66716
  - 2458618.77691
  - 2458618.78655
  - 2458618.81092
  - 2458618.81264
reproduce:
  command: null
  files:
  - path: findings/code/dso0259-nearly-round-orbit-tno-2005-2019/dso0259_2005_2019_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0035, 2015A-0610, 2016A-0189, 2017A-0389 and 2019A-0060 at CTIO; CFHT Legacy Survey (CFHT MegaPrime)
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
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match. The MPC marks the 16 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T07:23:51.142_0000CT7d by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 190 km across, on an orbit that is flat and almost perfectly round. Its distance from the Sun changes only between 42.6 and 43.4 au in a lap of about 281 years, tilted 4.3°. Orbits like this are typical of the “cold classical” group, which has changed little since the Solar System formed. Images from 2005 to 2019 fix the average distance to 0.002 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of June 2015 and followed to 2014, 2016, 2017 and 2019. The orbit then led to CFHT images of 2005 and 2006. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Sixteen DECam and six CFHT exposures on ten nights fit one orbit. The CFHT places were predicted to 1.3 arcsec, and the object is within 0.2 arcsec of them. The average distance is 42.96 au around the centre of mass of the Solar System; the value sent to the MPC, 43.05 au, is measured from the Sun. Orbit: a 42.96 au, e 0.009, i 4.33°. Brightness: r 23.3, VR 23.5, i 22.9, which at this distance gives H_V about 7.7.

## Discussion
The size is an estimate from brightness alone. The MPC marks the 16 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T07:23:51.142_0000CT7d); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
