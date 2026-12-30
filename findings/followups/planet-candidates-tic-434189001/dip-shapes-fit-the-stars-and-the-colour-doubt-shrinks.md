---
parent: planet-candidates-tic-434189001
id: dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks
title: "The three dips have the length and shape expected at these stars, and the colour doubt about TIC 28438952 shrinks"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "New light curves from the TESS images confirm all three dips. Each fits an orbit around its own star. The dip of TIC 28438952 is hardly deeper in green than in red light. A tidal signal in this star turned out to come from the camera."
reproduce:
  command: cd findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/run.sh
      label: "Runs every test"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/stars.txt
      label: "Places of the three stars"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tess.py
      label: "Own TESS light curves, clock and dip"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tess.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/clock.csv
      label: "The same as a table"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/ztf.py
      label: "Dip in green, red and infrared light (ZTF)"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/ztf.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/shape.py
      label: "Does the dip fit an orbit around this star?"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/shape.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tide.py
      label: "Search for tidal brightening"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tide.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tide2.py
      label: "The same for TIC 28438952 in many versions"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tide2.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tide3.py
      label: "Other stars at the same period"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/tide3.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/fold_P1.csv
      label: "Plot: TIC 434189001"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/fold_P2.csv
      label: "Plot: TIC 28438952"
    - path: findings/followups/planet-candidates-tic-434189001/code/dip-shapes-fit-the-stars-and-the-colour-doubt-shrinks/fold_P3.csv
      label: "Plot: TIC 354201899"
  data_inputs: "TESS full-frame images through TESScut (sectors 56 and 83), ZTF light curves (IRSA), TESS Input Catalog"
plot:
  mode: scatter
  x_label: "Hours from the middle of the dip"
  y_label: "Change of light (percent)"
  series:
    - label: "TIC 434189001"
      color: "#2855A7"
      style: points
      points:
        - [-3.999, 0.014, 56.0]
        - [-3.746, 0.065, 61.0]
        - [-3.499, -0.007, 56.0]
        - [-3.246, -0.017, 61.0]
        - [-3.0, 0.04, 56.0]
        - [-2.746, 0.017, 61.0]
        - [-2.5, -0.045, 56.0]
        - [-2.246, -0.084, 61.0]
        - [-2.0, 0.021, 56.0]
        - [-1.746, -0.065, 61.0]
        - [-1.5, 0.044, 56.0]
        - [-1.246, -0.005, 61.0]
        - [-1.0, -0.038, 56.0]
        - [-0.746, -0.634, 61.0]
        - [-0.5, -1.453, 56.0]
        - [-0.246, -1.505, 61.0]
        - [0.0, -1.581, 56.0]
        - [0.254, -1.622, 61.0]
        - [0.5, -1.389, 56.0]
        - [0.754, -0.706, 61.0]
        - [1.0, -0.039, 56.0]
        - [1.254, 0.101, 61.0]
        - [1.5, -0.141, 56.0]
        - [1.754, 0.099, 61.0]
        - [2.0, 0.042, 56.0]
        - [2.254, -0.031, 61.0]
        - [2.5, 0.085, 56.0]
        - [2.754, 0.001, 61.0]
        - [3.0, -0.011, 56.0]
        - [3.254, -0.002, 61.0]
        - [3.5, -0.014, 56.0]
        - [3.754, 0.066, 61.0]
    - label: "TIC 28438952"
      color: "#C2410C"
      style: points
      points:
        - [-3.751, 0.034, 126.0]
        - [-3.502, 0.021, 126.0]
        - [-3.252, -0.061, 123.0]
        - [-3.0, -0.002, 124.0]
        - [-2.748, -0.034, 124.0]
        - [-2.502, -0.076, 126.0]
        - [-2.251, 0.117, 126.0]
        - [-2.002, -0.031, 126.0]
        - [-1.751, 0.023, 126.0]
        - [-1.502, -0.024, 126.0]
        - [-1.251, -0.033, 126.0]
        - [-1.002, -0.013, 126.0]
        - [-0.751, -0.977, 126.0]
        - [-0.502, -1.852, 126.0]
        - [-0.251, -1.928, 126.0]
        - [-0.002, -1.864, 126.0]
        - [0.249, -1.793, 126.0]
        - [0.498, -1.771, 126.0]
        - [0.749, -1.043, 126.0]
        - [0.998, -0.025, 126.0]
        - [1.249, 0.046, 126.0]
        - [1.498, -0.007, 126.0]
        - [1.749, 0.035, 126.0]
        - [1.998, 0.026, 122.0]
        - [2.249, 0.005, 121.0]
        - [2.5, -0.054, 121.0]
        - [2.748, 0.146, 119.0]
        - [2.998, -0.092, 122.0]
        - [3.249, -0.038, 121.0]
        - [3.498, 0.006, 122.0]
        - [3.749, 0.002, 121.0]
        - [3.998, 0.003, 122.0]
    - label: "TIC 354201899"
      color: "#15803D"
      style: points
      points:
        - [-3.996, 0.004, 115.0]
        - [-3.748, 0.036, 119.0]
        - [-3.498, 0.063, 120.0]
        - [-3.248, 0.236, 123.0]
        - [-2.998, -0.046, 120.0]
        - [-2.748, 0.007, 123.0]
        - [-2.498, 0.052, 120.0]
        - [-2.248, -0.057, 123.0]
        - [-1.998, -0.013, 120.0]
        - [-1.751, -0.006, 120.0]
        - [-1.498, -0.13, 116.0]
        - [-1.248, -0.02, 118.0]
        - [-0.995, -0.139, 118.0]
        - [-0.748, -1.613, 123.0]
        - [-0.498, -2.428, 120.0]
        - [-0.244, -2.742, 121.0]
        - [0.002, -2.639, 120.0]
        - [0.252, -2.73, 123.0]
        - [0.502, -2.443, 120.0]
        - [0.754, -1.515, 122.0]
        - [1.002, 0.014, 120.0]
        - [1.252, -0.046, 123.0]
        - [1.502, 0.063, 120.0]
        - [1.752, 0.103, 123.0]
        - [2.002, -0.113, 120.0]
        - [2.252, -0.008, 123.0]
        - [2.502, 0.07, 120.0]
        - [2.752, 0.06, 123.0]
        - [3.002, -0.187, 120.0]
        - [3.252, -0.053, 123.0]
        - [3.502, 0.112, 120.0]
        - [3.752, 0.047, 123.0]
