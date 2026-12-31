---
id: uranus-subaru-2008-2024
name: 4 candidate moons of Uranus
batch_count: 4
short_description: Subaru images taken 16 years apart link four faint moving sources to possible moons of Uranus.
claim: Four proposed linkages connect September 2008 Subaru sources to the December 2024 tracklets u24112b, u24116a,
  u24112c and u24108b.
claim_type: link
status: candidate
kind: Uranian irregular satellite candidates
uat:
- Uranian satellites
- Irregular satellites
- Orbit determination
- Astrometry
moving: true
discoverer: James Mifflin (@JM12344321)
discovered_date: '2026-12-16'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/uranus-subaru-2008-2024/u24112b-2007-10-16.png
    label: u24112b · 2007-10-16 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24112b-2007-10-17.png
    label: u24112b · 2007-10-17 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24116a-2007-10-16.png
    label: u24116a · 2007-10-16 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24116a-2007-10-17.png
    label: u24116a · 2007-10-17 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24112c-2007-10-17.png
    label: u24112c · 2007-10-17 · Subaru response (trial)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24108b-2008-09-01.png
    label: u24108b · 2008-09-01 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 5.4
  crosshair:
  - 0.5
  - 0.5
coords:
  ra_deg: 352.0488745855347
  dec_deg: -4.434681791751115
  epoch_mjd: 54710.438650358796
identifiers:
- u24112b
- u24116a
- u24112c
- u24108b
summary_rows:
- label: u24112b · R3
  value: 0.128″ RMS
- label: u24116a · R2
  value: 0.094″ RMS
- label: u24112c · D102
  value: 0.199″ RMS
- label: u24108b · D101
  value: 0.093″ RMS
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: u24112b
      points:
      - - -0.064109
        - 0.020813
      - - -0.050833
        - -0.041312
      - - 0.185715
        - -0.099916
      - - 0.047228
        - 0.077006
      - - 0.006419
        - 0.019069
      - - -0.008837
        - -0.021903
      - - -0.080314
        - -0.181135
      - - -0.029184
        - 0.081828
      - - -0.022471
        - -0.077058
      - - 0.133133
        - 0.17602
      color: '#49c8ee'
    - label: u24116a
      points:
      - - 0.007424
        - -0.117685
      - - -0.000803
        - 0.068755
      - - 0.043897
        - -0.022508
      - - -0.045755
        - 0.057908
      - - 0.017868
        - -0.031506
      - - -0.019919
        - 0.025897
      - - -0.06622
        - -0.117076
      - - -0.038829
        - -0.097434
      - - 0.016234
        - 0.096629
      - - 0.088718
        - 0.117586
      color: '#ffad5a'
    - label: u24112c
      points:
      - - -0.111364
        - -0.020539
      - - 0.185612
        - 0.104126
      - - -0.03236
        - 0.105943
      - - -0.048068
        - -0.190247
      - - -0.015138
        - -0.323051
      - - 0.021693
        - 0.324227
      - - 0.187549
        - 0.012004
      - - -0.137928
        - -0.05244
      - - 0.064675
        - 0.048706
      - - -0.114154
        - -0.00826
      color: '#bc95ff'
    - label: u24108b (D101)
      points:
      - - -0.050961
        - 0.011949
      - - 0.14121
        - -0.014051
      - - 0.094319
        - 0.018777
      - - 0.009366
        - -0.077852
      - - -0.043077
        - 0.04422
      - - -0.019042
        - -0.073515
      - - -0.047241
        - 0.060366
      - - 0.049194
        - -0.059592
      - - -0.119702
        - -0.006317
      - - 0.021734
        - -0.112928
      color: '#72d59c'
reproduce:
  command: python3 findings/code/uranus-subaru-2008-2024/check.py
  files:
  - path: findings/code/uranus-subaru-2008-2024/catalog.csv
    label: Four candidate orbits and review references
  - path: findings/code/uranus-subaru-2008-2024/astrometry.csv
    label: 40 fitted positions and 4 external checks
  - path: findings/code/uranus-subaru-2008-2024/exposures.csv
    label: 2008 Subaru frame and detector identifiers
  - path: findings/code/uranus-subaru-2008-2024/satellites.csv
    label: Topocentric screen against 29 Uranian moons
  - path: findings/code/uranus-subaru-2008-2024/d101_covariance.csv
    label: D101 and u24108b covariance matrix
  - path: findings/code/uranus-subaru-2008-2024/comparison.csv
    label: D101 and D31 under 15 weighting choices
  - path: findings/code/uranus-subaru-2008-2024/withheld_dates.csv
    label: D101 and D31 date omissions
  - path: findings/code/uranus-subaru-2008-2024/stack_tests.csv
    label: 2008 exposure splits and reversed motion
  - path: findings/code/uranus-subaru-2008-2024/response_grids.csv
    label: Subaru motion and reversed-motion response maps
  - path: findings/code/uranus-subaru-2008-2024/tests.md
    label: Measurement choices, earlier checks and limits
  - path: findings/code/uranus-subaru-2008-2024/d102_predictions.csv
    label: Predictions for the four earlier D102 positions from six orbital periods
  - path: findings/code/uranus-subaru-2008-2024/hsc_transfer.csv
    label: u24112b predictions and measured centers in 2021 and November 2024
  - path: findings/code/uranus-subaru-2008-2024/hsc_frames.csv
    label: 48 Subaru HSC exposures used for the two u24112b checks
  - path: findings/code/uranus-subaru-2008-2024/season_fits.csv
    label: 13 orbit fits with one observing season left out
  - path: findings/code/uranus-subaru-2008-2024/omitted_positions.csv
    label: 40 withheld centers and their prediction errors
  - path: findings/code/uranus-subaru-2008-2024/early_images.csv
    label: CFHT and Subaru scores at the withheld positions, with split stacks and paired controls
  - path: findings/code/uranus-subaru-2008-2024/early_grids.csv
    label: 12 local response grids centered on the predictions
  - path: findings/code/uranus-subaru-2008-2024/models.csv
    label: Fitted state vectors for the expanded arcs and competing identifications
  - path: findings/code/uranus-subaru-2008-2024/model_residuals.csv
    label: Position errors and contributions to chi-square by observation block
  - path: findings/code/uranus-subaru-2008-2024/check.py
    label: Check residuals, satellite distances, predictions, response grids and fit statistics
  repo: https://github.com/JM12344321/ObjectStorage/tree/52dbaded9e9de8badd140265c974fad95f74c30bba1229105b900c6edbbae836
  data_inputs: Subaru Suprime-Cam o08317, MPC T09 tracklets from 2–3 December 2024, archival CFHT and Gemini checks.
    See exposures.csv for 2008 and hsc_frames.csv for 2021 and November 2024. The extended fits also use archival
    directions from CFHT (2004), Cerro Paranal (2005), Subaru (2007) and Gemini North (January 2025).
