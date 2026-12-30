---
parent: wdj1108-1547
id: decam-confirms-2019-and-a-new-fade-in-2023-24
title: "The star faded again in 2023 and 2024, and DECam confirms the 2019 fade that only Gaia had seen"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "DECam images not used by the entry show this white dwarf candidate 0.21 mag faint in March 2023 and 0.16 mag in January 2024. Hundreds of ZTF images added up show the same fade. DECam also has the star faint in June 2019, four days before a Gaia visit that shows the same."
reproduce:
  command: cd findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/run.sh
      label: "Runs every test"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/decam_find.py
      label: "Finds and downloads DECam images (script of the entry wdj0445-3855, position changed)"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/dphot.py
      label: "DECam: brightness from the pixels"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/dana.py
      label: "DECam: calibration and control stars"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/dana.txt
      label: "Its output"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/decam.csv
      label: "DECam results as a table"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/shape.py
      label: "DECam: is the star whole in each image"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/shape.txt
      label: "Its output"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/cut.py
      label: "Downloads the ZTF cutouts"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/phot.py
      label: "ZTF: brightness from the pixels"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/zana.py
      label: "ZTF: sum per season, three circle sizes"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/zana.txt
      label: "Its output"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/zfade.py
      label: "ZTF: test of the 2022-24 fade"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/zfade.txt
      label: "Its output"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/p_ps1.csv
      label: "Plot: Pan-STARRS"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/p_gaia.csv
      label: "Plot: Gaia"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/p_decam.csv
      label: "Plot: DECam"
    - path: findings/followups/wdj1108-1547/code/decam-confirms-2019-and-a-new-fade-in-2023-24/p_ztf.csv
      label: "Plot: ZTF"
  data_inputs: "DECam images (NOIRLab Astro Data Archive); ZTF images (IRSA); Pan-STARRS DR2 mean magnitudes; Gaia DR4 source table; table of the entry"
plot:
  mode: scatter
  x_label: "Year (after 2000)"
  y_label: "Fainter than normal by (hundredths of a magnitude)"
  series:
    - label: "Pan-STARRS (entry)"
      color: "#6B7280"
      style: points
      points:
        - [10.2, 3.8]
        - [10.21, -3.7]
        - [10.21, 11.0]
        - [10.37, -1.6]
        - [11.02, 14.7]
        - [11.12, 0.0]
        - [11.31, 1.6]
        - [12.02, 15.1]
        - [12.2, 28.7]
        - [12.22, 22.9]
        - [12.27, 12.4]
        - [12.4, -5.8]
        - [12.99, 29.7]
        - [13.18, -1.6]
        - [13.18, 3.9]
        - [13.35, 1.6]
        - [13.43, 12.7]
        - [13.96, 51.3]
        - [14.07, 27.0]
        - [14.12, 18.3]
        - [14.17, 37.2]
        - [14.19, 48.7]
        - [15.04, -1.6]
        - [15.08, 1.2]
        - [15.08, -1.2]
        - [15.09, 4.0]
    - label: "Gaia (entry)"
      color: "#2855A7"
      style: points
      points:
        - [14.58, 0.7]
        - [14.84, -1.9]
        - [14.88, -4.3]
        - [15.33, -0.8]
        - [15.38, 3.2]
        - [15.87, 2.4]
        - [15.92, 0.0]
        - [16.01, 2.6]
        - [16.35, -0.4]
        - [16.42, 0.8]
        - [16.5, 2.2]
        - [16.89, -0.4]
        - [16.96, 3.3]
        - [17.03, 4.8]
        - [17.38, -4.0]
        - [17.46, -5.4]
        - [17.53, -0.2]
        - [17.92, 11.5]
        - [18.0, 11.7]
        - [18.06, 8.6]
        - [18.41, 8.4]
        - [18.5, 7.7]
        - [18.56, 18.7]
        - [18.83, 3.9]
        - [18.84, 5.4]
        - [18.95, -2.3]
        - [19.04, 2.4]
        - [19.08, 8.9]
        - [19.44, 17.5]
        - [19.55, 20.0]
        - [19.59, 30.5]
        - [19.83, 16.5]
        - [19.95, 10.7]
        - [20.05, 13.1]
    - label: "DECam (new)"
      color: "#C2410C"
      style: points
      points:
        - [14.19, 38.8]
        - [14.19, 35.4]
        - [16.38, 0.9]
        - [16.38, -2.5]
        - [16.38, 0.0]
        - [16.38, 0.0]
        - [19.07, 1.4]
        - [19.08, 3.9]
        - [19.12, 5.8]
        - [19.43, 13.3]
        - [20.1, 6.5]
        - [21.1, 1.5]
        - [23.17, 21.0]
        - [24.03, 16.1]
    - label: "ZTF, sums (new)"
      color: "#0F766E"
      style: points
      points:
        - [18.29, 16.5]
        - [19.01, 7.1]
        - [19.28, 17.2]
        - [20.2, 15.7]
        - [21.04, 10.2]
        - [21.31, 15.3]
        - [22.26, 10.8]
        - [23.0, 23.1]
        - [23.3, 26.9]
        - [24.05, 28.5]
        - [24.3, 25.2]
        - [25.04, 15.9]
        - [25.28, 18.1]
        - [26.04, 17.6]
        - [26.21, 15.7]
