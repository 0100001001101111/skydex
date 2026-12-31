---
parent: gaia-dr3-5291458055806647168-close-triple
id: the-third-body-is-probably-an-ordinary-k-dwarf
title: "The single Gaia passes confirm the triple, and its third body is probably an ordinary K dwarf"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "One motion fits the eclipse dates and 78 single Gaia passes. The wobble leaves two options: a K dwarf that gives most of the light, or a dark body of about 1.2 Suns. Wobble and total light favour the K dwarf. The eclipse shape does not, so it is not proven."
reproduce:
  command: cd findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/tap.py
      label: "Gaia archive query"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/red.py
      label: "Reads Gaia passes"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/make_path.py
      label: "Path of the third body, added to the entry program"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/gaia_ecl.py
      label: "Eclipse dates before TESS"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/passes.py
      label: "How well those dates are known"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/passes.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/depth.py
      label: "Own TESS eclipse depths"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/depth.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/shape.py
      label: "Own eclipse shape"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/shape.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/cases.py
      label: "Star sizes"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/shape2.py
      label: "Shape test and planted eclipses"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/shape2.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/sky.py
      label: "Wobble, simple orbit"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/sky2.py
      label: "Wobble, true three-body motion"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/sky2.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/both.py
      label: "Eclipse dates and Gaia passes together"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/both.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/plant.py
      label: "Planted wobbles"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/plant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/light.py
      label: "Total light and wobble"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/light.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/height.py
      label: "Comparison with neighbours"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/height.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/joint.py
      label: "All tests in one sum"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/joint.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/predict.py
      label: "What new data would show"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/predict.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/plot.py
      label: "Makes the plot tables"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/p_gaia.csv
      label: "Plot: Gaia"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/p_K.csv
      label: "Plot: K dwarf"
    - path: findings/followups/gaia-dr3-5291458055806647168-close-triple/code/the-third-body-is-probably-an-ordinary-k-dwarf/p_dark.csv
      label: "Plot: dark body"
  data_inputs: "Gaia DR4 single-pass positions and brightness; TESS full-frame images, 15 sectors 7 to 95; eclipse dates and three-body program of the entry; Gaia DR3 and 2MASS neighbours; main-sequence table of E. Mamajek"
plot:
  mode: scatter
  x_label: "Predicted place of the third body along the line of its orbit (1 = mean distance)"
  y_label: "Measured shift of the light (mas)"
  series:
    - label: "Gaia, 64 passes in 12 groups"
      color: "#2563EB"
      style: points
      points:
        - [-0.909, -0.322]
        - [-0.819, -0.308]
        - [-0.61, -0.3]
        - [-0.547, -0.09]
        - [-0.319, -0.155]
        - [-0.197, -0.08]
        - [0.166, 0.066]
        - [0.405, 0.067]
        - [0.551, 0.205]
        - [0.729, 0.262]
        - [0.847, 0.297]
        - [0.918, 0.375]
    - label: "Expected: K dwarf"
      color: "#16A34A"
      style: line
      points:
        - [-0.929, -0.338]
        - [0.936, 0.341]
    - label: "Expected: dark body"
      color: "#C2410C"
      style: line
      points:
        - [-0.929, -0.408]
        - [0.936, 0.411]
evidence:
  - label: "Dates and Gaia passes in one motion"
    value: "chi-squared 149.9 for 143 dates, 69.8 for 78 passes"
  - label: "Same passes without the wobble"
    value: "chi-squared 212.4"
  - label: "Outer period, both together"
    value: "144.98 ± 0.14 days"
  - label: "Size of the wobble"
    value: "0.356 ± 0.030 mas; expected 0.36 (K dwarf) or 0.42 to 0.44 (dark body)"
  - label: "Height above the line of single stars"
    value: "0.41 and 0.52 mag; expected 0.38 and 0.46 (K dwarf) or 0.75 (dark body)"
  - label: "Eclipse shape"
    value: "slightly favours the dark body"
  - label: "Deciding test"
    value: "eclipse in J 4 times deeper than in blue light if K dwarf, equal if dark body"
---

## Findings

**The triple is real: the motion found from the eclipse dates also fits the single Gaia passes. The entry left the kind of third body open. Only two kinds fit, and an ordinary K dwarf that gives most of the light is the more likely one. This is not proven, because one of our four tests points the other way.**

**1. Eclipse dates and Gaia agree.** The entry compared its outer period with the period in the Gaia list. We used the 78 single Gaia passes (2014 to 2020) and the 143 eclipse dates of the entry (2019 to 2025), with one three-body motion for both.

