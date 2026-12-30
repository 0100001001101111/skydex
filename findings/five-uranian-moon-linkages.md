---
id: five-uranian-moon-linkages
name: Five Candidate Uranian Moon Linkages
batch_count: 5
discoverer: James Mifflin (@JM12344321)
moving: true
status: candidate
discovered_date: '2026-12-30'
short_description: M12 spans six nights from 2004 to 2010. Four more tracks link the 2021 and 2024 Subaru images.
claim: I linked 36 positions into five candidate orbits around Uranus. M12 has a fitted period of 1,140.97 days
  and a radial RMS of 0.234″ in Find_Orb.
claim_type: link
kind: Uranian satellite candidates
uat:
- Uranian satellites
- Orbit determination
- Astrometry
coords:
  ra_deg: 336.0865703264983
  dec_deg: -10.854881199745654
  epoch_mjd: 53263.376
viewer_data:
  plot:
    made_from:
      file: findings/code/five-uranian-moon-linkages/positions.csv
      x: find_orb_east_as
      y:
      - find_orb_north_as
      by: track
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: M12
      style: points
      color: '#ed7850'
      points:
      - - -0.019
        - -0.323
      - - 0.0157
        - 0.0896
      - - 0.258
        - 0.184
      - - 0.229
        - 0.003
      - - 0.234
        - 0.023
      - - -0.306
        - 0.065
      - - -0.33
        - -0.18
      - - 0.016
        - -0.106
      - - -0.085
        - 0.102
      - - 0.074
        - 0.021
      - - 0.022
        - -0.103
      - - 0.053
        - 0.213
    - label: M1
      style: points
      color: '#1f9e89'
      points:
      - - -0.0429
        - -0.0425
      - - 0.0474
        - 0.0516
      - - -0.007
        - 0.0006
      - - 0.0095
        - -0.0029
      - - 0.0033
        - -0.004
      - - -0.007
        - 0.0109
    - label: M2
      style: points
      color: '#778597'
      points:
      - - 0.0177
        - 0.0088
      - - -0.0231
        - -0.0077
      - - 0.0116
        - -0.0047
      - - -0.0113
        - 0.0041
      - - 0.0096
        - 0.0112
      - - -0.0165
        - -0.0202
    - label: M3
      style: points
      color: '#8d6aca'
      points:
      - - 0.0781
        - 0.0126
      - - -0.0465
        - -0.0167
      - - 0.0282
        - -0.0261
      - - -0.0436
        - 0.044
      - - -0.0104
        - -0.062
      - - 0.038
        - 0.207
    - label: M4
      style: points
      color: '#387cc6'
      points:
      - - -0.0171
        - -0.0297
      - - 0.0182
        - 0.0434
      - - 0.074
        - -0.078
      - - -0.0229
        - 0.0265
      - - -0.0706
        - -0.0254
      - - 0.115
        - 0.039
credit:
  observed_by: Subaru Telescope, NAOJ and the Canada-France-Hawaii Telescope. Observers include D. Jewitt and R.
    Stevenson (2008), the CFHT QSO Team (2010), D. Tholen and S. Sheppard (2024).
  measured_by: James Mifflin (archival reductions and astrometry).
  found_by: James Mifflin (archival linkages and orbit fits).
data:
  survey: CFHT MegaCam, Subaru Suprime-Cam and Hyper Suprime-Cam
  release: Public archives from 2004, 2008, 2010, 2021 and 2024
  usage_rules: Based on Subaru Telescope observations from the STARS archive operated by Subaru and ADC at NAOJ.
    The CADC Suprime-Cam Legacy Archive processed the data with Subaru and ADC/NAOJ (Gwyn 2020). CFHT observations
    were obtained through CADC. The 2024 Subaru images are from program o24280.
known_check:
  date: '2026-12-30'
  sources:
  - Skydex findings and published positions
  - Local Uranian satellite comparison tables
  result: I checked the tracks against the earlier entries in these fields and kept them separate from my archive
    of 676 movers. The M numbers are local identifiers.
