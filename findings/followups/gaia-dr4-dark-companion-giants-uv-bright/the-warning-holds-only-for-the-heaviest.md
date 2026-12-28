---
parent: gaia-dr4-dark-companion-giants-uv-bright
id: the-warning-holds-only-for-the-heaviest
title: "Dark-looking giants: hidden hot stars are common only for the heaviest companions"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "We tested the entry on 11,046 Gaia giant binaries. The heaviest dark-looking companions are often ultraviolet-bright (13 of 19), as the entry says. Just below them only 11 of 98 are. We list 55 heavy, dark and ultraviolet-normal systems."
reproduce:
  command: cd findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest && bash fetch.sh
  files:
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/fetch.sh
      label: "Fetches the data and runs the scripts"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/tap.py
      label: "Helper: Gaia archive queries"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/getbin.py
      label: "Gaia DR4 orbits of bright giants"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/pre.py
      label: "Size ratio and mass function"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/galex.py
      label: "Ultraviolet brightness from MAST"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/uvb.py
      label: "Ultraviolet excess against mass function and size ratio"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/uvb.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/rob.py
      label: "Other cuts, matched giants, the cuts of the entry"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/rob.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/quiet.csv
      label: "The 55 heavy, dark, ultraviolet-normal systems"
    - path: findings/followups/gaia-dr4-dark-companion-giants-uv-bright/code/the-warning-holds-only-for-the-heaviest/points_share.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 nss_two_body_orbit (AstroSpectroSB1) and gaia_source, GALEX all-sky survey (MAST)"
plot:
  mode: scatter
  x_label: "Reduced mass function F (suns)"
  y_label: "Share of ultraviolet-bright giants (%)"
  series:
    - label: "Dark-looking (ratio 0.9 or more)"
      color: "#3aa0ff"
      style: line
      points:
        - [0.022, 1.2]
        - [0.066, 2.3]
        - [0.12, 3.3]
        - [0.172, 12.9]
        - [0.22, 41.2]
        - [0.284, 36.6]
        - [0.386, 8.7]
        - [0.539, 13.5]
        - [0.765, 57.1]
    - label: "Companion light seen (ratio below 0.9)"
      color: "#ff9f43"
      style: line
      points:
        - [0.018, 8.6]
        - [0.074, 1.7]
        - [0.129, 8.3]
        - [0.174, 10.4]
        - [0.224, 47.2]
        - [0.286, 62.1]
        - [0.387, 75.0]
        - [0.593, 42.9]
        - [0.892, 83.9]
evidence:
  - label: "Heaviest class, cuts of the entry"
    value: "13 of 19 ultraviolet-bright (entry: 12 of 16)"
  - label: "Giant binaries with light companions, same cuts"
    value: "102 of 7,951 (1.3%)"
  - label: "F 0.35 to 0.75, dark-looking"
    value: "11 of 98 (11%; 95% range 5 to 18)"
  - label: "F 0.2 to 0.35, dark-looking"
    value: "125 of 316 (40%)"
  - label: "Matched giants"
    value: "11 of 98 against 49 of 156, p = 0.0002"
  - label: "Quiet heavy systems listed"
    value: "55"
---

The entry looks at giants whose companions seem dark in Gaia but would be very heavy. It finds that most of those seen by GALEX are bright in the ultraviolet, so hot stars hide there. Its message is that a dark look in Gaia does not prove a black hole. We tested this with a larger sample and a closer control group: other giants that also have companions.

## Findings

**The main result holds.** With the cuts of the entry (companion looks dark, F of 0.75 suns or more, period 300 to 3,000 days, G < 11), 13 of 19 giants are ultraviolet-bright. The entry had 12 of 16. The control group is giant binaries with light companions (F below 0.1). Only 102 of 7,951 of them are bright (1.3%). So the extra light is not a normal feature of giants in binaries.

F is the mass function with the tilt removed. A larger F means a heavier companion.

**It does not hold just below that limit.** This is the share of ultraviolet-bright giants whose companion looks dark:

| F (suns) | Companion of a 1.5-sun giant | Ultraviolet-bright | Share |
|---|---|---|---|
| below 0.1 | below 0.8 suns | 104 of 7,352 | 1% |
| 0.1 to 0.2 | 0.8 to 1.1 suns | 70 of 1,018 | 7% |
| 0.2 to 0.35 | 1.1 to 1.45 suns | 125 of 316 | 40% |
| **0.35 to 0.75** | **1.45 to 2.2 suns** | **11 of 98** | **11%** |
| 0.75 and more | above 2.2 suns | 4 of 7 | 57% |

The share rises, then falls, then rises again. This makes sense. Up to 0.35 the companion can be one normal star, and F stars are bright in the ultraviolet. A heavier single star would be bright enough for Gaia to notice, so it drops out of the dark-looking group. What is left is a pair of small, cool stars, a white dwarf with a small star, or a neutron star. None of these needs to be ultraviolet-bright. Above 0.75, even a pair must contain a hot star, unless the companion is a black hole.

**A list of 55 quiet systems.** These giants have a heavy companion (F 0.35 to 0.75), look dark in Gaia and have a normal ultraviolet brightness. They are in `quiet.csv`. They are not proven neutron stars, because pairs of cool stars also fit. But they are better targets than the ultraviolet-bright ones.

## How we did it

- We took all Gaia DR4 giants brighter than G = 12 with a combined orbit from positions and speeds: 59,976 stars. GALEX has 32,983 of them.
- "Looks dark" means that the light-centre orbit has at least 0.9 times the size of the giant's own orbit. This is the rule of the entry.
- "Ultraviolet-bright" means more than 1 mag above a normal giant of the same colour, brightness and dust.
- For the table we kept only giants that GALEX would see even without extra light, with good orbits: 11,046 stars. This avoids a bias to bright ones. It also leaves only 7 of the heaviest class.

## Controls

- **Other cuts.** With less dust, bluer giants, brighter stars or better orbits, the share at F 0.35 to 0.75 stays between 6 and 14%. At F 0.2 to 0.35 it stays between 34 and 43%.
- **Bright and faint giants.** Hidden light is easier to see next to a faint giant. Both groups show the same drop: 26% to 6% for faint giants, 62% to 29% for bright ones.
- **Matched giants.** We compared each of the 98 giants with giants of F 0.2 to 0.35 that have the same colour, brightness and size ratio. 11 of 98 are bright, against 49 of 156 (p = 0.0002).
- **Companions with visible light.** Where Gaia does see light from the companion, there is much less of a drop: 75% are bright at F 0.35 to 0.45 and 43% at 0.45 to 0.75.
- **A lower limit.** With 0.5 mag instead of 1 mag the shares are 71% and 29%.

## Limits

- Our table has only 7 giants in the heaviest class. The 13 of 19 uses the looser cuts of the entry and can favour bright stars.
- Our class has 77 giants before GALEX, and the entry has 89. We used G < 12, a colour limit and one fixed distance correction. The exact list of the entry is only in its paper, so we did not compare star by star.
- The companion masses in the table assume a giant of 1.5 suns. The real masses are not known for most stars.
- The reasons for the rise and fall are our reading. We did not model them.
- We did not test HD 241325. GALEX has no detection at its position.

## Next steps

- Measure the giant masses of the 55 quiet systems, for example from pulsations seen by TESS. This gives the companion masses.
- Look for the lines of cool stars in infrared spectra of the best ones. No lines would point to a neutron star.
