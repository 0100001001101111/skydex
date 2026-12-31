---
parent: tic-422288503-2d
id: dips-confirmed-but-the-star-may-be-two
title: "TIC 422288503: the K2 dips hold up in an own reduction, but the star is bright enough to be two"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Our own reduction of the K2 images shows the same dips every 2.4276 days, on the right star. But the star is 0.8 to 1.05 mag brighter than nearby red dwarfs of its colour, so it may be a close pair. The planet would still have about 3 Earth radii."
reproduce:
  command: cd findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/k2.py
      label: "Own K2 light curve and dip in every pixel"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/k2.txt
      label: "Its output"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/search.py
      label: "Period search, single dips, controls"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/search.txt
      label: "Its output"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/tess.py
      label: "TESS sector 91"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/tess.txt
      label: "Its output"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/blocked.py
      label: "Transit model"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/shape.py
      label: "Shape of the dip and star density"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/shape.txt
      label: "Its output"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/star.py
      label: "Brightness against nearby red dwarfs"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/star.txt
      label: "Its output"
    - path: findings/followups/tic-422288503-2d/code/dips-confirmed-but-the-star-may-be-two/p_dip.csv
      label: "Plot: folded dip"
  data_inputs: "K2 campaign 17 images (EPIC 212512256); TESS sector 91; Gaia DR3; 2MASS"
plot:
  mode: scatter
  x_label: "Hours from the middle of the dip"
  y_label: "Change of brightness (%)"
  series:
    - label: "Our K2 light curve, all dips folded"
      color: "#2563EB"
      style: points
      points:
        - [-2.96, -0.078]
        - [-2.64, -0.009]
        - [-2.32, -0.018]
        - [-2.0, 0.093]
        - [-1.68, -0.012]
        - [-1.36, -0.002]
        - [-1.05, 0.072]
        - [-0.73, -0.025]
        - [-0.41, -0.525]
        - [-0.09, -0.714]
        - [0.23, -0.631]
        - [0.55, -0.321]
        - [0.87, 0.047]
        - [1.19, 0.045]
        - [1.51, 0.001]
        - [1.83, 0.112]
        - [2.15, 0.094]
        - [2.47, 0.12]
        - [2.79, 0.025]
evidence:
  - label: "Period"
    value: "2.4276 days (entry 2.42768)"
  - label: "Depth"
    value: "0.61 ± 0.06%; all 27 single dips positive"
  - label: "Place"
    value: "only in the pixels of the red dwarf; bright neighbours 19 ± 19 electrons per second"
  - label: "Evenness of the dips"
    value: "normal: scatter 1.3 times the expected one, 2.1 at other phases"
  - label: "Brightness of the star"
    value: "0.83 to 1.05 mag above similar red dwarfs; 2 to 5% are as bright"
  - label: "Planet radius"
    value: "2.9 Earths for one star, about 3.2 for two equal stars"
  - label: "TESS sector 91"
    value: "no use: a planted dip adds about 0.3 sigma with real noise"
---

## Findings

**The dips are real in our own reduction of the K2 images, and they come from the red dwarf. But the star is about twice as bright as normal red dwarfs of its colour. It may be two stars in one. Even then, the planet would be about as large as the entry says. TESS cannot help.**

**1. The dips are there.** We summed the pixels of the star ourselves and removed the drift of the telescope with the position of the bright neighbour. The entry modelled the shape of the star images instead.

| | Entry | Our reduction |
|---|---|---|
| Period, blind search from 1 to 20 days | 2.42768 days | 2.4272 days |
| Period, fine search | 2.42768 ± 0.0002 | 2.4276 |
| Depth | 0.71 ± 0.04% | 0.61 ± 0.06% |
| Even and odd dips | 0.76 and 0.65% | 0.55 ± 0.06 and 0.53 ± 0.06% |

- The blind search finds the period with 8.3 sigma. The best unrelated period has 5.7.
- All 27 single dips are positive.
- Each half of the campaign finds the same period alone (2.4270 and 2.4275 days, 6.8 and 6.9 sigma).
- At 231 other start times, the same period gives at most 2.8 sigma.

**2. The right star.** We measured the dip in every pixel. It shows only in the pixels of the red dwarf, strongest in its brightest one (3.6 ± 0.5 electrons per second). The two bright neighbours together change by 19 ± 19, which is nothing.

**3. One worry of the entry goes away.** The entry found that the dips differ in depth a little more than expected. In our light curve the scatter is 1.3 times the expected one. At 76 other phases the middle value is 2.1, and 89% are as large. So the dips are not unusually uneven.

**4. A new worry: the star is too bright.** We compared it with about 860 to 1,060 nearby red dwarfs with good single-star fits in Gaia.

| Compared at the same | Light | Brighter by | Share of stars as bright |
|---|---|---|---|
| Colour BP−RP | G | 0.83 mag | 2% |
| Colour BP−RP | K | 0.88 mag | 3% |
| Colour G−K | K | 1.05 mag | 5% |

Two equal stars would give 0.75 mag. With a little dust in the way (0.04 mag), the numbers are 0.77, 0.79 and 0.89. A star rich in metals or a young star can also be this bright. At 196 parsecs, Gaia may not notice a pair closer than about 0.1 arcseconds with a long period.

**5. What this means for the planet.**

| | One star | Two equal stars |
|---|---|---|
| Radius of the star (Suns) | 0.342 | 0.257 each |
| Radius of the planet (Earths) | 2.9 | about 3.2 |

In a pair, the real dip is twice as deep, but the star is smaller. The two effects nearly cancel. If the planet belonged to a fainter second star, it would be larger.

## Controls

- **Other pixel sets.** A smaller and a larger set give 0.56 ± 0.06% and 0.64 ± 0.06%.
- **Upside-down light.** The same search finds at most 7.1 sigma, at 1.84 days. That is close to our 8.3, so our blind search alone would not be safe. The agreement of both halves is the stronger point.
- **Bright neighbours.** The search in their light finds 6.7 sigma at 11.5 days, with no link to 2.43 days.
- **Halfway between the dips** there is no second dip (−0.11 ± 0.04%).

## Tests that did not work

- **TESS.** Sector 91 (2025) is the only one. The forecast is uncertain by 0.2 days by then. A planted dip adds only 1.0 sigma, and about 0.3 with the real noise. The bright neighbours cover the star, and our image model even gives it negative light. So TESS says nothing here.
- **Star density from the shape of the dip.** The entry finds 3.4 to 8.1 times the density of the Sun and excludes a star like the Sun. Our fit allows 1 to 15. A Sun-like star is only 0.4 worse in chi-squared. With one image every 30 minutes, our shape test is too weak to repeat the entry's result.
- Our first comparison sample stopped at colour 2.95, right next to the star. It gave 0.3 to 0.7 mag. We extended it to 3.25 and use only that one.

## Limits

- Both reductions use the same K2 images. This is not a second telescope.
- Our depth includes a little light from the neighbours, so it is a lower limit.
- The brightness test shows that a pair is possible. It does not show that there is one.

## Next steps

- **A sharp image** (adaptive optics or speckle) can find a second star down to about 0.05 arcseconds.
- **One spectrum** would show two sets of lines for a close pair, or a high metal content for a single star.
- **A transit from the ground** in red light with a telescope of 1 metre or more. The time must be searched over about ± 0.3 days by now, or a longer observing run is needed.
