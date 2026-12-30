---
id: dso0719-distant-kuiper-belt-tno-2005-2006
name: DSO0719
short_description: 'Kuiper belt object near its farthest point: 37 to 51 au, tilt 6.4°, 290 years per lap, now 50.5 au away'
claim: 'Candidate Kuiper belt object DSO0719: a 43.80 au, e 0.157, i 6.42°, H_V about 7.9 (roughly 80-170 km), measured in 58 single archival exposures on 15 nights, 2005-06-29 to 2006-10-15 (16 months). No match to a designated object as of 2026-12-30. Positions submitted to the MPC (2026-12-30T09:37:59.111_0000CT9j), not yet designated.'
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
  ra_deg: 334.050153
  dec_deg: -17.305195
  epoch_mjd: 53550.51203
identifiers:
- DSO0719 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0719-distant-kuiper-belt-tno-2005-2006/2005-07-26.webp
    label: CFHT i · 2005-07-26 · 7.2 arcsec wide
  - src: findings/assets/dso0719-distant-kuiper-belt-tno-2005-2006/2006-09-01.webp
    label: CFHT r · 2006-09-01 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 43.80 au, e 0.157, i 6.42°
  dim: 36.9 to 50.7 au from the Sun, 290 years per lap, now 50.5 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.5, i 24.3
  dim: median magnitudes in the archival images
- label: positions
  value: 58 single exposures on 15 nights, all sent to the MPC
  dim: 2005-06-29 to 2006-10-15 (16 months)
viewer_data:
  export_pill: DSO0719 · a 43.80 au, e 0.157, i 6.42°
  el:
    a: 43.797
    e: 0.15699
    i: 6.4173
    node: 39.1724
    peri: 139.876
    M0: 139.53127
    n: 0.0034004552
    epoch: 2453559.5
  obs_jd:
  - 2453551.01203
  - 2453551.01863
  - 2453551.03181
  - 2453551.045
  - 2453551.0516
  - 2453552.0763
  - 2453552.08862
  - 2453555.04818
  - 2453555.05296
  - 2453555.06253
  - 2453555.07619
  - 2453559.01842
  - 2453559.02507
  - 2453559.03171
  - 2453559.03835
  - 2453559.04499
  - 2453559.05134
  - 2453559.05543
  - 2453565.99065
  - 2453566.05922
  - 2453578.05065
  - 2453578.05724
  - 2453578.06383
  - 2453586.95651
  - 2453586.96311
  - 2453587.00935
  - 2453592.91736
  - 2453592.92147
  - 2453594.89084
  - 2453594.90402
  - 2453594.94661
  - 2453970.90185
  - 2453970.91804
  - 2453979.84522
  - 2453979.85182
  - 2453979.85844
  - 2453979.86504
  - 2453979.87164
  - 2453979.87827
  - 2453979.88486
  - 2453979.8952
  - 2453979.90337
  - 2453979.90743
  - 2453992.81052
  - 2453992.81712
  - 2453992.82372
  - 2453992.8579
  - 2453992.86195
  - 2453996.84448
  - 2453996.85806
  - 2453996.86618
  - 2454000.77901
  - 2454000.79227
  - 2454000.81185
  - 2454000.81998
  - 2454000.82411
  - 2454023.74533
  - 2454023.75345
reproduce:
  command: null
  files:
  - path: findings/code/dso0719-distant-kuiper-belt-tno-2005-2006/cfhtls2005_dso0719_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D4 (CFHT MegaPrime)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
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
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match.
reported_to: MPC, submission 2026-12-30T09:37:59.111_0000CT9j by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 170 km across. It moves between 36.9 and 50.7 au from the Sun, tilted 6.4°, in about 290 years. It is 50.5 au away now, close to its farthest point, which it reaches around 2038. At its closest it would be about 3.5 times as bright.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of 2006 September 1 and followed through that autumn. The orbit then led to images of summer 2005. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fifty-eight exposures on 15 nights fit one orbit with a typical miss of 0.11 arcsec. The average distance is 43.80 ± 0.01 au around the centre of mass of the Solar System. Orbit: a 43.80 au, e 0.157, i 6.42°. Brightness: r 24.5, i 24.3, which at this distance gives H_V about 7.9.

## Discussion
Sixteen of the positions are weak, below 4.6 times the noise near the object. Three DECam images of 2019 show a faint source on the predicted line, too weak to report. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-30T09:37:59.111_0000CT9j); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
