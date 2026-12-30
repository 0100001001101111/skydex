---
id: dso0420-neptune-crossing-tno-2013-2019
name: DSO0420
short_description: 'Small object that crosses Neptune’s distance: 27 to 68 au, tilt 21°, 324 years per lap, now 27.8 au away'
claim: 'Candidate Neptune-crossing trans-Neptunian object DSO0420: a 47.19 au, e 0.436, i 21.24°, H_V about 8.8 (roughly 50-120 km), measured in 30 single archival exposures on 9 nights, 2013-05-11 to 2019-08-22 (6.3 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet F4e61Ih (2013, reported by others) is probably the same object. The MPC marks the 7 CFHT positions as near-duplicates. Positions submitted to the MPC (2026-12-30T06:29:18.159_0000CT6E), not yet designated.'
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
  ra_deg: 249.717999
  dec_deg: 0.11303
  epoch_mjd: 56423.29611
identifiers:
- DSO0420 (MPC trkSub)
- F4e61Ih (MPC isolated tracklet, probable)
images:
  cutouts:
  - src: findings/assets/dso0420-neptune-crossing-tno-2013-2019/2015-06-14.webp
    label: DECam r · 2015-06-14 · 10 arcsec wide
  - src: findings/assets/dso0420-neptune-crossing-tno-2013-2019/2015-06-16.webp
    label: DECam r · 2015-06-16 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 47.19 au, e 0.436, i 21.24°
  dim: 26.6 to 67.8 au from the Sun, 324 years per lap, now 27.8 au
- label: size
  value: roughly 50-120 km
  dim: H_V about 8.8; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.3, r 22.8, i 22.5
  dim: median magnitudes in the archival images
- label: positions
  value: 30 single exposures on 9 nights, all sent to the MPC
  dim: 2013-05-11 to 2019-08-22 (6.3 years)
viewer_data:
  export_pill: DSO0420 · a 47.19 au, e 0.436, i 21.24°
  el:
    a: 47.1903
    e: 0.43653
    i: 21.2431
    node: 156.7519
    peri: 101.411
    M0: 2.82923
    n: 0.003040364
    epoch: 2458617.5
  obs_jd:
  - 2456423.79611
  - 2456423.79909
  - 2456845.50522
  - 2456845.50688
  - 2456845.50896
  - 2456845.51403
  - 2457187.74883
  - 2457187.75228
  - 2457187.75573
  - 2457187.75919
  - 2457187.76264
  - 2457187.76609
  - 2457189.75646
  - 2457189.75992
  - 2457189.76336
  - 2457189.76681
  - 2457189.77025
  - 2457189.77369
  - 2457566.98588
  - 2457566.98908
  - 2457566.99017
  - 2457566.99228
  - 2457932.87559
  - 2457932.87681
  - 2457932.87803
  - 2458221.89136
  - 2458221.90104
  - 2458617.86218
  - 2458617.86502
  - 2458717.56358
reproduce:
  command: null
  files:
  - path: findings/code/dso0420-neptune-crossing-tno-2013-2019/dso0420_2013_2019_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes at CTIO; CFHT MegaPrime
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
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklet F4e61Ih (W84, June 2013), reported by others, is probably the same object. The MPC marks the 7 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T06:29:18.159_0000CT6E by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 50 to 120 km across, whose orbit crosses Neptune’s distance from the Sun. It moves between 26.6 and 67.8 au, tilted 21°, in about 324 years. Only 63 known objects average more than 40 au and come this close to Neptune’s orbit from inside, with a closest point of 24 to 30 au. Eighteen of them are tilted more than 20°. It was closest in 2016 and is 27.8 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2015 June 14 and 16. Its possible orbits then led to images of 2013, 2014 and later years. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-three DECam and seven CFHT exposures on nine nights fit one orbit with a typical miss of 0.07 arcsec. The average distance is 47.19 au around the centre of mass of the Solar System; the value sent to the MPC, 47.31 au, is measured from the Sun. Orbit: a 47.19 au, e 0.436, i 21.24°. Brightness: g 23.3, r 22.8, i 22.5, which at this distance gives H_V about 8.8.

## Discussion
The unidentified track F4e61Ih of June 2013, reported by others, fits the same orbit and is probably the same object. The size is an estimate from brightness alone. The MPC marks the 7 CFHT positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T06:29:18.159_0000CT6E); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
