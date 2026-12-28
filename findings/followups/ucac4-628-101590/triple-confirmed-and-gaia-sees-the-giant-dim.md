---
parent: ucac4-628-101590
id: triple-confirmed-and-gaia-sees-the-giant-dim
title: "New eclipse times confirm that UCAC4 628-101590 is a triple, and Gaia sees the giant itself dim"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "We measured the eclipse times again from the TESS pixels. A steady clock fails, and the delay from the Gaia orbit fits. The photometry of Gaia shows that the giant itself dims. The pair has about 2.35 suns and the giant about 1.7, a little lower than in the entry."
reproduce:
  command: cd findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/run.sh
      label: "Runs every test"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/fetchtc.sh
      label: "Helper: TESS pixels"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/lcdir.py
      label: "Helper: QLP light curves"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/ep.py
      label: "Helper: Gaia photometry"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/bary.py
      label: "Helper: clock correction for the star"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/ecl.py
      label: "Helper: QLP light curves and dip search"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/bend.py
      label: "Helper: plain dip shape"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/cut.py
      label: "Light curves from the pixels"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/gt.py
      label: "Eclipse time per sector"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/gt.txt
      label: "Its output"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/triple.py
      label: "Joint fit of positions, speeds and eclipses"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/triple.txt
      label: "Its output"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/mass.py
      label: "Masses with larger errors"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/mass.txt
      label: "Its output"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/size.py
      label: "Delay size and planted delays"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/size.txt
      label: "Its output"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/gdip.py
      label: "Dips in the Gaia photometry"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/gclock.py
      label: "Clock from the Gaia photometry"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/gclock.txt
      label: "Output of both"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/same.py
      label: "The same code on TESS data"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/same.txt
      label: "Its output"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/pts_a.csv
      label: "Points of the plot"
    - path: findings/followups/ucac4-628-101590/code/triple-confirmed-and-gaia-sees-the-giant-dim/line_a.csv
      label: "Line of the plot"
  data_inputs: "TESS full-frame pixels and QLP light curves; Gaia DR4 epoch astrometry, speeds, photometry and orbit tables"
plot:
  mode: scatter
  x_label: "Time (BJD - 2457000)"
  y_label: "Delay of the eclipses (minutes)"
  series:
    - label: "Eclipse times, one per sector"
      color: "#e84393"
      style: points
      points:
        - [1693.3, 8.47]
        - [1722.8, 7.36]
        - [2433.4, -9.96]
        - [2808.9, 10.58]
        - [3354.4, -11.49]
        - [3546.1, -13.18]
    - label: "Joint fit"
      color: "#2855A7"
      style: line
      points:
        - [1650.0, 9.78]
        - [1690.0, 8.75]
        - [1730.0, 7.33]
        - [1770.0, 5.65]
        - [1810.0, 3.77]
        - [1850.0, 1.79]
        - [1890.0, -0.25]
        - [1930.0, -2.27]
        - [1970.0, -4.25]
        - [2010.0, -6.13]
        - [2050.0, -7.88]
        - [2090.0, -9.46]
        - [2130.0, -10.83]
        - [2170.0, -11.96]
        - [2210.0, -12.81]
        - [2250.0, -13.34]
        - [2290.0, -13.51]
        - [2330.0, -13.28]
        - [2370.0, -12.6]
        - [2410.0, -11.44]
        - [2450.0, -9.77]
        - [2490.0, -7.59]
        - [2530.0, -4.92]
        - [2570.0, -1.89]
        - [2610.0, 1.31]
        - [2650.0, 4.37]
        - [2690.0, 6.98]
        - [2730.0, 8.89]
        - [2770.0, 10.0]
        - [2810.0, 10.34]
        - [2850.0, 10.0]
        - [2890.0, 9.11]
        - [2930.0, 7.8]
        - [2970.0, 6.19]
        - [3010.0, 4.36]
        - [3050.0, 2.41]
        - [3090.0, 0.38]
        - [3130.0, -1.65]
        - [3170.0, -3.65]
        - [3210.0, -5.57]
        - [3250.0, -7.36]
        - [3290.0, -8.99]
        - [3330.0, -10.43]
        - [3370.0, -11.64]
        - [3410.0, -12.58]
        - [3450.0, -13.21]
        - [3490.0, -13.5]
        - [3530.0, -13.39]
        - [3570.0, -12.86]
