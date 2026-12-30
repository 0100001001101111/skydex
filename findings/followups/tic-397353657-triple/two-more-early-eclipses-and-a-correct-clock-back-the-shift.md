---
parent: tic-397353657-triple
id: two-more-early-eclipses-and-a-correct-clock-back-the-shift
title: "Two more eclipses in Sector 1751 also come early, and the spacecraft clock is right"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The timing link of this triple candidate rested on one eclipse. Two others in the same sector, cut by gaps, are early too, and other eclipsing binaries show that the clock is right. The size of the shift fits the Gaia orbit only if the outer period is near 3,500 days."
reproduce:
  command: cd findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/lc.py
      label: "Own light curves and eclipse times"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/lc.txt
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/late.py
      label: "All whole eclipses against the entry"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/late.txt
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/own_times.csv
      label: "Our 67 eclipse times"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/clean.py
      label: "Sector 1751 with seven settings"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/clean.txt
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/null.py
      label: "The three eclipses of Sector 1751, final settings"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/null.txt
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/ebs.csv
      label: "The nine other binaries"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/geteb.py
      label: "Fetches their images"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/clock.py
      label: "Checks the clock of the sector"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/clock.txt
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/clock.csv
      label: "The same as a table"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/orbit.py
      label: "Light-travel orbit from Gaia, with and without eclipses"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/orbit.txt
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/curves.py
      label: "Predicted shifts of the models of the entry"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/curves.csv
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/asas.py
      label: "ASAS-SN test"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/asas.txt
      label: "Its output"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/p_1144.csv
      label: "Plot: eclipse 1144"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/p_1148.csv
      label: "Plot: whole eclipse 1148"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/p_early.csv
      label: "Plot: eclipse 23 minutes early"
    - path: findings/followups/tic-397353657-triple/code/two-more-early-eclipses-and-a-correct-clock-back-the-shift/p_ontime.csv
      label: "Plot: eclipse on time"
  data_inputs: "TESS full-frame images through TESScut (sectors 43, 44, 70, 71, 1751), Gaia DR4 visits of the entry, ASAS-SN Sky Patrol V3"
