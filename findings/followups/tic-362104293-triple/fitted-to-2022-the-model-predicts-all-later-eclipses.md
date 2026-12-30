---
parent: tic-362104293-triple
id: fitted-to-2022-the-model-predicts-all-later-eclipses
title: "Fitted only to data up to 2022, the third-star model predicts all 17 later eclipses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We refitted the published model without the eclipses of 2023 and 2024. It forecasts them to 1.8 minutes, while a straight clock misses by 15 and smooth curves by 25 or more. Eleven eclipses that the entry left out also fit, and the eclipses do get deeper."
reproduce:
  command: cd findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/holdout.py
      label: "Forecast: fit to 2022, predict 2023 and 2024"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/holdout.txt
      label: "Its output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/holdout.csv
      label: "The same as a table"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/smooth.py
      label: "Smooth curves without physics"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/smooth.txt
      label: "Their output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/predict.py
      label: "Predictions of the saved draws of the entry"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/predict.csv
      label: "Its output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/getspoc.py
      label: "Fetches the official light curves"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/spoc.py
      label: "Eclipse times from the official light curves"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/spoc.txt
      label: "Its output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/spoc.csv
      label: "All times"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/blind2.py
      label: "Helpers for cut eclipses"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/blind3.py
      label: "The 11 eclipses the entry left out"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/blind3.txt
      label: "Its output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/blind3.csv
      label: "The same as a table"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/get.py
      label: "Fetches the image cutouts"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/lcbase.py
      label: "Light curves from the raw images"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/cover.py
      label: "Which eclipses fall on data"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/times.py
      label: "Eclipse times from the raw images"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/times.txt
      label: "Its output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/own.csv
      label: "The same as a table"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/settings.py
      label: "Other settings"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/settings.txt
      label: "Its output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/depth.py
      label: "Depth by year and circle"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/depth.txt
      label: "Its output"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/p_blind_pri.csv
      label: "Plot: left out primary eclipses"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/p_blind_sec.csv
      label: "Plot: left out secondary eclipses"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/p_model_pri.csv
      label: "Plot: model of the entry, primary"
    - path: findings/followups/tic-362104293-triple/code/fitted-to-2022-the-model-predicts-all-later-eclipses/p_model_sec.csv
      label: "Plot: model of the entry, secondary"
  data_inputs: "TESS 2-minute light curves and full-frame images (39 sectors), Gaia DR4 visits, model code and saved draws of the entry"
plot:
  mode: scatter
  x_label: "Time (BTJD, days)"
  y_label: "Shift against a fixed clock (minutes)"
  series:
    - label: "Primary, left out by the entry"
      color: "#C2410C"
      style: points
      points:
        - [1735.92, 1.49]
        - [2807.53, 8.2]
        - [2836.5, 9.3]
        - [2923.38, 9.65]
        - [3299.89, 5.54]
        - [3531.59, -4.58]
    - label: "Secondary, left out by the entry"
      color: "#2855A7"
      style: points
      points:
        - [1803.43, 4.28]
        - [2035.13, 5.34]
        - [2730.22, -13.34]
        - [2846.07, -11.8]
        - [3367.41, 6.65]
    - label: "Model of the entry, primary"
      color: "#E39A6F"
      style: line
      points:
        - [1677.99, 2.76]
        - [1764.88, -0.38]
        - [1851.77, -3.34]
        - [1938.65, -6.01]
        - [2025.54, -8.26]
        - [2112.43, -9.92]
        - [2199.32, -10.78]
        - [2286.2, -10.65]
        - [2373.09, -9.37]
        - [2459.98, -6.9]
        - [2546.87, -3.35]
        - [2633.75, 0.92]
        - [2720.64, 5.34]
        - [2807.53, 9.22]
        - [2894.42, 11.96]
        - [2981.3, 13.17]
        - [3068.19, 12.78]
        - [3155.08, 10.98]
        - [3241.96, 8.13]
        - [3328.85, 4.64]
        - [3415.74, 0.86]
        - [3502.63, -2.97]
        - [3589.51, -6.67]
        - [3676.4, -10.16]
    - label: "Model of the entry, secondary"
      color: "#8FA9D6"
      style: line
      points:
        - [1687.58, 7.45]
        - [1774.47, 6.69]
        - [1861.36, 5.84]
        - [1948.24, 4.84]
        - [2035.13, 3.58]
        - [2122.02, 2.0]
        - [2208.91, 0.01]
        - [2295.79, -2.4]
        - [2382.68, -5.14]
        - [2469.57, -8.02]
        - [2556.45, -10.69]
        - [2643.34, -12.71]
        - [2730.23, -13.63]
        - [2817.12, -13.14]
        - [2904.0, -11.22]
        - [2990.89, -8.12]
        - [3077.78, -4.33]
        - [3164.67, -0.41]
        - [3251.55, 3.14]
        - [3338.44, 5.99]
        - [3425.33, 7.96]
        - [3512.22, 9.0]
        - [3599.1, 9.16]
        - [3685.99, 8.54]
