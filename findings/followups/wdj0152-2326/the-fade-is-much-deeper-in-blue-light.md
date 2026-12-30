---
parent: wdj0152-2326
id: the-fade-is-much-deeper-in-blue-light
title: "The star turned redder as it faded, as if behind dust, and it probably changed within minutes"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "DECam images in four filters show that the fade is deepest in green and shallowest in the near-infrared. The entry says the colour changed little. On 23 November 2017 the star also seems to have brightened by 15% within six minutes. Both fit passing dust."
reproduce:
  command: cd findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/run.sh
      label: "Runs every test"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/decam_find.py
      label: "Finds and downloads DECam images (script of the entry wdj0445-3855, position changed)"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/dphot.py
      label: "DECam: brightness from the pixels"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/dana.py
      label: "DECam: calibration against field stars"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/dana.txt
      label: "Its output"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/decam.csv
      label: "DECam results as a table"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/tests.py
      label: "Colour and minute-scale tests against field stars"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/tests.txt
      label: "Its output"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/colour.csv
      label: "Depth by period and filter"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/pos.py
      label: "Position of the light when faint"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/pos.txt
      label: "Its output"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/cut.py
      label: "Downloads the ZTF cutouts"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/phot.py
      label: "ZTF: brightness from the pixels"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/zana.py
      label: "ZTF: sums per season"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/zana.txt
      label: "Its output"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/zseason.csv
      label: "The same as a table"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/p_g.csv
      label: "Plot: green"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/p_r.csv
      label: "Plot: red"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/p_i.csv
      label: "Plot: near-infrared i"
    - path: findings/followups/wdj0152-2326/code/the-fade-is-much-deeper-in-blue-light/p_z.csv
      label: "Plot: near-infrared z"
  data_inputs: "DECam images (NOIRLab Astro Data Archive); ZTF images (IRSA); Pan-STARRS DR2 mean magnitudes; Gaia DR4 source table"
plot:
  mode: scatter
  x_label: "Year (after 2000)"
  y_label: "Brightness in percent of normal"
  series:
    - label: "Green (g)"
      color: "#15803D"
      style: points
      points:
        - [14.674, 100.0]
        - [15.032, 95.8]
        - [15.726, 99.6]
        - [16.76, 72.8]
        - [16.824, 73.0]
        - [17.894, 36.0]
        - [17.894, 41.4]
        - [18.03, 68.9]
        - [18.713, 16.6]
        - [18.918, 44.5]
    - label: "Red (r)"
      color: "#C2410C"
      style: points
      points:
        - [15.698, 95.0]
        - [15.791, 101.1]
        - [15.843, 104.3]
        - [16.76, 88.0]
        - [16.824, 85.0]
        - [17.894, 45.3]
        - [17.894, 53.0]
        - [18.707, 40.4]
        - [18.918, 54.1]
    - label: "Near-infrared (i)"
      color: "#7C3AED"
      style: points
      points:
        - [15.032, 100.3]
        - [15.644, 101.0]
        - [15.674, 98.6]
        - [16.747, 88.9]
        - [16.75, 91.8]
        - [17.894, 50.0]
        - [17.894, 50.4]
        - [18.096, 54.5]
        - [18.901, 44.1]
    - label: "Near-infrared (z)"
      color: "#6B7280"
      style: points
      points:
        - [14.942, 106.9]
        - [14.942, 93.0]
        - [15.674, 100.1]
        - [16.744, 100.2]
        - [16.921, 99.9]
        - [17.782, 57.7]
        - [17.833, 97.5]
        - [17.978, 66.5]
        - [18.748, 73.2]
        - [18.822, 65.8]
evidence:
  - label: "Depth in October 2016"
    value: "green 0.33, red 0.15, i 0.11, z 0.00 +- 0.05 mag"
  - label: "Depth in September and October 2018"
    value: "green 1.93, red 0.99, z 0.38 mag"
  - label: "Reddening (g-r) in exposures 2 to 4 minutes apart"
    value: "0.15 to 0.27 mag on four nights; field stars typically 0.02 to 0.04"
  - label: "23 November 2017, within 4 to 6 minutes"
    value: "15% brighter in green and 17% in red (4.3 sigma; 30 field stars at most 1.7)"
  - label: "Lowest point, ZTF 2020-21"
    value: "6 +- 5% of normal light in green, 13 +- 6% in red"
---

## Findings

**The fade and the recovery hold. New: the star became redder as it faded, and it probably changed within minutes. The entry says that the colour changed little. Its own DECam values show a change of 0.23 to 0.29 mag.**

The entry used 18 DECam exposures in green (g) and red (r). We measured the star in 38 good exposures from 2014 to 2018, including 19 in the near-infrared filters i and z. We also added up 488 ZTF images.

