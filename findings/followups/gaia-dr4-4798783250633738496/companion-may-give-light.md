---
parent: gaia-dr4-4798783250633738496
id: companion-may-give-light
title: "The unseen companion of Gaia DR4 4798783250633738496 may give off light, so it is not shown to be dark"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A new fit of the Gaia passes and speeds confirms the 1290-day orbit. But the light moves only 0.87 (0.83 to 0.92) times as far as the star. Two normal stars of about 0.76 suns fit as well as a dark object. If it is dark, it has 1.27 suns, not 1.57."
reproduce:
  command: cd findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/vtic.py
      label: "TIC numbers"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/five.py
      label: "Orbit with the light left free"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/five.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/ratio.py
      label: "The ratio test with the published numbers"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/ratio.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/eem.py
      label: "Helper: normal stars"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/pairs.py
      label: "Dark, two normal stars or one normal star"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/pairs.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/sim.py
      label: "Planted orbits"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/sim.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/rob.py
      label: "Other data choices"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/rob.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/ir.py
      label: "Infrared test with planted pairs"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/ir.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/ecl.py
      label: "Helper: TESS light curves"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/scan.py
      label: "Search for eclipses"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/scan5.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4798783250633738496/code/companion-may-give-light/pts_4798.csv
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
        - [0.76, 6.95]
        - [0.79, 3.48]
        - [0.82, 1.3]
        - [0.85, 0.21]
        - [0.88, 0.0]
        - [0.91, 0.53]
        - [0.94, 1.68]
        - [0.97, 3.33]
        - [1.0, 5.4]
        - [1.03, 7.81]
        - [1.06, 10.49]
        - [1.09, 13.4]
        - [1.12, 16.5]
        - [1.15, 19.73]
evidence:
  - label: "Orbit"
    value: "1289.8 days, eccentricity 0.43: confirmed"
  - label: "Motion of the light / motion of the star"
    value: "0.87 (0.83 to 0.92); a dark companion needs 1"
  - label: "Dark companion"
    value: "Worse by 5.5 in chi2, about 2.3 sigma"
  - label: "Mass if dark"
    value: "1.27 suns (1.24 to 1.31); entry 1.57"
  - label: "Mass if light is allowed"
    value: "1.56 suns"
  - label: "Two equal normal stars"
    value: "chi2 -5.4, +3.2 or +30.8 against dark, for a star of 1.27, 1.34 or 1.42 suns"
  - label: "One normal star"
    value: "Ruled out"
---

The entry says that this star of about 1.3 suns has a **dark** companion of 1.57 suns, in the range of neutron stars. We fitted the raw Gaia data again. The orbit is real. But the data do not show that the companion is dark. They lean the other way: **the companion may give about 7% of the light, as a close pair of normal stars would.**

## Findings

**The orbit is confirmed.** From 77 Gaia passes and 46 speeds we get 1289.8 days and an eccentricity of 0.431. The entry has 1290.4 days and 0.431.

**The light moves less than the star.** Gaia sees the middle of all the light. If the companion is dark, this point moves exactly as far as the star. If the companion shines, it moves less. The speeds tell us how far the star really moves, so we can compare:

| | Motion of the light / motion of the star |
|---|---|
| Dark companion | 1 |
| Measured | 0.87 (0.83 to 0.92) |
| Two equal normal stars, 1.53 suns in total | 0.86 |

A dark companion is worse by 5.5 in chi2. This is about 2.3 sigma, so it is a hint and not a proof.

**The entry's own test points the same way.** The entry gives a ratio of 1.093 ± 0.064 and calls it "consistent with a non-luminous companion". With Gaia's published numbers we get 1.085 if we divide the orbit from the speeds by the orbit from the sky. So a value above 1 means that the light moves *less* than the star. This value also uses the parallax without the correction that Gaia DR4 gives for this star (0.063 mas). With the correction the ratio is 1.145.

**"Dark" and "1.57 suns" do not belong together.** The mass depends on what we assume about the light:

| Assumption | Companion mass (star of 1.34 suns) |
|---|---|
| Dark | 1.27 suns |
| Light left free | 1.56 suns |

Gaia's own mass table gives 1.56 suns (1.41 to 1.72). In the same row it says that the companion has 0.072 (0.036 to 0.111) times the light of the star. So the mass in the entry comes from a solution where the companion shines. If the companion is really dark, it has 1.24 to 1.31 suns (for a star of 1.27 to 1.42 suns). A heavy white dwarf can have this mass.

**What can the companion be?** We gave each option its normal light and fitted the orbit again:

| Mass of the visible star | Two equal normal stars, chi2 against dark | Their total mass |
|---|---|---|
| 1.27 suns | -5.4 (better) | 1.51 |
| 1.34 suns | +3.2 (a little worse) | 1.53 |
| 1.42 suns | +30.8 (ruled out) | 1.53 |

So the answer depends on the mass of the visible star. One normal star is ruled out in all cases.

## How we did it

- We wrote the fit from scratch. It uses the sky position from each Gaia pass and the speed from each visit together, starting from 40 random orbits. Added noise: 0.006 mas in the positions, none in the speeds.
- We fixed the motion of the light at 16 values from 0.70 to 1.15 and fitted everything else each time.
- The light of normal stars is from the table of Pecaut and Mamajek. Mass and dust of the visible star are from Gaia.

## Controls

- **Planted orbits.** We made 150 false data sets with a dark companion, at the real times and with the real errors. Only 0.7% gave a value of 0.87 or less. With a planted value of 0.87 we got back 0.875 ± 0.049.
- **One point left out.** Without any one speed the value is 0.85 to 0.89. Without any one pass it is 0.87 to 0.88.
- **Distance correction.** With no correction at all, the value is 0.92 (0.87 to 0.97), and dark is worse by 2.1.
- **Larger speed errors.** With errors 1.3 times larger, dark is worse by 3.3.
- **A star where the test gives "dark".** The same code gives 1.02 (0.97 to 1.07) for Gaia DR4 3138415654972991488, from the same list.

## Limits

- 2.3 sigma can be chance. We looked at five stars from this list, so one result like this is less surprising.
- Two normal stars are only one option. A white dwarf next to a normal star would also give some light. We did not fit this.
- **The infrared does not help here.** The star is 0.06 ± 0.03 mag brighter in the infrared than normal stars of its colour. But a hidden pair would add only 0.01 to 0.03 mag.
- We searched six TESS sectors for eclipses with periods of 0.3 to 12 days and found none above the noise. A pair eclipses only if we see it from the side, so this does not rule out a pair.

## Next steps

- Change "dark companion of 1.57 suns" to "unseen companion: 1.27 suns if dark, about 1.5 suns if it is a pair of normal stars".
- **Take one good spectrum in red light.** Two stars of 0.76 suns give about 7% of the light in G, and more in the red. Their lines move fast, so they should show up next to the lines of the bright star.
- More speeds also help. The error of the ratio comes mostly from the speeds. The Gaia speeds have errors of a few km/s; ten speeds with errors of 0.1 km/s would settle the question.