plot:
  mode: scatter
  x_label: "Minutes from the time of the straight clock"
  y_label: "Change of light (percent)"
  series:
    - label: "Eclipse 1144, cut by a gap"
      color: "#C2410C"
      style: points
      points:
        - [-25.249, -1.792]
        - [-15.249, -1.438]
        - [-5.25, -1.546]
        - [4.749, -0.908]
        - [14.748, -0.641]
        - [24.748, -0.013]
        - [34.747, -0.043]
        - [44.746, -0.071]
        - [54.745, -0.138]
        - [64.745, -0.01]
        - [74.744, -0.052]
        - [84.743, 0.167]
        - [94.743, -0.113]
        - [104.742, 0.146]
        - [114.741, -0.078]
        - [124.74, -0.149]
        - [134.74, -0.116]
        - [144.739, 0.096]
        - [154.738, 0.054]
        - [164.737, -0.033]
    - label: "Eclipse 1148, whole"
      color: "#2855A7"
      style: points
      points:
        - [-126.401, 0.025]
        - [-116.402, 0.027]
        - [-106.403, -0.056]
        - [-96.404, 0.271]
        - [-86.404, -0.036]
        - [-76.405, -0.133]
        - [-66.406, -0.242]
        - [-56.407, -0.483]
        - [-46.408, -0.922]
        - [-36.409, -1.41]
        - [-26.41, -1.876]
        - [-16.41, -1.632]
        - [-6.411, -1.15]
        - [3.588, -0.886]
        - [13.587, -0.253]
        - [23.586, -0.15]
        - [33.585, 0.084]
        - [43.584, -0.017]
        - [53.583, 0.095]
        - [63.583, 0.083]
        - [73.582, -0.003]
        - [83.581, -0.013]
        - [93.58, 0.019]
        - [103.579, 0.054]
        - [113.578, -0.0]
        - [123.577, -0.033]
        - [133.577, -0.138]
        - [143.576, -0.05]
        - [153.575, -0.025]
        - [163.574, -0.06]
    - label: "23 minutes early"
      color: "#2F7D32"
      style: line
      points:
        - [-130.0, -0.0]
        - [-126.0, -0.0]
        - [-122.0, -0.0]
        - [-118.0, -0.0]
        - [-114.0, -0.0]
        - [-110.0, -0.0]
        - [-106.0, -0.001]
        - [-102.0, -0.002]
        - [-98.0, -0.003]
        - [-94.0, -0.006]
        - [-90.0, -0.011]
        - [-86.0, -0.021]
        - [-82.0, -0.036]
        - [-78.0, -0.06]
        - [-74.0, -0.097]
        - [-70.0, -0.151]
        - [-66.0, -0.228]
        - [-62.0, -0.33]
        - [-58.0, -0.462]
        - [-54.0, -0.623]
        - [-50.0, -0.81]
        - [-46.0, -1.015]
        - [-42.0, -1.226]
        - [-38.0, -1.428]
        - [-34.0, -1.604]
        - [-30.0, -1.737]
        - [-26.0, -1.813]
        - [-22.0, -1.824]
        - [-18.0, -1.77]
        - [-14.0, -1.656]
        - [-10.0, -1.494]
        - [-6.0, -1.299]
        - [-2.0, -1.089]
        - [2.0, -0.88]
        - [6.0, -0.686]
        - [10.0, -0.515]
        - [14.0, -0.373]
        - [18.0, -0.261]
        - [22.0, -0.175]
        - [26.0, -0.114]
        - [30.0, -0.071]
        - [34.0, -0.043]
        - [38.0, -0.025]
        - [42.0, -0.014]
        - [46.0, -0.008]
        - [50.0, -0.004]
        - [54.0, -0.002]
        - [58.0, -0.001]
        - [62.0, -0.0]
        - [66.0, -0.0]
        - [70.0, -0.0]
        - [74.0, -0.0]
        - [78.0, -0.0]
        - [82.0, -0.0]
        - [86.0, -0.0]
        - [90.0, -0.0]
        - [94.0, -0.0]
        - [98.0, -0.0]
        - [102.0, -0.0]
        - [106.0, -0.0]
        - [110.0, -0.0]
        - [114.0, -0.0]
        - [118.0, -0.0]
        - [122.0, -0.0]
        - [126.0, -0.0]
        - [130.0, -0.0]
        - [134.0, -0.0]
        - [138.0, -0.0]
        - [142.0, -0.0]
        - [146.0, -0.0]
        - [150.0, -0.0]
        - [154.0, -0.0]
        - [158.0, -0.0]
        - [162.0, -0.0]
        - [166.0, -0.0]
        - [170.0, -0.0]
    - label: "On time"
      color: "#888888"
      style: line
      points:
        - [-130.0, -0.0]
        - [-126.0, -0.0]
        - [-122.0, -0.0]
        - [-118.0, -0.0]
        - [-114.0, -0.0]
        - [-110.0, -0.0]
        - [-106.0, -0.0]
        - [-102.0, -0.0]
        - [-98.0, -0.0]
        - [-94.0, -0.0]
        - [-90.0, -0.0]
        - [-86.0, -0.0]
        - [-82.0, -0.001]
        - [-78.0, -0.002]
        - [-74.0, -0.004]
        - [-70.0, -0.007]
        - [-66.0, -0.013]
        - [-62.0, -0.023]
        - [-58.0, -0.039]
        - [-54.0, -0.065]
        - [-50.0, -0.105]
        - [-46.0, -0.163]
        - [-42.0, -0.244]
        - [-38.0, -0.351]
        - [-34.0, -0.488]
        - [-30.0, -0.654]
        - [-26.0, -0.845]
        - [-22.0, -1.052]
        - [-18.0, -1.263]
        - [-14.0, -1.461]
        - [-10.0, -1.631]
        - [-6.0, -1.754]
        - [-2.0, -1.82]
        - [2.0, -1.82]
        - [6.0, -1.754]
        - [10.0, -1.631]
        - [14.0, -1.461]
        - [18.0, -1.263]
        - [22.0, -1.052]
        - [26.0, -0.845]
        - [30.0, -0.654]
        - [34.0, -0.488]
        - [38.0, -0.351]
        - [42.0, -0.244]
        - [46.0, -0.163]
        - [50.0, -0.105]
        - [54.0, -0.065]
        - [58.0, -0.039]
        - [62.0, -0.023]
        - [66.0, -0.013]
        - [70.0, -0.007]
        - [74.0, -0.004]
        - [78.0, -0.002]
        - [82.0, -0.001]
        - [86.0, -0.0]
        - [90.0, -0.0]
        - [94.0, -0.0]
        - [98.0, -0.0]
        - [102.0, -0.0]
        - [106.0, -0.0]
        - [110.0, -0.0]
        - [114.0, -0.0]
        - [118.0, -0.0]
        - [122.0, -0.0]
        - [126.0, -0.0]
        - [130.0, -0.0]
        - [134.0, -0.0]
        - [138.0, -0.0]
        - [142.0, -0.0]
        - [146.0, -0.0]
        - [150.0, -0.0]
        - [154.0, -0.0]
        - [158.0, -0.0]
        - [162.0, -0.0]
        - [166.0, -0.0]
        - [170.0, -0.0]