evidence:
  - label: "Forecast of 17 eclipses in 2023 and 2024"
    value: "typical error 1.8 min; all inside the 95% range"
  - label: "Straight clock, same test"
    value: "15.3 min"
  - label: "Smooth curves without physics, same test"
    value: "25 min or more"
  - label: "Five whole eclipses the entry left out"
    value: "0.8 min from its model, 7.3 min from the straight clock"
  - label: "Depth of the primary eclipse, same circle on raw images"
    value: "3.23% (2019-20) to 3.86% (2024)"
---

## Findings

**The model of the entry passes a real forecast. Fitted only to eclipses up to the end of 2022, it predicts all 17 eclipses of 2023 and 2024 within its 95% range.** We also timed 11 eclipses that the entry did not use, and confirm that the eclipses get deeper.

**1. Forecast.** We took the model code of the entry without change, removed all eclipses after 2022, and fitted it again to the 33 older eclipses, their depths and the Gaia positions. Then we compared the forecast with the 17 later eclipses.

| Prediction for the 17 eclipses of 2023 and 2024 | Typical error |
|---|---|
| **Third-star model, middle of the fits** | **1.8 min** |
| Straight clock (separate offset for each kind of eclipse) | 15.3 min |
| Smooth curves without physics (degree 1 to 5) | 25 to 181 min |

All 17 are inside the 95% range of the forecast, which is about 2 to 3 minutes to each side. The seen times are all a little late, by 0.3 to 2.6 minutes. One common cause can do this, because the forecasts share the same orbit. The outer period without the later eclipses is about 5,960 days (68%: 5,530 to 6,350), close to the 6,186 days of the entry.

**2. Eclipses that the entry left out.** The official 2-minute light curves hold 11 more, five of them whole and six cut by gaps. The saved draws of the entry never saw them.

| Set | Third-star model | Straight clock |
|---|---|---|
| 5 whole eclipses | 0.8 min | 7.3 min |
| 6 cut eclipses | 1.7 min | 9.3 min |

This is a good check of the times, but **not a proof of a third star**: smooth curves of degree 5 to 7 through the 50 published times do as well (0.7 minutes for the whole ones), because these eclipses lie between the others. Only the forecast above separates the two ideas. Two neighbouring primary eclipses (cycles 76 and 78, summer 2022) come 1.0 minute earlier than the model. That is more than its stated range of 0.4 minutes, so the ranges of the entry are somewhat too narrow.

**3. The eclipses get deeper.** We measured the depth with the same circle on the raw images in every sector, so the choice of aperture cannot cause a change.

| Years | Primary | Secondary |
|---|---|---|
| 2019 to 2020 | 3.23% | 2.73% |
| 2021 to 2022 | 3.32% | 2.76% |
| 2024 | 3.86% | 2.85% |

The primary became a fifth deeper, the secondary only 4%. Circles of 1.8, 2.6 and 3.3 pixels give the same primary depths within 0.02 points. Light of a neighbour would change both kinds by the same factor, so it cannot explain this. The view of the orbit itself is changing, as a third star would make it do.

## Controls

- **Same eclipses.** For 48 shared whole eclipses our times agree with the entry (median -0.02 minutes, spread 0.15).
- **Cut eclipses.** We copied the exact pattern of missing images onto whole eclipses. This shows errors of 0.2 to 1.6 minutes and shifts of up to 3.1 minutes, which we removed.
- **Raw images against official light curves.** Times from the raw images scatter more (0.5 minutes). In Sector 81 they come about 1.7 minutes early. We used the official light curves for all times in the tables.

## Limits

- The forecast fit started from the solutions of the entry, which were found with all eclipses. It moved away from them freely and was stable over 6,900 steps, but we did not search for other solutions.
- Images with the flag for expected stray light were used for four of the eleven eclipses. The star is bright, and the same flagged images give smooth eclipses.
- We tested the timing. We did not test the mass of the third star or the speeds. Another kind of motion that bends both clocks in the same way is not excluded.

## Next steps

- The entry predicts a secondary eclipse at BTJD 4410.0423 (4 January 2027, about 13:01 barycentric time) and a primary at 4429.4027 (23 January 2027, about 21:40). The straight clock is 13 and 32 minutes later. The primary in January is the better test.
