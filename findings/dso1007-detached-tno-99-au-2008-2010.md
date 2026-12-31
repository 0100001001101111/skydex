---
id: dso1007-detached-tno-99-au-2008-2010
name: DSO1007
short_description: 'Object on a long orbit that never comes near Neptune: 45.6 to 153 au, tilt 32°, 987 years per lap'
claim: 'Candidate detached trans-Neptunian object DSO1007: a 99.2 au, e 0.540, i 31.78°, H_V about 7.7 (roughly 90-190 km), measured in 22 single archival exposures on 6 nights, 2008-03-02 to 2010-06-14 (2.3 years). No match to a designated object as of 2026-12-31. The unidentified MPC tracklet H249829 (2019, reported by others) fits the same orbit. Positions submitted to the MPC (2026-12-31T04:57:25.889_0000CTOa), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-30'
viewer: solar-orbit
coords:
  ra_deg: 188.026477
  dec_deg: 12.946521
  epoch_mjd: 54527.43768
identifiers:
- DSO1007 (MPC trkSub)
- H249829 (MPC isolated tracklet, fits the orbit)
images:
  cutouts:
  - src: findings/assets/dso1007-detached-tno-99-au-2008-2010/2008-03-02.webp
    label: CFHT r · 2008-03-02 · 7.2 arcsec wide
  - src: findings/assets/dso1007-detached-tno-99-au-2008-2010/2008-03-09.webp
    label: CFHT g · 2008-03-09 · 7.2 arcsec wide
summary_rows:
- label: orbit
  value: a 99.2 au, e 0.540, i 31.78°
  dim: 45.6 to 153 au from the Sun, 987 years per lap, now 46.7 au
- label: size
  value: roughly 90-190 km
  dim: H_V about 7.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.5, r 24.0, i 23.7
  dim: median magnitudes in the archival images
- label: positions
  value: 22 single exposures on 6 nights, all sent to the MPC
  dim: 2008-03-02 to 2010-06-14 (2.3 years)
viewer_data:
  export_pill: DSO1007 · a 99.2 au, e 0.540, i 31.78°
  el:
    a: 99.2031
    e: 0.54036
    i: 31.7816
    node: 26.8157
    peri: 157.251
    M0: 358.45857
    n: 0.0009975076
    epoch: 2454533.5
  obs_jd:
  - 2454527.93768
  - 2454527.94619
  - 2454527.95473
  - 2454527.97175
  - 2454527.98029
  - 2454527.9888
  - 2454532.94247
  - 2454532.94781
  - 2454533.94917
  - 2454533.95449
  - 2454533.9598
  - 2454533.96512
  - 2454534.90009
  - 2454534.90804
  - 2454534.92383
  - 2454534.93173
  - 2454534.94229
  - 2454534.9476
  - 2454559.89757
  - 2454559.91459
  - 2454559.92309
  - 2455361.88712
reproduce:
  command: null
  files:
  - path: findings/code/dso1007-detached-tno-99-au-2008-2010/cfht2008_2010_dso1007_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: CFHT MegaPrime (programmes 08AC16, 08AC17, 08AF20 and 10AD99)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-31'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Huang et al. DECam candidate list
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-31)
  result: No match to a designated object. The unidentified MPC tracklet H249829 (T09, 2019-04-06), reported by others, fits the same orbit.
reported_to: MPC, submission 2026-12-31T04:57:25.889_0000CTOa by F. Liao; not yet designated
---

## Plain-language summary
An object, probably 90 to 190 km across, that never comes near Neptune. It moves between 45.6 and 153 au from the Sun, tilted 32°, in about 987 years. Of about 1,000 known objects that average more than 50 au and never come inside 30 au, only 40 stay beyond 45 au as this one does. It was closest around 2012 and is 46.7 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-29, using only objects seen in at least two seasons.

## Introduction
A few objects have closest points so far out that Neptune hardly affects them today. How they got onto such orbits is still being studied. This entry gives the positions and the orbit of one more.

## Methods
The object was found in CFHT images of the field of the galaxy M87 from March 2008. Its orbit led to one image of June 2010. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Twenty-two exposures on six nights fit one orbit with a typical miss of 0.04 arcsec. The average distance is 99.20 ± 0.04 au around the centre of mass of the Solar System. Orbit: a 99.2 au, e 0.540, i 31.78°. Brightness: g 24.5, r 24.0, i 23.7, which at this distance gives H_V about 7.7.

## Discussion
The year 2010 rests on one exposure, 8.7 times the noise. Two things support it. The unidentified tracklet H249829 (Subaru, April 2019), reported by others, lies on the same orbit, and faint DECam survey images of 2017 show the object at the predicted place. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-31T04:57:25.889_0000CTOa); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
