---
parent: toi-2438-eclipse-timing
id: clean-white-dwarf-eclipse-in-all-eight-sectors
title: "The 46.62-hour eclipses are confirmed in all eight TESS sectors and point to a clean white dwarf and red dwarf pair"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "All 108 single eclipses we could test are there, also in three sectors the entry did not use. Flat floor, short edges and steady light point to a hot white dwarf behind a small red dwarf, not to a nova-like star. The bright neighbour probably belongs to it."
reproduce:
  command: cd findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/getone.sh
      label: "Downloads one TESS cutout"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/gz.py
      label: "Downloads the Gaia readings"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/base.py
      label: "Helper: star, clock, Gaia data"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/lc.py
      label: "TESS light curves from the images"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/chip.py
      label: "Place of the star on the TESS chips"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/chip.txt
      label: "Its output"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/times.py
      label: "Eclipse time in every sector"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/times.txt
      label: "Its output"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/fit.py
      label: "Clock, shape, rival periods, controls"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/fit.txt
      label: "Its output"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/stars.py
      label: "Sizes and brightness of the stars"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/stars.txt
      label: "Its output"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/star.csv
      label: "Gaia data of both stars"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/field.csv
      label: "Stars with the same distance and motion"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/plot.py
      label: "Plot data"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/p_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/toi-2438-eclipse-timing/code/clean-white-dwarf-eclipse-in-all-eight-sectors/p_gaia.csv
      label: "Plot: Gaia"
  data_inputs: "TESS full-frame images (sectors 4, 5, 31, 32, 98, 106, 107, 108); Gaia DR4; GALEX and VSX catalogue entries"
plot:
  mode: scatter
  x_label: "Minutes from mid-eclipse"
  y_label: "Light (normal = 1)"
  series:
    - label: "TESS, scaled to the Gaia depth"
      color: "#2855A7"
      style: points
      points:
        - [-70.5, 1.0]
        - [-67.5, 1.009]
        - [-64.5, 1.0]
        - [-61.5, 1.005]
        - [-58.5, 0.965]
        - [-55.5, 0.97]
        - [-52.5, 1.047]
        - [-49.5, 0.955]
        - [-46.5, 0.995]
        - [-43.5, 0.993]
        - [-40.5, 1.001]
        - [-37.5, 1.009]
        - [-34.5, 1.046]
        - [-31.5, 1.001]
        - [-28.5, 1.037]
        - [-25.5, 1.002]
        - [-22.5, 0.973]
        - [-19.5, 0.727]
        - [-16.5, 0.297]
        - [-13.5, 0.314]
        - [-10.5, 0.256]
        - [-7.5, 0.26]
        - [-4.5, 0.289]
        - [-1.5, 0.285]
        - [1.5, 0.267]
        - [4.5, 0.321]
        - [7.5, 0.296]
        - [10.5, 0.307]
        - [13.5, 0.245]
        - [16.5, 0.3]
        - [19.5, 0.752]
        - [22.5, 1.045]
        - [25.5, 1.019]
        - [28.5, 0.994]
        - [31.5, 1.014]
        - [34.5, 1.003]
        - [37.5, 1.004]
        - [40.5, 0.988]
        - [43.5, 0.989]
        - [46.5, 1.014]
        - [49.5, 1.004]
        - [52.5, 1.009]
        - [55.5, 1.023]
        - [58.5, 0.977]
        - [61.5, 0.995]
        - [64.5, 0.986]
        - [67.5, 0.978]
        - [70.5, 0.954]
    - label: "Gaia readings"
      color: "#C2410C"
      style: points
      points:
        - [-54.2, 1.102]
        - [11.6, 0.305]
        - [18.4, 0.281]
        - [18.5, 0.262]
        - [23.8, 0.997]
        - [58.8, 0.995]
        - [67.0, 0.985]
        - [70.7, 1.006]
evidence:
  - label: "Period"
    value: "46.623768 +- 0.000002 hours (1.942657 days), 108 of 108 single eclipses"
  - label: "Rival period of 49.19 hours"
    value: "3 to 7 sigma per sector, against 25 to 78 at 46.62 hours"
  - label: "Eclipse"
    value: "38.0 +- 0.1 min long, edges 1.2 +- 0.3 min, 28% of the light left"
  - label: "Gaia fades"
    value: "11.6, 18.4 and 18.5 min after the middle; the eclipse ends at 19.0"
  - label: "Bright neighbour"
    value: "only star within 1.5 degrees with the same distance and motion, about 700 au away"
