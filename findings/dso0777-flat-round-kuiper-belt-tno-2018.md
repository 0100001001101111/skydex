---
id: dso0777-flat-round-kuiper-belt-tno-2018
name: DSO0777
short_description: 'Kuiper belt object on a very flat, nearly circular orbit: 40 to 47 au, tilt 1.4°, 286 years per lap'
claim: 'Candidate Kuiper belt object DSO0777: a 43.41 au, e 0.074, i 1.42°, H_V about 7.7 (roughly 90-190 km), measured in 16 single archival exposures on 6 nights, 2018-03-07 to 2018-04-13 (37 days). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T10:42:28.329_0000CTBp), not yet designated.'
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
  ra_deg: 180.993184
  dec_deg: -0.210818
  epoch_mjd: 58184.10556
identifiers:
- DSO0777 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0777-flat-round-kuiper-belt-tno-2018/2018-03-10.webp
    label: DECam z · 2018-03-10 · 10 arcsec wide
  - src: findings/assets/dso0777-flat-round-kuiper-belt-tno-2018/2018-04-12.webp
    label: DECam VR · 2018-04-12 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 43.41 au, e 0.074, i 1.42°
  dim: 40.2 to 46.6 au from the Sun, 286 years per lap, now 40.6 au
- label: size
  value: roughly 90-190 km
  dim: H_V about 7.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 23.6, z 22.9
  dim: median magnitudes in the archival images
- label: positions
  value: 16 single exposures on 6 nights, all sent to the MPC
  dim: 2018-03-07 to 2018-04-13 (37 days)
viewer_data:
  export_pill: DSO0777 · a 43.41 au, e 0.074, i 1.42°
  el:
    a: 43.412
    e: 0.074
    i: 1.417
    node: 172.66
    peri: 50.3
    M0: 323.17369
    n: 0.0034457946
    epoch: 2458187.5
  obs_jd:
  - 2458184.60556
  - 2458184.61787
  - 2458184.62169
  - 2458185.60529
  - 2458185.61288
  - 2458185.79278
  - 2458187.60235
  - 2458187.60616
  - 2458187.60997
  - 2458187.61377
  - 2458187.61758
  - 2458187.79084
  - 2458187.79465
  - 2458188.79262
  - 2458220.6341
  - 2458221.63109
reproduce:
  command: null
  files:
  - path: findings/code/dso0777-flat-round-kuiper-belt-tno-2018/dso0777_2018_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2018A-0371 and 2018A-0393 at CTIO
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
  result: No match.
reported_to: MPC, submission 2026-12-30T10:42:28.329_0000CTBp by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 190 km across, on a very flat and nearly circular orbit. It moves between 40.2 and 46.6 au from the Sun, tilted 1.4°, in about 286 years. Such orbits are typical of the so-called cold belt, whose objects are thought to have formed about where they are now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2018 March 7, 8 and 10 and followed to April 13. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Sixteen exposures on six nights are reported; alone they give an average distance of only 39 ± 9 au. The object also shows up in added images of 2014, 2015, 2017 and 2019, and one orbit fits all of them, with an average distance of 43.41 au. Orbit: a 43.41 au, e 0.074, i 1.42°. Brightness: VR 23.6, z 22.9, which at this distance gives H_V about 7.7.

## Discussion
The precise orbit rests on those added images, which were not sent to the MPC. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T10:42:28.329_0000CTBp); no designation yet. The orbit drawn in the viewer is the one from all years, simplified for display.

## Corrections
