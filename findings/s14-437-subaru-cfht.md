---
id: s14-437-subaru-cfht
name: S14_437
short_description: Four nights of Subaru and CFHT images trace a candidate about 40 AU from the Sun.
claim: Four Subaru positions and two CFHT detections can be linked by a bound heliocentric orbit over 32.85 days in 2014.
claim_type: candidate linkage
kind: Trans-Neptunian object candidate
status: candidate
uat:
- 1705
moving: true
discoverer: James Mifflin (@JM12344321)
discovered_date: '2026-12-19'
viewer: solar-orbit
coords:
  ra_deg: 15.343612506209
  dec_deg: 6.432470345477
  epoch_mjd: 56864.555467743055
identifiers:
- S14_437
images:
  cutout: findings/assets/s14-437-subaru-cfht/cfht.png
  crosshair: false
viewer_data:
  el:
    a: 51.13652433502839
    e: 0.3611229952161312
    i: 1.3740809203960793
    node: 190.9426552756269
    peri: 111.10023091173485
    n: 0.0026953009493628577
    epoch: 2456865.291900065
    M0: 37.19779459285054
  obs_jd:
  - 2456865.055467743
  - 2456865.0578937326
  - 2456866.038315625
  - 2456866.0407408797
  - 2456892.048362556
  - 2456897.9099372425
summary_rows:
- label: Measured arc
  value: 32.85 days
  dim: 6 positions on 4 nights in 2014
- label: Held-out source
  value: 0.306″ from forecast
  dim: 28 August, CFHT MegaCam
- label: Distance in trial fits
  value: 40.14–40.53 AU
  dim: The displayed orbit is one example
reproduce:
  command: python3 findings/code/s14-437-subaru-cfht/verify.py de440s.bsp
  files:
  - path: findings/code/s14-437-subaru-cfht/positions.csv
    label: Six measured positions with UTC midpoints and archive frame IDs
  - path: findings/code/s14-437-subaru-cfht/astrometry.psv
    label: ADES table for independent fitting with local tracklet labels
  - path: findings/code/s14-437-subaru-cfht/selection.csv
    label: Twelve predictions tested in the second CFHT image
  - path: findings/code/s14-437-subaru-cfht/image-checks.csv
    label: CFHT source and same-sky comparisons on the other date
  - path: findings/code/s14-437-subaru-cfht/design.json
    label: Example orbit, saved forecast, station data and fit weights
  - path: findings/code/s14-437-subaru-cfht/verify.py
    label: Recalculate residuals and repeat the velocity tests
  data_inputs: Subaru Suprime-Cam frames and CFHT MegaCam products in positions.csv. JPL DE440s, astropy, astropy-iers-data, jplephem, pyerfa,
    scipy, numpy, Python 3.11+ and a C compiler. Run from a full SkyDex checkout.
credit:
  observed_by: Subaru Telescope, National Astronomical Observatory of Japan, Suprime-Cam (T09). Canada-France-Hawaii Telescope, MegaPrime/MegaCam
    (568).
  measured_by: James Mifflin, archival reductions with Gaia reference stars. The image panel uses CFHT data from the Canadian Astronomy Data
    Centre.
  found_by: James Mifflin with AI assistance, including OpenAI Codex for independent fitting, pixel checks, comparisons and writing.
data:
  survey: Subaru Suprime-Cam and CFHT MegaCam
  release: 2014 archival data. Subaru SUPA01474747, SUPA01474757, SUPA01477087 and SUPA01477097. CFHT 1734905p and 1736283p, HDU 2.
  usage_rules: Credit to the observing teams, the Subaru and CFHT staff, NAOJ, CADC, and the CEA/DAPNIA and CFHT MegaPrime partnership. We
    acknowledge the cultural significance of Maunakea to Native Hawaiians.
known_check:
  date: '2026-12-20'
  sources:
  - MPC Distant, MPCORB and Isolated Tracklet File
  - JPL Small-Body Database
  - IMCCE SkyBoT at four epochs
  - SkyDex public positions and GCT catalog
  result: No convincing identification. The nearest nominal distant path was 2013 UB17, at least 480″ away. No ITF row fell within 1,200″
    of three sampled paths from 17 July to 8 September 2014. Short arcs, uncertain elements and unpublished reports limit these tests.
reported_to: not yet
---

## Plain-language summary

A faint dot appears in Subaru images on two nights in July. Its motion matches two more detections at a second telescope in August. Its motion suggests an object about 40 times as far from the Sun as Earth.

## Introduction

The July images came from a search near Uranus. I tested whether a body orbiting the Sun could explain the motion across both telescopes.

## Methods

The first near-circular prediction missed. I tested a wider set of bound solutions using four July measurements and possible sources on 22 August, saving twelve forecasts before checking the 28 August image. Eleven fell on the detector and one passed the position, shape and brightness checks.

I also measured each CFHT sky position on the opposite date. The table gives point-source scores in units of local image scatter.

| CFHT image | At 22 August position | At 28 August position |
| --- | ---: | ---: |
| 22 August | 9.15 | −3.22 |
| 28 August | 0.87 | 11.62 |

## Results

The 28 August source was **0.306″ from the saved forecast**. Its approximate magnitude was 23.82, compared with 23.85 on 22 August. The illustrated orbit fits all six positions to 0.050″ radial RMS.

A separate test varied velocity along the nominal Sun–object direction in 0.25 km/s steps from −4.5 to +4.5 km/s. The 36 bound fits placed the source 40.14–40.53 AU from the Sun. Refitting with one CFHT night omitted predicted the missing source within 0.35″ throughout the bound grid.

## Discussion

**One observing season leaves the orbit poorly determined.** The grid spans semimajor axes of about 44 to over 900 AU, and freely fitted shorter arcs can give unbound solutions. The grid describes sensitivity to an assumption, without assigning confidence limits.

The 22 August comparison at the later position falls outside the local reference-star polygon. In 34 of 554 displaced trials, at least one aperture scored as high as the successful fixed forecast before the other selection tests. Those trials share sky and include stars, so the fraction cannot be interpreted as a false-alarm probability. A second season of matching motion would provide the decisive check.

## Reproduction details

The positions table gives UTC midpoints and ICRS degrees. The JM14 labels in the PSV are local references. The example orbit and forecast are distinct saved states. The script repeats the orbital calculations with the [Mifflin DE440s routines](https://github.com/macrogrants/skydex/blob/main/findings/followups/decam-etno-psdn01/code/rubin-rl00jyk-orbit-test/replay.py) and [gravity integrator](https://github.com/macrogrants/skydex/blob/main/findings/code/mifflin-decam-subaru-links/gravity.c). The velocity test uses the July covariance, including a shared nightly term, and an assumed 0.085″ per coordinate for CFHT. The saved forecast replays to within 0.002″ of the originally recorded miss. The image measurements and selection diagnostics are supplied as inputs.
