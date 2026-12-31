---
parent: lds-191-wd-compact-quadruple
id: the-dark-companion-is-probably-a-normal-white-dwarf-that-shines
title: "The companion of LDS 191 B is probably a normal white dwarf that gives a fifth of the light"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The orbit holds in our own fit. But the colours and the wobble fit two ordinary white dwarfs of about 0.61 and 0.71 Suns better than one light white dwarf of 0.43 Suns with a dark companion of 0.28. So the companion is probably neither dark nor light."
reproduce:
  command: cd findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/run.sh
      label: "Runs every test"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/tap.py
      label: "Gaia archive query"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/red.py
      label: "Reads Gaia passes"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/sky.py
      label: "Own orbit from the Gaia passes"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/sky.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/ctl.py
      label: "Comparison with nearby single white dwarfs"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/ctl.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/da.py
      label: "Same, hydrogen white dwarfs only"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/da.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/light.py
      label: "Same, light white dwarfs"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/light.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/pair.py
      label: "One white dwarf, SkyMapper colours"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/pair.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/two.py
      label: "Two white dwarfs, SkyMapper colours"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/two.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/pairc.py
      label: "One white dwarf, calibrated Gaia colours"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/pairc.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/twoc.py
      label: "Two white dwarfs, calibrated Gaia colours"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/twoc.txt
      label: "Its output"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/plot.py
      label: "Makes the plot tables"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/p_obs.csv
      label: "Plot: LDS 191 B"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/p_two.csv
      label: "Plot: two white dwarfs"
    - path: findings/followups/lds-191-wd-compact-quadruple/code/the-dark-companion-is-probably-a-normal-white-dwarf-that-shines/p_one.csv
      label: "Plot: one white dwarf"
  data_inputs: "Gaia DR4 single-pass positions; Gaia DR3 synthetic colours; SkyMapper DR4; VHS DR5; white dwarf tables of the Montreal group (Bedard et al. 2020); classes from Vincent et al. (2024)"
plot:
  mode: scatter
  x_label: "Wavelength (nm)"
  y_label: "Difference from the best single white dwarf (mag)"
  series:
    - label: "LDS 191 B"
      color: "#2563EB"
      style: points
      points:
        - [354.0, -0.102]
        - [475.0, 0.022]
        - [511.0, 0.007]
        - [622.0, 0.01]
        - [641.0, 0.006]
        - [763.0, -0.012]
        - [777.0, -0.014]
        - [905.0, -0.022]
    - label: "Expected: two normal white dwarfs"
      color: "#C2410C"
      style: points
      points:
        - [354.0, -0.114]
        - [475.0, 0.025]
        - [511.0, 0.009]
        - [622.0, 0.007]
        - [641.0, 0.007]
        - [763.0, -0.012]
        - [777.0, -0.013]
        - [905.0, -0.026]
    - label: "One white dwarf"
      color: "#6B7280"
      style: line
      points:
        - [354.0, 0.0]
        - [475.0, 0.0]
        - [511.0, 0.0]
        - [622.0, 0.0]
        - [641.0, 0.0]
        - [763.0, 0.0]
        - [777.0, 0.0]
        - [905.0, 0.0]
evidence:
  - label: "Orbit, own fit"
    value: "1,427 ± 7 days, 13.08 ± 0.10 mas, chi-squared 264 instead of 216,478"
  - label: "One light white dwarf and a dark one"
    value: "0.43 and 0.28 solar masses; chi-squared 11.8 in 10 colours"
  - label: "Two normal white dwarfs"
    value: "0.61 and 0.71 solar masses; chi-squared 1.3, one more free number"
  - label: "Light of the companion"
    value: "about 21% (68%: 19 to 24%)"
  - label: "Colour pattern of a pair"
    value: "strength 0.95; 0 of 418 normal hydrogen white dwarfs reach it"
  - label: "Same for light white dwarfs"
    value: "2 of 12 reach 0.94; middle 0.61, so not a proof"
  - label: "Speed test"
    value: "lines should split by up to 20 km/s if there are two"
---

## Findings

