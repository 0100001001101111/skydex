---
id: dso0137-kuiper-belt-tno-50-au-2020
name: DSO0137
short_description: 'Kuiper belt object 50 au from the Sun: 41 to 54 au, tilt 12°, 329 years per lap; also listed as TNO-CAND-22'
claim: 'Candidate Kuiper belt object DSO0137: a 47.63 au, e 0.141, i 11.87° (with Lehmann’s positions), H_V 6.0 to 7.8 from our images alone (roughly 80-420 km), measured in 5 single archival exposures on 3 nights, 2020-02-26 to 2020-02-28 (2.0 days). No match to a designated object as of 2026-12-30. The same object as TNO-CAND-22, listed on Skydex by T. Lehmann. Positions submitted to the MPC (2026-12-30T04:21:47.257_0000CT4q), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-22'
viewer: solar-orbit
coords:
  ra_deg: 188.159396
  dec_deg: 0.60272
  epoch_mjd: 58905.36074
identifiers:
- DSO0137 (MPC trkSub)
- TNO-CAND-22 (Skydex entry decam-2025-four-distant-worlds)
images:
  cutouts:
  - src: findings/assets/dso0137-kuiper-belt-tno-50-au-2020/2020-02-26.webp
    label: DECam r · 2020-02-26 · 10 arcsec wide
  - src: findings/assets/dso0137-kuiper-belt-tno-50-au-2020/2020-02-28.webp
    label: DECam r · 2020-02-28 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 47.63 au, e 0.141, i 11.87° (with Lehmann’s positions)
  dim: 40.9 to 54.4 au from the Sun, 329 years per lap, now 50.2 au; our three days alone allow 46 to 67 au
- label: size
  value: roughly 80-420 km
  dim: H_V 6.0 to 7.8 from our images alone; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.2
  dim: median magnitudes in the archival images
- label: positions
  value: 5 single exposures on 3 nights, all sent to the MPC
  dim: 2020-02-26 to 2020-02-28 (2.0 days)
viewer_data:
  export_pill: DSO0137 · a 47.63 au, e 0.141, i 11.87° (with Lehmann’s positions)
  el:
    a: 47.6324
    e: 0.14104
    i: 11.8723
    node: 24.7307
    peri: 288.002
    M0: 252.88694
    n: 0.002998129
    epoch: 2460726.5
  obs_jd:
  - 2458905.86074
  - 2458906.70584
  - 2458906.75561
  - 2458907.81567
  - 2458907.86536
reproduce:
  command: null
  files:
  - path: findings/code/dso0137-kuiper-belt-tno-50-au-2020/ngc4636_dso0137_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2020A-0353 at CTIO (NOIRLab)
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
  - MPChecker
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. It is the same object as TNO-CAND-22 in the Skydex entry decam-2025-four-distant-worlds by T. Lehmann, listed there first and marked “not yet” reported to the MPC on 2026-12-30.
reported_to: MPC, submission 2026-12-30T04:21:47.257_0000CT4q by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object about 50 au from the Sun. Our file holds only three nights of 2020, which leave the orbit open. T. Lehmann lists the same object on Skydex as TNO-CAND-22, with images from 2014 to 2025. Both sets together show that it moves between 41 and 54 au, tilted 12°, in about 329 years. His entry did not mark it as reported to the MPC when we filed ours.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing public images of several nights with each other, removing everything that stays in place and linking what is left into tracks. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Five exposures on three nights fit one orbit. They lie within 0.1 arcsec of the path of TNO-CAND-22. Our five positions and Lehmann’s 14 fit one common orbit: a 47.63 au, e 0.141, i 11.87°, closest point 40.9 au. Orbit: a 47.63 au, e 0.141, i 11.87° (with Lehmann’s positions). Brightness: r 24.2, which at this distance gives H_V 6.0 to 7.8 from our images alone.

## Discussion
The long orbit rests on Lehmann’s positions of the other years, which are not in our file. Our own images only show an object 46 to 67 au from the Sun. F. Liao uploaded the positions to the MPC (2026-12-30T04:21:47.257_0000CT4q); no designation yet. The orbit drawn in the viewer uses our positions together with Lehmann’s.

## Corrections
