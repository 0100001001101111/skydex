---
parent: ogle-lmc-ecl-26996-fading-eclipses
id: macho-shows-the-eclipses-were-weak-in-the-1990s-too
title: "The eclipses of OGLE-LMC-ECL-26996 were also weak in the 1990s: they came and went in about 24 years"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Old MACHO light shows eclipses of 13 ± 12% and 18 ± 5% of their later size up to 1997, and 62 ± 6% by 1997 to 2000. They were gone again by about 2018. A slowly tilting orbit fits the whole record. TESS is too noisy here to add much."
reproduce:
  command: cd findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/run.sh
      label: "Runs every test"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/lc.py
      label: "Reads the light curves"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/geo.py
      label: "Two-star model with changing tilt"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/geo_26996.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/scale.py
      label: "Eclipse size by years, wrong clocks, planted eclipses"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/scale_26996.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/years.py
      label: "Depths by year without a model"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/years_26996.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/nights.py
      label: "Nights in eclipse"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/nights_26996.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/tess.py
      label: "TESS sizes"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/tess_26996.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/tess_26996.csv
      label: "TESS by sector"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/leave.py
      label: "Forecast without the old survey"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/leave_26996.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/boot.py
      label: "Error ranges"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/boot_26996.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/macho.py
      label: "MACHO: control stars and period search"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/macho.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/omap.py
      label: "Scatter in OGLE-III"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/omap.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/extra.py
      label: "Colours and neighbours"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/extra.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/tess_01431.txt
      label: "TESS control star"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/plot.py
      label: "Plot data"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/p_26996_ground.csv
      label: "Plot: ground and Gaia"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/p_26996_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/ogle-lmc-ecl-26996-fading-eclipses/code/macho-shows-the-eclipses-were-weak-in-the-1990s-too/p_26996_model.csv
      label: "Plot: steady tilt"
  data_inputs: "MACHO (NCI Australia), OGLE-III map and OGLE-IV, Gaia DR4 (ESA), TESS cutouts (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Size of the eclipses (% of 2009.6 to 2012.6)"
  series:
    - label: "MACHO, OGLE and Gaia"
      color: "#2563EB"
      style: points
      points:
        - [1994.74, 13.0]
        - [1996.76, 18.0]
        - [1998.74, 62.0]
        - [2011.0, 103.0]
        - [2012.04, 91.0]
        - [2012.95, 56.0]
        - [2016.01, 32.0]
        - [2019.84, 7.0]
    - label: "TESS"
      color: "#D97706"
      style: points
      points:
        - [2018.85, 2.0]
        - [2020.85, -11.0]
        - [2023.4, 5.0]
        - [2025.45, 23.0]
    - label: "Orbit tilting at a steady rate"
      color: "#059669"
      style: line
      points:
        - [1992.5, 0.0]
        - [1993.0, 0.0]
        - [1993.5, 0.0]
        - [1994.0, 0.0]
        - [1994.5, 0.5]
        - [1995.0, 1.5]
        - [1995.5, 3.9]
        - [1996.0, 8.3]
        - [1996.5, 14.2]
        - [1997.0, 21.5]
        - [1997.5, 29.8]
        - [1998.0, 39.0]
        - [1998.5, 48.7]
        - [1999.0, 58.8]
        - [1999.5, 69.0]
        - [2000.0, 79.2]
        - [2000.5, 88.7]
        - [2001.0, 97.2]
        - [2001.5, 103.5]
        - [2002.0, 107.8]
        - [2002.5, 110.8]
        - [2003.0, 113.0]
        - [2003.5, 114.5]
        - [2004.0, 115.5]
        - [2004.5, 116.1]
        - [2005.0, 116.5]
        - [2005.5, 116.7]
        - [2006.0, 116.8]
        - [2006.5, 116.8]
        - [2007.0, 116.7]
        - [2007.5, 116.5]
        - [2008.0, 116.1]
        - [2008.5, 115.5]
        - [2009.0, 114.6]
        - [2009.5, 113.1]
        - [2010.0, 111.1]
        - [2010.5, 108.1]
        - [2011.0, 104.0]
        - [2011.5, 97.9]
        - [2012.0, 89.6]
        - [2012.5, 80.2]
        - [2013.0, 70.1]
        - [2013.5, 59.8]
        - [2014.0, 49.7]
        - [2014.5, 39.9]
        - [2015.0, 30.6]
        - [2015.5, 22.2]
        - [2016.0, 14.9]
        - [2016.5, 8.8]
        - [2017.0, 4.3]
        - [2017.5, 1.7]
        - [2018.0, 0.5]
        - [2018.5, 0.0]
        - [2019.0, 0.0]
        - [2019.5, 0.0]
        - [2020.0, 0.0]
        - [2020.5, 0.0]
        - [2021.0, 0.0]
        - [2021.5, 0.0]
        - [2022.0, 0.0]
        - [2022.5, 0.0]
        - [2023.0, 0.0]
        - [2023.5, 0.0]
        - [2024.0, 0.0]
        - [2024.5, 0.0]
        - [2025.0, 0.0]
        - [2025.5, 0.0]
        - [2026.0, 0.0]
evidence:
  - label: "Size 1992.9 to 1995.6 (MACHO)"
    value: "13 ± 12% of the size in 2009.6 to 2012.6"
  - label: "Size 1995.6 to 1997.6 (MACHO)"
    value: "18 ± 5%"
  - label: "Size 1997.6 to 2000.0 (MACHO)"
    value: "62 ± 6%"
  - label: "Size 2017.6 to 2024 (OGLE, Gaia)"
    value: "7 ± 4%"
  - label: "Eclipses possible, if the tilt changes steadily"
    value: "about 1994.5 to 2018.1"