---

## Findings

**The 46.62-hour period is right, and the fading star is the one the entry names. All 108 single eclipses that we can test in TESS are there. The eclipse also says what the pair is: most likely a hot white dwarf that disappears behind a small red dwarf, with no gas flowing between them.**

**1. The clock.**

| | Here | Entry |
|---|---|---|
| Period | 46.623768 ± 0.000002 hours (1.942657 days) | 46.62377 hours |
| Mid-eclipse (BJD TDB) | 2461240.44982 ± 0.00004 | 2461240.44991 |
| Length at half depth | 38.0 ± 0.1 minutes | 37.7 minutes |
| TESS sectors | 8 | 5 |

The entry used sectors 32, 98, 106, 107 and 108. The star was also observed in sectors 4, 5 and 31. The eclipse is there too, at 25 to 41 sigma. That extends the TESS record from six to eight years (2018 to 2026). In no sector is it off by more than one minute.

**2. The Gaia period fails.** At 49.19 hours, with the time of the dip left free in every sector, the best dip reaches 3 to 7 sigma. At 46.62 hours it reaches 25 to 78.

**3. The three Gaia fades are not late.** The entry notes that they fall 12 to 18 minutes after mid-eclipse. We find 11.6, 18.4 and 18.5 minutes. That is still inside the eclipse, which ends 19.0 minutes after its middle. A drifting clock cannot be the reason. The Gaia fades date from 2015 to 2019, and TESS sectors 4 and 5 (2018) lie between them and are on time. So Gaia passed by near the end of the eclipse three times by chance.

**4. New: a clean pair, probably not a "nova-like" star.** VSX lists it as a possible eclipsing nova-like system, a star that swallows gas from its neighbour. Several things speak against that:

- The floor of the eclipse is flat and the edges are short: 1.2 ± 0.3 minutes. For normal masses, the hidden star has at most about 0.015 solar radii. That is the size of a white dwarf. A disc of gas would be much larger.
- Outside the eclipse the light is steady. The Gaia readings scatter by 0.008 mag. Stars of this kind usually flicker more.
- In mid-eclipse 28% of the G light is left. At the Gaia distance this is a star of absolute magnitude 10.5, like a red dwarf of about 0.3 solar masses.
- To hide the white dwarf for 38 minutes, the red dwarf must have at least 0.24 to 0.32 solar radii. That fits such a star. It would have to be about 2 solar radii large to lose gas.
- The hidden star has absolute magnitude 9.5 and is bright in the far ultraviolet (GALEX 15.24 mag). That fits a hot white dwarf.

**5. New: probably a triple.** The entry says that the bright neighbour has a similar distance and motion. We searched 1.5 degrees around the pair for other stars that share both. There are none. Two such stars only 2.35 arcsec apart are very unlikely by chance. They are about 700 au apart on the sky, and their motions differ by about 0.5 km/s, which allows a bound orbit.

## Controls

- **Single eclipses.** The shallowest of the 108 still has 80% of the average depth.
- **Double period.** Odd and even eclipses are equally deep (17.7 ± 0.2 and 17.9 ± 0.3 electrons per second).
- **Second eclipse.** Half a cycle later there is no dip. The light changes by less than 1 electron per second in every sector, against 16 to 20 in the main eclipse.
- **Other places.** With the same clock, other places in the images reach at most 2.6 sigma.
- **Position on the chip.** We checked that the star lies on the light-sensitive part in all eight sectors.
- **Errors** come from redrawing whole eclipses.

## Limits

- TESS cannot separate the two stars. That the fainter one is eclipsed rests on the three Gaia fades, as in the entry.
- The masses are assumed, not measured. Sizes scale with them only weakly. The images last 200 seconds or longer, so the edge time is an estimate.
- The Gaia colours in eclipse (blue light down to 4 to 11%, red to 52 to 62%) fit a red dwarf, but the bright neighbour can spoil them.
- Variations slower than a day were removed from the TESS light curves, so we cannot see slow changes there.

## Next steps

A spectrum in mid-eclipse would show the red dwarf alone, and one outside it the white dwarf. Fast photometry of one edge would give the size of the white dwarf. The next eclipses can be predicted to a few seconds from the clock above.
