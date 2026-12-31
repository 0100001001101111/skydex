---
parent: hip-98645-71d
id: dips-too-long-for-the-companion
title: "HIP 98645: the dips are too long for the companion star, unless the orbit is stretched"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The entry could not tell which star of the pair dims. The dips last 7.4 hours, but the small, dense companion allows only 6.1 on a round orbit. So the brighter star is favoured: by a factor of 4 to 5 if stretched orbits are common, by far more if the orbit is nearly round."
reproduce:
  command: cd findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/list.py
      label: "Finds the TESS files"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/fetch.sh
      label: "Fetches the light"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/run.sh
      label: "Runs the test"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/length.py
      label: "Length of the dips, both stars, planted dips"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/length_98645.txt
      label: "Its output"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/eem.txt
      label: "Table of normal stars (Mamajek)"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/p_len_98645.csv
      label: "Plot: length"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/p_maxa_98645.csv
      label: "Plot: limit, brighter star"
    - path: findings/followups/hip-98645-71d/code/dips-too-long-for-the-companion/p_max_98645.csv
      label: "Plot: limit, companion"
  data_inputs: "TESS light (MAST: SPOC, TESS-SPOC, QLP), Gaia DR3, table of normal stars by Mamajek"
plot:
  mode: scatter
  x_label: "Length of the dips (hours)"
  y_label: "Fit (best = 100)"
  series:
    - label: "Measured length"
      color: "#2563EB"
      style: line
      points:
        - [2.4, 0.0]
        - [2.6, 0.0]
        - [2.8, 0.0]
        - [3.0, 0.0]
        - [3.2, 0.0]
        - [3.4, 0.0]
        - [3.6, 0.0]
        - [3.8, 0.0]
        - [4.0, 0.0]
        - [4.2, 0.0]
        - [4.4, 0.0]
        - [4.6, 0.0]
        - [4.8, 0.0]
        - [5.0, 0.0]
        - [5.2, 0.0]
        - [5.4, 0.0]
        - [5.6, 0.0]
        - [5.8, 0.0]
        - [6.0, 0.0]
        - [6.2, 0.0]
        - [6.4, 0.001]
        - [6.6, 0.022]
        - [6.8, 0.389]
        - [7.0, 5.5]
        - [7.2, 48.862]
        - [7.4, 100.0]
        - [7.6, 71.676]
        - [7.8, 29.445]
        - [8.0, 12.336]
        - [8.2, 5.728]
        - [8.4, 3.179]
        - [8.6, 1.842]
        - [8.8, 0.849]
        - [9.0, 0.271]
        - [9.2, 0.059]
        - [9.4, 0.009]
        - [9.6, 0.001]
        - [9.8, 0.0]
        - [10.0, 0.0]
        - [10.2, 0.0]
        - [10.4, 0.0]
        - [10.6, 0.0]
        - [10.8, 0.0]
        - [11.0, 0.0]
        - [11.2, 0.0]
        - [11.4, 0.0]
        - [11.6, 0.0]
        - [11.8, 0.0]
        - [12.0, 0.0]
    - label: "Longest dip, companion, round orbit"
      color: "#DC2626"
      style: line
      points:
        - [6.07, 0.0]
        - [6.07, 100.0]
    - label: "Longest dip, brighter star, round orbit"
      color: "#059669"
      style: line
      points:
        - [8.7, 0.0]
        - [8.7, 100.0]
evidence:
  - label: "Length of the dips"
    value: "7.4 hours (68%: 7.2 to 7.7; 95%: 7.0 to 8.2)"
  - label: "Longest dip on a round orbit"
    value: "companion 6.1 hours, brighter star 8.7 hours"
  - label: "Factor for the brighter star"
    value: "4.2 (stretched orbits common), 84 (nearly round)"
  - label: "Eccentricity needed for the companion"
    value: "at least about 0.16"
  - label: "Planted planets of the companion"
    value: "round orbits: 0 of 60 look like the real signal"
---

## Findings

**The main doubt of the entry is which of the two stars dims. The length of the dips gives an answer: it fits a planet of the brighter star. A planet of the companion on a round orbit is ruled out. On a stretched orbit it stays possible, but fits worse.**

The companion is smaller and denser than the brighter star. So a planet with a period of 70.94 days crosses it faster. The entry gives the length of the dips and the longest possible dip for the brighter star, but not for the companion.

| | Brighter star | Companion |
|---|---|---|
| Density (Sun = 1) | 0.69 | 2.03 |
| Longest possible dip, round orbit | 8.7 hours | **6.1 hours** |
| Length we measure | 7.4 hours (7.2 to 7.7) | 7.4 hours (7.2 to 7.7) |

We measured the length again with our own program, from four dips in the TESS light. The 95% range is 7.0 to 8.2 hours. The entry found 7.7 h (7.2 to 8.2). The depth in the middle of the dip is 554 ppm; the entry's 473 ppm is a mean over the dip.

**How much better does the brighter star fit?** This depends on the shape of the orbit, which nobody knows. A planet on a stretched orbit can cross its star more slowly.

| Assumed orbits | Brighter star fits better by a factor of |
|---|---|
| Round | about 8,000 |
| Nearly round (typical eccentricity 0.05) | 84 |
| Often stretched (half normal, width 0.32) | 4.2 |
| Orbits like those of planets weighed by speeds (Kipping 2013) | 5.1 |

For the companion, the orbit needs an eccentricity of at least 0.19 (0.16 for the short end of our range), and the planet must cross the star near the far end of its orbit. This is possible, but not common for planets of this size.

So the length alone favours the brighter star by a factor of about 4 or more. If the orbit is nearly round, the question is almost settled.

## Controls

- **Planted dips.** We put made-up dips into the same TESS light at other times, with the same number of dips and round orbits. For 60 planets of the companion, none gave a factor as high as the real one. (Planets of the companion on stretched orbits could; that is what the table above allows for.) For 60 planets of the brighter star, 30 of 60 did (round orbits).
- **Are the ranges right?** The true length was inside our 68% range in 46 of 60 (brighter star) and 41 of 60 cases (companion).
- **One dip at a time.** We left out each dip in turn. The factor for round orbits stays above 110, and the one for stretched orbits stays between 3.6 to 5.3.
- **A larger star.** One survey gives 1.23 instead of 1.11 times the size of the Sun for the brighter star. With that size the four numbers fall a little, to about 3,800, 59, 3.5 and 4.4.

## Limits

- **Size of the companion.** It is not measured. We took it from the star's brightness and a table of normal stars: 0.70 times as wide and 0.71 times as heavy as the Sun. For the brighter star we used the entry's values (1.11 times as wide and 0.94 times as heavy). Even if the companion were 10% wider, its longest dip on a round orbit would be 6.7 hours, less than the 7.2 hours at the short end of our range.
- **A double companion.** The entry says that the companion may itself be two stars. Each would then be smaller and denser, and the dips even shorter.
- The entry's calculation of the odds already uses the shape of the dips in part. So our factors must not simply be multiplied with its result.
- We did not test a third star that nobody has seen.
- All four dips are in the official TESS light. The dip of 2021 is cut off and was not used.
- The clock comes from the entry. Our test does not check that the signal is real.

## Next steps

- The next dips come on 13 January, 25 March and 4 June 2027 (times in the entry). A telescope on the ground with sharp images could see both stars apart and settle the question.
- If the planet does circle the companion, it is about 3.8 times as wide as Earth and its orbit is stretched.
