---
parent: wdj0445-3855
id: the-2024-fade-is-real-and-follows-the-2017-one
title: "The 2024 fade holds up against hot control stars, and so far it repeats the 2017 fade about 6.9 years later"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "Seven hot stars near this white dwarf stay steady in ASAS-SN while it drops by 0.11 mag in 2024. Joined with Gaia, both fades have the same depth and the same course for 2.5 years. This is the second hot white dwarf we find with two such fades about seven years apart."
reproduce:
  command: cd findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/run.sh
      label: "Runs every test"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/asget.py
      label: "Downloads the ASAS-SN light curves"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/asan.py
      label: "Seasons for every star"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/asan.txt
      label: "Its output"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/seasons.csv
      label: "The same as a table"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/lag.py
      label: "60-day bins and Gaia visits"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/lag.txt
      label: "Its output"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/copy2.py
      label: "The 2024 drop, its date, and the two fades side by side"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/copy2.txt
      label: "Its output"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/drops.csv
      label: "Drop and rise of every star"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/aligned.csv
      label: "The two fades by time since the drop"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/p_gaia.csv
      label: "Plot: Gaia"
    - path: findings/followups/wdj0445-3855/code/the-2024-fade-is-real-and-follows-the-2017-one/p_asassn.csv
      label: "Plot: ASAS-SN"
  data_inputs: "ASAS-SN Sky Patrol V3 light curves; Gaia DR4 source table; Gaia DR4 epoch photometry (table of the entry)"
plot:
  mode: scatter
  x_label: "Year (after 2000)"
  y_label: "Fainter than the 2018-19 level by (hundredths of a magnitude)"
  series:
    - label: "Gaia, shifted to the ASAS-SN scale"
      color: "#2855A7"
      style: points
      points:
        - [14.72, -9.26]
        - [14.83, -12.02]
        - [14.95, -11.0]
        - [15.02, -9.87]
        - [15.11, -8.96]
        - [15.2, -9.5]
        - [15.37, -9.57]
        - [15.53, -9.93]
        - [15.6, -10.72]
        - [15.69, -10.96]
        - [15.79, -8.67]
        - [15.86, -11.42]
        - [15.98, -10.92]
        - [16.14, -10.99]
        - [16.24, -9.81]
        - [16.41, -9.93]
        - [16.45, -11.77]
        - [16.56, -10.36]
        - [16.73, -11.94]
        - [16.83, -11.27]
        - [16.9, -11.35]
        - [17.01, -11.85]
        - [17.09, -11.2]
        - [17.27, -12.09]
        - [17.32, -11.26]
        - [17.44, -11.65]
        - [17.49, -10.77]
        - [17.6, -3.64]
        - [17.67, -2.19]
        - [17.76, -2.05]
        - [17.87, -1.86]
        - [17.94, -2.15]
        - [17.94, -1.4]
        - [18.05, -2.35]
        - [18.2, -3.1]
        - [18.31, -3.57]
        - [18.35, -1.52]
        - [18.47, -0.27]
        - [18.52, -0.0]
        - [18.63, 0.31]
        - [18.71, 0.05]
        - [18.79, -1.21]
        - [18.91, -0.52]
        - [18.98, -1.01]
        - [19.08, -1.54]
        - [19.17, -1.69]
        - [19.23, -1.9]
        - [19.34, -2.08]
        - [19.39, -2.32]
        - [19.5, -2.71]
        - [19.58, -3.83]
        - [19.68, -4.14]
        - [19.74, -3.92]
        - [19.85, -4.3]
        - [19.85, -4.64]
        - [19.89, -4.16]
        - [20.0, -4.51]
    - label: "ASAS-SN green"
      color: "#C2410C"
      style: points
      points:
        - [17.82, -3.32]
        - [18.01, -2.0]
        - [18.18, -4.1]
        - [18.61, 0.53]
        - [18.83, -0.55]
        - [19.01, 0.1]
        - [19.17, 1.48]
        - [19.59, -4.63]
        - [19.81, -4.94]
        - [19.97, -5.67]
        - [20.16, -7.17]
        - [20.86, -11.08]
        - [20.98, -9.15]
        - [21.18, -10.99]
        - [21.62, -17.69]
        - [21.82, -10.7]
        - [22.0, -12.62]
        - [22.22, -12.97]
        - [22.64, -11.67]
        - [22.8, -13.42]
        - [22.99, -12.59]
        - [23.2, -13.83]
        - [23.84, -13.9]
        - [24.03, -10.07]
        - [24.21, -7.52]
        - [24.65, -2.84]
        - [24.82, -2.94]
        - [24.94, -3.9]
        - [25.21, 0.01]
        - [25.63, -2.49]
        - [25.82, 1.02]
        - [25.98, -1.99]
        - [26.2, 0.22]
        - [26.63, -7.68]
        - [26.83, -4.11]
evidence:
  - label: "Drop in 2024, ASAS-SN"
    value: "0.107 +- 0.010 mag"
  - label: "Largest change of 19 other stars in 2024, 7 of them hot"
    value: "0.018 mag"
  - label: "Time between the two drops"
    value: "6.9 years (6.7 to 7.1)"
  - label: "Level at the same time after each drop"
    value: "equal within 0.02 mag in four periods up to 2.55 years"
  - label: "Brightening since June 2026"
    value: "0.042 +- 0.015 mag, not proven: two hot control stars change by 0.036 and 0.039"
