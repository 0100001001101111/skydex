---
parent: gaia-dr4-3082412751767070720
id: pair-ruled-out-mass-lower
title: "The companion of Gaia DR4 3082412751767070720 is not a pair of normal stars, but it is lighter than claimed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A new fit of the Gaia passes and speeds confirms the 456-day orbit. Two normal stars fail in the orbit and in the infrared, so the companion looks dark. But a dark companion has 1.35 suns, not 1.50, and this fits a heavy white dwarf."
reproduce:
  command: cd findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/vtic.py
      label: "TIC numbers"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/five.py
      label: "Orbit with the light left free"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/five.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/ratio.py
      label: "The ratio test with the published numbers"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/ratio.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/eem.py
      label: "Helper: normal stars"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/pairs.py
      label: "Dark, two normal stars or one normal star"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/pairs.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/sim.py
      label: "Planted orbits"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/sim.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/rob.py
      label: "Other data choices"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/rob.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/ir.py
      label: "Infrared test with planted pairs"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/ir.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/ecl.py
      label: "Helper: TESS light curves"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/scan.py
      label: "Search for eclipses"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/scan5.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/dips.py
      label: "Single dips in TESS"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/dips.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3082412751767070720/code/pair-ruled-out-mass-lower/pts_3082.csv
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
        - [0.79, 15.88]
        - [0.82, 9.12]
        - [0.85, 4.48]
        - [0.88, 1.61]
        - [0.91, 0.19]
        - [0.94, 0.0]
        - [0.97, 0.82]
        - [1.0, 2.48]
        - [1.03, 4.83]
        - [1.06, 7.77]
        - [1.09, 11.18]
        - [1.12, 14.98]
        - [1.15, 19.1]
evidence:
  - label: "Orbit"
    value: "456.1 days, eccentricity 0.14: confirmed"
  - label: "Mass if dark"
    value: "1.35 suns (1.32 to 1.38 for a star of 1.25 to 1.37); entry 1.50"
  - label: "Motion of the light / motion of the star"
    value: "0.93 (0.89 to 0.97); a dark companion needs 1; 1.6 sigma"
  - label: "Two equal normal stars"
    value: "Worse by 171 to 309 in chi2"
  - label: "Infrared light"
    value: "-0.026 mag against normal stars; a pair adds about +0.07"
  - label: "Same test with planted pairs"
    value: "About 0.1% of 6903 stars look as clean"
  - label: "What is left"
    value: "Heavy white dwarf, two white dwarfs, or a neutron star"
---

The entry says that this star of about 1.3 suns has a dark companion of 1.50 suns. We tested two things: is it really dark, and is the mass right? **A pair of normal stars is ruled out, so "dark" holds up. But the mass for a dark companion is 1.35 suns, not 1.50.**

## Findings

**The orbit is confirmed.** From 59 Gaia passes and 27 speeds we get 456.1 days and an eccentricity of 0.144. The entry has 455.9 days and 0.142.

**Two normal stars do not fit the orbit.** Gaia sees the middle of all the light. If the companion shines, this point moves less than the star. We gave two equal normal stars their normal light and fitted again. Equal stars give the least light for their mass, so this is the best case for a pair:

| Mass of the visible star | Two equal normal stars, chi2 against dark |
|---|---|
| 1.25 suns | +171 |
| 1.31 suns | +235 |
| 1.37 suns | +309 |

**Two normal stars do not fit the infrared.** Small stars are red, so they add infrared light. We compared the star with 6903 normal stars of the same colour and brightness:

| | Extra infrared light (mag) |
|---|---|
| This star | -0.026 |
| Scatter of normal stars | 0.026 |
| After we add two stars of 0.68 suns | +0.065 |

When we add such a pair to each normal star, only about 0.1% look as clean as this star. This test uses no orbit data. It also rules out a single hidden normal star of 0.52 suns or more (98%) next to a white dwarf.

**The mass in the entry needs light from the companion.**

| Assumption | Companion mass (star of 1.31 suns) |
|---|---|
| Dark | 1.35 suns |
| Light left free | 1.51 suns |

Gaia's own mass table gives 1.51 suns, but in the same row it gives the companion 0.039 (0.012 to 0.065) times the light of the star. This does not fit a dark object. For a dark one, 1.35 suns is the right number (1.32 to 1.38 for a star of 1.25 to 1.37 suns). A heavy white dwarf can have this mass.

**One small tension stays.** If we leave the light free, it moves 0.93 (0.89 to 0.97) times as far as the star. A dark companion needs 1. The difference is 2.6 in chi2, or 1.6 sigma. This can be chance (see the controls).

## How we did it

- We wrote the orbit fit from scratch. It uses the sky position from each Gaia pass and the speed from each visit together, starting from 40 random orbits. Added noise: 0.013 mas and 1.30 km/s.
- We used the parallax with the correction that Gaia DR4 gives for this star (0.060 mas). The ratio in the entry (1.032) agrees with the parallax *without* this correction. With it, the published numbers give 1.079. The value is the orbit from the speeds divided by the orbit from the sky, so above 1 means that the light moves less.
- The infrared data (K) are from 2MASS. The light of normal stars is from the table of Pecaut and Mamajek. Mass and dust of the visible star are from Gaia.

## Controls

- **Planted dark companions.** In 120 false data sets with the real times and errors, 7.5% give 0.93 or less. So the small tension is not strange.
- **Planted light.** With planted values of 0.93 and 0.90 we got back 0.925 ± 0.040 and 0.896 ± 0.038.
- **One point left out.** Without any one speed the value is 0.90 to 0.95. Without any one pass it is 0.93.
- **Distance correction.** With no correction the value is 0.96 and the dark mass is 1.42 suns.

## Limits

- **This does not show a neutron star.** One heavy white dwarf or two white dwarfs still fit.
- The mass depends on the mass of the visible star, which is from Gaia and stellar models.
- **TESS does not help.** We searched four sectors for eclipses. There are single dips of 0.7 to 1.6% in three of them, and other stars nearby do not show them as strongly. But two of the three come during slow drifts and near small jumps of the pointing. A star that is six times brighter is only 44 arcsec away, so its light is mixed in. We cannot say where these dips come from. They do not repeat with one clear period.

## Next steps

- Change the mass in the entry to 1.35 suns if the companion is dark.
- Add to the entry that a pair of normal stars is ruled out.
- Look for a hot white dwarf in ultraviolet light.
- Take a light curve with a telescope that separates the star from its bright neighbour. This would show if the dips are real.