**1. The fade is deepest in green light.** The table shows how much fainter the star was than in 2014 and 2015, in magnitudes, each filter against itself.

| Period | Green (g) | Red (r) | i | z |
|---|---|---|---|---|
| October 2016 (z: 29 September and 3 December) | 0.33 ± 0.01 | 0.15 ± 0.02 | 0.11 ± 0.02 | 0.00 ± 0.05 |
| 23 November 2017 | 1.02 ± 0.08 | 0.77 ± 0.08 | 0.75 ± 0.04 | none |
| December 2017 to February 2018 | none | none | 0.66 ± 0.07 | 0.44 ± 0.09 |
| September and October 2018 | 1.93 ± 0.07 | 0.99 ± 0.04 | none | 0.38 ± 0.06 |
| November and December 2018 | 0.86 ± 0.02 | 0.67 ± 0.03 | 0.89 ± 0.06 | none |

The nights within a period differ, and the star varies, so single rows are not a clean colour. The next test avoids this.

**2. The same in exposures 2 to 4 minutes apart.** The colour g-r compared with normal, on every night with good exposures in both filters:

| Night | Redder by | Field stars, typical |
|---|---|---|
| 5 October 2016 | 0.19 ± 0.02 | 0.02 |
| 28 October 2016 | 0.15 ± 0.03 | 0.03 |
| 23 November 2017 | 0.25 and 0.27 (each ± 0.04) | 0.04 |
| 2 December 2018 | 0.19 ± 0.03 | 0.03 |

On these nights the fade in green is 1.3 to 2.4 times as deep as in red. Ordinary dust between the stars gives about 1.4. So small dust grains in front of the star would explain the colour. Something that blocks all colours equally would not.

**Why the entry saw little change.** It compares g-r of +0.04 to +0.10 on the faint nights with -0.03 before the fade. The -0.03 matches its Pan-STARRS values (20.54 and 20.57). Its DECam values before the fade give -0.19 (20.60 and 20.79). The two telescopes have different filters, so DECam should be compared with DECam.

**3. The star probably changed within minutes.** On 23 November 2017 DECam took each filter twice.

| Filter | Times (UT) | Second against first |
|---|---|---|
| Green | 05:22 and 05:28 | 1.15 ± 0.05 |
| Red | 05:20 and 05:24 | 1.17 ± 0.05 |
| i | 05:18 and 05:26 | 1.01 ± 0.08 |

Together this is 4.3 sigma (3.7 to 5.1 in circles of three sizes). None of 30 field stars passes 1.7 sigma. Such quick changes are known from white dwarfs with clouds of debris in close orbits. It is one night, so we call it probable.

**4. The star also changed within weeks.** In z it was at 58% of normal on 13 October 2017, at 98 ± 7% on 1 November and at 67% on 24 December. This helps with a puzzle in the entry: SkyMapper had the star bright on 6 to 21 November and DECam had it at half that on 23 November. A star that jumps like this can explain both.

**5. The lowest point and the recovery.** ZTF, from the sum of all images, in percent of the light in 2024 to 2026:

| Season | Green | Red |
|---|---|---|
| 2018-19 | 45 ± 5 | 58 ± 7 |
| 2019-20 | 22 ± 6 | 25 ± 8 |
| 2020-21 | 6 ± 5 | 13 ± 6 |
| 2021-22 | 11 ± 7 | 18 ± 6 |
| Mid 2023 | 76 ± 6 | none |
| Late 2023 to early 2024 | 88 ± 7 | none |
| Mid 2026 to October 2026 | 98 ± 10 | 97 ± 8 |

This agrees with the limits of the entry. Red is a little higher than green in every faint season (by 8 ± 4 percentage points), as in DECam.

## Controls

- **Field stars.** On the good nights 8 to 32 field stars, measured in the same way, typically stay within 0.003 to 0.024 of their usual light.
- **Position.** When the star is faint, the remaining light is still at its place, within about 0.1 arcseconds. So a neighbour does not cause the red colour, unless it is hidden right behind or beside the star.
- **Shape.** Circles of 1.0, 1.4 and 2.0 arcseconds agree within a few percent in g and r.

## Limits

- A red companion or background source at the same place would also make the faint star look redder. In October 2018 the z light was still 66 to 73%. The data do not exclude this, but such a source could not produce the quick changes.
- The normal level rests on three exposures per filter, which differ by up to 5% in g and r and 7% in z.
- The star is bluer than most field stars. This hardly matters here, because each filter is compared only with itself.
- The night of 12 January 2018 was poor and is not used for the colour. The Y images are too shallow.
- 56 of 544 ZTF images could not be downloaded. DECam has no public images of this star after December 2018.

## Next steps

- The star is bright now, so a spectrum is possible. Metal lines would point to debris.
- Fast photometry over a few hours could look for short dips.
- If it fades again, take several colours at the same time.
