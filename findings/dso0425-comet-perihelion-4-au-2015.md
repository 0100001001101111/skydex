---
id: dso0425-comet-perihelion-4-au-2015
name: DSO0425
short_description: 'New comet in images of 2015: 5.8 au from the Sun when seen, closest point 4.3 au in July 2016, tilt 53°'
claim: 'Candidate comet DSO0425: q 4.32 au, e 1.00, i 52.9°, measured in 30 single archival exposures on 3 nights, 2015-03-31 to 2015-04-24 (24 days). No match to a designated object as of 2026-12-30. Four unidentified MPC tracklets reported by others in July 2020 come from the same images. The MPC marks the 29 DECam positions as near-duplicates. Positions submitted to the MPC (2026-12-30T03:37:03.640_0000CT4N), not yet designated.'
claim_type: new discovery
status: candidate
kind: comet
uat:
- Comets
- Long period comets
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-28'
viewer: solar-orbit
coords:
  ra_deg: 179.189478
  dec_deg: -26.380251
  epoch_mjd: 57112.45534
identifiers:
- DSO0425 (MPC trkSub)
- G1i31JF, G1hH1In, G1hb1Ij, G1hR1Im (MPC isolated tracklets)
images:
  cutouts:
  - src: findings/assets/dso0425-comet-perihelion-4-au-2015/2015-03-31.webp
    label: Subaru i · 2015-03-31
  - src: findings/assets/dso0425-comet-perihelion-4-au-2015/2015-04-23.webp
    label: DECam, sum of 29 images · 2015-04-23 and 24
  - src: findings/assets/dso0425-comet-perihelion-4-au-2015/2015-04-24.webp
    label: DECam, same sum, star subtracted · 2015-04-23 and 24
summary_rows:
- label: orbit
  value: q 4.32 au, e 1.00, i 52.9°
  dim: perihelion about 2016-07-26; e is 1.002 with an error of 0.004, so the lap time is unknown
- label: activity
  value: faint fan of light north of the centre
  dim: 9.9 times the noise in the sum of 29 DECam images
- label: brightness
  value: g 22.9, i 22.3 (centre)
  dim: median magnitudes in the archival images
- label: positions
  value: 30 single exposures on 3 nights, all sent to the MPC
  dim: 2015-03-31 to 2015-04-24 (24 days)
viewer_data:
  export_pill: DSO0425 · q 4.32 au, e 1.00, i 52.9°
  dots:
  - - 179.18948
    - -26.38025
    - 5.8
  - - 175.44051
    - -26.42019
    - 5.8
  - - 175.39753
    - -26.41725
    - 5.8
  - - 175.24913
    - -26.4069
    - 5.8
reproduce:
  command: null
  files:
  - path: findings/code/dso0425-comet-perihelion-4-au-2015/dso0425_comet_2015_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: public Subaru archives; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2015A-0630 at CTIO; Subaru Hyper Suprime-Cam
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Subaru (T09), DECam (W84)
  release: public Subaru archives; NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-30'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - SkyBoT
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-30)
  result: No match to a known comet or designated object. The unidentified MPC tracklets G1i31JF, G1hH1In, G1hb1Ij and G1hR1Im (July 2020, reported by others) come from the same images of April 2015. The MPC marks the 29 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here.
reported_to: MPC, submission 2026-12-30T03:37:03.640_0000CT4N by F. Liao; not yet designated
---

## Plain-language summary
A comet that we found in images of 2015. It was 5.8 au from the Sun then, on its way in, and passed its closest point, 4.3 au, in July 2016. Its path is tilted 53° and close to a parabola, so it comes from very far out. The images show faint light, probably dust, on its north side. We did not find it in images of June 2016 and August 2017, so it may have faded. Others reported it from the same April images in 2020, not as a comet.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Few comets are seen while they are still beyond 5 au. Those that are show how activity starts far from the Sun, where water ice does not yet turn to gas quickly.

## Methods
The object was found in 29 DECam images of 2015 April 23 and 24. Its orbit then led to one Subaru image of March 31. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
The 30 positions cover 24 days and three nights. They give a closest distance of 4.325 ± 0.012 au, e 1.002 ± 0.004 and a tilt of 52.9°. In the sum of the DECam images the light north of the centre is 9.9 times the noise, and in both telescopes the object is wider than the stars. Orbit: q 4.32 au, e 1.00, i 52.9°. Brightness: g 22.9, i 22.3 (centre).

## Discussion
The March night rests on a single image. The comet should have been bright enough to see in June 2016 and August 2017, and it was not found. Four one-night tracks that others reported in July 2020 (G1i31JF, G1hH1In, G1hb1Ij, G1hR1Im) come from the same April images, so the first report may be credited to them. The MPC marks the 29 DECam positions as near-duplicates, which can mean that someone else has already reported some of the same images. We know of no public report beyond what is said here. F. Liao uploaded the positions to the MPC (2026-12-30T03:37:03.640_0000CT4N); no designation yet. The viewer shows the measured places on the sky, not a full orbit, because the orbit is close to a parabola.

## Corrections
