---
id: dso0110-tilted-tno-38-au-2014
name: DSO0110
short_description: Object beyond Neptune, 38 au from the Sun in 2014, tilt about 30°; seen on four nights, probably also in 2013
claim: 'Candidate trans-Neptunian object DSO0110: 38.4 au from the Sun in 2014, i 30.1° (with others’ positions of 2013), H_V about 8.0 (roughly 70-170 km), measured in 7 single archival exposures on 4 nights, 2014-03-01 to 2014-03-05 (4.1 days). No match to a designated object as of 2026-12-31. The unidentified MPC tracklets S000844 and K160441 (2013, reported by others) fit the same orbit. Positions submitted to the MPC (2026-12-31T10:02:16.762_0000CTVP), not yet designated.'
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
  ra_deg: 159.895801
  dec_deg: -4.812851
  epoch_mjd: 56717.25978
identifiers:
- DSO0110 (MPC trkSub)
- S000844, K160441 (MPC isolated tracklets, fit the orbit)
images:
  cutouts:
  - src: findings/assets/dso0110-tilted-tno-38-au-2014/2014-03-01.webp
    label: DECam g · 2014-03-01 · 10 arcsec wide
  - src: findings/assets/dso0110-tilted-tno-38-au-2014/2014-03-03.webp
    label: DECam g · 2014-03-03 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 38.4 au from the Sun in 2014, i 30.1° (with others’ positions of 2013)
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 70-170 km
  dim: H_V about 8.0; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.9
  dim: median magnitudes in the archival images
- label: positions
  value: 7 single exposures on 4 nights, all sent to the MPC
  dim: 2014-03-01 to 2014-03-05 (4.1 days)
viewer_data:
  export_pill: DSO0110 · 38.4 au from the Sun in 2014, i 30.1° (with others’ positions of 2013)
  el:
    a: 38.0462
    e: 0.01892
    i: 31.9282
    node: 183.1636
    peri: 164.919
    M0: 171.63444
    n: 0.0041998836
    epoch: 2456720.5
  obs_jd:
  - 2456717.75978
  - 2456719.63771
  - 2456719.72897
  - 2456720.6407
  - 2456721.54486
  - 2456721.64953
  - 2456721.83976
reproduce:
  command: null
  files:
  - path: findings/code/dso0110-tilted-tno-38-au-2014/candidate110_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2014A-0608 (HiTS) at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match to a designated object. The unidentified MPC tracklets S000844 (W84) and K160441 (807), two reports by others of the same three exposures of 2013-03-16, fit the same orbit.
reported_to: MPC, submission 2026-12-31T10:02:16.762_0000CTVP by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 70 to 170 km across. Our images of four nights in March 2014 alone allow 35 to 51 au. Others reported a one-night track of March 2013 that fits the same orbit. With it, the object was 38.4 au from the Sun in 2014, tilted 30°, with an average distance of about 43 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found by comparing DECam images of 2014 March 1 to 5. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Seven exposures on four nights fit one orbit with a typical miss of 0.12 arcsec. Together with the track of 2013 the average distance is 43.0 ± 2.8 au, e 0.21 ± 0.16 and the tilt 30.08°. Orbit: 38.4 au from the Sun in 2014, i 30.1° (with others’ positions of 2013). Brightness: g 23.9, which at this distance gives H_V about 8.0.

## Discussion
The track of 2013 was reported twice, as S000844 and K160441, from the same three images. The first report may be credited to its observers. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2026-12-31T10:02:16.762_0000CTVP); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