evidence:
  - label: "Second primary eclipse (cycle 1144)"
    value: "19 min early; on time is worse by 373 in chi-square"
  - label: "Secondary eclipse (cycle 1147)"
    value: "already over; on time is worse by 17"
  - label: "Clock of Sector 1751, eight other binaries"
    value: "median shift -0.2 min, largest 6.0 min"
  - label: "Bend against the four older sectors"
    value: "-31.0 +- 1.0 min; Gaia alone predicts -15.7 (95%: -29.4 to -7.1)"
  - label: "Outer period if the bright star has 0.7 to 1.0 suns"
    value: "3,500 days (95%: 3,368 to 3,626)"
---

## Findings

**The early eclipses of January 2026 are real. They no longer rest on one event, and the clock of the spacecraft is right.** The entry warned that one eclipse in Sector 1751 carries the whole timing link. We made our own light curves from the raw TESS images and looked for other evidence.

**1. Two more eclipses in the same sector.** The entry used only the one eclipse that was fully covered. Two others are partly covered: the data begin 32 minutes before one and 27 minutes after the other, counted from the straight clock. An early eclipse and an eclipse on time look very different in such pieces. We fixed the depth to that of the older sectors and fitted only the time.

| Eclipse (cycle of the entry) | Coverage | Shift against the straight clock | On time instead of early |
|---|---|---|---|
| 1148, primary | whole | -24 min (entry: -23.3) | worse by 913 in chi-square |
| **1144, primary** | middle and second half | **-19 min** | **worse by 373** |
| **1147, secondary** | only the end | no light is missing; fits best if at least 20 min early | worse by 17 |

Eclipse 1144 is clearly seen, and it is early. Eclipse 1147 should still have been in progress if it had been on time, and nothing is left of it. So primary and secondary eclipses both come early. That is what a third star does through the travel time of light. A slow turn of the orbit of the pair would move the two kinds in opposite directions.

**2. The clock of Sector 1751.** We timed nine other eclipsing binaries nearby, with periods set by the years 2021 to 2023. For eight of them the time in January 2026 could be measured. The median shift is -0.2 minutes and the largest is 6.0 minutes. A clock error of 23 minutes is excluded.

**3. Does the shift fit the orbit that Gaia sees?** We fitted a simple light-travel orbit to the 67 Gaia positions and 29 Gaia speeds.

- **Without any eclipse times** Gaia predicts early eclipses in January 2026. For a normal bright star of 0.85 suns the bend against the straight line of the four older sectors is -15.7 minutes (95%: -29.4 to -7.1). We see -31.0 ± 1.0 minutes. The direction is right, but the size is just outside the 95% range.
- **With the eclipse times** a bright star of 0.7 to 1.0 suns is possible only in a corner of the solutions: outer period 3,500 days (95%: 3,368 to 3,626) and 0.72 suns (0.59 to 0.88) for the pair. Longer periods need a bright star that is too heavy for its colour.
- **The mirror orbit** fits the Gaia speeds far worse (difference in log likelihood 32), as the entry says.

So the third star explains the data, but only with an outer period at the short end of what Gaia allows. This agrees with the listed solution of the entry (3,516 days).

## Controls

- **Same eclipses, other method.** For 63 eclipses in common our times differ from those of the entry by +0.20 minutes, with a spread of 0.54.
- **Other settings.** With seven choices of measuring circle, noise removal and slow curve, eclipse 1144 is 10 to 20 minutes early, and "on time" is always worse by at least 27 in chi-square. The whole eclipse stays at -23 to -25 minutes.
- **Noise.** Averages over 20 minutes scatter as expected from single images (factor 0.97).

## What did not work

- **ZTF** has no light curve of this star.
- **ASAS-SN** has 4,104 usable points from 2012 to 2026, but the eclipses are too shallow there: 0.28 ± 0.17% on the straight clock, against 1.8% in TESS. The Kepler value of the entry (1.0%) lies in between. This fits a pair of red stars next to a brighter, bluer one. It also means that small telescopes should observe in far-red light.

## Limits

- The three eclipses of Sector 1751 lie within six days. They exclude a fault in a single event, but they are still one epoch. No other season confirms the bend.
- Eclipse 1144 lies at the very start of the data, where the light is less steady. Its time moves with the measuring circle (-10 to -20 minutes), so it does not decide between the listed orbit and the mirror. The whole eclipse does.
- In the Gaia-only prediction we assumed that the pair gives 10% of the Gaia light. In the joint fit we let this vary from 3 to 12%.
- Our chains cover only about 14 memory lengths, fewer than the usual 50. The two halves agree within 0.08 sigma.

## Next steps

- **Time the primary eclipse of 1 January 2027 in far-red light.** Our fit gives BTJD 4406.782 (95%: 4406.778 to 4406.792), about 06:46 barycentric time. The listed solution of the entry gives 4406.790, the straight clock 4406.806, about 35 minutes later than ours. Any eclipse of this season serves as well.
