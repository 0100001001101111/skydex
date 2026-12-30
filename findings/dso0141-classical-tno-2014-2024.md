---
id: dso0141-classical-tno-2014-2024
name: DSO0141
short_description: 'Kuiper belt object with images over 10 years: 42 to 47 au, tilt 4.7°, 299 years per lap'
claim: 'Candidate classical Kuiper belt object DSO0141: a 44.71 au, e 0.055, i 4.70°, H_V about 7.5 (roughly 90-210 km), measured in 23 single archival exposures on 7 nights, 2014-04-28 to 2024-02-17 (9.8 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet H242090 (2017, reported by others) is the same object. Positions submitted to the MPC (2026-12-30T07:14:07.840_0000CT7a), not yet designated.'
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
  ra_deg: 185.042635
  dec_deg: 3.024568
  epoch_mjd: 56775.11165
identifiers:
- DSO0141 (MPC trkSub)
- H242090 (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0141-classical-tno-2014-2024/2020-02-27.webp
    label: DECam r · 2020-02-27 · 10 arcsec wide
  - src: findings/assets/dso0141-classical-tno-2014-2024/2024-02-17.webp
    label: DECam r · 2024-02-17 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 44.71 au, e 0.055, i 4.70°
  dim: 42.3 to 47.2 au from the Sun, 299 years per lap, now 46.0 au
- label: size
  value: roughly 90-210 km
  dim: H_V about 7.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.3, r 23.8
  dim: median magnitudes in the archival images
- label: positions
  value: 23 single exposures on 7 nights, all sent to the MPC
  dim: 2014-04-28 to 2024-02-17 (9.8 years)
viewer_data:
  export_pill: DSO0141 · a 44.71 au, e 0.055, i 4.70°
  el:
    a: 44.7128
    e: 0.05505
    i: 4.7009
    node: 97.7313
    peri: 337.096
    M0: 115.1114
    n: 0.0032965285
    epoch: 2460357.5
  obs_jd:
  - 2456775.61165
  - 2458905.87066
  - 2458906.71577
  - 2458906.81538
  - 2458907.72181
  - 2458907.87527
  - 2458912.8191
  - 2460352.82847
  - 2460352.84131
  - 2460357.82538
  - 2460357.83342
  - 2460357.83609
  - 2460357.83876
  - 2460357.84142
  - 2460357.85211
  - 2460357.86015
  - 2460357.86286
  - 2460357.86553
  - 2460357.8682
  - 2460357.87088
  - 2460357.87356
  - 2460357.87622
  - 2460357.87891
reproduce:
  command: null
  files:
  - path: findings/code/dso0141-classical-tno-2014-2024/dso0141_2014_2024_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: ESO archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2020A-0353 and 2024A-613294 at CTIO; VST OmegaCAM (KiDS survey) at Paranal (ESO)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: VST (309), DECam (W84)
  release: ESO archive; NOIRLab Astro Data Archive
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
  result: No match to a designated object. The unidentified MPC tracklet H242090 (T09, 2017-04-02), reported by others, is the same object.
reported_to: MPC, submission 2026-12-30T07:14:07.840_0000CT7a by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 210 km across. It moves between 42.3 and 47.2 au from the Sun, tilted 4.7°, in about 299 years. It is 46 au away now. Images from 2014 to 2024 fix the average distance to 0.04 au. Others reported it in 2017 as the one-night track H242090.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of February and March 2020 and followed to 2024. The unidentified track H242090 of 2017 made the orbit good enough to find it in a VST image of 2014. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-two DECam exposures and one VST exposure on seven nights fit one orbit. The average distance is 44.71 ± 0.04 au around the centre of mass of the Solar System. Orbit: a 44.71 au, e 0.055, i 4.70°. Brightness: g 24.3, r 23.8, which at this distance gives H_V about 7.5.

## Discussion
The year 2014 rests on a single image. The positions of H242090 are not in our file. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T07:14:07.840_0000CT7a); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
