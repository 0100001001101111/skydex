---
parent: j1512-1843-radio-brightening
id: fading-since-2018-while-j0440-still-rises
title: "J1512-1843 has more than halved in radio since 2018, while its sibling J0440+2314 is still rising"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We measured five of the brightened radio galaxies in every VLASS pass up to January 2026. J1512-1843 fell from 22 to 10 mJy at 3 GHz, and an infrared flare faded too. J0440+2314 rose from 7 to 12 mJy. The other three changed by a quarter or less."
reproduce:
  command: cd findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/run.sh
      label: "Runs every test"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/cadc.py
      label: "Lists the VLASS images"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/dlf.py
      label: "Downloads them"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/casda.py
      label: "Downloads the RACS catalogues"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/dates.py
      label: "Dates of the RACS images"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/dates.txt
      label: "Its output"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/flux.py
      label: "Helper: fits the beam to a source"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/flux2.py
      label: "Main test: every VLASS pass"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/flux2.txt
      label: "Its output"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/flux.csv
      label: "Table of the sources"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/neighbours.csv
      label: "Table of the neighbours"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/control.py
      label: "How much neighbours change"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/control.txt
      label: "Its output"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/near.py
      label: "Neighbours by distance"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/near.txt
      label: "Its output"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/lowr.py
      label: "RACS-low 2020 against 2022"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/lowr.txt
      label: "Its output"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/wise.py
      label: "Infrared and optical light curves"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/wise.txt
      label: "Its output"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/wisen.py
      label: "Infrared control stars"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/wisen.txt
      label: "Its output"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/p_J1512.csv
      label: "Plot: J1512"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/p_J0440.csv
      label: "Plot: J0440"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/p_J0142.csv
      label: "Plot: J0142"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/p_J1059.csv
      label: "Plot: J1059"
    - path: findings/followups/j1512-1843-radio-brightening/code/fading-since-2018-while-j0440-still-rises/p_J0753.csv
      label: "Plot: J0753"
  data_inputs: "VLASS quick-look images of all passes (CADC); RACS-low 1 and 2, RACS-mid and RACS-high catalogues (CASDA); AllWISE, NEOWISE and ZTF (IRSA)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Brightness at 3 GHz (mJy)"
  series:
    - label: "J1512-1843"
      color: "#C2410C"
      style: line
      points:
        - [2018.099, 22.11]
        - [2020.824, 16.86]
        - [2023.438, 14.2]
        - [2026.082, 9.66]
    - label: "J0440+2314"
      color: "#2855A7"
      style: line
      points:
        - [2019.222, 7.0]
        - [2021.901, 9.96]
        - [2024.496, 11.82]
    - label: "J0142-3723"
      color: "#15803D"
      style: line
      points:
        - [2018.096, 14.46]
        - [2020.83, 14.0]
        - [2023.427, 12.17]
        - [2026.074, 13.22]
    - label: "J1059-0855"
      color: "#7C3AED"
      style: line
      points:
        - [2018.088, 17.57]
        - [2020.901, 21.7]
        - [2023.238, 19.53]
    - label: "J0753+4541"
      color: "#6B7280"
      style: line
      points:
        - [2019.372, 10.42]
        - [2021.898, 8.2]
        - [2024.435, 10.14]
evidence:
  - label: "J1512-1843 at 3 GHz"
    value: "22.1 ± 2.1 mJy (Feb 2018) to 9.7 ± 0.8 mJy (Jan 2026)"
  - label: "J0440+2314 at 3 GHz"
    value: "7.0 ± 0.3 mJy (Mar 2019) to 11.8 ± 0.7 mJy (Jun 2024)"
  - label: "J0440+2314 at 0.89 GHz"
    value: "6.6 ± 1.1 mJy (2020) to 12.4 ± 1.0 mJy (2022)"
  - label: "Neighbours, last pass over first"
    value: "59 sources, 0.72 to 1.63"
  - label: "J1512-1843 in the infrared (W2)"
    value: "0.35 mag brighter in 2019-2020 than in 2014, then 0.12 mag fainter by 2024"
---

## Findings

**J1512-1843 is fading. At 3 GHz it fell from 22 mJy in February 2018 to 10 mJy in January 2026. Another source from the same search, J0440+2314, does the opposite: it has kept rising, from 7 to 12 mJy.**