reported_to: Submitted M12, M1, M2, M3 and M4 to the Minor Planet Center on December 30, 2026. M5 and M6 appear
  only in the appendix.
identifiers: []
images:
  cutouts:
  - src: findings/assets/five-uranian-moon-linkages/m12-early.webp
    label: M12 · September 29, 2008 · First 30 exposures
    crosshair: true
  - src: findings/assets/five-uranian-moon-linkages/m12-late.webp
    label: M12 · September 29, 2008 · Last 29 exposures
    crosshair: true
  fov_arcsec: 16
  scale_label: 16″ field
summary_rows:
- label: MPC submission
  value: 5 tracks, 36 positions
- label: M12 arc
  value: 6 nights in 2004, 2008 and 2010
- label: M12 period
  value: 1,140.97 days
- label: M12 radial RMS
  value: 0.234″
viewer: data-plot
reproduce:
  data_inputs: The five PSV files in the main folder match the astrometry sent to the MPC. The appendix contains
    both M6 alternatives and the M5 measurements. Compare one fit at a time because alternate fits share exposures.
  command: python3 findings/code/five-uranian-moon-linkages/check.py
  files:
  - path: findings/code/five-uranian-moon-linkages/catalog.csv
    label: Five reported linkages and their orbital elements
  - path: findings/code/five-uranian-moon-linkages/positions.csv
    label: All 36 positions, weights and signed residuals
  - path: findings/code/five-uranian-moon-linkages/cerati.csv
    label: Cerati solutions for the five reported tracks
  - path: findings/code/five-uranian-moon-linkages/frames.csv
    label: Source exposures at CFHT and Subaru
  - path: findings/code/five-uranian-moon-linkages/comparisons.csv
    label: M4 and the alternative September matches
  - path: findings/code/five-uranian-moon-linkages/appendix/catalog.csv
    label: Appendix · M5 and M6 fit summaries
  - path: findings/code/five-uranian-moon-linkages/appendix/positions.csv
    label: Appendix · M5 and M6 measurements and residuals
  - path: findings/code/five-uranian-moon-linkages/appendix/comparisons.csv
    label: Appendix · M5 and M6 alternate fits
  - path: findings/code/five-uranian-moon-linkages/appendix/alternate_positions.csv
    label: Appendix · Astrometry for the alternate fits
  - path: findings/code/five-uranian-moon-linkages/appendix/december_pairs.csv
    label: Appendix · Both nights and split scores
  - path: findings/code/five-uranian-moon-linkages/alternate_positions.csv
    label: M4 · Positions for the comparison fits
  - path: findings/code/five-uranian-moon-linkages/M4_pairings.csv
    label: M4 · September pairing results
  - path: findings/code/five-uranian-moon-linkages/december_pairs.csv
    label: M4 · December stack scores
  - path: findings/code/five-uranian-moon-linkages/appendix/cerati.csv
    label: Appendix · Cerati state vectors
  - path: findings/code/five-uranian-moon-linkages/appendix/frames.csv
    label: Appendix · Exposure identifiers
  - path: findings/code/five-uranian-moon-linkages/appendix/M5_pairings.csv
    label: Appendix · M5 scores for all 720 pairings
  - path: findings/code/five-uranian-moon-linkages/appendix/M5_periods.csv
    label: Appendix · M5 period tests across reductions
  - path: findings/code/five-uranian-moon-linkages/appendix/M6_pairings.csv
    label: Appendix · M6 pairing results
  - path: findings/code/five-uranian-moon-linkages/M12C10.psv
    label: M12 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/M12C10-elements.txt
    label: M12 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/F1Y074.psv
    label: M1 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/F1Y074-elements.txt
    label: M1 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/F2Y058.psv
    label: M2 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/F2Y058-elements.txt
    label: M2 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/E3Y093.psv
    label: M3 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/E3Y093-elements.txt
    label: M3 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/F4Y026.psv
    label: M4 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/F4Y026-elements.txt
    label: M4 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/appendix/E5Y001.psv
    label: Appendix · M5 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/appendix/E5Y001-elements.txt
    label: Appendix · M5 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/appendix/F6Y076.psv
    label: Appendix · M6 · Y076 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/appendix/F6Y076-elements.txt
    label: Appendix · M6 · Y076 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/appendix/F6Y088.psv
    label: Appendix · M6 · Y088 · Astrometry for Find_Orb
  - path: findings/code/five-uranian-moon-linkages/appendix/F6Y088-elements.txt
    label: Appendix · M6 · Y088 · Find_Orb elements
  - path: findings/code/five-uranian-moon-linkages/check.py
    label: Check the inputs and reproduce the radial RMS values
