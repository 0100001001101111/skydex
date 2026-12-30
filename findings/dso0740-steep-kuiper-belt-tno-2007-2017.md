---
id: dso0740-steep-kuiper-belt-tno-2007-2017
name: DSO0740
short_description: 'Kuiper belt object on a steep orbit: 40 to 52 au, tilt 27°, 309 years per lap, now 49.5 au away'
claim: 'Candidate high-inclination Kuiper belt object DSO0740: a 45.72 au, e 0.129, i 26.58°, H_V about 7.9 (roughly 80-170 km), measured in 38 single archival exposures on 7 nights, 2007-02-22 to 2017-03-25 (10.1 years). No match to a designated object as of 2026-12-30. The MPC marks the 2 DECam positions as near-duplicates. Positions submitted to the MPC (2026-12-30T07:32:36.348_0000CT7j), not yet designated.'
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
  ra_deg: 150.564534
  dec_deg: 2.08012
  epoch_mjd: 54153.39942
identifiers:
- DSO0740 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0740-steep-kuiper-belt-tno-2007-2017/2007-02-22.webp
    label: CFHT i · 2007-02-22 · 7.2 arcsec wide
  - src: findings/assets/dso0740-steep-kuiper-belt-tno-2007-2017/2007-03-20.webp
    label: CFHT r · 2007-03-20 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 45.72 au, e 0.129, i 26.58°
  dim: 39.8 to 51.6 au from the Sun, 309 years per lap, now 49.5 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 24.3, VR 24.4, i 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 38 single exposures on 7 nights, all sent to the MPC
  dim: 2007-02-22 to 2017-03-25 (10.1 years)
viewer_data:
  export_pill: DSO0740 · a 45.72 au, e 0.129, i 26.58°
  el:
    a: 45.7202
    e: 0.12947
    i: 26.5789
    node: 170.6508
    peri: 225.022
    M0: 100.21605
    n: 0.0031881725
    epoch: 2454176.5
  obs_jd:
  - 2454153.89942
  - 2454153.90602
  - 2454153.91924
  - 2454153.93242
  - 2454153.93905
  - 2454153.94532
  - 2454153.94936
  - 2454153.9534
  - 2454153.95745
  - 2454153.9615
  - 2454172.75332
  - 2454172.76652
  - 2454172.77312
  - 2454172.77973
  - 2454172.78632
  - 2454176.78318
  - 2454176.79749
  - 2454176.80223
  - 2454176.81163
  - 2454176.8238
  - 2454179.73524
  - 2454179.74846
  - 2454179.76824
  - 2454179.77483
  - 2454179.7811
  - 2454179.78921
  - 2454179.79327
  - 2454179.79734
  - 2454183.74676
  - 2454183.75628
  - 2454183.76102
  - 2454183.76577
  - 2454183.7832
  - 2454183.78726
  - 2454186.7552
  - 2454186.78121
  - 2457837.5926
  - 2457837.68513
reproduce:
  command: null
  files:
  - path: findings/code/dso0740-steep-kuiper-belt-tno-2007-2017/dso0740_2007_2017_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: CFHT Legacy Survey, field D2 (CFHT MegaPrime); DECam at CTIO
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
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match. The MPC marks the 2 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T07:32:36.348_0000CT7j by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 170 km across, on an orbit tilted 27°. About 11 percent of the known objects at similar average distances are tilted that much. It moves between 39.8 and 51.6 au from the Sun in about 309 years. It was closest around 1921 and is 49.5 au away now, near the far end. The year 2017 rests on two images of one night.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of February and March 2007. The orbit then led to DECam images of March 2017. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Thirty-six CFHT and two DECam exposures on seven nights fit one orbit. The average distance is 45.72 ± 0.03 au. In added survey images of 2014 to 2020 the object shows at 5.6 times the noise at the predicted places. Orbit: a 45.72 au, e 0.129, i 26.58°. Brightness: r 24.3, VR 24.4, i 24.0, which at this distance gives H_V about 7.9.

## Discussion
A second night of 2017 shows the object close to stars, so its positions were not sent. The size is an estimate from brightness alone. The MPC marks the 2 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T07:32:36.348_0000CT7j); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
