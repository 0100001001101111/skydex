---
parent: tic-337134552-eclipsing-red-dwarfs
id: gaia-spectra-show-the-second-star-and-give-masses
title: "Gaia spectra show the second star of TIC 337134552 and give masses of 0.34 and 0.19 Suns"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "24 Gaia spectra fitted together show faint lines of the second star, moving opposite to the first at 109 km/s. With the TESS eclipses this gives about 0.34 and 0.19 Suns. The brighter star is lighter than the entry assumed."
reproduce:
  command: cd findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/sb2.py
      label: "Reads the spectra; first scan"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/sb2.txt
      label: "Its output"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/sb2b.py
      label: "Two-star fit, planted spectra, controls"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/sb2b.txt
      label: "Its output"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/lc.py
      label: "TESS light around the eclipses"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/lc.txt
      label: "Its output"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/ecl.py
      label: "Eclipse model, masses and sizes"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/ecl.txt
      label: "Its output"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/prof.py
      label: "Size ratio and other speeds"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/prof.txt
      label: "Its output"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/plot.py
      label: "Makes the plot table"
    - path: findings/followups/tic-337134552-eclipsing-red-dwarfs/code/gaia-spectra-show-the-second-star-and-give-masses/p_swing.csv
      label: "Plot: gain for every swing"
  data_inputs: "Gaia DR4 single spectra and speeds; TESS sectors 42, 43, 70 and 71; star table of Pecaut and Mamajek (2013, updated)"
plot:
  mode: scatter
  x_label: "Swing of the second star (km/s, positive = opposite to the first)"
  y_label: "Chi-squared gain over a single star"
  series:
    - label: "Real spectra"
      color: "#2563EB"
      style: line
      points:
        - [-240.0, -27.4]
        - [-220.0, -33.7]
        - [-200.0, -31.5]
        - [-180.0, -31.4]
        - [-160.0, -27.0]
        - [-140.0, -21.8]
        - [-120.0, -21.2]
        - [-100.0, -20.0]
        - [-80.0, -17.4]
        - [-60.0, -0.1]
        - [-40.0, -10.6]
        - [-20.0, -7.7]
        - [0.0, -1.5]
        - [20.0, -0.7]
        - [40.0, -2.2]
        - [60.0, 1.6]
        - [80.0, 4.8]
        - [100.0, 18.6]
        - [120.0, 15.3]
        - [140.0, 11.7]
        - [160.0, 8.8]
        - [180.0, -1.8]
        - [200.0, 3.4]
        - [220.0, 3.4]
        - [240.0, -4.6]
evidence:
  - label: "Speed swings"
    value: "63.2 ± 1.5 and 109 ± 6 km/s"
  - label: "Second star in the spectra"
    value: "chi-squared gain 23; best of 100 planted single stars −11"
  - label: "Masses"
    value: "0.34 ± 0.04 and 0.19 ± 0.02 Suns"
  - label: "Radii"
    value: "0.375 ± 0.02 and 0.235 ± 0.03 Suns"
  - label: "Tilt"
    value: "about 84 degrees, partial eclipses"
  - label: "Size ratio"
    value: "not fixed by the eclipses alone: 0.6 to 1.1 fit almost equally well"
---

## Findings

**Gaia's stored spectra show faint lines of the second star, moving opposite to the first. This gives the first direct masses for this pair: about 0.34 and 0.19 Suns. The brighter star is lighter than the entry assumed (0.42 to 0.52).**

The entry said that a few spectra showing both stars would fix the masses. Gaia DR4 already holds 24 spectra of this star. Each one is too noisy to show the second star, so we fitted all of them together on the entry's eclipse clock.

**1. The second star shows up.** The fit has one free line pattern, carried by one star or by two. The entry's period and eclipse time were kept fixed.

| | Value |
|---|---|
| Speed swing of the brighter star | 63.2 ± 1.5 km/s |
| Speed swing of the second star | 109 ± 6 km/s |
| Chi-squared gain from the second star | 23 |
| Best gain if the second star moves the same way as the first | none (−0.1) |

The second star has to move opposite to the first, and only that direction gives a clear gain. In 100 false data sets with a single star and the real noise, the best gain was −11.

**2. Masses and sizes.** We combined the speeds with our own model of the TESS eclipses (sector 42, 2-minute data).

| | Brighter star | Second star |
|---|---|---|
| Mass (Suns) | 0.34 ± 0.04 | 0.19 ± 0.02 |
| Radius (Suns) | 0.375 ± 0.02 | 0.235 ± 0.03 |
| Normal radius for this mass | 0.34 | 0.23 |

The two sizes together are 0.60 to 0.62 Suns, about 5% to 9% more than normal. That is not significant: if the second star moves at 117 km/s instead of 109, both sizes are normal.

**3. The eclipses do not cover the whole star.** The orbit is tilted by about 84 degrees, so each star covers only a part of the other. This has a consequence: the eclipses alone do not fix the size ratio.

| Size ratio | Chi-squared above the best | Light from the second star |
|---|---|---|
| 0.40 | 138 | 10% |
| 0.50 | 17 | 15% |
| 0.60 | 7 | 20% |
| 0.70 | 4 | 26% |
| 0.90 | 0 | 37% |
| 1.10 | 2 | 47% |

The spectra break this tie. The second star gives about 16% of the light there, and planted tests show that the fit reads this share too low by about a third. So about 15% to 28% is likely, and we used size ratios from 0.55 to 0.7 for the radii above.

**4. Against the entry.** The entry's mass for the second star (0.19 to 0.21) agrees with ours. Its mass for the brighter star came from the brightness and is higher than ours by about two errors. Our speed swing of the brighter star is also higher than the entry's 56 km/s. The entry used Gaia's single speeds, which treat the light as one star. The lines of the second star pull those speeds towards the middle.

## Controls

- **Planted pairs.** We planted our solution in the real noise 36 times. The fit returns 63.0 ± 0.9 and 108.3 ± 5.0 km/s.
- **Third star.** A star 3.2 arcseconds away may add still light. With 15% of still light in the fit, the swings are 63.8 and 109.1 km/s, and the gain falls to 13.
- **One spectrum left out.** The second swing stays between 100 and 111 km/s and the gain between 8 and 24. The smallest gain comes when the last spectrum is missing.
- **Other TESS sectors.** Sectors 43, 70 and 71 give the same summed size (0.185 of the orbit) and the same surface brightness ratio (0.72 to 0.73).
- **Limb darkening.** Two other laws change the summed size by less than 1%.

## Tests that did not work

- Our first fit did not keep the total light fixed. It then preferred a meaningless solution with a huge second star. We fixed the total light and ran all tests again.
- Resampling the eclipses gave an error of only 0.03 for the size ratio. The table above shows that this is far too small, so we did not use it.

## Limits

- The signal of the second star is weak. It is clear against planted single stars, but its swing rests on 24 noisy spectra.
- The mass of the brighter star changes by about 10% if the second swing changes by 5 km/s.
- We assumed a round orbit and the same line pattern for both stars. The second star is cooler, so its pattern will differ a little.
- Star spots were removed with a smooth curve. Spots inside the eclipsed area could shift the sizes.

## Next steps

- **A few sharp spectra near the largest swing.** The lines should be about 172 km/s apart. That would bring the masses to a few percent and settle the size ratio through the light ratio.
- **Eclipses in infrared light.** They show the cooler star better and would also narrow the size ratio.
