---
id: dso0735-tno-near-7-3-resonance-2005-2018
name: DSO0735
short_description: 'Small object with images over 13 years: 39 to 66 au, tilt 9.2°, 383 years per lap'
claim: 'Candidate trans-Neptunian object on an oval orbit DSO0735: a 52.79 au, e 0.255, i 9.21°, H_V about 8.2 (roughly 70-150 km), measured in 96 single archival exposures on 13 nights, 2005-01-08 to 2018-04-13 (13.3 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklets S002136 and K197134 (2013, reported by others) are the same object. The MPC marks the 4 DECam positions as near-duplicates. Positions submitted to the MPC (2026-12-30T06:17:58.896_0000CT61), not yet designated.'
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
  ra_deg: 150.596135
  dec_deg: 2.289185
  epoch_mjd: 53378.4528
identifiers:
- DSO0735 (MPC trkSub)
- S002136, K197134 (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso0735-tno-near-7-3-resonance-2005-2018/2005-01-20.webp
    label: CFHT i · 2005-01-20 · 7.2 arcsec wide
  - src: findings/assets/dso0735-tno-near-7-3-resonance-2005-2018/2006-05-01.webp
    label: CFHT i · 2006-05-01 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 52.79 au, e 0.255, i 9.21°
  dim: 39.3 to 66.3 au from the Sun, 383 years per lap, now 44.2 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.0, VR 24.3, i 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 96 single exposures on 13 nights, all sent to the MPC
  dim: 2005-01-08 to 2018-04-13 (13.3 years)
viewer_data:
  export_pill: DSO0735 · a 52.79 au, e 0.255, i 9.21°
  el:
    a: 52.7911
    e: 0.25517
    i: 9.2047
    node: 227.501
    peri: 251.83
    M0: 18.39867
    n: 0.0025695881
    epoch: 2453390.5
  obs_jd:
  - 2453378.9528
  - 2453378.95761
  - 2453378.96238
  - 2453378.96716
  - 2453378.97193
  - 2453386.03651
  - 2453386.04312
  - 2453386.04973
  - 2453386.05635
  - 2453386.06298
  - 2453386.0696
  - 2453386.07622
  - 2453386.08242
  - 2453386.08651
  - 2453386.09059
  - 2453386.09467
  - 2453386.09874
  - 2453390.91453
  - 2453390.92112
  - 2453390.92771
  - 2453390.93534
  - 2453390.94196
  - 2453390.94856
  - 2453390.95518
  - 2453390.96132
  - 2453390.96544
  - 2453390.96951
  - 2453390.97374
  - 2453390.98171
  - 2453408.92192
  - 2453408.92856
  - 2453408.93517
  - 2453408.94176
  - 2453408.94835
  - 2453408.95495
  - 2453408.96155
  - 2453408.96773
  - 2453408.97181
  - 2453408.97995
  - 2453408.98403
  - 2453411.96421
  - 2453411.98406
  - 2453411.99065
  - 2453411.99724
  - 2453416.93929
  - 2453416.94406
  - 2453416.94882
  - 2453418.84686
  - 2453418.85345
  - 2453418.86023
  - 2453418.87478
  - 2453418.91541
  - 2453418.922
  - 2453418.93518
  - 2453418.94176
  - 2453848.7534
  - 2453848.76662
  - 2453848.77324
  - 2453848.79304
  - 2453848.80007
  - 2453848.80412
  - 2453848.80816
  - 2453848.81221
  - 2453853.7547
  - 2453853.75953
  - 2453853.7643
  - 2453853.78492
  - 2453853.78968
  - 2453853.79445
  - 2453853.82741
  - 2453853.83223
  - 2453853.83701
  - 2453853.84181
  - 2453853.84658
  - 2453853.85145
  - 2453853.85621
  - 2453853.86101
  - 2453856.74533
  - 2453856.75193
  - 2453856.75857
  - 2453856.77181
  - 2453856.77843
  - 2453856.7914
  - 2453856.79546
  - 2453856.80764
  - 2453856.81221
  - 2453858.75239
  - 2453858.75899
  - 2453858.76561
  - 2453858.78546
  - 2453858.79587
  - 2453858.80403
  - 2456367.58378
  - 2456367.65395
  - 2456367.72284
  - 2458221.5684
reproduce:
  command: null
  files:
  - path: findings/code/dso0735-tno-near-7-3-resonance-2005-2018/cfhtls2005_dso0735_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime); DECam programmes 2013A-0455 and 2018A-0393 at CTIO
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
  - MPChecker
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklets S002136 (W84) and K197134 (807) of 2013-03-16, reported by others, are the same object in the same images. The MPC marks the 4 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T06:17:58.896_0000CT61 by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 70 to 150 km across. It moves between 39.3 and 66.3 au from the Sun, tilted 9.2°, in about 383 years. It was closest in 1985 and is 44 au away now. Its lap is close to seven thirds of Neptune’s, so it may be locked in the 7:3 resonance. We have not tested that. Others reported it in 2013 as two one-night tracks. We found its orbit.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in CFHT images of January 2005 to May 2006. Its orbit then led to three deep DECam images of March 2013 and one of April 2018. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Ninety-two CFHT and four DECam exposures on 13 nights fit one orbit. The average distance is known to 0.001 au. Orbit: a 52.79 au, e 0.255, i 9.21°. Brightness: r 24.0, VR 24.3, i 23.7, which at this distance gives H_V about 8.2.

## Discussion
The three images of 2013 are the ones used by the unidentified tracks S002136 and K197134, so the first report may be credited to their observers. Eight of the CFHT positions are weak. The size is an estimate from brightness alone. The MPC marks the 4 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T06:17:58.896_0000CT61); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
