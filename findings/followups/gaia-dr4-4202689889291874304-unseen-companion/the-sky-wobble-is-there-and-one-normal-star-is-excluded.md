---
parent: gaia-dr4-4202689889291874304-unseen-companion
id: the-sky-wobble-is-there-and-one-normal-star-is-excluded
title: "The double image is an unrelated star, and with it removed the sky wobble of the orbit appears"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Gaia lists the star behind the double image: magnitude 17.4, 0.69 arcsec away, unrelated. With its pull removed, the 3.8-year orbit shows in the positions. It is seen nearly edge-on, and the companion has about 3.4 Suns. It is not one normal star; two are possible."
reproduce:
  command: cd findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/tap.py
      label: "Gaia archive query"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/orbit.py
      label: "Helper, reads lists"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/common.py
      label: "Data and models"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/rv.py
      label: "Own orbit from the speeds"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/rv.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/sky.py
      label: "First look at the positions"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/sky.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/joint.py
      label: "Speeds and positions together"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/joint.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/control.py
      label: "Wrong periods and planted wobbles"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/control.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/mass.py
      label: "Mass and light of the companion"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/plot.py
      label: "Plot tables, speeds against the neighbour"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/plot.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/p_sky.csv
      label: "Plot: Gaia"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/p_dark.csv
      label: "Plot: dark companion"
    - path: findings/followups/gaia-dr4-4202689889291874304-unseen-companion/code/the-sky-wobble-is-there-and-one-normal-star-is-excluded/p_star.csv
      label: "Plot: one normal star"
  data_inputs: "Gaia DR4 single-pass speeds and positions; Gaia DR4 source list; main-sequence table of E. Mamajek; dust map of Schlafly and Finkbeiner (IRSA)"
plot:
  mode: scatter
  x_label: "Shift expected if the companion is dark (mas, along the scan)"
  y_label: "Shift measured by Gaia (mas)"
  series:
    - label: "Gaia, 99 passes in 14 groups"
      color: "#2563EB"
      style: points
      points:
        - [-0.588, -0.449]
        - [-0.364, -0.311]
        - [-0.325, -0.307]
        - [-0.308, -0.319]
        - [-0.302, -0.237]
        - [-0.295, -0.235]
        - [-0.288, -0.197]
        - [-0.216, -0.191]
        - [-0.098, -0.114]
        - [0.132, 0.099]
        - [0.295, 0.276]
        - [0.434, 0.342]
        - [0.61, 0.538]
        - [0.664, 0.603]
    - label: "Expected: dark companion"
      color: "#6B7280"
      style: line
      points:
        - [-0.687, -0.687]
        - [0.745, 0.745]
    - label: "Expected: one normal star"
      color: "#C2410C"
      style: line
      points:
        - [-0.687, 0.206]
        - [0.745, -0.224]
evidence:
  - label: "Neighbour"
    value: "Gaia DR4 4202689893618041728, G = 17.4, 0.69 arcsec, 4% of the light, other motion"
  - label: "Orbit in the positions"
    value: "chi-squared 97 instead of 389 for 99 passes"
  - label: "Tilt"
    value: "82 degrees (95%: 73 to 89), nearly edge-on"
  - label: "Wobble, compared with a dark companion"
    value: "0.84 (68%: 0.70 to 1.03; 95%: 0.60 to 1.26)"
  - label: "Companion mass"
    value: "3.4 solar masses (68%: 2.7 to 4.1; 95%: 2.1 to 5.0)"
  - label: "One normal star as companion"
    value: "excluded: expected wobble below 0"
  - label: "Close pair of normal stars"
    value: "not excluded: expected wobble about 0.5 to 0.8 for a light giant"
  - label: "Parallax with the orbit included"
    value: "0.26 ± 0.04 mas, not 0.41 as in the catalogue"
---

## Findings

**The heavy companion is confirmed, and by a second method. The entry called the sky wobble inconclusive, because Gaia saw a double image. We found the star that causes it. When its effect is taken out, the wobble of the 3.8-year orbit shows clearly. One normal star is excluded as the companion. A close pair of normal stars is not, so this is still not proof of a black hole.**

**1. The double image is an unrelated star.** It is in the Gaia DR4 list, but not in DR3.

