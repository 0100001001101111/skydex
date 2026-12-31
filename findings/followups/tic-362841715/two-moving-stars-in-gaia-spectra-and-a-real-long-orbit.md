---
parent: tic-362841715
id: two-moving-stars-in-gaia-spectra-and-a-real-long-orbit
title: "Gaia spectra show both eclipsing stars, the long orbit is real, and a triple of about 3.1 + 0.55 Suns fits"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "24 faint Gaia spectra, stacked on the eclipse clock, show two stars moving at about 63 and 48 km/s. So the eclipses belong to this star. The 1,300-day orbit is real too. A third star near 0.55 Suns fits the steady eclipse times, unless the orbits are strongly tilted."
reproduce:
  command: cd findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/orbit.py
      label: "Gaia orbit, own fit and shuffles"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/orbit.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/times.py
      label: "TESS eclipse times"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/times.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/times.csv
      label: "Eclipse times"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/flank.py
      label: "Eclipse seen by Gaia in 2015"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/flank.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/nbody.py
      label: "Three-star simulation"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/compare.py
      label: "Simulated against measured times, wrong phases"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/compare.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/angles.py
      label: "Angle between the orbits"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/angles.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/lines.py
      label: "Two stars in the Gaia spectra"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/lines.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/masses.py
      label: "Speeds and masses, clocks, made-up spectra"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/masses.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/outer.py
      label: "Speed of the pair on the long orbit"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/outer.txt
      label: "Its output"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/p_a.csv
      label: "Plot: star A"
    - path: findings/followups/tic-362841715/code/two-moving-stars-in-gaia-spectra-and-a-real-long-orbit/p_b.csv
      label: "Plot: star B"
  data_inputs: "Gaia DR4 (ESA), TESS (MAST), eclipse list of the entry"
plot:
  mode: scatter
  x_label: "Speed relative to the expected speed of each star (km/s)"
  y_label: "Strength of the calcium lines (sigma)"
  series:
    - label: "Spectra shifted to star A"
      color: "#2563EB"
      style: line
      points:
        - [-240.0, 1.005]
        - [-232.0, 0.811]
        - [-224.0, 0.494]
        - [-216.0, 0.034]
        - [-208.0, -0.546]
        - [-200.0, -1.167]
        - [-192.0, -1.712]
        - [-184.0, -2.071]
        - [-176.0, -2.18]
        - [-168.0, -2.018]
        - [-160.0, -1.584]
        - [-152.0, -0.885]
        - [-144.0, 0.052]
        - [-136.0, 1.165]
        - [-128.0, 2.355]
        - [-120.0, 3.515]
        - [-112.0, 4.554]
        - [-104.0, 5.424]
        - [-96.0, 6.125]
        - [-88.0, 6.683]
        - [-80.0, 7.131]
        - [-72.0, 7.491]
        - [-64.0, 7.781]
        - [-56.0, 8.032]
        - [-48.0, 8.299]
        - [-40.0, 8.652]
        - [-32.0, 9.15]
        - [-24.0, 9.803]
        - [-16.0, 10.542]
        - [-8.0, 11.218]
        - [0.0, 11.65]
        - [8.0, 11.7]
        - [16.0, 11.341]
        - [24.0, 10.678]
        - [32.0, 9.905]
        - [40.0, 9.224]
        - [48.0, 8.779]
        - [56.0, 8.608]
        - [64.0, 8.656]
        - [72.0, 8.814]
        - [80.0, 8.971]
        - [88.0, 9.047]
        - [96.0, 9.0]
        - [104.0, 8.828]
        - [112.0, 8.559]
        - [120.0, 8.233]
        - [128.0, 7.884]
        - [136.0, 7.518]
        - [144.0, 7.107]
        - [152.0, 6.617]
        - [160.0, 6.04]
        - [168.0, 5.418]
        - [176.0, 4.831]
        - [184.0, 4.339]
        - [192.0, 3.952]
        - [200.0, 3.639]
        - [208.0, 3.365]
        - [216.0, 3.129]
        - [224.0, 2.955]
        - [232.0, 2.853]
        - [240.0, 2.776]
    - label: "Spectra shifted to star B"
      color: "#D97706"
      style: line
      points:
        - [-240.0, 0.106]
        - [-232.0, 0.108]
        - [-224.0, 0.149]
        - [-216.0, 0.174]
        - [-208.0, 0.18]
        - [-200.0, 0.199]
        - [-192.0, 0.274]
        - [-184.0, 0.454]
        - [-176.0, 0.778]
        - [-168.0, 1.258]
        - [-160.0, 1.857]
        - [-152.0, 2.497]
        - [-144.0, 3.095]
        - [-136.0, 3.607]
        - [-128.0, 4.042]
        - [-120.0, 4.433]
        - [-112.0, 4.809]
        - [-104.0, 5.171]
        - [-96.0, 5.5]
        - [-88.0, 5.775]
        - [-80.0, 6.003]
        - [-72.0, 6.246]
        - [-64.0, 6.629]
        - [-56.0, 7.303]
        - [-48.0, 8.374]
        - [-40.0, 9.834]
        - [-32.0, 11.523]
        - [-24.0, 13.174]
        - [-16.0, 14.496]
        - [-8.0, 15.271]
        - [0.0, 15.41]
        - [8.0, 14.971]
        - [16.0, 14.105]
        - [24.0, 12.988]
        - [32.0, 11.758]
        - [40.0, 10.487]
        - [48.0, 9.207]
        - [56.0, 7.954]
        - [64.0, 6.795]
        - [72.0, 5.819]
        - [80.0, 5.086]
        - [88.0, 4.591]
        - [96.0, 4.262]
        - [104.0, 4.011]
        - [112.0, 3.782]
        - [120.0, 3.574]
        - [128.0, 3.4]
        - [136.0, 3.249]
        - [144.0, 3.077]
        - [152.0, 2.851]
        - [160.0, 2.587]
        - [168.0, 2.348]
        - [176.0, 2.199]
        - [184.0, 2.164]
        - [192.0, 2.21]
        - [200.0, 2.268]
        - [208.0, 2.263]
        - [216.0, 2.146]
        - [224.0, 1.921]
        - [232.0, 1.647]
        - [240.0, 1.425]
