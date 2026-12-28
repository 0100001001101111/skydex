---
parent: hd-162635
id: orbit-real-period-open
title: "The orbit and the 1.1-sun companion are real, but the period has no upper limit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own blind search finds the same orbit; none of 24 neighbour stars shows anything like it. The companion has 1.14 suns for every possible period. The best period is about 8 years, and 16 years is still allowed. The 0.448-day signal is a vibration of the star."
reproduce:
  command: cd findings/followups/hd-162635/code/orbit-real-period-open && bash fetch.sh && bash run_h16.sh
  files:
    - path: findings/followups/hd-162635/code/orbit-real-period-open/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/ep.py
      label: "Gaia brightness"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/lcdir.py
      label: "TESS light curves"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/jf.py
      label: "Helper: orbit of positions and speeds"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/wide.py
      label: "Helper: orbit with Gaia and Tycho-2"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/ecl.py
      label: "Search for eclipses in TESS"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/run_h16.sh
      label: "Runs every test"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/b16.py
      label: "Blind orbit, neighbours, periods and planted orbits"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/b16.txt
      label: "Its output"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/t16.py
      label: "Waves in four TESS sectors"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/t16.txt
      label: "Its output"
    - path: findings/followups/hd-162635/code/orbit-real-period-open/points_p16.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry and source table; Tycho-2; TESS QLP from MAST"
plot:
  mode: scatter
  x_label: "Period (years)"
  y_label: "chi2 above the best fit"
  series:
    - label: "This work"
      color: "#2ecc71"
      style: line
      points:
        - [5.0, 18.4]
        - [5.5, 8.1]
        - [6.0, 3.7]
        - [6.6, 1.3]
        - [7.5, 0.2]
        - [9.0, 0.2]
        - [11.0, 1.2]
        - [13.0, 2.0]
        - [16.0, 3.3]
    - label: "Entry"
      color: "#ff9f43"
      style: points
      points:
        - [6.6, 1.3]
evidence:
  - label: "Orbit against a straight line"
    value: "Better by 8446 in chi2; at most 56 in 24 neighbour stars"
  - label: "Companion"
    value: "1.14 suns for a star of 5.3 suns; entry 1.19"
  - label: "Period"
    value: "Best 8.3 years, more than 5.5 at 3 sigma, no upper limit; entry 6.6 (5.2 to 13.1)"
  - label: "Parallax with the orbit"
    value: "0.869 mas; entry 0.861"
  - label: "0.448-day signal"
    value: "Same period and size in four TESS sectors, with other periods next to it"
  - label: "Planted companions of 1.2 suns"
    value: "Found as 1.20 (1.17 to 1.23)"
---

The entry says that the hot star HD 162635 has a companion of about 1.2 suns on an orbit of 6.6 years. Gaia did not list this star as a binary. We tested this with our own code.

## Findings

**The orbit is real.** We searched blind, without the numbers of the entry. An orbit is better than a straight line by 8446 in chi2, and better than a simple curve by 571. We did the same search for 24 quiet neighbour stars. Their largest values are 56 and 51.

**The mass is safe.** For a star of 5.3 suns the companion has 1.14 suns; the entry has 1.19. It stays almost the same for every possible period and star mass:

| Star | Companion |
|---|---|
| 4.8 suns | 1.07 suns |
| 5.3 suns | 1.14 suns |
| 5.8 suns | 1.20 suns |

**The period is less certain than the entry says.** The entry gives 6.6 years, with a range of 5.2 to 13.1 years (2 sigma). We added the position from Tycho-2 (about 1991) and get:

| Period (years) | chi2 above the best | Companion (suns) |
|---|---|---|
| 5.0 | 18.4 | 1.22 |
| 5.5 | 8.1 | 1.20 |
| 6.0 | 3.7 | 1.18 |
| 6.6 | 1.3 | 1.16 |
| 8.3 | 0.0 | 1.14 |
| 11.0 | 1.2 | 1.12 |
| 13.0 | 2.0 | 1.11 |
| 16.0 | 3.3 | 1.10 |

So the best period is about 8 years, and 6.6 years is still fine. But there is no real upper limit: 16 years is allowed at 2 sigma. The entry calls the period "bounded". We do not agree with this word. Gaia saw the star for only 5 years.

**The new parallax is right.** The entry says that the Gaia parallax (0.708 mas) is wrong, because Gaia did not know about the orbit. We get 0.869 mas with the orbit; the entry has 0.861. Gaia DR3 had 0.901.

**The signal of 0.448 days is real and steady.** The entry saw it in one TESS sector and asked if it is a vibration of the star or a hidden close pair. We looked at four sectors:

| Sector | Year | Period (days) | Size (ppm) |
|---|---|---|---|
| 13 | 2019 | 0.448 | 2013 |
| 39 | 2021 | 0.448 | 1957 |
| 66 | 2023 | 0.448 | 2033 |
| 93 | 2025 | 0.448 | 1922 |

There are also weaker waves near 1.04, 1.14 and 0.74 days in most sectors. These numbers are not simple multiples of each other. A close pair gives one period and its multiples. A slowly pulsating B star gives many different periods. So the star itself vibrates, which is the first idea of the entry.

**What is the companion?** A normal star of 1.1 to 1.2 suns would give less than 1% of the light next to this bright star. Nobody would see it. So nothing here points to a dark object, and the entry does not claim one.

## How we did it

- We used 58 Gaia passes. We did not use the speeds, because the lines of this hot star are too poor.
- For the period we fitted the orbit again for each fixed period, with 0.025 mas of added noise.
- We used the parallax with the correction from the Gaia main table. With the raw value the companion has 1.22 suns.

## Controls

We added known orbits to the real Gaia data of the 24 neighbour stars:

| Planted | Found | Period found (years, planted 8.3) |
|---|---|---|
| 0.6 suns | 0.61 (0.57 to 0.62) | 6.3 to 12.6 |
| 1.2 suns | 1.20 (1.17 to 1.23) | 7.1 to 10.0 |

So the method measures the mass well and the period badly, as we say above. The parallax comes back to 0.003 mas.

## Limits

- The position from Tycho-2 has an error of 13 to 17 mas. It changes the result very little.
- The mass needs the mass of the bright star, which we did not measure.
- The sizes of the TESS waves depend on how we remove slow changes.

## Next steps

- Change the period to "about 8 years, more than 5.5".
- Take blue spectra for some years. They give the speed of the star, which Gaia could not measure.