---

## Findings

**The 2024 fade is real as far as ASAS-SN can show it. New: it repeats the 2017 fade, about 6.9 years later, with the same depth and the same course so far.**

The entry says that the 2024 fade is seen by ASAS-SN only, and that all its comparison stars are much redder than the white dwarf. Such a difference in colour can produce false changes. So we added hot stars as controls.

**1. Hot stars nearby stay steady.** We measured the star again from fresh ASAS-SN data, together with the 12 comparison stars of the entry and 7 hot stars within 3.3 degrees. Plus means fainter, in magnitudes.

| | Rise, 2018-19 to 2020-24 | Drop in 2024 |
|---|---|---|
| WD J0445-3855 | -0.120 ± 0.008 | +0.107 ± 0.010 |
| Hot star of the same brightness, 0.7 degrees away | -0.003 ± 0.008 | +0.004 ± 0.008 |
| 7 hot stars, largest change | -0.025 | -0.018 |
| 12 redder stars, largest change | +0.017 | +0.013 |
| WD J0445-3855 against hot stars only | -0.110 ± 0.010 | +0.117 ± 0.010 |

The entry gives 0.114 ± 0.006 for the drop.

**2. The star returned fully after the first fade.** The entry left this open, because ASAS-SN changed its filter in between. We tied Gaia to ASAS-SN green with 25 Gaia visits from late 2017 to January 2020. On this scale the star was at -0.10 to -0.11 before the 2017 fade and at -0.10 to -0.14 in 2020 to 2024. So it came back to about the old level.

**3. The two fades look alike.** Gaia puts the first drop between 27 June and 6 August 2017. The second lies between about 20 April and early August 2024. The time between them is 6.9 years (6.7 to 7.1). The table compares the star at the same time after each drop, in magnitudes against the 2018-19 level.

| Years after the drop | First fade, Gaia | First fade, ASAS-SN | Second fade, ASAS-SN |
|---|---|---|---|
| 1.4 to 0.7 before | -0.108 ± 0.005 | no data | -0.137 ± 0.019 |
| 0.7 to 0 before | -0.114 ± 0.002 | no data | -0.103 ± 0.012 |
| 0.1 to 0.55 | -0.021 ± 0.002 | -0.024 ± 0.008 | -0.032 ± 0.011 |
| 0.55 to 1.3 | -0.007 ± 0.007 | -0.022 ± 0.014 | -0.011 ± 0.013 |
| 1.3 to 1.8 | -0.015 ± 0.003 | -0.003 ± 0.008 | -0.004 ± 0.013 |
| 1.8 to 2.55 | -0.040 ± 0.004 | -0.047 ± 0.010 | -0.047 ± 0.014 |

Each time the star drops within a few months, stays faint for about two years, and then starts to return.

**4. A second case.** We recently found the same for another hot white dwarf, [PHL 1494](https://skydex.org/phl-1494): two fades of equal shape, 7.0 years apart, in ZTF data. A third one, [KUV 21168+7338](https://skydex.org/kuv-21168-7338), dropped in 2018 but did not repeat after seven years.

**5. What to expect if the pattern continues.** This is a forecast to test, not a result.

| Period | Level against 2018-19 |
|---|---|
| Until about mid 2027 | slowly brighter, by 0.04 to 0.07 mag |
| Late 2027 to 2030 | bright again, by 0.10 to 0.13 mag |
| 2031.0 to 2031.7 | next drop of about 0.11 mag |

## Controls

- **The brightening of 2026 is not proven.** The entry mentions a possible brightening since June 2026. In our measurement, with usable data to mid November 2026 as in the entry, it is 0.042 ± 0.015 mag, or 0.029 ± 0.013 against the hot stars. But two of the seven hot stars brighten by 0.036 and 0.039 mag in the same months. It fits the pattern, but the pattern does not rest on it.
- **Date of the 2024 drop.** A fit of a single step to the ASAS-SN data alone gives 2024.17 to 2024.53 (68%). The narrower range above uses the last bright and the first faint weeks. ASAS-SN has only 2 usable camera-nights between 2024.31 and 2024.50.
- **Other telescopes.** We searched for a second survey of the 2024 drop. The public DECam images of this star end in December 2018, and Gaia DR4 ends in January 2020. We did not check ATLAS, which needs an account, or measure the TESS data.

## Limits

- Two fades do not prove a cycle. The data cover about 12 years, so two fades in them can hardly be much more than ten years apart. An interval of seven years in two stars may be chance.
- The first drop and the level before it come from Gaia, the second from ASAS-SN. The link between them has a scatter of 0.016 mag per visit.
- Hot stars can vary themselves, and Gaia flags most of the seven as variable. We use them only because they stay steady here.
- Four of the seven hot stars are covered by only some of the cameras.
- The errors describe random scatter. The other stars show that slow errors of 0.01 to 0.02 mag remain.

## Next steps

- ATLAS forced photometry could confirm the 2024 drop and date it better.
- Watch the star in 2027: a return to the bright level would be the first real test of the pattern.
- Search other hot white dwarfs for pairs of fades about seven years apart, and count how many show other intervals.