| | Main star | Neighbour |
|---|---|---|
| Gaia DR4 number | 4202689889291874304 | 4202689893618041728 |
| Magnitude G | 13.82 | 17.38 |
| Distance on the sky | | 0.69 arcsec |
| Motion, east and north (mas per year) | −1.0, +0.3 | −5.0, −10.5 |

The two do not move together, so the neighbour is not the companion. It gives 4% of the light. When Gaia scans so that both images fall on top of each other, it pulls the measured place by up to 1.8 mas. For a star with 4% of the light we expect 1.4 to 1.9. In one week of December 2019 the measured place moved by 3.5 mas, while the scan direction turned by 12 degrees.

**2. The orbit is in the positions.** We let the pull of the neighbour be any smooth curve, and took period, shape and phase from the speeds.

| | Passes | Chi-squared, no orbit | With the orbit |
|---|---|---|---|
| All passes | 99 | 389 | 97 |
| Only passes not marked as blended | 49 | 136 | 25 |

**3. What the speeds alone say.** Our own fit agrees with the entry, but the range is wider.

| | Entry | All 36 speeds | Without the 111 km/s reading |
|---|---|---|---|
| Period (days) | about 1,394 | 1,390 (1,360 to 1,410) | 1,420 (1,390 to 1,450) |
| Mass function (Suns), 95% range | 1.5 to 2.7 | 1.4 to 3.9 | 1.3 to 3.0 |

**4. Speeds and positions together.** The positions give the tilt, which the speeds cannot.

| | All data | Without the 111 km/s reading | Only clean passes |
|---|---|---|---|
| Tilt (degrees) | 82 | 82 | 85 |
| Parallax (mas) | 0.26 ± 0.04 | 0.25 ± 0.04 | 0.25 ± 0.04 |
| Companion (Suns), 68% range | 2.7 to 4.1 | 2.5 to 3.7 | 2.8 to 4.3 |
| Companion, 95% range | 2.1 to 5.0 | 2.0 to 4.3 | 2.2 to 5.2 |

This is for a visible star of 0.8 to 2 Suns. The catalogue parallax of 0.41 comes from a fit that knows neither the orbit nor the neighbour. The star is probably about 3,500 to 4,000 parsecs away, not 2,400.

**5. Does the companion shine?** If it does, the light of both moves less than the visible star alone. We measure the wobble as a part of what a dark companion gives.

| Companion | Expected | Measured |
|---|---|---|
| Dark | 1 | 0.84 (68%: 0.70 to 1.03) |
| Two equal normal stars, visible star 0.8 Suns | 0.76 | |
| Two equal normal stars, visible star 1.2 Suns | 0.58 | |
| Two equal normal stars, visible star 2 Suns | about 0 | |
| One normal star | below 0 | |

One normal star would give most of the light, and the wobble would be small or reversed. That does not fit. Two equal stars of 1.3 to 1.7 Suns fit well if the visible star is light.

## Controls

- **Wrong periods.** With the orbit at 300 to 800 days, chi-squared improves by at most 55, against 292 at the period of the speeds. The positions alone fix the period poorly: 1,200 days is as good, and 1,600 to 2,400 days still gives 214 to 243.
- **Planted wobbles.** We planted 16 wobbles in the real scatter of the passes. Planted 0 came back as −0.01 to 0.01, planted 0.8 as 0.67 to 0.89, and planted 1.0 as 0.93 to 1.15. So a real 0.8 and a real 1.0 cannot be told apart. Planted 0.3 came back as 0.07 to 0.31.
- **Speeds and the neighbour.** The light of the neighbour could disturb the speeds. We see no sign of it: the mean misfit is 1 to 2 km/s in all scan directions, each with an error of 1 to 1.7.

## Limits

- **We nearly got this wrong.** With the catalogue parallax, the wobble looks only half as large as it should, as if the companion shone. A fit with a free parallax removes this. The size of the wobble and the distance depend on each other. If the usual small correction is added to the parallax (+0.035 mas), the measured part falls from 0.84 to 0.74.
- The speeds and positions both cover only about 1.2 laps.
- The mass of the visible star is assumed. Light and dust were estimated roughly.
- Between about 150 and 300 mas the pull of the neighbour is only known from this star itself. The fit with clean passes only gives the same answer.

## Next steps

- **One good spectrum.** Two stars of 1.3 to 1.7 Suns would show weak, fast-moving lines of warmer stars, best in blue light.
- **The next Gaia release.** It will cover more laps and should settle the distance, and with it whether the companion shines.