evidence:
  - label: "3 March 2023, DECam red"
    value: "0.21 +- 0.02 mag fainter than normal"
  - label: "11 January 2024, DECam green"
    value: "0.16 +- 0.02 mag fainter than normal"
  - label: "Late 2022 to mid 2024, ZTF"
    value: "0.120 +- 0.023 mag fainter than in the other seasons; 18 field stars at most 0.039; 0 of 2000 shuffles"
  - label: "7 June 2019, DECam green"
    value: "0.13 +- 0.03 mag (Gaia on 11 June: 0.18 +- 0.03)"
  - label: "Control stars in the same DECam images"
    value: "typical change 0.005 to 0.010 mag"
---

## Findings

**The entry follows this star to January 2020. Later images show that it faded again in 2023 and 2024. DECam also confirms the 2019 fade, which rested on Gaia alone.**

The entry used DECam only up to 2015 and set ZTF aside as too noisy for so faint a star. We measured DECam images from 2014 to 2024 and added up 442 ZTF images. Plus means fainter, in magnitudes.

**1. DECam.** Normal light is the level of May 2016, when Gaia saw the star steady.

| Date | Colour | Fainter than normal | Gaia nearby |
|---|---|---|---|
| 11 Mar 2014 | green | +0.39 ± 0.04 | none (entry, from DECam: 0.43) |
| 28 Jan 2019 | red | +0.01 ± 0.02 | +0.02 ± 0.02 (17 Jan) |
| 29 Jan 2019 | red | +0.04 ± 0.02 | +0.09 ± 0.02 (31 Jan) |
| 14 Feb 2019 | green | +0.06 ± 0.02 | |
| **7 Jun 2019** | green | **+0.13 ± 0.03** | +0.18 ± 0.03 (11 Jun) |
| 6 Feb 2020 | green | +0.06 ± 0.02 | +0.13 ± 0.02 (18 Jan) |
| 5 Feb 2021 | near-infrared (i) | +0.02 ± 0.05 | no data |
| **3 Mar 2023** | red | **+0.21 ± 0.02** | no data |
| **11 Jan 2024** | green | **+0.16 ± 0.02** | no data |

Gaia's rise and fall in 2019 show up in DECam as well, a little weaker. The last two rows are new fades.

**2. ZTF sees the new fade too.** One ZTF image is too noisy, but the sum of many is not. We compared late 2022 to mid 2024 with all other seasons from 2018 to 2026.

| | Star | 18 field stars of similar brightness |
|---|---|---|
| Green | +0.140 ± 0.034 | -0.188 to +0.136 (typically 0.067) |
| Red | +0.103 ± 0.032 | -0.043 to +0.022 (typically 0.017) |
| Both | +0.120 ± 0.023 | -0.039 to +0.034 |

If the images are shuffled at random, none of 2000 trials gives as large a value. Red carries the proof; green is weak on its own, because field stars shift by as much.

**3. How long it lasted.** ZTF in shorter periods, against the mean of 2018 to 2022:

| Period | Change |
|---|---|
| Late 2021 to mid 2022 | -0.02 ± 0.03 |
| Late 2022 to early 2023 | +0.11 ± 0.06 |
| Spring 2023 | +0.15 ± 0.04 |
| Late 2023 to early 2024 | +0.16 ± 0.05 |
| Spring 2024 | +0.13 ± 0.04 |
| Late 2024 to early 2025 | +0.03 ± 0.03 |
| Late 2025 to mid 2026 | +0.04 ± 0.02 |

So the star was faint in every period from late 2022 to mid 2024, and mostly recovered afterwards. The data do not show whether it was one long fade or several short ones.

## Controls

- **Control stars in DECam.** In the exposures of the table, 6 to 19 field stars of similar brightness, measured the same way, typically differ from their own middle value by 0.005 to 0.023 mag, and by 0.04 in February 2021.
- **The star's image is whole.** In two DECam exposures of March 2021 the archive's processing has wiped out many faint stars, this one included. This probably happened because sharp stars were taken for cosmic rays. It would look like a very deep fade, so we excluded both. A cloudy exposure of 14 May 2016 is also left out. In all other exposures used, the star has the same profile as its neighbours.
- **Circle size.** The new DECam fades are 0.21 to 0.23 and 0.16 to 0.18 mag in three circles. In ZTF, circles of 1.5, 2 and 2.5 pixels agree within about 0.04 mag in green and red.

## Limits

- The two 2016 exposures in each colour set the normal level. They agree within 0.03 mag.
- The star is bluer than most field stars. We used one colour correction per filter for all dates, so an error in it would shift all dates alike.
- In the z band DECam has no image at normal light. From January and February 2019 to 8 January 2024 the star faded there by only 0.03 ± 0.04 mag. This may be less than in green three days later, but the errors are too large to tell.
- ZTF alone does not give the normal level. Tied to Gaia in 2018 to 2020, the star was still about 0.1 to 0.2 mag below normal in 2020 to 2022 and after 2024. The DECam image of February 2021 shows it near normal. This remains open.
- 77 of 639 ZTF images could not be downloaded, so we had 562. Of these, 442 green and red ones were good enough. The rest are cloudy or in the i band, which is too noisy here.
- Several DECam images of 24 to 28 December 2026 exist, but they are not public yet.

## Next steps

- The December 2026 DECam images will show the present state once they are released.
- A spectrum is still missing. It would show whether this is a white dwarf with debris.
- Deeper monitoring, for example with Rubin, could follow single fades.
