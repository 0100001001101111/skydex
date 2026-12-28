---
parent: likely-six-solar-mass-black-hole
id: orbit-and-motion-confirmed
title: "The black hole candidate passes: its wobble and its motion are both real"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "We tested the 148.75-day orbit with our own code. The position wobble is far above noise, and the weak Gaia spectra move with it (0 of 1,000 shuffled tests as good). A dark companion has at least 4.7 suns. One normal star cannot do this; a close pair is very unlikely."
reproduce:
  command: cd findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed && bash fetch.sh && python3 wob.py && python3 mass.py && python3 orb.py && python3 run.py && python3 joint2.py && python3 falarm.py && python3 pair.py
  files:
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/orbit.py
      label: "Helper: Gaia scan positions"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/rv.py
      label: "Visit times"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/templates.txt
      label: "Gaia numbers of the template stars"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/tp.txt
      label: "Hot templates"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/tl_used.csv
      label: "Properties of the template stars"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/wob.py
      label: "Period search and noise tests"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/wob.txt
      label: "Its output"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/mass.py
      label: "Orbit size, mass and double-star test"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/mass.txt
      label: "Its output"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/orb.py
      label: "Orbits from positions for the speed test"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/spd.py
      label: "Speed likelihood of each spectrum"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/run.py
      label: "Speed test with ten templates"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/run.txt
      label: "Its output, before the pixel correction"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/corr.py
      label: "Correlation between pixels"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/corr.txt
      label: "Its output"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/joint2.py
      label: "Host type and speed"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/joint2.txt
      label: "Its output"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/falarm.py
      label: "False-alarm rate"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/falarm.txt
      label: "Its output"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/pair.py
      label: "Normal pairs and single visits"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/pair.txt
      label: "Its output"
    - path: findings/followups/likely-six-solar-mass-black-hole/code/orbit-and-motion-confirmed/points_period.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 scan positions, visit spectra and average spectra of template stars"