evidence:
  - label: "Star density from the dips, against the catalogue (Sun = 1)"
    value: "1.8, 1.1 and 2.1 against 1.25, 1.2 and 1.8: all agree"
  - label: "TIC 28438952, green minus red dip"
    value: "+0.24 +- 0.17% (entry: +0.8%, 2.6 sigma)"
  - label: "Alternate dips and second eclipses"
    value: "alternate dips agree within 1.5 sigma; no second eclipse, limits near 0.1%"
  - label: "Tidal wave of TIC 28438952"
    value: "307 +- 103 ppm, but four other sources show 90 to 205 ppm too"
  - label: "Limit from the tidal wave"
    value: "below about 100 Jupiter masses for TIC 28438952"
---

## Findings

**All three candidates pass new tests. Each dip has the length and shape expected at its own star. The doubt about the colour of one dip becomes smaller. None of this shows that the objects are planets: brown dwarfs remain possible.**

**1. The dips in our own light curves.** We made them from the raw TESS images of the same two sectors.

| Star (TIC) | Dip in sector 56 | Dip in sector 83 | Even dips | Odd dips | Second eclipse |
|---|---|---|---|---|---|
| 434189001 | 1.62 ± 0.05% | 1.51 ± 0.04% | 1.55 ± 0.04% | 1.55 ± 0.04% | -0.04 ± 0.03% |
| 28438952 | 1.90 ± 0.04% | 1.81 ± 0.03% | 1.88 ± 0.04% | 1.83 ± 0.03% | 0.00 ± 0.02% |
| 354201899 | 2.68 ± 0.06% | 2.54 ± 0.05% | 2.54 ± 0.06% | 2.66 ± 0.06% | -0.03 ± 0.04% |

