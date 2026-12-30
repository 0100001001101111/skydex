---
parent: kuv-21168-7338
id: the-drop-is-real-and-has-not-repeated-after-seven-years
title: "The 2018 drop is real, and it did not repeat after seven years"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The July 2018 drop is in the ZTF pixels in circles of every size. Unlike PHL 1494, this white dwarf showed no second drop seven years later. ASAS-SN hints at a new fading of about 0.03 mag since October 2026, which is not yet proven."
reproduce:
  command: cd findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/run.sh
      label: "Runs every test"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/cut.py
      label: "Downloads the image cutouts"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/phot.py
      label: "Brightness from the pixels"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/ana.py
      label: "Change by period, colour and circle size"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/ana.txt
      label: "Its output"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/season.csv
      label: "The same as a table"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/field.py
      label: "Neighbours and other blue stars in ZTF"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/fieldsum.csv
      label: "Its table"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/extra.py
      label: "Airmass, placebo dates, ASAS-SN windows, search for a repeat"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/extra.txt
      label: "Its output"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/asget.py
      label: "Downloads the ASAS-SN light curves"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/asan.py
      label: "ASAS-SN nightly values"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/asan.txt
      label: "Its output"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/late.py
      label: "Late 2026 in ASAS-SN, year by year"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/late.txt
      label: "Its output"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/p_zr.csv
      label: "Plot: red"
    - path: findings/followups/kuv-21168-7338/code/the-drop-is-real-and-has-not-repeated-after-seven-years/p_zg.csv
      label: "Plot: green"
  data_inputs: "ZTF images and light curves (IRSA); Gaia DR4 source table; ASAS-SN Sky Patrol V3 light curves (release 85548276addd484b)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Fainter than in 2022 to 2024 by (hundredths of a magnitude)"
  series:
    - label: "ZTF red"
      color: "#C2410C"
      style: points
      points:
        - [2018.35, -0.26]
        - [2018.474, 0.57]
        - [2018.597, 3.52]
        - [2018.72, 3.82]
        - [2018.843, 4.29]
        - [2018.966, 3.08]
        - [2019.336, 1.43]
        - [2019.459, 2.44]
        - [2019.582, 1.82]
        - [2019.706, 2.27]
        - [2019.829, 2.27]
        - [2019.952, 2.38]
        - [2020.075, 1.73]
        - [2020.322, 2.55]
        - [2020.445, 2.3]
        - [2020.568, 2.32]
        - [2020.691, 2.46]
        - [2020.815, 2.78]
        - [2020.938, 4.1]
        - [2021.061, 4.82]
        - [2021.307, 1.99]
        - [2021.431, 1.59]
        - [2021.554, 1.06]
        - [2021.677, 1.02]
        - [2021.8, 1.06]
        - [2021.923, 1.63]
        - [2022.293, 0.41]
        - [2022.416, 0.43]
        - [2022.539, -0.13]
        - [2022.663, 0.27]
        - [2022.786, -0.02]
        - [2022.909, -0.45]
        - [2023.032, -0.95]
        - [2023.279, -0.01]
        - [2023.402, -1.23]
        - [2023.525, -0.41]
        - [2023.648, -0.06]
        - [2023.771, 0.69]
        - [2023.895, 1.53]
        - [2024.387, 0.45]
        - [2024.511, 0.07]
        - [2024.634, -0.11]
        - [2024.757, 0.51]
        - [2024.88, 0.77]
        - [2025.003, 1.13]
        - [2025.25, 0.96]
        - [2025.373, -1.06]
        - [2025.496, 0.44]
        - [2025.619, 0.72]
        - [2025.743, 0.37]
    - label: "ZTF green"
      color: "#2855A7"
      style: points
      points:
        - [2018.35, 3.02]
        - [2018.474, 2.29]
        - [2018.597, 5.38]
        - [2018.72, 5.03]
        - [2018.843, 4.7]
        - [2018.966, 4.75]
        - [2019.336, 3.27]
        - [2019.459, 2.62]
        - [2019.582, 2.27]
        - [2019.706, 3.02]
        - [2019.829, 3.13]
        - [2019.952, 2.42]
        - [2020.322, 2.35]
        - [2020.445, 2.2]
        - [2020.568, 2.73]
        - [2020.691, 3.36]
        - [2020.815, 2.67]
        - [2020.938, 2.89]
        - [2021.061, 5.43]
        - [2021.307, 2.43]
        - [2021.431, 1.1]
        - [2021.554, 2.02]
        - [2021.677, 1.64]
        - [2021.8, 1.57]
        - [2021.923, 3.59]
        - [2022.293, -0.05]
        - [2022.416, -0.13]
        - [2022.539, 0.63]
        - [2022.663, 0.43]
        - [2022.786, -0.43]
        - [2022.909, -1.46]
        - [2023.402, -2.0]
        - [2023.525, -0.26]
        - [2023.648, 0.06]
        - [2023.771, 0.69]
        - [2023.895, 1.59]
        - [2024.387, 0.22]
        - [2024.511, 0.04]
        - [2024.634, -0.24]
        - [2024.757, -0.49]
        - [2024.88, -0.35]
        - [2025.003, 1.7]
        - [2025.25, 0.68]
        - [2025.373, -0.8]
        - [2025.496, 0.14]
        - [2025.619, 0.22]
        - [2025.743, 1.05]