plot:
  mode: scatter
  x_label: "Period (days)"
  y_label: "Gain in chi2 over a single star"
  series:
    - label: "Orbit at this period"
      color: "#3aa0ff"
      style: line
      points:
        - [25.02, 12.5]
        - [25.08, 16.4]
        - [25.14, 15.3]
        - [25.21, 14.5]
        - [25.27, 15.5]
        - [25.33, 17.3]
        - [25.39, 17.4]
        - [25.45, 16.3]
        - [25.51, 17.1]
        - [25.58, 19.5]
        - [25.64, 20.9]
        - [25.7, 20.8]
        - [25.77, 19.8]
        - [25.83, 19.6]
        - [25.89, 16.1]
        - [25.96, 7.0]
        - [26.02, 2.2]
        - [26.09, 7.5]
        - [26.15, 14.9]
        - [26.22, 20.1]
        - [26.28, 22.3]
        - [26.35, 19.4]
        - [26.42, 14.1]
        - [26.48, 7.3]
        - [26.55, 8.4]
        - [26.62, 9.6]
        - [26.69, 11.3]
        - [26.76, 13.9]
        - [26.82, 16.6]
        - [26.89, 20.6]
        - [26.96, 19.0]
        - [27.03, 15.8]
        - [27.1, 12.4]
        - [27.17, 6.6]
        - [27.24, 5.6]
        - [27.32, 7.4]
        - [27.39, 11.0]
        - [27.46, 11.9]
        - [27.53, 10.0]
        - [27.61, 11.9]
        - [27.68, 11.9]
        - [27.75, 9.5]
        - [27.83, 9.9]
        - [27.9, 9.3]
        - [27.97, 9.5]
        - [28.05, 8.6]
        - [28.13, 8.8]
        - [28.2, 4.5]
        - [28.28, 4.0]
        - [28.35, 3.3]
        - [28.43, 4.3]
        - [28.51, 7.1]
        - [28.59, 8.7]
        - [28.67, 6.9]
        - [28.75, 8.3]
        - [28.82, 11.7]
        - [28.9, 13.5]
        - [28.98, 14.0]
        - [29.07, 12.9]
        - [29.15, 10.0]
        - [29.23, 8.2]
        - [29.31, 6.4]
        - [29.39, 4.6]
        - [29.48, 5.8]
        - [29.56, 6.5]
        - [29.64, 4.8]
        - [29.73, 4.2]
        - [29.81, 3.3]
        - [29.9, 5.5]
        - [29.98, 7.4]
        - [30.07, 11.0]
        - [30.16, 13.2]
        - [30.24, 20.5]
        - [30.33, 18.3]
        - [30.42, 17.9]
        - [30.51, 22.2]
        - [30.6, 27.1]
        - [30.69, 22.4]
        - [30.78, 17.5]
        - [30.87, 14.8]
        - [30.96, 12.7]
        - [31.05, 12.0]
        - [31.15, 13.4]
        - [31.24, 16.0]
        - [31.33, 16.1]
        - [31.43, 18.1]
        - [31.52, 18.8]
        - [31.62, 15.5]
        - [31.71, 10.7]
        - [31.81, 6.2]
        - [31.91, 10.6]
        - [32.01, 13.5]
        - [32.1, 15.2]
        - [32.2, 12.1]
        - [32.3, 17.8]
        - [32.4, 17.2]
        - [32.5, 18.3]
        - [32.61, 26.6]
        - [32.71, 35.7]
        - [32.81, 35.8]
        - [32.91, 29.5]
        - [33.02, 22.2]
        - [33.12, 18.2]
        - [33.23, 15.7]
        - [33.33, 10.6]
        - [33.44, 7.4]
        - [33.55, 7.2]
        - [33.66, 7.1]
        - [33.77, 7.7]
        - [33.88, 6.2]
        - [33.99, 7.8]
        - [34.1, 10.1]
        - [34.21, 11.2]
        - [34.32, 4.8]
        - [34.43, 3.9]
        - [34.55, 5.4]
        - [34.66, 8.4]
        - [34.78, 11.2]
        - [34.89, 13.5]
        - [35.01, 17.3]
        - [35.13, 23.2]
        - [35.25, 27.7]
        - [35.37, 27.3]
        - [35.49, 27.8]
        - [35.61, 25.8]
        - [35.73, 21.8]
        - [35.85, 18.1]
        - [35.98, 14.7]
        - [36.1, 13.5]
        - [36.23, 13.8]
        - [36.35, 13.7]
        - [36.48, 13.8]
        - [36.61, 9.2]
        - [36.74, 11.2]
        - [36.87, 11.5]
        - [37.0, 13.2]
        - [37.13, 10.7]
        - [37.26, 10.8]
        - [37.39, 10.7]
        - [37.53, 10.3]
        - [37.66, 6.9]
        - [37.8, 5.6]
        - [37.94, 6.3]
        - [38.08, 6.9]
        - [38.22, 10.3]
        - [38.36, 12.0]
        - [38.5, 13.7]
        - [38.64, 13.1]
        - [38.78, 15.0]
        - [38.93, 14.0]
        - [39.07, 12.4]
        - [39.22, 15.1]
        - [39.37, 16.1]
        - [39.52, 13.8]
        - [39.67, 9.8]
        - [39.82, 8.6]
        - [39.97, 4.0]
        - [40.13, 6.4]
        - [40.28, 7.1]
        - [40.44, 8.3]
        - [40.59, 13.8]
        - [40.75, 19.1]
        - [40.91, 22.1]
        - [41.07, 18.3]
        - [41.23, 11.7]
        - [41.4, 16.2]
        - [41.56, 15.1]
        - [41.73, 9.1]
        - [41.9, 4.2]
        - [42.07, 3.1]
        - [42.24, 2.2]
        - [42.41, 3.6]
        - [42.58, 7.2]
        - [42.75, 8.7]
        - [42.93, 10.3]
        - [43.11, 10.6]
        - [43.29, 9.4]
        - [43.47, 8.7]
        - [43.65, 8.2]
        - [43.83, 7.3]
        - [44.02, 8.2]
        - [44.2, 10.6]
        - [44.39, 10.3]
        - [44.58, 6.0]
        - [44.77, 5.0]
        - [44.96, 6.2]
        - [45.16, 6.2]
        - [45.35, 7.3]
        - [45.55, 6.9]
        - [45.75, 9.8]
        - [45.95, 13.7]
        - [46.16, 14.7]
        - [46.36, 19.7]
        - [46.57, 21.0]
        - [46.78, 26.1]
        - [46.99, 24.4]
        - [47.2, 19.2]
        - [47.41, 12.4]
        - [47.63, 10.9]
        - [47.85, 12.6]
        - [48.07, 9.6]
        - [48.29, 6.4]
        - [48.52, 7.6]
        - [48.74, 5.8]
        - [48.97, 5.1]
        - [49.2, 9.3]
        - [49.44, 16.9]
        - [49.67, 24.4]
        - [49.91, 27.2]
        - [50.15, 26.3]
        - [50.39, 26.7]
        - [50.63, 28.9]
        - [50.88, 30.9]
        - [51.13, 32.5]
        - [51.38, 32.6]
        - [51.64, 29.3]
        - [51.89, 15.5]
        - [52.15, 11.7]
        - [52.41, 14.8]
        - [52.68, 17.3]
        - [52.95, 17.0]
        - [53.22, 19.4]
        - [53.49, 17.1]
        - [53.76, 21.0]
        - [54.04, 22.8]
        - [54.32, 13.5]
        - [54.61, 8.7]
        - [54.89, 4.6]
        - [55.18, 13.2]
        - [55.48, 18.2]
        - [55.77, 24.6]
        - [56.07, 28.0]
        - [56.38, 27.8]
        - [56.68, 24.9]
        - [56.99, 22.7]
        - [57.31, 26.2]
        - [57.62, 28.5]
        - [57.94, 27.5]
        - [58.26, 21.9]
        - [58.59, 17.5]
        - [58.92, 15.2]
        - [59.26, 11.3]
        - [59.59, 8.1]
        - [59.94, 8.3]
        - [60.28, 10.1]
        - [60.63, 9.1]
        - [60.99, 9.3]
        - [61.35, 6.8]
        - [61.71, 8.0]
        - [62.08, 7.8]
        - [62.45, 8.2]
        - [62.82, 9.7]
        - [63.2, 9.5]
        - [63.59, 10.0]
        - [63.98, 13.4]
        - [64.37, 18.9]
        - [64.77, 19.8]
        - [65.18, 22.1]
        - [65.59, 21.0]
        - [66.0, 18.7]
        - [66.42, 18.9]
        - [66.85, 14.6]
        - [67.28, 17.1]
        - [67.71, 18.5]
        - [68.15, 19.0]
        - [68.6, 16.1]
        - [69.06, 10.1]
        - [69.52, 8.6]
        - [69.98, 6.5]
        - [70.45, 6.0]
        - [70.93, 8.6]
        - [71.42, 9.7]
        - [71.91, 10.9]
        - [72.41, 11.2]
        - [72.91, 13.5]
        - [73.43, 11.0]
        - [73.95, 8.9]
        - [74.47, 6.8]
        - [75.01, 6.0]
        - [75.55, 5.6]
        - [76.1, 8.2]
        - [76.66, 9.4]
        - [77.23, 9.5]
        - [77.81, 9.0]
        - [78.39, 6.9]
        - [78.98, 5.4]
        - [79.58, 3.9]
        - [80.2, 5.5]
        - [80.82, 6.5]
        - [81.45, 10.5]
        - [82.09, 13.8]
        - [82.74, 11.6]
        - [83.4, 11.5]
        - [84.07, 10.2]
        - [84.75, 9.5]
        - [85.45, 10.1]
        - [86.15, 10.8]
        - [86.87, 10.3]
        - [87.6, 10.7]
        - [88.34, 10.1]
        - [89.09, 7.3]
        - [89.86, 5.8]
        - [90.64, 6.5]
        - [91.43, 6.2]
        - [92.24, 7.8]
        - [93.06, 10.8]
        - [93.9, 11.7]
        - [94.75, 8.7]
        - [95.62, 11.7]
        - [96.51, 9.9]
        - [97.41, 9.6]
        - [98.32, 7.6]
        - [99.26, 8.2]
        - [100.21, 8.0]
        - [101.18, 10.5]
        - [102.17, 14.6]
        - [103.18, 13.3]
        - [104.21, 7.1]
        - [105.26, 6.7]
        - [106.34, 7.6]
        - [107.43, 8.3]
        - [108.55, 10.1]
        - [109.69, 13.1]
        - [110.85, 16.4]
        - [112.04, 19.0]
        - [113.26, 15.9]
        - [114.5, 13.3]
        - [115.77, 13.6]
        - [117.07, 11.6]
        - [118.4, 9.6]
        - [119.75, 11.2]
        - [121.14, 12.1]
        - [122.57, 9.6]
        - [124.02, 9.7]
        - [125.51, 8.2]
        - [127.04, 6.1]
        - [128.6, 4.2]
        - [130.21, 6.2]
        - [131.85, 8.0]
        - [133.54, 10.3]
        - [135.27, 11.3]
        - [137.05, 9.5]
        - [138.87, 10.4]
        - [140.74, 15.7]
        - [142.66, 26.3]
        - [144.64, 39.4]
        - [146.67, 49.2]
        - [147.0, 50.6]
        - [147.49, 52.3]
        - [147.98, 53.6]
        - [148.48, 54.5]
        - [148.76, 54.8]
        - [148.98, 54.8]
        - [149.48, 54.1]
        - [149.99, 52.6]
        - [150.5, 50.6]
        - [150.91, 49.1]
        - [153.13, 36.6]
        - [155.41, 28.8]
        - [157.76, 28.2]
        - [160.18, 26.7]
        - [162.67, 27.8]
        - [165.25, 29.4]
        - [167.9, 28.4]
        - [170.65, 21.2]
        - [173.48, 14.6]
        - [176.42, 8.5]
        - [179.45, 9.1]
        - [182.59, 7.4]
        - [185.84, 5.1]
        - [189.21, 4.5]
        - [192.7, 3.1]
        - [196.32, 7.4]
        - [200.08, 10.2]
        - [203.99, 15.6]
        - [208.06, 14.4]
        - [212.29, 18.1]
        - [216.7, 20.2]
        - [221.29, 26.6]
        - [226.08, 30.0]
        - [231.09, 25.0]
        - [236.32, 20.3]
        - [241.79, 14.6]
        - [247.53, 15.4]
        - [253.54, 17.9]
        - [259.85, 24.0]
        - [266.48, 24.7]
        - [273.46, 21.5]
        - [280.82, 17.9]
        - [288.58, 15.9]
        - [296.78, 12.6]
        - [305.47, 7.0]
        - [314.67, 7.6]
        - [324.45, 11.1]
        - [334.86, 15.5]
        - [345.96, 14.0]
        - [357.82, 13.5]
        - [370.52, 12.9]
        - [384.15, 13.6]
        - [398.83, 17.5]
        - [414.67, 18.2]
        - [431.82, 16.4]
        - [450.45, 14.0]
        - [470.77, 8.6]
        - [493.0, 6.3]
        - [517.43, 6.8]
        - [544.42, 4.8]
        - [574.37, 4.9]
        - [607.81, 5.7]
        - [645.38, 9.0]
        - [687.91, 12.3]
        - [736.44, 15.6]
        - [792.33, 16.1]
        - [857.41, 13.4]
        - [934.13, 9.8]
        - [1025.92, 8.6]
        - [1137.73, 9.4]
        - [1276.89, 7.6]
        - [1454.84, 5.5]
    - label: "Best of 144 noise tests"
      color: "#ff9f43"
      style: line
      points:
        - [25, 27.7]
        - [1500, 27.7]
