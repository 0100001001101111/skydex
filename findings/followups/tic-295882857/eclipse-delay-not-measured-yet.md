---
parent: tic-295882857
id: eclipse-delay-not-measured-yet
title: "The eclipse delay of TIC 295882857 is not measured yet: it depends on the light curve that is used"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The eclipses are real. But the 2021 delay runs from 3 minutes late to at least 36 minutes early, depending on the light curve and the dip length. The stated 9.1 +- 2.9 minutes, 3.1 sigma, is too certain."
reproduce:
  command: cd findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/fetchtc.sh
      label: "Helper: TESS pixels"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/lcdir.py
      label: "Helper: QLP light curves"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/bary.py
      label: "Helper: clock correction for the star"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/ecl.py
      label: "Helper: QLP light curves and dip search"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/cut.py
      label: "Light curves from the pixels"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/cut.txt
      label: "Its output"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/gt.py
      label: "First method, learned dip shape"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/gt.txt
      label: "Its output"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/bend.py
      label: "Delay of 2021 and planted delays"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/bend.txt
      label: "Its output"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/scan.py
      label: "Every light curve and dip length"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/scan.txt
      label: "Its output"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/lag.py
      label: "Clock check and shared time stamps"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/lag.txt
      label: "Its output"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/jack.py
      label: "One eclipse left out"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/jack.txt
      label: "Its output"
    - path: findings/followups/tic-295882857/code/eclipse-delay-not-measured-yet/scan.csv
      label: "Points of the plot"
  data_inputs: "TESS full-frame pixels and QLP light curves, sectors 10, 11, 37, 38, 64 and 65"
plot:
  mode: scatter
  x_label: "Assumed dip length (days)"
  y_label: "2021 eclipses against a steady clock (minutes)"
  series:
    - label: "Our pixels, narrow aperture"
      color: "#e84393"
      style: points
      points:
        - [0.1, 0.0]
        - [0.14, -9.0]
        - [0.18, -27.0]
    - label: "Our pixels, wide aperture"
      color: "#CC6633"
      style: points
      points:
        - [0.1, 0.0]
        - [0.14, -24.0]
        - [0.18, -36.0]
    - label: "QLP"
      color: "#2855A7"
      style: points
      points:
        - [0.1, -18.0]
        - [0.14, -15.0]
        - [0.18, -18.0]
evidence:
  - label: "Stated delay in 2021"
    value: "9.1 +- 2.9 minutes early"
  - label: "Our pixels, dips of 0.10 days"
    value: "0 minutes, both apertures"
  - label: "QLP light curve, same dips"
    value: "18 minutes early"
  - label: "Full range of all versions"
    value: "3 minutes late to at least 36 minutes early"
  - label: "Planted delays of 0 and 9 minutes"
    value: "Found 1.0 and 10.2, scatter 3"
  - label: "Not touched by this test"
    value: "The lower limit of 1.0 suns from Gaia"
---

The entry says that a pair of small stars circles this red giant, and that their eclipses came 9.1 ± 2.9 minutes early in 2021. It gives this delay a strength of 3.1 sigma. We measured the eclipses again from the TESS pixels and from the QLP light curves.

## Findings

**The eclipses are real, but the delay is not measured yet.** The answer depends on choices that should not matter: which light curve is used, and how long the dips are taken to be.

| Light curve | Dips of 0.10 days | Dips of 0.14 days | Dips of 0.18 days |
| --- | ---: | ---: | ---: |
| Our pixels, narrow aperture | 0 min | −9 min | −27 min |
| Our pixels, wide aperture | 0 min | −24 min | −36 min* |
| QLP | −18 min | −15 min | −18 min |

*Edge of our search range.

The numbers show how early (minus) the 2021 eclipses are, against a steady clock through 2019 and 2023.

- **Dips of 0.10 days fit best of the three in every light curve.** With those, our pixels show no delay at all, and QLP shows 18 minutes. Even shorter dips of 0.06 days give 9 to 15 minutes early.
- **The sign mostly agrees with the entry.** No version gives clearly late eclipses in 2021.
- **The size is open.** The versions run from 3 minutes late to at least 36 minutes early. An error of 2.9 minutes is too small, and so 3.1 sigma is too strong.

The entry uses the delay to choose an outer period of 3,783 days and a companion of 1.76 suns. Those two numbers should wait for a better delay. The lower limit of 1.0 suns comes from Gaia alone, and this test does not touch it.

## How we did it

- We cut out 11 by 11 pixels in sectors 10, 11, 37, 38, 64 and 65. We corrected the times for the position of this star, by up to 32 seconds.
- We fitted two dips of the same length, half a cycle apart, to all sectors at once. The slow flicker of the giant is part of the error model.
- We searched a full grid of start time, period and 2021 delay. We did this for five light curves and several dip lengths.

## Controls

- **Planted delays.** We planted no delay and a delay of 9 minutes in time-reversed noise, nine times each. We got back −1.0 and −10.2 minutes on average, with a scatter of 3 minutes. So noise alone does not explain the spread in the table. The cleaning of the light curves does.
- **Same clock.** The flicker of the giant arrives at the same time in both light curves, within 8 minutes in every sector and with no trend between seasons.
- **Same time stamps.** We kept only the half hours that both light curves share. The disagreement stayed: 3 minutes late against 15 minutes early.
- **One eclipse left out.** We dropped each 2021 eclipse in turn. The answer moved from −1 to −9 minutes in our pixels and from −20 to −23 minutes in QLP. No single eclipse causes the disagreement.

## Limits

- We tried a first method that learns the dip shape from the data. For this faint signal it copied the noise, and single sectors differed by up to 28 minutes from another method. We dropped it.
- We do not know which light curve is right. Neighbours blend in the pixels, and each method removes them in its own way.
- Sector 100 does not help. The star is outside the active part of the camera, as the entry says.
- We did not repeat the Gaia orbit fit or the test of where the dips come from.

## Next steps

- Light curves that model each neighbour could settle which version is right.
- Eclipse times from a telescope with sharper images would avoid the blending. The main dip is only about 0.3% deep, so it needs a stable instrument.
- A new TESS season would help more than a new analysis of the same six sectors.
