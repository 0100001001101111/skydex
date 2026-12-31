---
parent: tic-187310205-7h
id: dips-found-again-in-the-raw-images
title: "TIC 187310205: the 7-hour dips are found again in the raw K2 images"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "New light curves from the raw K2 images show the dips in both campaigns, 89 ppm deep each. The claimed period is the strongest of 4,217 in each campaign alone. The count of orbits between the campaigns is a little less safe."
reproduce:
  command: cd findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/k2.py
      label: "Own light curves from the images"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/k2.txt
      label: "Its output"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/choose.py
      label: "Settings chosen by planted dips"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/choose.txt
      label: "Its output"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/best6.txt
      label: "Chosen settings, campaign 6"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/best17.txt
      label: "Chosen settings, campaign 17"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/search.py
      label: "Blind period search and controls"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/search.txt
      label: "Its output"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/count.py
      label: "Orbit count between the campaigns"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/count.txt
      label: "Its output"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/count2.py
      label: "Orbit count in public light, planted tests"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/count2.txt
      label: "Its output"
    - path: findings/followups/tic-187310205-7h/code/dips-found-again-in-the-raw-images/p_fold.csv
      label: "Plot: folded light"
  data_inputs: "K2 images of EPIC 212675239, campaigns 6 and 17; K2SFF light curves; cleaned light of the entry"
plot:
  mode: scatter
  x_label: "Hours from the middle of the dip"
  y_label: "Light against the mean (ppm)"
  series:
    - label: "Both campaigns, own light curves"
      color: "#2563EB"
      style: points
      points:
        - [-3.37, 16.2]
        - [-3.07, 22.3]
        - [-2.78, 1.4]
        - [-2.49, 28.1]
        - [-2.2, 37.9]
        - [-1.9, 42.3]
        - [-1.61, 9.7]
        - [-1.32, -6.9]
        - [-1.02, 5.5]
        - [-0.73, -10.6]
        - [-0.44, -17.2]
        - [-0.15, -58.4]
        - [0.15, -101.5]
        - [0.44, -18.9]
        - [0.73, -1.8]
        - [1.02, -6.9]
        - [1.32, 18.8]
        - [1.61, 2.5]
        - [1.9, -12.2]
        - [2.2, 15.2]
        - [2.49, 8.8]
        - [2.78, -2.9]
        - [3.07, 14.3]
        - [3.37, 19.8]
evidence:
  - label: "Depth in campaign 6 and 17"
    value: "89 ± 20 and 89 ± 22 ppm (entry: 92 ± 13 and 112 ± 13)"
  - label: "Blind search"
    value: "0.2928 days is the strongest of 4,217 periods in each campaign"
  - label: "Shuffled campaign 6"
    value: "0 of 900 reach the real strength at this period"
  - label: "One orbit more between the campaigns"
    value: "equally good in our light; worse by 17.5 in the light of the entry"
  - label: "Safety of the entry margin"
    value: "0 of 150 planted wrong counts give such a margin"
---

## Findings

**The 7-hour dips are real light changes in the K2 data. We made new light curves from the raw images, and the claimed period is the strongest one in each campaign on its own. The exact period is a little less safe than the dips themselves.**

**1. New light curves.** The entry uses two public light curves (K2SFF and EVEREST). We used neither. We summed the pixels ourselves and removed the drift of the telescope with our own fit.

We chose the settings of this fit without looking at the real dips. We planted dips of 100 ppm at other periods and took the settings that found them best.

| Campaign | Depth in the entry (ppm) | Our depth (ppm) |
|---|---|---|
| 6 (2015) | 92 ± 13 | 89 ± 20 |
| 17 (2018) | 112 ± 13 | 89 ± 22 |

Our errors come from 300 measurements at random periods and start times in the same light. They are larger than those of the entry because our light curves are noisier. Together, the two campaigns give 6 sigma. The entry has 11 sigma.

**2. Blind search.** We searched 4,217 frequencies between 3.4 and 12 hours in each campaign.

| Light | Strongest period (days) | Strength |
|---|---|---|
| Campaign 6 | **0.2928** | 5.1 |
| Campaign 17 | **0.2929** | 5.4 |
| Campaign 6, upside down | 0.2356 | 4.5 |
| Campaign 17, upside down | 0.4186 | 5.1 |
| Both together | **0.292826** | 7.2 |
| Both together, upside down | 0.3844 | 5.0 |

One campaign alone would not convince us, because upside-down light gives almost the same strength. But both campaigns pick the same period out of 4,217. That is the strong evidence.

**3. The count of orbits.** The two campaigns are 2.6 years apart. A period that fits one orbit more or fewer in between is hard to tell apart. The entry says that these fit worse by 13.5 and 17.6 in chi-squared.

| Light | One orbit fewer (0.292738 d) | Claimed (0.292827 d) | One orbit more (0.292917 d) |
|---|---|---|---|
| Entry | worse by 15.3 | best | worse by 17.5 |
| K2SFF alone | worse by 5.5 | best | worse by 9.6 |
| Ours | worse by 20.1 | best | **equally good** |

We get the margins of the entry back from its own light. In our noisier light, one orbit more fits just as well.

We tested how safe the margin of the entry is. We planted dips with one orbit more in its light 150 times. The claimed count never won by 17.5 or more. So the claimed period is very likely right, but the proof rests on the light cleaned by the entry. The planet itself does not depend on this, because the size stays the same.

## Controls

- **Shuffled days.** We shuffled campaign 6 in blocks of 1.5 days, 900 times, and looked at the period of campaign 17. The strongest result was 4.4. The real light gives 5.2.
- **All settings.** We tried 54 settings per campaign. The dip is there in all of them, from 35 to 112 ppm in campaign 6 and from 43 to 148 in campaign 17.
- **Halves.** The four half-campaigns give 67 ± 23, 96 ± 22, 91 ± 25 and 74 ± 25 ppm.
- **Odd and even dips.** They give 96 ± 16 and 66 ± 17 ppm. This is a difference of 1.3 sigma.
- **Planted orbit counts in our light.** The right count wins in 76 of 90 tests, often by only a few units. So the tie in our light is not strange.

## Tests that did not work

- **EVEREST alone.** The archive did not deliver the campaign 6 file, so we could not test the orbit count in EVEREST apart.
- **TESS.** Only one sector (91) covers the star. The entry expects about 1 sigma from it, so we did not try.

## Limits

- We used the same photons as the entry. A new light curve can show that the cleaning did not make the dips. It cannot show what causes them.
- The position drift of the telescope repeats about every 6 hours, not far from the period. The entry tested the thruster firings and about 20,000 other stars and found no link. We did not repeat that test. Only another telescope can fully exclude it.
- We did not test whether the dips come from an unseen companion star. The 3.7% chance of the entry still stands.

## Next steps

- A better cleaned light curve of both campaigns, made by a third method, could settle the orbit count.
- Observers should also plan for the period with one orbit more. By 2027, the two clocks no longer agree on when a dip happens.
