---
id: dso0764-extreme-orbit-r1400-d031-2014
name: DSO0764
short_description: '2014 images of an object that never comes inside 43 au: average 239 au, tilt 24°; first listed as R1400-D031'
claim: 'Candidate extreme trans-Neptunian object DSO0764: a 239 au, e 0.818, i 23.9° (orbit of R1400-D031), H_V 6.8 to 8.5 from our images alone (roughly 60-290 km), measured in 5 single archival exposures on 3 nights, 2014-09-18 to 2014-09-22 (4.1 days). No match to a designated object as of 2026-12-30. The same object as R1400-D031, listed first on Skydex by L. Billings and J. Guillochon. The MPC marks all 5 positions as near-duplicates. Positions submitted to the MPC (2026-12-30T05:33:59.642_0000CT5R), not yet designated.'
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
  ra_deg: 20.74961
  dec_deg: -16.767406
  epoch_mjd: 56918.33582
identifiers:
- DSO0764 (MPC trkSub)
- R1400-D031 (Skydex entry four-distant-worlds-roman-1400-orbits)
images:
  cutouts:
  - src: findings/assets/dso0764-extreme-orbit-r1400-d031-2014/2014-09-21.webp
    label: DECam VR · 2014-09-21 · 10 arcsec wide
  - src: findings/assets/dso0764-extreme-orbit-r1400-d031-2014/2014-09-22.webp
    label: DECam VR · 2014-09-22 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 239 au, e 0.818, i 23.9° (orbit of R1400-D031)
  dim: 43.4 to about 435 au from the Sun, about 3,700 years per lap; our four days alone allow 43 to 65 au
- label: size
  value: roughly 60-290 km
  dim: H_V 6.8 to 8.5 from our images alone; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.5
  dim: median magnitudes in the archival images
- label: positions
  value: 5 single exposures on 3 nights, all sent to the MPC
  dim: 2014-09-18 to 2014-09-22 (4.1 days)
viewer_data:
  export_pill: DSO0764 · a 239 au, e 0.818, i 23.9° (orbit of R1400-D031)
  el:
    a: 238.9646
    e: 0.81831
    i: 23.9425
    node: 85.3565
    peri: 296.784
    M0: 0.52883
    n: 0.0002668109
    epoch: 2461398.8
  obs_jd:
  - 2456918.83582
  - 2456918.8815
  - 2456921.8069
  - 2456922.81828
  - 2456922.89682
reproduce:
  command: null
  files:
  - path: findings/code/dso0764-extreme-orbit-r1400-d031-2014/decam2014_dso0764_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2014B-0303 at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: L. Billings and J. Guillochon (R1400-D031, orbit); independently in images of 2014, F. Liao, with Claude (Anthropic)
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
  result: No match to a designated object. It is the same object as R1400-D031 in the Skydex entry four-distant-worlds-roman-1400-orbits, listed there first. The MPC marks all 5 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T05:33:59.642_0000CT5R by F. Liao; not yet designated
---

## Plain-language summary
Images of September 2014 of a very distant object. L. Billings and J. Guillochon list it on Skydex as R1400-D031, with an orbit from 12 years of images: 43.4 to about 435 au from the Sun, tilted 24°, about 3,700 years per lap. Their list came first, and the size of the orbit is theirs. We found the object on our own in images taken two months before their first one, and sent those positions to the MPC.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects that stay beyond 40 au and travel hundreds of au out are used to test whether an unseen planet shapes their orbits. Earlier images make each orbit more certain.

## Methods
The object was found by comparing public images of several nights with each other, removing everything that stays in place and linking what is left into tracks. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Five exposures on three nights fit one orbit. They lie within 0.2 arcsec of the path of R1400-D031, which was worked out without them. A second reading of the raw images confirms the three positions of September 21 and 22. Of the two of September 18, one is weak and the other could not be confirmed. Orbit: a 239 au, e 0.818, i 23.9° (orbit of R1400-D031). Brightness: VR 24.5, which at this distance gives H_V 6.8 to 8.5 from our images alone.

## Discussion
Our four days alone only show an object 43 to 65 au from the Sun. When we filed, the list on Skydex marked R1400-D031 as not yet reported to the MPC. The MPC marks all 5 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T05:33:59.642_0000CT5R); no designation yet. The orbit drawn in the viewer is the published orbit of R1400-D031, not a fit to our positions.

## Corrections