**The orbit of white dwarf B is right. But the entry's lower limit for the companion (0.27 Suns) is probably far from the true mass. The entry takes all the light to come from one star. The brightness and colours fit better if there are two ordinary white dwarfs, with the second one giving about a fifth of the light.**

**1. The orbit is confirmed.** We fitted the single Gaia passes ourselves.

| | Entry | Our fit |
|---|---|---|
| Period (days) | 1,419.9 | 1,427 ± 7 |
| Size on the sky (mas) | 13.130 | 13.08 ± 0.10 |
| Chi-squared without and with an orbit | | 216,478 and 264 |

At periods more than about 25% away, chi-squared is at least 17,580.

**2. Why the companion may shine.** White dwarf catalogues give B a mass of only 0.43 to 0.45 Suns. They compute this from its brightness: a brighter white dwarf must be larger, and so lighter. If two stars share the light, each one is fainter, smaller and heavier. The wobble then also changes its meaning, because the light of the second star pulls the other way.

**3. Two options, tested on brightness, colours and wobble together.**

| | One light star and a dark one | Two normal white dwarfs |
|---|---|---|
| Star 1 (Suns) | 0.43 (0.41 to 0.43) | 0.61 (0.60 to 0.62) |
| Star 2 (Suns) | 0.28 (0.28 to 0.29) | 0.71 (0.65 to 0.76) |
| Temperatures (K) | 17,200 and cold | 19,500 and 10,600 |
| Light from star 2 | none | 21% (19 to 24%) |
| Chi-squared, calibrated Gaia colours (10 values) | 11.8 | 1.3 |
| Chi-squared, SkyMapper colours (11 values) | 11.9 | 4.5 |

The ranges are 68%. The second option has one more free number, the temperature of star 2. With the SkyMapper colours the masses are 0.62 and 0.67.

The masses in the second option are the most common ones for white dwarfs. The first option needs two unusual stars. White dwarfs of 0.28 Suns are thought to form only when a close partner strips a star, and those pairs usually have orbits of days, not 1,420 days.

**4. The colours show the pattern of a pair.** We fitted single white dwarfs to nearby stars of similar temperature and looked at what was left over in eight colour bands. Strength 1 is the pattern of a pair of 0.62 and 0.65 Suns, and 0 is a single star.

| Stars | Number | Middle | As strong as LDS 191 B |
|---|---|---|---|
| LDS 191 B | 1 | 0.95 | |
| Hydrogen white dwarfs, 0.50 to 0.75 Suns | 418 | −0.02 (scatter 0.18) | 0 |
| Hydrogen white dwarfs, 0.35 to 0.50 Suns | 12 | 0.61 | 1, and one more at 0.94 |

The main signal is in the ultraviolet band u, where B is 0.10 mag brighter than the best single star.

## Controls

- **Calibration.** We took the typical misfit of 604 nearby white dwarfs out of all colours first. It is 0.03 mag or less in each band.
- **Helium white dwarfs.** At first, 26 of the 604 stars looked as strong as B. Of these, 23 are listed as helium white dwarfs, which have a different spectrum, and 3 have no class. B is listed as a hydrogen white dwarf.
- **Two sets of colours.** SkyMapper from the ground and Gaia from space give the same answer.

## Limits

- **The light white dwarfs are a warning.** Most of the 12 also show part of the pattern. Many of them may be hidden pairs, but the models could also be a little wrong for light white dwarfs. So the colour pattern is not a proof.
- **A third option is open.** A star of 0.42 Suns with a hot, heavy one of 1.09 Suns also fits (chi-squared 3.2). It has 17% to 28% of the weight if all masses are equally likely beforehand.
- We assumed that both stars have hydrogen surfaces.
- We did not test the other pair (star A) or whether A and B belong together.

## Next steps

- **A sharp spectrum of the hydrogen lines.** For two normal white dwarfs, two narrow line cores should separate by up to about 20 km/s: 11 km/s for star 1 and 9 for star 2, in opposite directions. For one light star there is one core that moves by 6.5 km/s to each side. The second star is faint, so this needs a large telescope.
- **An ultraviolet brightness.** We found no GALEX measurement at this place.
