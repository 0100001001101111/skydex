---
parent: gaia-dr4-spherex-6012744383779376640-compact-binaries
id: masses-hold-if-dark
title: "Both masses hold at about 1.2 suns, and 1.35 suns needs a companion that shines"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own fit gives 1.21 and 1.20 suns for the two dark companions; the entry has 1.225 for both. Other work gives 1.35 for the first. The star mass cannot explain that. It comes from allowing 4% light from the companion, which a white dwarf cannot give."
reproduce:
  command: cd findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark && bash fetch.sh && bash run_kd.sh
  files:
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/run_kd.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/ep.py
      label: "Gaia brightness"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/jf.py
      label: "Joint orbit of positions and speeds"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/two.py
      label: "Companion masses"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/two.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/rvonly.py
      label: "Orbit from speeds alone"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/rvonly.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/kmass.py
      label: "Star masses from K brightness"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/kmass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/light.py
      label: "Companion mass if it gives light"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/light.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/plantm.py
      label: "Known companions planted in real Gaia data"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/plantm.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/points_kd.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-spherex-6012744383779376640-compact-binaries/code/masses-hold-if-dark/points_k2.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds, source table and mass table; 2MASS"
plot:
  mode: scatter
  x_label: "Motion of the light / motion of the star (1 = dark companion)"
  y_label: "Mass of the companion (suns)"
  series:
    - label: "First star, this work"
      color: "#2ecc71"
      style: line
      points:
        - [1.03, 1.153]
        - [1.0, 1.213]
        - [0.97, 1.28]
        - [0.94, 1.354]
        - [0.91, 1.435]
        - [0.88, 1.526]
        - [0.85, 1.627]
    - label: "Second star, this work"
      color: "#54a0ff"
      style: line
      points:
        - [1.03, 1.145]
        - [1.0, 1.202]
        - [0.97, 1.265]
        - [0.94, 1.334]
        - [0.91, 1.411]
        - [0.88, 1.496]
        - [0.85, 1.591]
    - label: "Entry"
      color: "#ff9f43"
      style: points
      points:
        - [1.0, 1.225]
    - label: "Gaia mass table, first star"
      color: "#e84393"
      style: points
      points:
        - [0.94, 1.352]
evidence:
  - label: "First companion, dark"
    value: "1.213 (1.204 to 1.223) suns; entry 1.225"
  - label: "Second companion, dark"
    value: "1.202 (1.191 to 1.213) suns; 1.15 with the star mass from K"
  - label: "First companion with 4% light"
    value: "1.354 suns, the same as the Gaia mass table (1.352)"
  - label: "Effect of 7% star mass"
    value: "Only 0.035 suns, so it cannot explain 1.35"
  - label: "Planted companions of 1.38 suns"
    value: "0 of 54 weighed as low as the real ones"
---

The entry describes two orange dwarf stars with unseen companions. Both companions get a mass of 1.225 suns, with a total error of about 0.036. We fitted both orbits again from the Gaia positions and speeds with our own code.

## Findings

**Both orbits are real, and the masses mostly hold.** If the companions are dark:

| Star | Period (days) | Companion, this work | Companion, entry |
|---|---|---|---|
| Gaia DR4 6012744383779376640 | 345.04 | 1.213 (1.204 to 1.223) suns | 1.225 |
| Gaia DR4 5923703183421288064 | 1441.6 | 1.202 (1.191 to 1.213) suns | 1.225 |

These ranges cover the orbit only. We use star masses of 0.634 and 0.807 suns from the Gaia mass table, and the parallax with the correction given in the Gaia main table. Without this correction we get 1.236 and 1.239 suns.

**The mass of the visible star matters more than the orbit.** The brightness in K gives another estimate of it:

| Star | Star mass from K | Companion |
|---|---|---|
| 6012744383779376640 | 0.663 | 1.236 (1.226 to 1.245) |
| 5923703183421288064 | 0.733 | 1.152 (1.142 to 1.163) |

So the second companion is less certain than the entry says: about 1.15 to 1.24 suns. The equal values of 1.225 suns depend on the star masses used.

**Why another work found 1.35 suns.** Stahl (2026) and the Gaia mass table give 1.35 suns for the first companion. The entry explains the difference by the 7% error of the star mass. That does not work: 7% changes the companion by only 0.035 suns. The real reason is light. If the companion gives a little light, the light of the pair moves less than the star does, and the companion must be heavier:

| Motion of the light / motion of the star | Companion | chi2 above the best |
|---|---|---|
| 1.00 (dark) | 1.213 | 1.5 |
| 0.97 | 1.280 | 0.3 |
| 0.94 | 1.354 | 0.0 |
| 0.91 | 1.435 | 0.6 |
| 0.88 | 1.526 | 2.4 |

The value 0.94 gives 1.354 suns, the same as the Gaia table (1.352). It needs a companion with about 4% of the light. The Gaia table lists a light ratio of 0.042 (0.006 to 0.078) for this star, so it does include this light.

A white dwarf of this mass cannot give 4%. With the temperature limit in the entry (below about 13,700 K) we estimate about 0.1%. So there are two choices:

- The companion is dark, and has about 1.21 suns.
- Something else shines, such as a small red dwarf next to the companion. Then 1.35 suns is possible, but it is not one single object.

The data prefer neither: the chi2 differs by only 1.5.

**No neutron star is needed.** Both companions are well below 1.38 suns, near the largest mass of a white dwarf. The entry says that they sit at the border between white dwarfs and neutron stars. The simplest reading is two heavy white dwarfs.

## How we did it

- We fitted the positions (65 passes for the first star, 79 for the second) and the Gaia speeds (38 and 34 visits) together.
- For the ranges we moved the companion mass in small steps and fitted all other numbers again.
- The masses from K use the relation of Mann et al. (2019) for small stars.

## Controls

- **Speeds alone, first star.** They give a period of 346.1 +- 2.2 days and a speed of 20.6 +- 0.9 km/s. The positions alone, with a dark companion, predict 20.3 km/s. This is a good, separate check.
- **Positions alone.** They give 1.211 and 1.203 suns.
- **Planted companions.** We added orbits with a known companion to the real Gaia data of 27 quiet neighbour stars for each target. This shows the true error of the method:

| Planted | Found, like the first star | Found, like the second star |
|---|---|---|
| same mass as the real one | 1.214 (1.207 to 1.221) | 1.204 (1.199 to 1.213) |
| 1.38 suns | 1.379 (lowest 1.353) | 1.383 (lowest 1.341) |

No planted companion of 1.38 suns was weighed as low as the real ones.

## Limits

- **The speeds of the second star are too poor to help.** The usual error is 7.5 km/s and the predicted motion is 3.9 km/s. So Gaia cannot test there if the companion gives light. If it gave 4%, its mass would be about 1.33 suns.
- The K relation is made for stars up to about 0.7 suns, so 0.733 is slightly outside its range.
- We did not repeat the infrared and ultraviolet tests of the entry.

## Next steps

- Give the masses as about 1.21 and 1.15 to 1.24 suns, and replace the explanation of the difference to 1.35.
- Take a few good spectra of the first star. A speed of 20.4 km/s means dark, 21.6 km/s means extra light. An error of 0.3 km/s is enough.