| | Eclipse dates (143) | Gaia passes (78) |
|---|---|---|
| Chi-squared, fitted together | 149.9 | 69.8 |
| Chi-squared, dates fitted alone | 146.8 | |
| Chi-squared, no wobble | | 212.4 |

The outer period becomes 144.98 ± 0.14 days and the third body has 0.85 ± 0.04 times the mass of the pair.

**2. The wobble leaves two options.** Gaia sees the light of all three stars as one point. How far that point moves depends on who gives the light. We measure 0.356 ± 0.030 milliarcseconds (Gaia lists 0.370 ± 0.039). This fits only if the third body gives almost none of the light, or about 88% of it.

| Third body | Pair stars (Suns) | Third body (Suns) | Misfit of light and wobble (chi-squared) |
|---|---|---|---|
| K dwarf | 0.46 each | 0.78 | 1.9 |
| Dark body | 0.69 each | 1.12 | 8.5 |
| Itself two stars, 3 to 1 | 0.53 each | 0.99 | 16.9 |
| Itself two equal stars | 0.71 each | 1.05 | 29.8 |

So a system of four similar normal stars does not fit.

**3. Four tests of the two options.**

| Test | Measured | K dwarf + two M dwarfs | Dark body + two K dwarfs | Favours |
|---|---|---|---|---|
| Wobble (mas) | 0.356 ± 0.030 | 0.36 | 0.42 to 0.44 | K dwarf |
| Height above the line of single stars, Gaia colour (mag) | 0.41 | 0.38 | 0.75 | K dwarf |
| The same with G − K colour (mag) | 0.52 | 0.46 | 0.75 | K dwarf |
| Eclipse shape in TESS (chi-squared, 100 bins) | | 120 | 112 | dark body |

For the height we used 1,475 neighbours at the same distance, so they are behind about the same dust. Two equal stars together are 0.75 mag brighter than one star of the same colour. The scatter of single stars around the line is about 0.17 mag. The two colour tests are not independent.

With one mass setting everything, the sum of all tests favours the K dwarf by 11, 0 and 6 in chi-squared. The three values are for TESS circles of 1.5, 2.2 and 3 pixels. So the answer depends on how the TESS light is measured, and we call it "probable", not more.

**4. The eclipses did get deeper.** Our own light curves show the same trend, with somewhat lower values than the entry. They are the light lost at the middle, in percent of all light.

| Year | Eclipse A | Eclipse B |
|---|---|---|
| 2019 | 2.9 ± 0.2 | 2.5 ± 0.2 |
| 2021 | 3.7 ± 0.3 | 3.3 ± 0.3 |
| 2023 | 4.5 ± 0.2 | 3.6 ± 0.2 |
| 2025 | 4.3 ± 0.2 | 3.8 ± 0.2 |

## Controls

- **Planted wobbles.** Wobbles from 0 to 0.46 mas were planted in the passes with the star's own noise. They came back right, except that zero comes back as 0.03. A wobble of 0.417 looks as small as the measured one in 1.8% of cases, one of 0.439 in 0.2%.
- **Two halves.** The first and second half of the passes give 0.333 ± 0.039 and 0.390 ± 0.041.
- **Planted eclipses.** We planted 60 eclipse sets of each kind. None of the K dwarf sets leaned towards the dark body as much as the real data. Of the dark-body sets, 17% did. This is the main reason for caution.

## Tests that did not work

- **Our first wobble fit was wrong.** We ran the outer orbit back as a simple oval. It was then off by about a tenth of an orbit. The pair pulls the orbit around, so the full three-body motion is needed.
- **Gaia brightness during eclipses.** Six good passes before 2019 fall within about 0.05 days of a predicted eclipse, and none shows a dip above 0.01 mag. But the predicted dates are uncertain by 0.03 to 0.07 days, so this says nothing about depth.
- **Speeds.** Gaia made 47 single speed measurements, and all are flagged as unusable. The star is too faint.

## Limits

- The K dwarf option needs near-total eclipses of two M dwarfs, and slightly more light from them than the total light prefers.
- We assume normal main-sequence stars, two equal stars in the pair, and a motion in one plane. Unequal stars could change the shape test.
- We use the eclipse dates of the entry and did not measure them again.
- A dark body of about 1.2 Suns would be a heavy white dwarf or something denser. We found no sign of one.

## Next steps

- **One eclipse in two colours.** If the third body is a K dwarf, the eclipse is about 4 times deeper in J (up to 10%) than in blue light (up to 3%). If it is dark, both are about equal.
- **Two or three spectra.** A K dwarf gives one set of strong lines that moves slowly, by up to about 28 km/s to each side in 145 days. A dark body leaves two equal sets of lines that move by about 73 km/s to each side in 4.5 days.