---

## Findings

**The fading is real. But the eclipses were not always there before: in the 1990s they were weak or absent. They grew, were largest at some time between 2001 and 2011, and were gone again by about 2018. The whole episode lasted roughly 24 years. A slowly tilting orbit explains this.**

The entry has light from 2010 onwards. We added the MACHO survey, which watched the same star from November 1992 to January 2000 (MACHO star 45.1635.974, 0.2 arcsec from the OGLE position).

### Size of the eclipses, 1992 to 2024

We took the shape of both eclipses from 2009.6 to 2012.6 and fitted only its size. 100% is a deepest dip of 0.158 mag.

| Years | Source | Measurements | Size |
|---|---|---|---|
| 1992.9 to 1995.6 | MACHO | 162 | 13 ± 12% |
| 1995.6 to 1997.6 | MACHO | 340 | 18 ± 5% |
| 1997.6 to 2000.0 | MACHO | 307 | 62 ± 6% |
| 2009.6 to 2011.6 | OGLE | 322 | 103 ± 3% |
| 2011.6 to 2012.6 | OGLE | 252 | 91 ± 4% |
| 2012.6 to 2014.6 | OGLE | 119 | 56 ± 4% |
| 2014.6 to 2017.6 | OGLE, Gaia | 177 | 32 ± 4% |
| 2017.6 to 2024 | OGLE, Gaia | 245 | 7 ± 4% |

The last two rows add to the entry. Its late block starts in 2014, when the eclipses were not quite gone.

The same result without any fit: before 1997.6, 43 MACHO measurements fall where full eclipses would dim the star by more than 0.06 mag. The expected mean is 0.104 mag. The measured mean is 0.022 mag.

### A tilting orbit fits

We fitted all ground light and Gaia light with two round stars on a slightly stretched orbit.

| Tilt of the orbit | Misfit (1,924 measurements) |
|---|---|
| Fixed | 2510 |
| Changes at a steady rate | 2044 |
| Rate may change too | 2036 |

With a steady rate, the tilt changes by 0.91 degrees per year (0.84 to 0.99). Eclipses are then possible from 1994.5 (1993.8 to 1995.1) to 2018.1 (2017.7 to 2018.6). They are deepest in 2006. These ranges are for 95% and hold only for a steady rate. If the rate may change, the dates are much less certain.

### What this says about a third star

The usual cause of such a tilt is a third star. We did not detect one. If it is there, the speed of the tilt limits its orbit. For a round outer orbit, the period is at most about 330 days if the third star has half of all the mass, and about 230 days if it has a quarter. These are rough estimates. A stretched outer orbit may be longer.

### Which star makes the eclipses

The entry asks this. Its variable neighbour, 3 arcsec away, has magnitude 20.30 in Gaia. It gives 11% of the joint light. If it went completely dark, the joint light would drop by only 0.12 mag. OGLE saw 0.144 ± 0.008 mag in the middle of the main eclipse and 0.104 ± 0.006 mag in the second one (2010.6 to 2011.6). So this neighbour is very unlikely to be the source. A closer star that Gaia does not separate stays possible.

## Controls

- **Known eclipsing stars in the same MACHO images.** OGLE-LMC-ECL-01431 is as bright as 26996. MACHO shows its eclipses at 0.232 and 0.107 mag (OGLE catalog: 0.249 and 0.121). OGLE-LMC-ECL-01484 also shows both eclipses.
- **Wrong clock.** With the clock moved to 40 wrong moments, the size is 0 within 4 percentage points, with a scatter of 4 to 8 points.
- **Planted eclipses.** Full eclipses planted in each block come back at 96 to 102%.
- **Clock not tuned to MACHO.** With the period from OGLE and Gaia only, we tried 100 shifts all around the orbit on MACHO light after 1995.8. The best is no shift, with 29 ± 4%.
- **Red and blue apart.** From 1997.6 on, MACHO red gives 63 ± 12% and blue 52 ± 9%. A neighbour 5 arcsec away gives 6 ± 18% and 7 ± 12%.

## Tests that did not settle anything

- **OGLE-III, 2001 to 2008.** The light curve is not public, but the star map gives its scatter: 0.044 mag over 57 nights. This is more than for 94% of stars of the same brightness. The tilt model expects 0.044 (0.031 to 0.059). This fits deep eclipses in those years, but it is weak evidence.
- **TESS, 2018 to 2025.** We used 23 sectors, including 2018 to 2019 and 2023, which the entry left out. The size is 2 ± 15%. So full eclipses are excluded, but small ones are not. The control star 01431 gives 100 ± 18%. Its wrong-clock value is −16%, so the method is not very clean at this brightness.
- **Search for the period in MACHO alone.** The known period is only fifth best and is not significant.
- **Forecast from OGLE and Gaia alone.** This failed. A steady tilt fitted without MACHO puts the first eclipses in 1977 to 1989, and MACHO rules that out. Without MACHO, the start could not be known.

## Limits

- There is no public light curve between January 2000 and 2010. We infer the maximum from the model and did not see it.
- The sizes of the two stars are poorly known, because the two tilt laws give different values.
- The errors in the table are formal. The wrong-clock scatter is a fairer guide.
- We used the MACHO measurements with errors below 0.15 mag and set the level separately for each side of the telescope mount.

## Next steps

- The OGLE-III light curve of star LMC134.7.361 would show the maximum directly.
- Spectra could show a third star, or a slow change of the speed of the pair.
- A tilting orbit can bring the eclipses back. We cannot say when.
