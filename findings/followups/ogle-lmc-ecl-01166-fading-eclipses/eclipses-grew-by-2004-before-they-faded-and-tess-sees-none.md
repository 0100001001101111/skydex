---
parent: ogle-lmc-ecl-01166-fading-eclipses
id: eclipses-grew-by-2004-before-they-faded-and-tess-sees-none
title: "The eclipses of OGLE-LMC-ECL-01166 grew by 2004 before they faded, and TESS sees none from 2018 to 2025"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Split by year, the OGLE light shows eclipses at 31 ± 3% of full size in 2001 to 2003, full size from about 2004, and almost nothing after 2014. TESS gives 0 ± 1% in 26 sectors. A slowly tilting orbit fits, with eclipses from about 1999 to 2016."
reproduce:
  command: cd findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/run.sh
      label: "Runs every test"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/lc.py
      label: "Reads the light curves"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/geo.py
      label: "Two-star model with changing tilt"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/geo_01166.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/scale.py
      label: "Eclipse size by years, wrong clocks, planted eclipses"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/scale_01166.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/years.py
      label: "Depths by year without a model"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/years_01166.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/nights.py
      label: "Nights in eclipse"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/nights_01166.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/tess.py
      label: "TESS sizes"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/tess_01166.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/tess_01166.csv
      label: "TESS by sector"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/leave.py
      label: "Forecast without the old survey"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/leave_01166.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/boot.py
      label: "Error ranges"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/boot_01166.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/plot.py
      label: "Plot data"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/p_01166_ground.csv
      label: "Plot: ground and Gaia"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/p_01166_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/ogle-lmc-ecl-01166-fading-eclipses/code/eclipses-grew-by-2004-before-they-faded-and-tess-sees-none/p_01166_model.csv
      label: "Plot: steady tilt"
  data_inputs: "OGLE-III and OGLE-IV, Gaia DR4 (ESA), TESS cutouts (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Size of the eclipses (% of 2004.6 to 2009.6)"
  series:
    - label: "OGLE and Gaia"
      color: "#2563EB"
      style: points
      points:
        - [2002.53, 31.0]
        - [2004.05, 92.0]
        - [2005.77, 96.0]
        - [2008.11, 102.0]
        - [2011.04, 78.0]
        - [2012.04, 58.0]
        - [2012.95, 39.0]
        - [2015.99, 3.0]
        - [2019.85, 1.0]
    - label: "TESS"
      color: "#D97706"
      style: points
      points:
        - [2018.85, 0.0]
        - [2020.85, -3.0]
        - [2023.4, 3.0]
        - [2025.45, 2.0]
    - label: "Orbit tilting at a steady rate"
      color: "#059669"
      style: line
      points:
        - [1992.5, 0.0]
        - [1993.0, 0.0]
        - [1993.5, 0.0]
        - [1994.0, 0.0]
        - [1994.5, 0.0]
        - [1995.0, 0.0]
        - [1995.5, 0.0]
        - [1996.0, 0.0]
        - [1996.5, 0.0]
        - [1997.0, 0.0]
        - [1997.5, 0.0]
        - [1998.0, 0.0]
        - [1998.5, 0.0]
        - [1999.0, 0.4]
        - [1999.5, 1.7]
        - [2000.0, 5.0]
        - [2000.5, 9.9]
        - [2001.0, 16.0]
        - [2001.5, 23.4]
        - [2002.0, 31.5]
        - [2002.5, 40.3]
        - [2003.0, 49.6]
        - [2003.5, 59.2]
        - [2004.0, 69.0]
        - [2004.5, 78.5]
        - [2005.0, 87.4]
        - [2005.5, 94.7]
        - [2006.0, 99.0]
        - [2006.5, 101.5]
        - [2007.0, 103.2]
        - [2007.5, 104.0]
        - [2008.0, 104.1]
        - [2008.5, 103.4]
        - [2009.0, 101.9]
        - [2009.5, 99.5]
        - [2010.0, 95.7]
        - [2010.5, 88.8]
        - [2011.0, 80.1]
        - [2011.5, 70.7]
        - [2012.0, 60.9]
        - [2012.5, 51.3]
        - [2013.0, 41.8]
        - [2013.5, 33.0]
        - [2014.0, 24.7]
        - [2014.5, 17.3]
        - [2015.0, 10.9]
        - [2015.5, 5.7]
        - [2016.0, 2.2]
        - [2016.5, 0.5]
        - [2017.0, 0.0]
        - [2017.5, 0.0]
        - [2018.0, 0.0]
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
  - label: "Size 2001.6 to 2003.6 (OGLE)"
    value: "31 ± 3% of the size in 2004.6 to 2009.6, from few nights"
  - label: "Size 2006.6 to 2009.6 (OGLE)"
    value: "102 ± 1%"
  - label: "Size 2014.6 to 2017.6 (OGLE, Gaia)"
    value: "3 ± 1%"
  - label: "Size 2018 to 2025 (TESS, 26 sectors)"
    value: "0 ± 1%"
  - label: "Misfit: fixed tilt against steady change"
    value: "7097 against 2224 for 1,545 measurements"
