---
id: dsol001-oval-orbit-tno-2012-2018
name: DSOL001
short_description: Object beyond Neptune near its closest point, 35 to 74 au, tilt 17°, 400 years per lap; also reported by Patel
claim: 'Candidate trans-Neptunian object on an oval orbit DSOL001: a 54.33 au, e 0.355, i 16.88°, H_V about 7.1 (roughly 110-250 km), measured in 15 single archival exposures on 11 nights, 2012-01-28 to 2018-11-04 (6.8 years). No match to a designated object. Also TMOA11 of D. Patel, reported to the MPC on 2026-12-25. The MPC marks all 15 positions as near-duplicates. Positions submitted to the MPC: the 7 DECam positions on 2026-12-17 (2026-12-17T06:22:56.886_0000CQCX) and the 8 CFHT positions on 2026-12-31 (2026-12-31T04:42:18.885_0000CTOW); not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-17'
viewer: solar-orbit
coords:
  ra_deg: 19.030603
  dec_deg: 26.140682
  epoch_mjd: 55954.22301
identifiers:
- DSOL001 (MPC trkSub)
- TMOA11 (D. Patel, MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dsol001-oval-orbit-tno-2012-2018/2012-01-28.webp
    label: CFHT r · 2012-01-28 · 13 arcsec wide
  - src: findings/assets/dsol001-oval-orbit-tno-2012-2018/2017-08-24.webp
    label: CFHT r · 2017-08-24 · 13 arcsec wide
  - src: findings/assets/dsol001-oval-orbit-tno-2012-2018/2017-09-13-same-place.webp
    label: CFHT r · 2017-09-13 · same place as 2017-08-24, nothing there
  - src: findings/assets/dsol001-oval-orbit-tno-2012-2018/2017-11-24.webp
    label: CFHT r · 2017-11-24 · 13 arcsec wide
summary_rows:
- label: orbit
  value: a 54.33 au, e 0.355, i 16.88°
  dim: 35.0 to 73.6 au from the Sun, 400 years per lap, now 35.05 au
- label: size
  value: roughly 110-250 km
  dim: H_V about 7.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.1, r 22.2, z 21.3
  dim: median magnitudes in the archival images
- label: positions
  value: 15 single exposures on 11 nights, all sent to the MPC
  dim: 2012-01-28 to 2018-11-04 (6.8 years)
viewer_data:
  export_pill: DSOL001 · a 54.33 au, e 0.355, i 16.88°
  el:
    a: 54.3292
    e: 0.35504
    i: 16.88438
    node: 304.7759
    peri: 116.591
    M0: 352.41
    n: 0.0024612408
    epoch: 2458802.81
  obs_jd:
  - 2455954.72301
  - 2455972.76158
  - 2456183.11501
  - 2456882.9088
  - 2457984.10249
  - 2457990.05339
  - 2457990.05596
  - 2458010.10572
  - 2458081.92037
  - 2458393.74578
  - 2458393.74703
  - 2458425.6728
  - 2458425.67472
  - 2458425.68762
  - 2458426.69309
reproduce:
  command: null
  files:
  - path: findings/code/dsol001-oval-orbit-tno-2012-2018/candidateL1_submit.psv
    label: ADES PSV exactly as uploaded to the MPC on 2026-12-17 (7 DECam positions)
  - path: findings/code/dsol001-oval-orbit-tno-2012-2018/candidateL1_followup_submit.psv
    label: ADES PSV exactly as uploaded to the MPC on 2026-12-31 (8 CFHT positions)
  repo: null
  data_inputs: NOIRLab Astro Data Archive; CADC archive; Gaia
credit:
  observed_by: DECam programme 2014B-0404 at CTIO; CFHT MegaPrime runs 11BF25, 12BF96 and 17BP99
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84), CFHT (568)
  release: NOIRLab Astro Data Archive; CADC archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations of single-opposition objects (2026-12-23)
  - MPC isolated tracklet file (2026-12-23)
  - MPChecker (2026-12-23)
  - Huang et al. DECam candidate list
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match to a designated object. The same object is TMOA11 in the Skydex entry tess-archive-distant-object-candidates of D. Patel, reported to the MPC on 2026-12-25 (2026-12-25T00:50:11.699_0000CRvQ). The MPC marks all 15 of our positions as near-duplicates.
reported_to: MPC, submissions 2026-12-17T06:22:56.886_0000CQCX and 2026-12-31T04:42:18.885_0000CTOW by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 110 to 250 km across, on a long oval orbit. It moves between 35.0 and 73.6 au from the Sun, tilted 17°, in about 400 years. It is 35.05 au away now and will be closest in about 2028. Darsh Patel found the same object separately and lists it as TMOA11. We reported it to the MPC on 17 December 2026 and Patel on 25 December. Patel's Skydex page came before this one.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and how they compare with Patel's.

## Methods
The object was first seen in summed TESS images of 2019 and 2022, in a search for objects that share Neptune's orbit. Its orbit then led to single DECam images of 2014 and 2018, and later to single CFHT images of 2012 and 2017. Only the single images are used here; the MPC does not take positions from summed ones. The DECam positions use the archive's Gaia calibration. The CFHT positions were measured against Gaia DR3 stars. A second, independent analysis measured the CFHT positions again and fitted the orbit again before those went to the MPC.

## Results
Fifteen exposures on 11 nights fit one orbit with a typical miss of 0.05 arcsec. The average distance is 54.329 ± 0.002 au, measured from the Sun. An earlier orbit, from the DECam positions and the summed images, predicted all eight CFHT positions within 0.1 arcsec before we looked at them. The places are empty in CFHT images of other dates. Orbit: a 54.33 au, e 0.355, i 16.88°. Brightness: g 23.1, r 22.2, z 21.3, which at this distance gives H_V about 7.1.

## Discussion
Patel's report ([TMOA11](https://skydex.org/tess-archive-distant-object-candidates)) has 14 positions from 2010 to 2018. Twelve of them come from the same images as ours: all seven DECam images and five of our eight CFHT images. There the two measurements agree within 0.08 arcsec. Patel reported those five CFHT images to the MPC first, on 25 December; we added ours on 31 December. Our CFHT images of 2012-09-12, 2017-08-18 and 2017-09-13 are not in Patel's report. Patel has two earlier positions that we do not have, from Pan-STARRS in 2010 and La Silla in 2011.

The MPC marks all 15 of our positions as near-duplicates. The shared images may be the reason for twelve of them; we do not know the reason for the other three. The size is an estimate from brightness alone. There is no designation yet.

## Corrections