The entries compare the 1990s with one pass of the VLASS survey (2017-2019) and with RACS (2020-2022). VLASS has since come back two or three times. We measured this source and four others by the same author in every pass: [J0440+2314](https://skydex.org/j0440-2314-radio-brightening), [J0142-3723](https://skydex.org/j0142-3723-radio-brightening), [J1059-0855](https://skydex.org/j1059-0855-radio-brightening) and [J0753+4541](https://skydex.org/j0753-4541-radio-brightening).

| Source | Pass 1 | Pass 2 | Pass 3 | Pass 4 | Last / first |
|---|---|---|---|---|---|
| J1512-1843 | 22.1 ± 2.1 (Feb 2018) | 16.9 ± 1.5 (Oct 2020) | 14.2 ± 1.1 (Jun 2023) | 9.7 ± 0.8 (Jan 2026) | 0.44 |
| J0440+2314 | 7.0 ± 0.3 (Mar 2019) | 10.0 ± 0.5 (Nov 2021) | 11.8 ± 0.7 (Jun 2024) | - | 1.69 |
| J0142-3723 | 14.5 ± 1.0 (Feb 2018) | 14.0 ± 0.8 (Oct 2020) | 12.2 ± 0.3 (Jun 2023) | 13.2 ± 0.8 (Jan 2026) | 0.91 |
| J1059-0855 | 17.6 ± 0.3 (Feb 2018) | 21.7 ± 0.6 (Nov 2020) | 19.5 ± 0.9 (Mar 2023) | - | 1.11 |
| J0753+4541 | 10.4 ± 0.3 (May 2019) | 8.2 ± 0.4 (Nov 2021) | 10.1 ± 0.4 (Jun 2024) | - | 0.97 |

Values are in mJy at 3 GHz, corrected with neighbours in the same image. The errors are the scatter of those neighbours.

**1. All five are still there.** So all five are lasting sources and not short flashes.

**2. J1512-1843 had an infrared flare at about the same time.** The WISE satellite saw it brighten by 0.28 mag (W1) and 0.35 mag (W2) between 2014 and 2018-2020. It then faded by about 0.19 and 0.12 mag until 2024. Ten nearby stars stay within 0.04 (W1) and 0.14 mag (W2). The radio fall and the infrared fall overlap in time. That fits a flare in an active nucleus, one of the two explanations in the entry. A jet that is still growing is less likely, at least at 3 GHz.

**3. J0440+2314 also rose at a lower frequency.** At 0.89 GHz the RACS-low catalogues give 6.6 ± 1.1 mJy in spring 2020 and 12.4 ± 1.0 mJy in spring 2022. None of 43 neighbours rose as much. Its infrared light shows no clear flare.

**4. What this means for the spectra.** The entries put surveys from different years together.

- J1512-1843: 24 mJy at 3 GHz is from 2018 and 14.4 mJy at 1.37 GHz is from 2022. In 2022-2023 the two frequencies were about equal, so the steep climb towards 3 GHz came mostly from the different dates. The drop towards low frequencies is real: 6.7 ± 0.6 mJy at 0.89 GHz in April 2022, two months before the 14.4 mJy.
- J0440+2314: the peak near 1.4 GHz rests on values from 2019, 2020 and 2021, while the source was rising. With the values nearest to 2021-2022 (12.4, 14.5, 12.1 and 10.0 mJy at 0.89, 1.37, 1.66 and 3 GHz) the peak is much weaker.

| 0.89 GHz (mJy) | 2020 | 2022 | Ratio, corrected | Neighbours: scatter |
|---|---|---|---|---|
| J0440+2314 | 6.6 ± 1.1 | 12.4 ± 1.0 | 1.84 | 0.10 |
| J0142-3723 | 9.7 ± 1.2 | 14.0 ± 1.0 | 1.45 | 0.06 |
| J1059-0855 | 8.8 ± 1.3 | 10.6 ± 0.8 | 1.28 | 0.13 |
| J1512-1843 | 5.8 ± 1.0 | 6.7 ± 0.6 | 1.21 | 0.06 |

J0142-3723 rose at 0.89 GHz but not at 3 GHz. The rises of the last two are within twice their own errors.

## Controls

- **Neighbours at 3 GHz.** 59 compact sources in the same images were measured in the same way. Their last pass over their first lies between 0.72 and 1.63. J1512-1843 (0.44) and J0440+2314 (1.69) are both outside, but the single highest neighbour, at 1.63, comes close to J0440+2314. That neighbour is in the J1512 field. In the field of J0440+2314 itself the highest is 1.24.
- **Steady change.** J1512-1843 falls by 10% a year; its 16 neighbours scatter by 2% a year, the largest by 6%. J0440+2314 rises by 10% a year; its 11 neighbours scatter by 2%, the largest by 4%.
- **Only close neighbours.** With the 7 sources within 20 arcmin, J1512-1843 goes 21.1, 16.4, 14.9, 10.0 mJy.
- **Other ways to measure.** Peak values and total values give the same fall for J1512-1843 (17.5 to 8.3 and 24.6 to 10.2) and the same rise for J0440+2314.
- **Against the entries.** Our uncorrected totals in the first pass (23.6, 6.9, 16.2, 18.4 and 10.1 mJy) agree with the five entries (24.0, 6.9, 16.8, 18.3 and 10.1).

## Limits

- Quick-look images are not made for precise brightness. The field of J1512-1843 is the worst of the five: its neighbours scatter by up to 1.8 between their highest and lowest pass. Trust the overall fall, not the exact value of one pass.
- The changes of J0142-3723, J1059-0855 and J0753+4541 at 3 GHz (up to 1.27 between highest and lowest) are not clearly larger than those of some neighbours. We do not claim that they vary.
- For J0440+2314 in 2020 the entry gives 9.7 ± 1.7 mJy, which is the sum of two catalogue components. One lies on the source (6.6 ± 1.1 mJy, 0.7 arcsec away), the other 35 arcsec north (3.1 ± 1.3 mJy). We use only the first. With the entry's value the rise would be 1.3 and not convincing at 0.89 GHz. The rise at 3 GHz does not depend on this.
- We did not test the comparison with the 1990s, and we have no new value at 1.4 GHz. J1512-1843 may still be about three times above its old limit there, if its spectrum has not changed.
- We looked at five sources and report the two that changed most.

## Next steps

- RACS observed all five again at 1.37 GHz between October 2024 and August 2025 (for example SB75445 for J1512-1843 and SB67315 for J0440+2314). The files need a CSIRO login, which we did not use. They would show directly how much of the brightening is left.
- J0440+2314 is worth observing now, at several frequencies on one day, together with a spectrum for its distance.
