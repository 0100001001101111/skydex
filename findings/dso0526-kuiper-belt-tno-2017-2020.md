---
id: dso0526-kuiper-belt-tno-2017-2020
name: DSO0526
short_description: 'Kuiper belt object near the inner end of its orbit: 37 to 47 au, tilt 7.5°, 274 years per lap'
claim: 'Candidate Kuiper belt object DSO0526: a 42.22 au, e 0.113, i 7.54°, H_V about 7.9 (roughly 80-170 km), measured in 8 single archival exposures on 6 nights, 2017-03-23 to 2020-03-15 (3.0 years). No match to a designated object as of 2026-12-30. The unidentified MPC tracklet GqrM1Iu (2017, reported by others) is the same object. The MPC marks all 8 positions as near-duplicates. Positions submitted to the MPC (2026-12-30T06:23:09.838_0000CT63), not yet designated.'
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
  ra_deg: 169.949206
  dec_deg: 2.957239
  epoch_mjd: 57835.15091
identifiers:
- DSO0526 (MPC trkSub)
- GqrM1Iu (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0526-kuiper-belt-tno-2017-2020/2017-03-23.webp
    label: DECam VR · 2017-03-23 · 10 arcsec wide
  - src: findings/assets/dso0526-kuiper-belt-tno-2017-2020/2020-02-28.webp
    label: DECam r · 2020-02-28 · 10 arcsec wide
summary_rows:
- label: orbit
  value: a 42.22 au, e 0.113, i 7.54°
  dim: 37.4 to 47.0 au from the Sun, 274 years per lap, now 38.7 au
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.3, VR 23.6, z 22.7
  dim: median magnitudes in the archival images
- label: positions
  value: 8 single exposures on 6 nights, all sent to the MPC
  dim: 2017-03-23 to 2020-03-15 (3.0 years)
viewer_data:
  export_pill: DSO0526 · a 42.22 au, e 0.113, i 7.54°
  el:
    a: 42.2174
    e: 0.11349
    i: 7.5425
    node: 179.2462
    peri: 53.627
    M0: 311.97624
    n: 0.0035930773
    epoch: 2458912.5
  obs_jd:
  - 2457835.65091
  - 2457835.71773
  - 2457836.65496
  - 2458485.83315
  - 2458485.83663
  - 2458907.7012
  - 2458912.74848
  - 2458923.69787
reproduce:
  command: null
  files:
  - path: findings/code/dso0526-kuiper-belt-tno-2017-2020/dso0526_2017_2020_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2017A-0367, 2014B-0404 (Legacy Survey) and 2020A-0335 at CTIO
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
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a designated object. The unidentified MPC tracklet GqrM1Iu (W84, 2017-03-23), reported by others, is the same object in two of the same images. The MPC marks all 8 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T06:23:09.838_0000CT63 by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 170 km across. It moves between 37.4 and 47.0 au from the Sun, tilted 7.5°, in about 274 years. It is 38.7 au away now and still coming closer, until about 2057. Others reported two of the images of March 2017 as the one-night track GqrM1Iu. We found its orbit.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in deep DECam images of 2017 March 23 and 24. Its possible orbits then led to images of 2019 and 2020. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Eight exposures on six nights fit one orbit with a typical miss of 0.05 arcsec. The average distance is 42.216 ± 0.004 au around the centre of mass of the Solar System; the value sent to the MPC, 42.50 au, is measured from the Sun. Orbit: a 42.22 au, e 0.113, i 7.54°. Brightness: r 23.3, VR 23.6, z 22.7, which at this distance gives H_V about 7.9.

## Discussion
The first report may be credited to the observers of GqrM1Iu. The lap is close to five thirds of Neptune’s; whether the two are linked was not tested. The size is an estimate from brightness alone. The MPC marks all 8 positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T06:23:09.838_0000CT63); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
