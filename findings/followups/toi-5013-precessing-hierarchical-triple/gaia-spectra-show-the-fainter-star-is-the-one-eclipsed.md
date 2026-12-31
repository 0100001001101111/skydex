---
parent: toi-5013-precessing-hierarchical-triple
id: gaia-spectra-show-the-fainter-star-is-the-one-eclipsed
title: "The single Gaia spectra support the hidden star as the one eclipsed, and the deepening holds"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The entry could not settle which star is eclipsed. In 45 single Gaia spectra a second star moves by about 45 km/s on the 9-day eclipse clock, as the entry predicted. Our own light curves show the eclipses growing from 0.15% to 1.0%."
reproduce:
  command: cd findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/lc.py
      label: "Own TESS light curves and depths"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/lc.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/second.py
      label: "Search for a second eclipse"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/second.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/speeds.py
      label: "Gaia speeds on the eclipse clock"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/speeds.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/sign.py
      label: "Direction of the outer orbit"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/sign.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/times.py
      label: "Own eclipse times"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/times.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/spec.py
      label: "Reads and fits 45 Gaia spectra"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/two.py
      label: "One or two stars, one spectrum"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/two.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/host.py
      label: "Both hosts, one spectrum"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/host.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/sep.py
      label: "Both hosts, own spectrum for each star"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/sep.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/ctl.py
      label: "Controls and planted spectra"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/ctl.txt
      label: "Its output"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/plot.py
      label: "Makes the plot tables"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/p_swing.csv
      label: "Plot: real clock"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/p_rand.csv
      label: "Plot: highest random clock"
    - path: findings/followups/toi-5013-precessing-hierarchical-triple/code/gaia-spectra-show-the-fainter-star-is-the-one-eclipsed/p_zero.csv
      label: "Plot: equal line"
  data_inputs: "TESS full-frame images, 32 sectors 2 to 98; Gaia DR4 single speeds, single spectra and orbit; eclipse times of the entry"
plot:
  mode: scatter
  x_label: "Assumed 9-day swing of the second star (km/s)"
  y_label: "Advantage of the hidden star as host (chi-squared)"
  series:
    - label: "Eclipse clock"
      color: "#2563EB"
      style: points
      points:
        - [0.0, -56.5]
        - [15.0, 25.5]
        - [25.0, 78.9]
        - [35.0, 107.6]
        - [45.0, 114.6]
        - [55.0, 105.1]
        - [70.0, 96.2]
        - [90.0, 101.1]
    - label: "Highest of 300 random clocks"
      color: "#C2410C"
      style: line
      points:
        - [0.0, 69.8]
        - [90.0, 69.8]
    - label: "Both hosts equal"
      color: "#6B7280"
      style: line
      points:
        - [0.0, 0.0]
        - [90.0, 0.0]
evidence:
  - label: "Second star in the spectra"
    value: "better than the bright star as host by 111 in chi-squared"
  - label: "Its 9-day swing"
    value: "about 45 km/s; 35 to 90 fit nearly as well (entry: 35, +12/−13)"
  - label: "Highest of 300 random clocks"
    value: "70"
  - label: "Planted spectra, 40 of each kind"
    value: "bright host: −167 to −38; hidden host: 145 to 307"
  - label: "Own eclipse times"
    value: "51 times, same direction as in the entry"
  - label: "Own eclipse depth, 2019 to 2026"
    value: "0.15, 0.36, 0.61, 0.84, 1.03 percent"
  - label: "Second eclipse"
    value: "none at any phase, below about 0.1 percent"
---

## Findings

**The main claims of the entry hold up. The eclipses do get deeper, and the eclipsed star is not the bright one that Gaia sees best, but its fainter companion. The entry called this second point uncertain. The single Gaia spectra now support it directly.**

**1. The eclipses get deeper.** We made our own light curves from the TESS images, with one method for all sectors. The numbers are the light lost within 0.72 hours of the middle, in percent of the light of the star.

