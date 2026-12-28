---
parent: gaia-dr4-3138415654972991488
id: normal-pair-ruled-out
title: "The companion of Gaia DR4 3138415654972991488 is not a pair of normal stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A new fit of the Gaia passes and speeds confirms the 315-day orbit and a companion of 1.34 suns. The light moves 1.02 (0.97 to 1.07) times as far as the star, as for a dark companion. Two normal stars fail in the orbit and in the infrared."
reproduce:
  command: cd findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/vtic.py
      label: "TIC numbers"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/five.py
      label: "Orbit with the light left free"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/five.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/ratio.py
      label: "The ratio test with the published numbers"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/ratio.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/eem.py
      label: "Helper: normal stars"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/pairs.py
      label: "Dark, two normal stars or one normal star"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/pairs.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/sim.py
      label: "Planted orbits"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/sim.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/rob.py
      label: "Other data choices"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/rob.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/ir.py
      label: "Infrared test with planted pairs"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/ir.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/ecl.py
      label: "Helper: TESS light curves"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/scan.py
      label: "Search for eclipses"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/scan5.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3138415654972991488/code/normal-pair-ruled-out/pts_3138.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds, source, orbit and mass tables; 2MASS; TESS QLP from MAST; Pecaut and Mamajek table of normal stars"
plot:
  mode: scatter
  x_label: "Motion of the light / motion of the star (1 = dark companion)"
  y_label: "Chi2 above the best fit"
  series:
    - label: "Orbit fit"
      color: "#e84393"
      style: points
      points:
        - [0.82, 21.57]
        - [0.85, 14.59]
        - [0.88, 9.27]
        - [0.91, 5.34]
        - [0.94, 2.62]
        - [0.97, 0.91]
        - [1.0, 0.08]
        - [1.03, 0.0]
        - [1.06, 0.55]
        - [1.09, 1.64]
        - [1.12, 3.2]
        - [1.15, 5.14]
evidence:
  - label: "Orbit"
    value: "314.9 days, eccentricity 0.31: confirmed"
  - label: "Mass if dark"
    value: "1.34 suns (1.30 to 1.38 for a star of 1.20 to 1.35)"
  - label: "Motion of the light / motion of the star"
    value: "1.02 (0.97 to 1.07); a dark companion needs 1"
  - label: "Two equal normal stars"
    value: "Worse by 74 to 167 in chi2"
  - label: "Infrared light"
    value: "-0.016 mag against normal stars; a pair adds about +0.08"
  - label: "Same test with planted pairs"
    value: "0 of 777 stars look as clean"
  - label: "What is left"
    value: "Heavy white dwarf, two white dwarfs, or a neutron star"
---

The entry says that this star of about 1.3 suns has a dark companion of 1.35 suns. It leaves some options open. We tested the most common false alarm: a close pair of normal stars that is too faint to notice. **This is ruled out, in two independent ways.** The mass in the entry is right too.

## Findings

**The orbit and the mass are confirmed.** We fitted 33 Gaia passes and 21 speeds with our own code:

| | This work | Entry |
|---|---|---|
| Period (days) | 314.9 | 314.4 |
| Eccentricity | 0.307 | 0.291 |
| Companion mass if dark (suns) | 1.34 | 1.35 |

For a star of 1.20 to 1.35 suns the companion has 1.30 to 1.38 suns.

**The light moves as far as the star.** Gaia sees the middle of all the light. If the companion shines, this point moves less than the star. We measure 1.02 (0.97 to 1.07) times the motion of the star. A dark companion gives 1.

**Two normal stars do not fit the orbit.** We gave two equal normal stars their normal light and fitted again. Equal stars give the least light for their mass, so this is the best case for a pair:

| Mass of the visible star | Two equal normal stars, chi2 against dark |
|---|---|
| 1.20 suns | +74 |
| 1.27 suns | +116 |
| 1.35 suns | +167 |

A light pair cannot move the star enough. A heavy pair shines too much, and then the light moves too little.

**Two normal stars do not fit the infrared.** Small stars are red, so they are easy to see in infrared light next to a hot star like this one. We compared the star with 777 normal stars of the same colour and brightness:

| | Extra infrared light (mag) |
|---|---|
| This star | -0.016 |
| Scatter of normal stars | 0.022 |
| After we add two stars of 0.67 suns | +0.076 |

When we add such a pair to each of the 777 stars, none of them looks as clean as this star. This test uses no orbit data at all.

**A small normal star next to a white dwarf is limited too.** The same test rules out a single hidden normal star of 0.52 suns or more (98%).

## How we did it

- We wrote the orbit fit from scratch. It uses the sky position from each Gaia pass and the speed from each visit together, starting from 40 random orbits. Added noise: 0.021 mas in the positions, none in the speeds.
- We used the parallax with the correction that Gaia DR4 gives for this star (0.059 mas).
- The infrared data (K) are from 2MASS. The light of normal stars is from the table of Pecaut and Mamajek. Mass and dust of the visible star are from Gaia.

## Controls

- **Planted orbits.** We made 150 false data sets with a companion that shines (value 0.88). None gave 1.02 or more. With a planted value of 1 we got back 0.995 ± 0.053.
- **One point left out.** Without any one speed the value is 1.00 to 1.04. Without any one pass it is 1.01 to 1.03.
- **Distance correction.** With no correction the value is 1.04, and the mass is 1.38 suns.
- **A star where the test gives another answer.** The same code gives 0.87 (0.83 to 0.92) for Gaia DR4 4798783250633738496, from the same list. So it does not always say "dark".

## Limits

- **This does not show a neutron star.** The mass of 1.30 to 1.38 suns is at the top of the range for white dwarfs. One heavy white dwarf or two white dwarfs still fit.
- The mass depends on the mass of the visible star, which is from Gaia and stellar models. We did not measure it.
- The planted pairs are added to stars that are as bright as the whole system. If we take the light of the pair away first, the extra infrared light is a little larger. So our test is on the safe side.
- We searched two TESS sectors for eclipses with periods of 0.3 to 12 days and found none above the noise.

## Next steps

- Look for hot white dwarfs in ultraviolet light. This is the best way to separate the options that are left.
- Take speeds near the closest approach on 2027-06-29. They make the mass better, but they cannot separate a white dwarf from a neutron star.
- Add to the entry that a pair of normal stars is ruled out.
