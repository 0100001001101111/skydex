---
id: dso0584-tilted-plutino-2016-2017
name: DSO0584
short_description: 'Small plutino, in step with Neptune like Pluto: 29.5 to 49 au, tilt 21°, 245 years per lap'
claim: 'Candidate plutino DSO0584: a 39.18 au, e 0.247, i 21.01°, H_V 8.6 to 8.9 (roughly 50-130 km), measured in 6 single archival exposures on 3 nights, 2016-09-22 to 2017-10-26 (13 months). No match to a designated object as of 2026-12-30. The unidentified MPC tracklets H505978, H506068 and H505795 (2015, reported by others) are the same object. Positions submitted to the MPC (2026-12-30T09:47:56.120_0000CT9n), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-25'
viewer: solar-orbit
coords:
  ra_deg: 36.048608
  dec_deg: -5.205998
  epoch_mjd: 57653.19901
identifiers:
- DSO0584 (MPC trkSub)
- H505978, H506068, H505795 (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso0584-tilted-plutino-2016-2017/2017-10-14.webp
    label: DECam r · 2017-10-14 · 8.7 arcsec wide
  - src: findings/assets/dso0584-tilted-plutino-2016-2017/2017-10-26.webp
    label: DECam r · 2017-10-26 · 8.7 arcsec wide
summary_rows:
- label: orbit
  value: a 39.18 au, e 0.247, i 21.01°
  dim: 29.5 to 48.9 au from the Sun, 245 years per lap, now 37.6 au
- label: size
  value: roughly 50-130 km
  dim: H_V 8.6 to 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.2
  dim: median magnitudes in the archival images
- label: positions
  value: 6 single exposures on 3 nights, all sent to the MPC
  dim: 2016-09-22 to 2017-10-26 (13 months)
viewer_data:
  export_pill: DSO0584 · a 39.18 au, e 0.247, i 21.01°
  el:
    a: 39.176
    e: 0.2469
    i: 21.0145
    node: 153.03
    peri: 349.67
    M0: 279.8511
    n: 0.0040195176
    epoch: 2458046.5
  obs_jd:
  - 2457653.69901
  - 2457653.70397
  - 2458040.66365
  - 2458040.66861
  - 2458052.73852
  - 2458052.74348
reproduce:
  command: null
  files:
  - path: findings/code/dso0584-tilted-plutino-2016-2017/decam2016_dso0584_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam, Dark Energy Survey programme 2012B-0001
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
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklets H505978, H506068 and H505795 (T09, August 2015), reported by others, are the same object.
reported_to: MPC, submission 2026-12-30T09:47:56.120_0000CT9n by F. Liao; not yet designated
---

## Plain-language summary
A small plutino, probably 50 to 130 km across. Like Pluto, it goes around the Sun twice for every three laps of Neptune. It moves between 29.5 and 48.9 au, tilted 21°, in about 245 years. We followed its orbit for 30,000 years in a computer and it stayed in step with Neptune. Others reported it in August 2015 as three one-night tracks.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by adding the DECam images of each visit in October and November 2017 along slow motions. The orbit then led to images of September 2016. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
The six positions sent to the MPC and 69 fainter single-image positions, on 17 nights, fit one orbit with a typical miss of 0.16 arcsec. The average distance is 39.18 ± 0.03 au; the six alone give 38.5 ± 1.6 au. Orbit: a 39.18 au, e 0.247, i 21.01°. Brightness: r 24.2, which at this distance gives H_V 8.6 to 8.9.

## Discussion
The first report may be credited to the observers of H505978, H506068 and H505795, which fit this orbit to 0.3 arcsec. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:47:56.120_0000CT9n); no designation yet. The orbit drawn in the viewer is the one from all 75 positions, simplified for display.

## Corrections
