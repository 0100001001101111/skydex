---
id: dso0199-kuiper-belt-tno-2013-2014
name: DSO0199
short_description: 'Kuiper belt object near the inner end of its orbit: 40 to 52 au, tilt 8.0°, about 313 years per lap'
claim: 'Candidate Kuiper belt object DSO0199: a 46.17 au, e 0.134, i 7.99°, H_V about 7.7 (roughly 90-190 km), measured in 9 single archival exposures on 6 nights, 2013-10-06 to 2014-10-21 (12 months). No match to a designated object as of 2026-12-30. The unidentified MPC tracklets H441787 (2015) and H365857 (2019), reported by others, appear to be the same object. Positions submitted to the MPC (2026-12-30T07:11:34.104_0000CT7Z), not yet designated.'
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
  ra_deg: 17.266258
  dec_deg: 0.218172
  epoch_mjd: 56571.08338
identifiers:
- DSO0199 (MPC trkSub)
- H441787, H365857 (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso0199-kuiper-belt-tno-2013-2014/2013-10-07.webp
    label: DECam r · 2013-10-07 · 10 arcsec wide
  - src: findings/assets/dso0199-kuiper-belt-tno-2013-2014/2013-11-05.webp
    label: DECam r · 2013-11-05 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 46.17 au, e 0.134, i 7.99°
  dim: 40.0 to 52.4 au from the Sun, 313 years per lap, now 40.3 au
- label: size
  value: roughly 90-190 km
  dim: H_V about 7.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.1, r 23.7, i 23.3
  dim: median magnitudes in the archival images
- label: positions
  value: 9 single exposures on 6 nights, all sent to the MPC
  dim: 2013-10-06 to 2014-10-21 (12 months)
viewer_data:
  export_pill: DSO0199 · a 46.17 au, e 0.134, i 7.99°
  el:
    a: 46.1718
    e: 0.13448
    i: 7.9881
    node: 69.2219
    peri: 346.902
    M0: 328.80327
    n: 0.003141511
    epoch: 2456572.5
  obs_jd:
  - 2456571.58338
  - 2456572.57181
  - 2456572.58418
  - 2456572.58684
  - 2456601.54602
  - 2456601.58436
  - 2456619.63114
  - 2456932.78628
  - 2456951.7574
reproduce:
  command: null
  files:
  - path: findings/code/dso0199-kuiper-belt-tno-2013-2014/decam2013_2014_dso0199_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2013B-0438 (SHELA), 2013B-0453 and 2012B-0001 (Dark Energy Survey) at CTIO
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
  result: No match to a designated object. The unidentified MPC tracklets H441787 (2015-10-10) and H365857 (2019-11-28), both T09 and reported by others, appear to be the same object.
reported_to: MPC, submission 2026-12-30T07:11:34.104_0000CT7Z by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 190 km across. It moves between 40 and 52 au from the Sun, tilted 8.0°, in about 313 years. It is 40.3 au away now and will be closest around 2041. Two one-night tracks that others reported in 2015 and 2019 appear to be the same object. With them the average distance is 46.13 au, without them 46.17 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of October 2013, and then in images of November 2013 and October 2014. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nine exposures on six nights over one year fit one orbit. The average distance from them alone is 46.17 ± 0.08 au around the centre of mass of the Solar System. The unidentified tracks H441787 and H365857 fit the same orbit. Orbit: a 46.17 au, e 0.134, i 7.99°. Brightness: g 24.1, r 23.7, i 23.3, which at this distance gives H_V about 7.7.

## Discussion
The positions of the two tracks are not in our file. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:11:34.104_0000CT7Z); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