---

## Findings

**The eclipses are gone, as the entry says. TESS confirms it for 2018 to 2025, with a limit of a few percent. But the eclipses did not only fade: in 2001 to 2003 they were small, and they grew to full size by about 2004 to 2005. The whole episode lasted roughly 17 years. A slowly tilting orbit explains it.**

### Size of the eclipses, year by year

The entry puts all OGLE-III data (2001 to 2009) in one block, with a median depth of 0.321 mag. We split it. We took the shape of both eclipses from 2004.6 to 2009.6 and fitted only its size. 100% is a deepest dip of 0.368 mag.

| Years | Measurements | Size |
|---|---|---|
| 2001.6 to 2003.6 | 96 | 31 ± 3% |
| 2003.6 to 2004.6 | 84 | 92 ± 3% |
| 2004.6 to 2006.6 | 116 | 96 ± 1% |
| 2006.6 to 2009.6 | 195 | 102 ± 1% |
| 2009.6 to 2011.6 | 278 | 78 ± 1% |
| 2011.6 to 2012.6 | 253 | 58 ± 1% |
| 2012.6 to 2014.6 | 121 | 39 ± 1% |
| 2014.6 to 2017.6 | 172 | 3 ± 1% |
| 2017.6 to 2024 | 230 | 1 ± 1% |

The first row is the new point, and it rests on few nights. Nine measurements fall where full eclipses would dim the star by more than 0.08 mag. The expected mean is 0.154 mag, and the measured mean is 0.061 mag. None of them is in the middle of an eclipse. A small error in the clock does not help: with a free shift, the size is 38%.

### TESS: gone, and still gone

We measured the eclipses in 26 TESS sectors from 2018 to 2025. The entry left out the first year, because its control star was not clear enough there.

| Years | Sectors | Size |
|---|---|---|
| 2018 to 2019 | 7 | 0 ± 3% |
| 2020 to 2021 | 9 | −3 ± 2% |
| 2023 | 5 | 3 ± 2% |
| 2025 | 5 | 2 ± 2% |
| All | 26 | 0 ± 1% |

The entry found a small second dip in 2023 that it could not explain. It would be about 12% of the old second eclipse. We get 1 ± 6% for the second eclipse in 2023. So we do not see that dip, but our error is too large to exclude it.

### A tilting orbit fits

We fitted all OGLE and Gaia light with two round stars on a slightly stretched orbit.

| Tilt of the orbit | Misfit (1,545 measurements) |
|---|---|
| Fixed | 7097 |
| Changes at a steady rate | 2224 |
| Rate may change too | 2115 |

| | Steady rate (95% range) | Rate may change (95% range) |
|---|---|---|
| First eclipses | 1998.8 (1997.6 to 1999.4) | 1999.7 (1998.0 to 2000.3) |
| Deepest | 2007.8 (2007.4 to 2008.0) | 2007.7 (2007.1 to 2007.9) |
| Last eclipses | 2016.8 (2016.4 to 2017.3) | 2015.7 (2015.3 to 2016.2) |
| Tilt per year | 1.8 degrees (1.6 to 1.9) | 1.7 degrees (1.4 to 2.0) |

As a test, we fitted only the data from 2010 onwards and asked what they say about OGLE-III. They put the first eclipses in 1999.9. For 2001 to 2004 this forecast fits better (346) than no eclipses (394) or full eclipses (536). For 2004 to 2009 it is much better than no eclipses (1320 against 5102), but full eclipses fit best (573). So the forecast has the right course, but not the right depths.

### What this says about a third star

The usual cause of such a tilt is a third star. We did not detect one. If it is there, the speed of the tilt limits its orbit. For a round outer orbit, the period is at most about 220 days if the third star has half of all the mass, and about 150 days if it has a quarter. These are rough estimates. A stretched outer orbit may be longer.

## Controls

- **Wrong clock.** With the clock moved to 40 wrong moments, OGLE and Gaia give −1 to 0%, with a scatter of 2% or less. TESS gives −1 to 0%.
- **Planted eclipses.** Full eclipses planted in the ground light come back at 99 to 100%. Eclipses of 10% planted in TESS come back at 9 ± 1%.
- **Shape and clock** for TESS come only from the ground data. Only the size is fitted, as lost light. So the bright neighbour 3 arcsec away does not dilute the result.

## Limits

- The model is simple. During eclipses its misfit is up to about two to three times the noise of single measurements, and more before mid-2004. The real eclipses grew faster than the steady tilt says.
- The date ranges come from redrawing blocks of 30 days. They do not include errors of the model itself.
- There is no light before 2001. The star falls outside the MACHO fields. So the start in about 1999 is a result of the model and was not seen.
- We dropped 18 of 44 TESS sectors because their scatter was more than twice, or less than 0.3 times, the usual value.
- We did not repeat the entry's test of the neighbour OGLE-LMC-LPV-03766.

## Next steps

- Older photographic plates or other light from the 1990s could show whether the eclipses were absent then.
- Spectra could show a third star.
- A tilting orbit can bring the eclipses back. We cannot say when.