evidence:
  - label: "Period from positions alone"
    value: "148.7 +- 0.3 days"
  - label: "Gain of the orbit in chi2"
    value: "55 (best of 144 noise tests: 28)"
  - label: "Dark companion, host of 2.7 suns"
    value: "above 4.7 suns (97.5% limit); entry: at least 3.75"
  - label: "Speeds, best template"
    value: "ln odds +10.9; 0 of 1,000 shuffles as good"
  - label: "Host type from the spectra"
    value: "Hot: 8,400 to 9,400 K templates fit best"
  - label: "Planted normal pairs that look as heavy"
    value: "4 of 300"
---

The entry says that the A-type giant Gaia DR4 4306843262838331008 most probably moves around a dormant black hole of about 6 suns. The evidence is a small wobble in the Gaia positions and weak motion in 41 Gaia spectra. We tested both with our own code.

## Findings

**The wobble is real.** Our search over all periods from 18 days to 9 years finds 148.76 days as the best period, with no hint from the entry. It improves chi2 by 55. In 144 noise tests the best gain was 28.

**The spectra move with it.** We predicted the motion of the star from the positions alone. Then we asked if the 41 spectra follow this path better than a constant speed. They do. With the best-fitting template the odds are about e^11 to 1. When we shuffled the dates 1,000 times, no case was as good.