evidence:
  - label: "Pair in the Gaia spectra"
    value: "63 (56 to 76) and 48 (42 to 54) km/s; together 3.1 Suns (2.2 to 4.2)"
  - label: "Gain over stars at rest"
    value: "165; at clocks a quarter period off 57"
  - label: "Long orbit"
    value: "chi-square 437 for a straight path, 44 with an orbit (59 free)"
  - label: "Third star, if dark"
    value: "0.55 Suns (95%: 0.41 to 0.75)"
  - label: "Orbits tilted by 60 to 90 deg"
    value: "4 to 5% of the simulated systems fit the complete eclipses"
---

## Findings

**The triple star becomes much more likely. The entry left two doubts: the eclipses could come from a blended star, and the long Gaia orbit could be wrong. Gaia's faint spectra show two stars that move in opposite directions on the 21.23-day clock. And the long orbit is clearly present in the Gaia positions. A third star of about 0.55 Suns explains it.**

### Two stars in the Gaia spectra

Gaia took 24 spectra. Each is too faint alone, and only four gave a valid speed. We stacked them along the orbit that the eclipses predict, and searched for the calcium lines of two stars.

| | Result (68% range) |
|---|---|
| Star hidden in eclipse A | 63 km/s (56 to 76) |
| Star hidden in eclipse B | 48 km/s (42 to 54) |
| Mass of both together | 3.1 Suns (2.2 to 4.2) |
| Common speed | 40 km/s |

The pattern of two moving stars beats two stars at rest by 165 in chi-square. With only one star moving and visible, the fit is clearly worse (238 against 324 in total gain). So the eclipsing pair is this star and not the variable 9 arcsec away.

### The long orbit is real

We fitted the Gaia passes ourselves. A straight path gives a chi-square of 437 for 66 free values. An orbit brings it to 44 for 59. In 300 sets with shuffled leftovers, an orbit never removes more than 37% of the misfit. For the real star it removes 89%.

The period is less certain than Gaia states. We find 1,338 ± 37 days (Gaia: 1,296 ± 17), and the eccentricity is 0.48 ± 0.13 (Gaia: 0.63 ± 0.08). The passes cover less than two orbits.

If the third star is dark, it has 0.55 Suns (95%: 0.41 to 0.75). For this we took 2.2 to 3.4 Suns for the pair. If it gives light, it is heavier.

### The eclipse clock allows it

A third star also moves the eclipses in time. We measured nine eclipses in TESS, two more than the entry. Those two are cut off by the edge of the data. Then we simulated 2,160 systems with three stars that all fit the Gaia passes. The typical size of the shifts is 1 to 30 minutes.

| Tilt between the two orbits | Systems that fit the seven complete eclipses |
|---|---|
| 0 to 15 deg | 62% |
| 15 to 30 deg | 71% |
| 30 to 45 deg | 72% |
| 45 to 60 deg | 27% |
| 60 to 75 deg | 5% |
| 75 to 90 deg | 4% |

So the third star is allowed if the orbits lie within roughly 45 deg of one plane. "Fit" means a chi-square below 9.5 for four free values.

Gaia also caught one eclipse in December 2015. Its two measurements fit our TESS clock to about 10 minutes, more than five years before the first TESS eclipse. This rests on one eclipse and an assumed shape.

## Controls

- **Wrong clocks.** We moved the orbit of the pair in steps of 1%. The gain falls to about 55 to 60 near a quarter period. It is high again near half a period, as it must be, because there the two stars only change names.
- **Made-up spectra.** 60 sets with a pair at 48 and 60 km/s gave back 47.5 ± 2.9 and 60.4 ± 4.9. With two stars at rest the gain is 2 ± 2.
- **No third star.** The simulation then gives a steady clock, as it should. Half the time step changes the eclipse times by at most 1.1 minutes.

## Tests that did not settle anything

- **Eclipse times as proof of the third star.** With all nine eclipses a steady clock fits poorly (chi-square 22.7 for 6), and the simulated triples fit better (median about 10). This looked like a detection. It is not. Orbits with a wrong phase do as well, and the gain comes from the two cut-off eclipses. With the seven complete ones the steady clock is fine (5.2 for 4).
- **Speed of the pair on the long orbit.** The pair should swing by about 5 km/s. The spectra prefer 8 km/s with the right sense (gain 10.6). But one of nine wrong phases reaches 9.6, so this is only a hint.

## Limits

- The spectra have a signal of only 1.5 times the noise per point. The masses are rough.
- We assumed a nearly round orbit for the pair, as the eclipse spacing suggests.
- The entry's own seven times fit the simulated triples less well than ours (median chi-square 14 to 22 near one plane, 8.2 for a steady clock; we assumed errors of 2 minutes). The two sets differ by up to 9 minutes for the noisy eclipse of sector 66.
- We left out two Gaia passes that are 6 and 10 mas off. Gaia did not use them either.

## Next steps

- Six to ten spectra over one long orbit would show both stars and the slow swing of the pair. The star has magnitude 14.
- Complete eclipses soon after a closest approach of the third star are the most useful for timing. From the Gaia passes the next approach falls between late November 2026 and September 2027 (68%).
