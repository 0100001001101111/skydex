---
id: dso0615-scattered-tno-110-au-2017-2020
name: DSO0615
short_description: 'Object on a long oval orbit, now near its closest point: 38 to 110 au, tilt 4.3°, 636 years per lap'
claim: 'Candidate scattered trans-Neptunian object DSO0615: a 73.96 au, e 0.492, i 4.25°, H_V about 7.1 (roughly 110-250 km), measured in 11 single archival exposures on 5 nights, 2017-11-15 to 2020-11-12 (3.0 years). No match to a designated object as of 2026-12-30. Four unidentified MPC tracklets of November 2024, reported by others, are the same object. The MPC marks all 11 positions as near-duplicates. Positions submitted to the MPC (2026-12-30T05:27:20.059_0000CT5N), not yet designated.'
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
  ra_deg: 352.775716
  dec_deg: -1.77076
  epoch_mjd: 58072.05969
identifiers:
- DSO0615 (MPC trkSub)
- Jo011Nb, Jo061Le, Jo9y1Np, JoAA1Nl (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso0615-scattered-tno-110-au-2017-2020/2017-11-15.webp
    label: DECam r · 2017-11-15 · 10 arcsec wide
  - src: findings/assets/dso0615-scattered-tno-110-au-2017-2020/2020-11-12.webp
    label: DECam g · 2020-11-12 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 73.96 au, e 0.492, i 4.25°
  dim: 37.6 to 110 au from the Sun, 636 years per lap, now 38.3 au
- label: size
  value: roughly 110-250 km
  dim: H_V about 7.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.5, r 22.9, i 22.8, z 22.6
  dim: median magnitudes in the archival images
- label: positions
  value: 11 single exposures on 5 nights, all sent to the MPC
  dim: 2017-11-15 to 2020-11-12 (3.0 years)
viewer_data:
  export_pill: DSO0615 · a 73.96 au, e 0.492, i 4.25°
  el:
    a: 73.9559
    e: 0.49176
    i: 4.2534
    node: 190.6013
    peri: 199.145
    M0: 349.34575
    n: 0.0015496913
    epoch: 2458375.5
  obs_jd:
  - 2458072.55969
  - 2458072.56107
  - 2458072.56245
  - 2458375.79647
  - 2458375.79783
  - 2458375.79921
  - 2458392.72842
  - 2459164.60047
  - 2459164.60778
  - 2459165.55569
  - 2459165.56296
reproduce:
  command: null
  files:
  - path: findings/code/dso0615-scattered-tno-110-au-2017-2020/dso0615_2017_2020_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2020B-0909 and Dark Energy Survey programme 2012B-0001 at CTIO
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
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklets Jo011Nb, Jo061Le, Jo9y1Np and JoAA1Nl (W84, November 2024), reported by others, are the same object. The MPC marks all 11 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T05:27:20.059_0000CT5N by F. Liao; not yet designated
---

## Plain-language summary
An object probably 110 to 250 km across on a long oval orbit. It moves between 37.6 and 110 au from the Sun, tilted 4.3°, in about 636 years. It is 38 au away now and will be closest in 2037. Four unidentified tracks that others reported in November 2024 belong to it: our orbit passes through all four.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of November 2020. Four unidentified tracks of 2024 in the MPC’s files gave a better orbit, which led to Dark Energy Survey images of 2017 and 2018. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eleven exposures on five nights fit one orbit. Without the tracks of 2024 they predict them to 4.7 arcsec, within the expected error. The average distance is 73.96 ± 0.02 au around the centre of mass of the Solar System; the value sent to the MPC, 74.80 au, is measured from the Sun. Orbit: a 73.96 au, e 0.492, i 4.25°. Brightness: g 23.5, r 22.9, i 22.8, z 22.6, which at this distance gives H_V about 7.1.

## Discussion
The tracks Jo011Nb, Jo061Le, Jo9y1Np and JoAA1Nl are not ours and are not in our file. Their observers may have linked and reported the object already. The MPC marks all 11 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T05:27:20.059_0000CT5N); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