| Template star | ln odds for the motion | Shuffled cases as good |
|---|---|---|
| 8,661 K, sharp lines (best fit) | +10.9 | 0 of 1,000 |
| 8,446 K, broad lines | +5.1 | 4 of 1,000 |
| 9,359 K, broad lines | +1.9 | 58 of 1,000 |
| 7,486 K, sharp lines | +18.8 | 0 of 1,000 |

The entry gives 592 to 1, which is ln odds of 6.4. This lies inside our range.

**The companion is heavy.** From the positions alone, for a dark companion:

| Mass of the visible star | Companion, middle value | 97.5% lower limit |
|---|---|---|
| 2.7 suns (entry) | 7.7 suns | 4.7 suns |
| 1.0 suns | | 3.3 suns |
| 0.4 suns (stripped star) | | 2.6 suns |

The entry has 6.2 suns (5.0 to 7.6) and a lower limit of 3.75. We agree, but our upper end is open: up to about 30 suns is possible, because the shape of the orbit is not well known.

**The visible star is hot.** Templates of 8,400 to 9,400 K fit the spectra best. Templates of 4,500 to 5,100 K are clearly worse. So the red colour comes from dust, as the entry says, and the star is not a cool giant.

**Normal stars cannot easily hide there.** A normal companion would also shine, and this makes the wobble smaller. The size and period of the wobble give a mass function of 2.7 suns (above 1.9 at 97.5%). For a visible star of 2.7 suns, one normal star reaches at most 0.2, two equal stars 0.6, and four equal stars 1.65.