evidence:
  - label: "Drop in July 2018, red pixels"
    value: "0.038, 0.039, 0.040 and 0.044 mag in circles of 1.5, 2.5, 4 and 6 pixels"
  - label: "Largest step at 199 placebo dates in 2022 to 2026, red"
    value: "0.015 mag (real step: 0.035 in the same data)"
  - label: "Drop in ASAS-SN, repeated here"
    value: "0.045 +- 0.009 mag; 8 comparison stars at most 0.013, 3 other blue stars at most 0.009"
  - label: "Repeat seven years later (2025)"
    value: "none: red -0.004 +- 0.002, green -0.001 +- 0.002 mag against 2024"
  - label: "Since October 2026, ASAS-SN"
    value: "+0.033 +- 0.010 mag from two cameras; the star itself wandered by up to 0.034 in quiet years"
---

## Findings

**The drop of July 2018 is real. It did not repeat seven years later. There is a hint of a new fading since October 2026, but it is not proven.**

The entry asks whether the dimming repeats. The question matters because another hot white dwarf, [PHL 1494](https://skydex.org/phl-1494), dropped in 2018 and again about seven years later with the same shape.

**1. The drop is in the pixels.** We measured the star in 466 ZTF images against 12 comparison stars in the same images. The table shows the change from spring 2018 to July to November 2018. Plus means fainter, in magnitudes.

| Circle | Red | Largest rise of a comparison star, red | Green |
|---|---|---|---|
| 1.5 pixels | +0.038 ± 0.006 | 0.008 | +0.019 ± 0.015 |
| 2.5 pixels | +0.039 ± 0.004 | 0.012 | +0.038 ± 0.009 |
| 4 pixels | +0.040 ± 0.003 | 0.015 | +0.045 ± 0.005 |
| 6 pixels | +0.044 ± 0.002 | 0.021 | +0.045 ± 0.004 |

Red is the firm result. It agrees with the entry (0.038 ± 0.004). Green agrees too, but proves less: some faint, very red comparison stars shift by as much or more there.

**2. It is not a usual fluctuation.** We slid the same two time windows through the quiet years 2022 to 2026, in ZTF's own light curve.

| | Step in July 2018 | Largest step at other dates | Dates tried (overlapping) |
|---|---|---|---|
| Red | +0.035 | +0.015 | 199 |
| Green | +0.028 | +0.016 | 171 |

These steps are not corrected for airmass, so green is smaller than in the entry.

**3. ASAS-SN shows it too.** From fresh downloads, the drop is 0.045 ± 0.009 mag in green (entry: 0.053 ± 0.006, with slightly different windows). Eight comparison stars change by at most 0.013 mag. Three other blue stars, which the entry did not have, change by at most 0.009 mag.

**4. No second drop in 2025.** A repeat like that of PHL 1494 (6.6 to 7.4 years) would have come between February and December 2025. The star stayed level:

| Pixels, 2.5-pixel circle | Red | Green |
|---|---|---|
| April to November 2025 | -0.004 ± 0.002 | -0.001 ± 0.002 |
| December 2025 | -0.010 ± 0.005 | -0.005 ± 0.008 |

Both are measured against May 2024 to January 2025. The last interval has only 5 or 6 images.

**5. A hint of a new fading since October 2026.** The entry mentions a possible fading in late 2026 and does not count it. We extended the ASAS-SN data to 16 December 2026 and compared October to December with January to September of the same year.

| Camera | Star | Typical change of 8 comparison stars | Three blue stars |
|---|---|---|---|
| br | +0.023 ± 0.010 | 0.010 | +0.022, -0.019, +0.006 |
| cB | +0.045 ± 0.014 | 0.006 | +0.003, 0.000 (one not covered) |
| both | +0.033 ± 0.010 | | |

This looks like three sigma, but the same comparison in quiet years shows how far ASAS-SN wanders on this star. Eight such values from 2019 to 2025 have a typical size of 0.018 mag and reach -0.034. The value of camera cB is larger than all eight; that of br is not. So we call it a hint. ZTF cannot decide yet: its public images of this star end in January 2026.

## Controls

- **Neighbours.** The 14 nearest suitable stars in ZTF change by at most 0.008 mag in red in July 2018.
- **Other blue stars in ZTF.** Seven other blue stars change by -0.006 to +0.027 mag in red and by -0.006 to +0.040 mag in green. The largest values belong to one star that is about six times fainter. Three of the seven, all in one neighbouring field, rise by 0.017 mag or more in green. So ZTF's green light may carry an error that depends on colour, up to about the size of the drop. Red, Gaia and ASAS-SN do not rest on it.
- **Airmass and seeing.** After a correction for both, the drop is 0.039 ± 0.004 in red and 0.032 ± 0.006 in green.

## Limits

- **A small extra dip around December 2020 is not claimed.** The star looks 0.018 ± 0.003 mag fainter in red than in the months around it. But the value halves in wide circles, airmass was higher, and a comparison star reaches 0.009.
- One missing repeat does not exclude a longer or irregular cycle. If the hint of late 2026 is real, it comes a little over eight years after the first drop.
- We looked at late 2026 because the entry had pointed to it, so it was not a blind test.
- Comparison stars are all redder than the star, as the entry says.
- 64 of the 530 chosen images could not be downloaded.

## Next steps

- Look at the ZTF images from summer 2026 onward when they are released. A fading of 0.03 mag would show clearly in red.
- A few nights of careful photometry in early 2027 would also settle it.