| Year | Own depth, circle of 2.5 pixels | Own depth, circle of 1.5 pixels | Eclipses (each circle) |
|---|---|---|---|
| 2019 | 0.15 ± 0.06 | 0.16 ± 0.03 | 21 |
| 2021 | 0.36 ± 0.06 | 0.29 ± 0.03 | 25 |
| 2023 | 0.61 ± 0.03 | 0.53 ± 0.02 | 19 |
| 2025 | 0.84 ± 0.03 | 0.72 ± 0.03 | 14 |
| late 2025 and early 2026 | 1.03 ± 0.13 | 0.76 ± 0.05 | 13 |

The smaller circle misses some light of the star, so its values are lower. Ours are averages over the middle, so they are below the full depths in the entry (0.75, 1.06 and 1.19 percent for the last three rows).

**2. The eclipse times point to the hidden star.** The eclipses come early and late with the 1,383-day outer orbit. If the bright star were eclipsed, its own path would set the direction.

| | Chi-squared of the entry's 52 times |
|---|---|
| Steady clock | 126 |
| Bright star eclipsed, with the direction from Gaia | 296 |
| Size and direction free | 34 |

The best size is −1.47 ± 0.15 times the light delay of the bright star. The minus sign means the opposite direction. Our own 51 times give −1.60 ± 0.32.

**3. A puzzle: the measured speeds seem to say the opposite.** The entry mentions a 9-day rhythm in the Gaia speeds of the bright star. We confirm it. With the phase fixed by the eclipses, the swing is 13.5 km/s and the fit improves by 15 in chi-squared. The best of 120 random periods reaches 5.6. The phase is exactly the one expected if the *bright* star were eclipsed.

**4. The spectra solve it.** Gaia's speeds assume one star per spectrum. We fitted all 45 single spectra at once with two stars, each with its own free spectrum.

| Star that moves on the 9-day clock | Best 9-day swing | Chi-squared, compared with the first row |
|---|---|---|
| The bright star | 20 km/s | 0 |
| The second star | 50 km/s | better by 111 |

So the second star carries the 9-day motion. Its lines blend with those of the bright star and pull the Gaia speeds along. The entry predicted a swing of 35 km/s (+12/−13) for this star.

**5. No second eclipse.** We searched the whole orbit in the data from 2023 to 2026. Outside the main eclipse nothing is deeper than 0.08 percent, which is noise level. The body that covers the star is therefore much fainter than the star it covers, or the orbit is oval and only one eclipse is seen.

## Controls

- **Random clocks.** We gave the second star 300 random periods and phases. The highest advantage is 70, and 95% stay below 40. The true clock gives 115.
- **Planted spectra.** We made 40 sets with the bright star as host and 40 with the second star, with the real noise. The bright-host sets gave −167 to −38 and the hidden-host sets 145 to 307. The real value, 111, is on the side of the hidden star, but lower than in our planted sets. The true speeds or spectra probably differ from what we planted.
- **Leaving out one spectrum** at a time never removes the result.
- **Empty phases.** At 0.25, 0.5 and 0.75 of the orbit our light curves show no dips.

## Limits

- **A simpler test gave the wrong answer first.** If both stars must have the same spectrum, the bright star wins as host (83 against 67). That test cannot handle two stars of different temperature or rotation. The result therefore depends on letting the spectra differ.
- Each single spectrum is very noisy. The swing of the second star is only loosely known: 35 to 90 km/s fit nearly as well.
- We tried to weigh the stars from the spectra. The speed on the outer orbit came out as 24 km/s, against about 14 from Gaia's own speeds. This is not stable, so we give no masses.
- We did not test the tilt between the orbits, the long-term future of the system, or the predicted eclipses of 2027.
- TESS has not observed this field since sector 98, so there was no new data to test the forecast.

## Next steps

- **Two good spectra, 4.5 days apart,** at one quarter and three quarters of the 9-day orbit. The lines of the second star should jump by about 70 to 180 km/s.
- **One eclipse from the ground in 2027.** The entry lists the times. It predicts a full depth of about 1.4 percent.
