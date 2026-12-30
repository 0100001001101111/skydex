---
id: dso0766-faint-tno-2014
name: DSO0766
short_description: Faint distant object from four images of September 2014, 36 to 54 au from the Sun; one of our thinner cases
claim: 'Candidate trans-Neptunian object DSO0766: 36 to 54 au from the Sun in 2014, H_V 7.5 to 9.2 (roughly 40-210 km), measured in 4 single archival exposures on 3 nights, 2014-09-19 to 2014-09-22 (3.1 days). No match to a designated object as of 2026-12-30. The MPC marks all 4 positions as near-duplicates. Positions submitted to the MPC (2026-12-30T06:51:31.114_0000CT7P), not yet designated.'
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
  ra_deg: 15.326647
  dec_deg: -18.220419
  epoch_mjd: 56919.26261
identifiers:
- DSO0766 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0766-faint-tno-2014/2014-09-21.webp
    label: DECam VR · 2014-09-21 · 10 arcsec wide
  - src: findings/assets/dso0766-faint-tno-2014/2014-09-22.webp
    label: DECam VR · 2014-09-22 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 36 to 54 au from the Sun in 2014
  dim: from three days of images; tilt, length and shape of the orbit are open
- label: size
  value: roughly 40-210 km
  dim: H_V 7.5 to 9.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.6
  dim: median magnitudes in the archival images
- label: positions
  value: 4 single exposures on 3 nights, all sent to the MPC
  dim: 2014-09-19 to 2014-09-22 (3.1 days)
viewer_data:
  export_pill: DSO0766 · 36 to 54 au from the Sun in 2014
  el:
    a: 40.8212
    e: 0.03956
    i: 22.2638
    node: 91.4762
    peri: 279.297
    M0: 355.55531
    n: 0.0037789842
    epoch: 2456922.5
  obs_jd:
  - 2456919.76261
  - 2456921.7927
  - 2456922.80795
  - 2456922.8691
reproduce:
  command: null
  files:
  - path: findings/code/dso0766-faint-tno-2014/decam2014_dso0766_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2014B-0303 at CTIO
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
  result: No match. The MPC marks all 4 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T06:51:31.114_0000CT7P by F. Liao; not yet designated
---

## Plain-language summary
A faint distant object that we have seen in only four images, on three nights of September 2014. It was 36 to 54 au from the Sun. Three days are too short to say more about the orbit. This is one of our thinner cases, because the first night rests on a single weak image. Its size is probably between 40 and 210 km, but that depends on the distance.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing public images of several nights with each other, removing everything that stays in place and linking what is left into tracks. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Four exposures on three nights fit one orbit within 0.04 arcsec. A second reading of the raw images finds the object in all four, at 4.4 to 6.6 times the noise. Orbit: 36 to 54 au from the Sun in 2014. Brightness: VR 24.6, which at this distance gives H_V 7.5 to 9.2.

## Discussion
Two more images of the first night do not help, because the object fell into a gap between detectors. Images from another year are needed to fix the orbit. The MPC marks all 4 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T06:51:31.114_0000CT7P); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