---

## Plain-language summary

M12 is the one I'm most excited about. I traced it from two nights at CFHT in 2004 through three nights at Subaru in 2008 to a sixth night at CFHT in 2010. I sent M12 and four other linkages to the Minor Planet Center for review on December 30, 2026.

## Orbit explorer

[Open the interactive orbit map](https://uranus-orbits.snappy-shore-2778.chatgpt.site/)

Drag to rotate the view around Uranus. Click any orbit and choose **Compare** to isolate a pair. Try [M12 and D31 in September 2008](https://uranus-orbits.snappy-shore-2778.chatgpt.site/#2008/M12,D31). The dotted line marks the shortest gap between the paths. The dots show where the fits place each object on the selected date.

![M12 and the other candidate paths around Uranus, with the known moons in white and a magnified view of the inner system](findings/assets/five-uranian-moon-linkages/orbit-map.webp)

The five tracks in this post are red. M5 and M6 are light red. Green marks the extant tracklets u24112b and u24116a. Light green marks u24112c, u24108b and D31.

## Introduction

For M12, the September 29 images were the key test. The two panels show the first 30 and last 29 exposures from that night in 2008. The source stays close to the center in both groups.

The other four linkages connect Subaru images from September 8, 2021 and December 2 and 3, 2024.

## Methods

I shifted and stacked the images to follow each source, then measured its position in separate groups of exposures. I fitted the same positions with Find_Orb and Cerati. Each point on the plot shows the east and north residuals for one of the 36 positions in Find_Orb.

## Results

| Track | Positions | Nights | Find_Orb period (days) | Find_Orb RMS | Cerati RMS |
| --- | ---: | ---: | ---: | ---: | ---: |
| M12 | 12 | 6 | 1,140.97 | 0.234″ | 0.232″ |
| M1 | 6 | 3 | 3,539.11 | 0.039″ | 0.039″ |
| M2 | 6 | 3 | 4,986.31 | 0.019″ | 0.019″ |
| M3 | 6 | 3 | 2,158.59 | 0.102″ | 0.102″ |
| M4 | 6 | 3 | 2,867.02 | 0.078″ | 0.078″ |

## Discussion

Find_Orb retained all 12 M12 positions. The largest residual was 0.376″.

For M4, two September sources gave nearly identical residuals. I chose Y026 because both of its measured centers were within 0.063″ of the prediction. I also tried all 720 ways of pairing the first six exposures with the last six. Y026 met the score threshold of 3 in 584 pairings, compared with 172 for Y071. These tests reuse the same 12 exposures.

## Appendix for M5 and M6

**M5 and M6** both appear in the early, late, odd and even stacks on each December night. I kept them separate from the five I sent to the MPC.

For **M5**, Y001 passed 716 of 720 pairings. The best fit to the separate time groups crosses Uranus's Hill radius in the integration. A nearby 5,192-day solution stays inside it and fits three reductions.

For **M6**, Y076 lies closer to the prediction but passed only 14 pairings. Y088 passed 674. I've included both fits so the two September matches can be compared against the same December track.