evidence:
  - label: "Steady clock"
    value: "chi2 665; with the delay of the Gaia orbit 1.2"
  - label: "Dip in the photometry of Gaia"
    value: "1.34 +- 0.06%, 21 sigma; none of 2000 wrong clocks is as strong"
  - label: "Pair"
    value: "2.33 +- 0.11 suns; entry 2.55 +- 0.15"
  - label: "Giant"
    value: "1.69 +- 0.17 suns; entry 2.06 +- 0.14"
  - label: "Light share of the pair"
    value: "3.0 +- 1.4%"
  - label: "Planted delays of 0.73 and 0.81"
    value: "Found 0.735 and 0.814"
  - label: "Open"
    value: "Eclipses in the Gaia photometry come 4 to 9 minutes early"
---

The entry says the hidden companion of this red giant is a pair of stars that eclipse each other. It uses the eclipses as a clock: they run early and late as the pair moves around the giant. Its public code starts from finished eclipse times. We measured the times again from the TESS pixels, and added two new tests.

## Findings

**The triple is real.** The eclipses follow the orbit that Gaia measured.

| Clock model, 6 sector times | Chi2 |
| --- | ---: |
| Steady clock | 665 |
| Clock with a steady drift | 592 |
| Delay from Gaia's orbit, only its size free | 1.2 for 3 |

**The giant itself dims.** The entry warned that nearby stars blend in the TESS pixels. Gaia separates them. In Gaia's own photometry of this star, 103 passes from December 2014 to January 2020, the light drops at the predicted eclipse times. The dip is 1.34 ± 0.06% deep, a 21 sigma signal. None of 2,000 wrong clocks gave a signal as strong.

**The masses may be a little lower.** We fitted Gaia's positions, Gaia's speeds and our eclipse times together.

| Eclipse times from | Pair (suns) | Giant (suns) |
| --- | ---: | ---: |
| Our pixels, wide aperture | 2.33 ± 0.11 | 1.69 ± 0.17 |
| Our pixels, narrow aperture | 2.36 ± 0.09 | 1.75 ± 0.14 |
| QLP, without sectors 14 and 15 | 2.50 ± 0.12 | 1.98 ± 0.20 |
| The entry | 2.55 ± 0.15 | 2.06 ± 0.14 |
| Gaia mass table | 2.00 | 1.20 |

With the entry's masses our fit is worse by 4 in chi2, so the two results agree. With the masses in Gaia's table it is worse by 10.

**The pair gives about 3% of the light.** The light centre moves 5 ± 2.5% less than the giant. That gives the pair 3.0 ± 1.4% of the light, enough for dips of 1.3%.

**One thing is open.** The eclipses in Gaia's photometry come early by 9 ± 3 minutes. With another dip shape it is 4 minutes, with a range from 1 to 16. Where Gaia and TESS overlap, in 2019 and 2020, there is no offset. We do not claim a real change.

## How we did it

- We cut out 11 by 11 pixels in sectors 14, 15, 41, 55, 75 and 82. We corrected the times for the position of this star. The correction is up to 27 seconds.
- We fitted one time per sector. The slow flicker of the giant is part of the error model.
- The joint fit has a free orbit, a free mass for the giant and one for the pair, and a free light centre.
- We made the errors of the eclipse times 1.4 times larger, because planted signals scatter that much.

## Controls

- **Planted delays.** We planted delays of 0.73 and 0.81 times the giant's own motion in time-reversed noise. We got back 0.735 and 0.814 on average, with a scatter of 0.036. So the method does not shrink the delay.
- **Upside-down clock.** With the delays reversed the chi2 of the eclipse times is 1,032 instead of 1.
- **Two eclipses.** The main and the second eclipse each agree with the joint time in every sector, within 1.2 minutes.
- **One sector left out.** The size of the delay stays between 0.721 and 0.724.
- **Gaia alone.** A clock from Gaia's photometry prefers the right sign of the delay. No delay costs 13 in chi2, and the wrong sign costs 28.
- **Same code on TESS.** The code that predicts the Gaia eclipses gives an offset of 1 minute on the TESS data.

## Limits

- The delay size depends on the light curve: 0.72 with the wide aperture and 0.76 with the narrow one. The entry has 0.81. The true error is about 0.04.
- The published QLP times of sectors 14 and 15 run about 6 minutes early for this star. This is a known fault. Do not use them without a correction.
- Gaia alone prefers a delay size of 1.4 ± 0.3. That is 2 sigma larger than TESS gives.
- We did not split the pair into two masses.

## Next steps

- Spectra at two opposite phases of the 0.98-day orbit could show the lines of the two small stars.
- The eclipses should be about 13 minutes early in October 2027 and 10 minutes late in March 2029. New eclipse times then would fix the giant's mass.