## How we did it

- We averaged each Gaia pass over the star field and fitted position, motion, parallax and an orbit. We added extra noise until the fit was fair.
- For the spectra we used average Gaia spectra of 16 bright stars as templates. For each visit we computed how well each speed fits. We did not use Gaia's own visit speeds, because they are only noise for this faint star.

## Controls

- **Close double star?** Gaia's image shape value is a little high (0.11). A close double star can fake an orbit through the scan direction. When we add terms for this, the orbit still gains 50 (or 42 with more terms) at the same period.
- **Single visits.** Without the two strongest passes the gain is 45. Without the two passes that raise the mass most, the companion limit is 4.3 suns.
- **Speeds without the two strongest visits.** The ln odds fall from 10.9 to 5.8 for the best template. For the two broad-line templates they fall to about 1 and -2.
- **Noise in the spectra.** Neighbouring pixels are linked. We found this in our first run, where the odds were far too high, and divided the ln odds by 2.03.
- **Planted pairs.** We planted the strongest wobble that two normal stars can make. In 4 of 300 cases it looked as heavy as the real one.

## Limits

- The planted pairs show that chance can still make a normal pair look this heavy, in about 1% of cases. This does not include how common such triples and black holes are. The entry gives 0.75 for a black hole, and we did not compute our own value.
- The strength of the motion depends on the template. Templates that fit the lines badly gave even higher odds. We do not trust these. The 7,486 K value may be affected in the same way.
- The speed itself is not well measured: 116 km/s, with a 68% range of 84 to 165 for the best template. The entry has 92.
- The mass of the visible star is taken from the entry. We only tested its temperature.
- We did not use the SDSS-V spectrum.

## Next steps

- A few spectra with a normal telescope, near the fast part of the orbit, would settle the speed. The entry suggests mid-2027.
- They would also show if a second set of lines from a normal pair is there.
