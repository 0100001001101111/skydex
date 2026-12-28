---
parent: gaia-dr4-1874164131285937408
id: lighter-if-dark-pair-unlikely
title: "The companion of Gaia DR4 1874164131285937408 has 1.35 suns if it is dark, and a pair of normal stars is unlikely"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A new fit of the Gaia passes and speeds confirms the 1169-day orbit. A dark companion has 1.35 suns, not 1.50. Two normal stars fit worse in the orbit and show too little infrared light, but they are not fully ruled out."
reproduce:
  command: cd findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/vtic.py
      label: "TIC numbers"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/five.py
      label: "Orbit with the light left free"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/five.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/ratio.py
      label: "The ratio test with the published numbers"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/ratio.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/eem.py
      label: "Helper: normal stars"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/pairs.py
      label: "Dark, two normal stars or one normal star"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/pairs.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/sim.py
      label: "Planted orbits"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/sim.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/rob.py
      label: "Other data choices"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/rob.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/ir.py
      label: "Infrared test with planted pairs"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/ir.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/ecl.py
      label: "Helper: TESS light curves"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/scan.py
      label: "Search for eclipses"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/scan5.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/dips.py
      label: "Single dips of another star"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/dips.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1874164131285937408/code/lighter-if-dark-pair-unlikely/pts_1874.csv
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
        - [0.7, 19.09]
        - [0.73, 13.32]
        - [0.76, 8.89]
        - [0.79, 5.56]
        - [0.82, 3.15]
        - [0.85, 1.51]
        - [0.88, 0.5]
        - [0.91, 0.03]
        - [0.94, 0.0]
        - [0.97, 0.34]
        - [1.0, 0.99]
        - [1.03, 1.9]
        - [1.06, 3.02]
        - [1.09, 4.31]
        - [1.12, 5.76]
        - [1.15, 7.32]
evidence:
  - label: "Orbit"
    value: "1168.8 days, eccentricity 0.41: confirmed"
  - label: "Mass if dark"
    value: "1.35 suns (1.30 to 1.40 for a star of 1.23 to 1.42); entry 1.50"
  - label: "Motion of the light / motion of the star"
    value: "0.93 (0.86 to 1.00); a dark companion needs 1"
  - label: "Two equal normal stars"
    value: "Worse by 2.3, 10.9 or 25.4 in chi2, for a star of 1.23, 1.33 or 1.42 suns"
  - label: "Infrared light"
    value: "+0.008 mag against normal stars; a pair adds about +0.05"
  - label: "Same test with planted pairs"
    value: "4 to 5% of stars look as clean"
  - label: "Status"
    value: "Dark is preferred, but not proven"
---

The entry says that this star of about 1.3 suns has a dark companion of 1.50 suns. We fitted the raw Gaia data again and tested if a close pair of normal stars could be hidden there. **The orbit is right. If the companion is dark, it has 1.35 suns, not 1.50. A pair of normal stars is unlikely, but not fully ruled out.**

## Findings

**The orbit is confirmed.** From 81 Gaia passes and 57 speeds we get 1168.8 days and an eccentricity of 0.411. The entry has 1167.6 days and 0.414.

**The mass in the entry needs light from the companion.**

| Assumption | Companion mass (star of 1.33 suns) |
|---|---|
| Dark | 1.35 suns |
| Light left free | 1.51 suns |

Gaia's own mass table gives 1.51 suns, but in the same row it gives the companion 0.045 (0.002 to 0.087) times the light of the star. For a dark companion the mass is 1.30 to 1.40 suns (for a star of 1.23 to 1.42 suns). A heavy white dwarf can have this mass.

**Does the light move as far as the star?** Gaia sees the middle of all the light. With a dark companion it moves exactly as far as the star. We measure 0.93 (0.86 to 1.00). So dark is fine (worse by only 1.0 in chi2), but the test is not very sharp.

**Two normal stars fit the orbit worse.** We gave two equal normal stars their normal light and fitted again. Equal stars give the least light for their mass, so this is the best case for a pair:

| Mass of the visible star | Two equal normal stars, chi2 against dark |
|---|---|
| 1.23 suns | +2.3 |
| 1.33 suns | +10.9 |
| 1.42 suns | +25.4 |

**The infrared also speaks against a pair.** Small stars are red, so they add infrared light. We compared the star with 5332 normal stars of the same colour and brightness:

| | Extra infrared light (mag) |
|---|---|
| This star | +0.008 |
| Scatter of normal stars | 0.025 |
| After we add two stars of 0.76 suns | +0.049 |

When we add such a pair to each normal star, 4 to 5% look as clean as this star. So this test alone is weak evidence, but it uses no orbit data and points the same way.

## How we did it

- We wrote the orbit fit from scratch. It uses the sky position from each Gaia pass and the speed from each visit together, starting from 40 random orbits. No added noise was needed.
- We used the parallax with the correction that Gaia DR4 gives for this star (0.061 mas). The ratio in the entry (1.004) is close to what we get *without* this correction (1.022). With it, the published numbers give 1.084 ± 0.076. The value is the orbit from the speeds divided by the orbit from the sky, so above 1 means that the light moves less.
- The infrared data (K) are from 2MASS. The light of normal stars is from the table of Pecaut and Mamajek. Mass and dust of the visible star are from Gaia.

## Controls

- **Planted dark companions.** In 120 false data sets with the real times and errors, 18% give 0.93 or less. So our value is normal for a dark companion.
- **Planted light.** With planted values of 0.925 and 0.87 we got back 0.929 ± 0.065 and 0.874 ± 0.058.
- **One point left out.** Without any one speed the value is 0.90 to 0.97. Without any one pass it is 0.91 to 0.93.
- **Distance correction.** With no correction the value is 0.98 and the dark mass is 1.47 suns. So the correction matters for the mass.

## Limits

- **The answer depends on the visible star.** If it has only 1.23 suns, the pair is almost as good as a dark companion in the orbit.
- A white dwarf next to a small normal star is not ruled out. For this star the infrared gives no limit.
- This does not show a neutron star. One heavy white dwarf or two white dwarfs also fit.
- We searched two TESS sectors for eclipses with periods of 0.3 to 12 days and found nothing convincing. A pair eclipses only if we see it from the side.

## Next steps

- Change the mass in the entry to 1.35 suns if the companion is dark.
- **Take one good spectrum in red light.** Two stars of 0.76 suns would give about 7% of the light in G, and more in the red.
- Measure the mass of the visible star better. This decides if the orbit alone can rule out a pair.