Our circle of 2 pixels misses a few percent of the light of each star, so these dips are slightly too shallow. With a circle of 2.8 pixels we get 1.74, 2.02 and 2.87%, as in the entry (1.7, 2.0 and 2.9%).

**2. Does the shape fit the star?** The length and the roundness of a dip tell how dense the star is that is being crossed. A pair of other stars hidden in the light would usually give a wrong density.

| Star (TIC) | Density from the dip (Sun = 1) | Density from the catalogue | Width of the object (star = 1) | Distance of the crossing from the middle (star radius = 1) |
|---|---|---|---|---|
| 434189001 | 1.8 (68%: 1.5 to 2.3) | 1.25 ± 0.26 | 0.125 ± 0.003 | 0.73 (95%: 0.53 to 0.80) |
| 28438952 | 1.1 (68%: 0.9 to 1.3) | 1.20 ± 0.24 | 0.133 ± 0.002 | 0.61 (95%: 0.44 to 0.71) |
| 354201899 | 2.1 (68%: 1.8 to 2.4) | 1.81 ± 0.36 | 0.153 ± 0.002 | 0.26 (95%: 0.02 to 0.53) |

All three agree. The widths give about 1.1, 1.2 and 1.1 Jupiter radii, close to the entry (1.1, 1.3 and 1.2).

**3. The colour of the dip of TIC 28438952.** The entry finds a deeper dip in green (2.8 ± 0.3%) than in red (2.0 ± 0.2%) and asks for a check. We corrected every ZTF image with 11 to 16 neighbours. The images then scatter by only 0.7%.

| Star (TIC) | Green | Red | Infrared (i) | Green minus red |
|---|---|---|---|---|
| 28438952 | 2.31 ± 0.11% | 2.06 ± 0.13% | 1.96 ± 0.35% | +0.24 ± 0.17% (1.5 sigma) |
| 434189001 | 1.65 ± 0.18% | 1.73 ± 0.22% | 1.65 ± 0.58% | -0.09 ± 0.28% |

A star is darker near its edge, more so in green. That alone should make a planet's dip slightly deeper in green, by about 0.05%. So nothing here speaks against a planet. For TIC 354201899 ZTF has too few images in the dip for this test.

**4. A signal that did not survive.** A heavy companion stretches its star, which then brightens twice per orbit. In TIC 28438952 we first found such a wave: 307 ± 103 ppm, in both sectors, with the right timing. It would mean about 48 Jupiter masses. Then we measured other light at the same period and timing:

| Source | Wave |
|---|---|
| Neighbour in sector 56 | +205 ± 175 ppm |
| Neighbour in sector 83 | +90 ± 51 ppm |
| TIC 434189001 | +153 ± 50 ppm |
| TIC 354201899 | +136 ± 81 ppm |

All four show a wave of the same sign. So a good part of the signal comes from the camera and not from the star. The Gaia speeds of the entry (-1.8 ± 3.0 km/s) also speak against 48 Jupiter masses, which would need 8.9 km/s. What remains is a limit: below about 100 Jupiter masses (3 sigma). It does not use the Gaia spectra, but it is weaker than the limit of the entry.

## Controls

- **Wrong times.** At wrong phases the ZTF dip of TIC 28438952 scatters by 0.10% (green) and 0.13% (red), and the deepest is 0.14%.
- **Neighbours in ZTF** show no dip at the same times: -0.07 ± 0.09% and -0.01 ± 0.13%.
- **Planted waves** of 600 ppm come back in full.
- **Four separate chains** of the shape fit agree with each other.

## Limits

- The TESS images are the ones the entry used. We tested the method there. The ZTF data overlap too, but we treated them differently.
- The shape test cannot exclude a pair of stars that happens to imitate the right density. It also cannot tell a planet from a brown dwarf, because both are about as wide as Jupiter.
- The densities use star sizes from the TESS Input Catalog, with an assumed error of 5%.
- We did not repeat the analysis of the Gaia spectra.

## Next steps

- Two precise speeds per star, a quarter and three quarters of an orbit after a dip, would decide. For TIC 28438952, 10 Jupiter masses would show as a swing of 3.7 km/s between the two.