credit:
  observed_by: Subaru Telescope, NAOJ. D. Jewitt and R. Stevenson (2008), S. S. Sheppard and collaborators (2024). CFHT
    and Gemini North archival teams.
  measured_by: James Mifflin (archival stacks) and the original T09 observers (2024 astrometry).
  found_by: James Mifflin (archival linkages, with AI assistance). K. Ly drew attention to the 2024 tracklets.
data:
  survey: Subaru Suprime-Cam and Hyper Suprime-Cam, MPC, CFHT MegaCam, ESO Cerro Paranal, Gemini North
  release: Public archive and MPC tracklet records
  usage_rules: Derived measurements and response maps. Credit the original observing teams, Subaru Telescope, SMOKA,
    CFHT, ESO, Gemini and the Minor Planet Center.
known_check:
  date: '2026-12-20'
  sources:
  - JPL DE440s and URA117, URA182, URA184
  - MPC WAMO
  - Skydex
  - MPML
  result: No match to the nominal positions of 29 Uranian satellites. The nearest was Setebos at 33.17 arcsec. The four
    tracklets were previously reported. The proposed associations were discussed on MPML.
reported_to: MPC helpdesk review requests TNONSHLP-300, TNONSHLP-297, TNONSHLP-298 and TNONSHLP-301, respectively.
---

## Plain-language summary

I found two promising ways to connect the Subaru images across 16 years. For **u24112b**, an orbit based on 2004, 2007 and 2008 predicts where faint sources appear in both 2021 and 2024 to within 0.3″. **u24116a** also fits several seasons. Two other identifications remain open.

## Introduction

I [discussed these four matches on MPML](https://groups.io/g/mpml/topic/evaluate_four_candidate_moons/122785537). At Gioele Cerati’s suggestion I tested 8,397 archival paths against seven tracklets. Of 956 groups sharing the first two nights, 403 matched at least one tracklet. Moving the tracklets two arcminutes in opposite directions gave 403 and 425 matches. A close fit alone tells us little.

## Methods

I shifted and stacked Subaru images from September 1, 2 and 29, 2008. The plot shows observed minus computed positions for six measurements from those nights and four from December 2–3, 2024.

I then added archival positions and left out one observing season at a time. I knew the December tracklets when choosing the earlier matches. These tests are retrospective.

## Results

| Tracklet | 2008 source | Frames | Reference period | Radial RMS |
| --- | --- | ---: | ---: | ---: |
| u24112b | R3 | 165 | 681 d | 0.128″ |
| u24116a | R2 | 191 | 2,247 d | 0.094″ |
| u24112c | D102 | 193 | 1,138 d | 0.199″ |
| u24108b | D101 | 195 | 664 d | 0.093″ |

**u24112b.** Adding the two CFHT nights in 2004 made the biggest difference in November. I compared two forecasts with the same Subaru measurements. Both fits excluded all 2021 and 2024 observations.

| Night tested | Exposures | Miss using 2007–08 | Miss including 2004 |
| --- | ---: | ---: | ---: |
| 8 Sep 2021 | 12 | 0.507″ | 0.090″ |
| 27 Nov 2024 | 36 | 3.147″ | 0.282″ |

The September source is weaker in the second half of the images.

**u24116a.** Leaving out 2004, 2005, 2007 or 2008 in turn gives prediction errors of 0.115″, 0.229″, 0.164″ and 0.181″ RMS. Leaving out December 2024 and January 2025 together gives 0.644″ RMS.

**u24112c.** The 947-day orbit ranked first in the earlier image tests. Fit to 2008 and December 2024 alone, it misses the four proposed 2004 and 2007 positions by 4.12″ RMS. The October 16 prediction lacks usable image support when I leave out 2007.

**u24108b.** D101 and D31 are distinct sources. With nightly positions and rates, D101 fits better (χ² 14.30 versus 46.56). Using ten directions with 0.20″ errors favors D31 (7.48 versus 5.37). Both comparisons have 14 degrees of freedom. This tests D31 against u24108b, separate from the [906-day D31 proposal](https://skydex.org/d31-subaru-2008).

## Discussion

I shifted each pair of 2004 and 2007 images together and compared the weaker night. For u24112b and u24116a, none of 1,595–2,048 usable shifts per test matched the predicted location. These overlapping controls measure local contrast. The [test notes](https://github.com/dexes-org/skydex/blob/main/findings/code/uranus-subaru-2008-2024/tests.md) give the split results and limits.

## Corrections

2026-12-31 UTC. Added two Subaru nights for u24112b, season tests and alternative fits. The original plot and four reference orbits are unchanged.
