---
parent: ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik
id: three-more-telescopes-see-the-new-eclipses-level-off
title: "Gaia, ASAS-SN and TESS confirm the new eclipses, which have hardly deepened since 2022"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The eclipses of pair B are seen by three more instruments. They grew fast from 2015 to 2020 and have been about level since 2022, as the entry expected. Pair A is steady in TESS up to 2025. The eclipse clocks cannot yet show or exclude a short mutual orbit."
reproduce:
  command: cd findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/run.sh
      label: "Runs every test"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/timing.py
      label: "Shapes of the eclipses, Gaia depths"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/timing_20045.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/asas.py
      label: "Depths in ASAS-SN"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/asas.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/clockb.py
      label: "ASAS-SN with a free clock"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/clockb.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/tess.py
      label: "Depths in TESS"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/tess_20045.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/tess_20045.csv
      label: "TESS depths, all sectors"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/orbit.py
      label: "Clock search for the mutual orbit"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/orbit_20045.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/limit.py
      label: "Shuffled data and planted orbits"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/limit_20045.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/entry_20045.txt
      label: "Output of the entry script"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/p_20045_oldB.csv
      label: "Plot: MACHO and OGLE"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/p_gaiaB.csv
      label: "Plot: Gaia"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/p_asasB.csv
      label: "Plot: ASAS-SN"
    - path: findings/followups/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/code/three-more-telescopes-see-the-new-eclipses-level-off/p_20045_tessB.csv
      label: "Plot: TESS"
  data_inputs: "MACHO and OGLE light curves from the entry, Gaia DR4 epoch photometry (ESA), ASAS-SN Sky Patrol V3, TESS full-frame images (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse depth of pair B (percent of reference)"
  series:
    - label: "MACHO and OGLE"
      color: "#111827"
      style: line
      points:
        - [1993.3, 1.0]
        - [1994.5, 1.0]
        - [1996.5, 3.0]
        - [1999.1, 4.0]
        - [2004.1, 3.0]
        - [2008.2, 2.0]
        - [2011.4, 6.0]
        - [2013.3, 16.0]
        - [2015.8, 68.0]
        - [2018.9, 100.0]
        - [2023.3, 138.0]
    - label: "Gaia DR4"
      color: "#16A34A"
      style: points
      points:
        - [2016.1, 63.0]
        - [2017.9, 118.0]
        - [2019.4, 124.0]
    - label: "ASAS-SN"
      color: "#2563EB"
      style: points
      points:
        - [2019.2, 115.0]
        - [2020.2, 120.0]
        - [2021.2, 121.0]
        - [2022.2, 135.0]
        - [2023.2, 124.0]
        - [2024.2, 132.0]
        - [2025.2, 129.0]
        - [2026.2, 116.0]
    - label: "TESS"
      color: "#DC2626"
      style: points
      points:
        - [2018.7008, 116.4]
        - [2018.7801, 134.2]
        - [2018.9417, 120.6]
        - [2019.4522, 150.5]
        - [2020.5713, 137.6]
        - [2020.7046, 152.0]
        - [2021.1677, 160.5]
        - [2021.4703, 157.5]
        - [2023.1093, 159.2]
        - [2023.1801, 174.3]
        - [2025.4897, 134.4]
        - [2025.8066, 149.8]
evidence:
  - label: "Pair B in Gaia DR4, 2016 and 2019"
    value: "63 ± 3% and 124 ± 3% of the reference depth"
  - label: "Pair B in ASAS-SN, 2015 and 2020"
    value: "65 ± 2% and 120 ± 2%"
  - label: "Pair B in ASAS-SN, 2022 to 2026"
    value: "135, 124, 132, 129, 116%"
  - label: "Pair B in TESS, 2023 and 2025"
    value: "168 ± 8% and 140 ± 9%"
  - label: "Pair A in TESS, 2025"
    value: "110 ± 11%"
---

## Findings

**The new eclipses of pair B are confirmed by Gaia, ASAS-SN and TESS. After the fast growth from 2015 to 2020, they have hardly deepened since about 2022. The entry expected this levelling off.**

### Pair B

All depths are in percent of the entry's reference shape (0.24 mag). The entry gives OGLE depths up to 2024, and two Gaia depths.

| Years | OGLE (entry's script) | Gaia DR4 | ASAS-SN | TESS |
|---|---|---|---|---|
| 1993 to 2008 | 1 to 4 | | | |
| 2013 | 16 ± 2 | | | |
| 2015 to 2016 | 68 ± 2 | 63 ± 3 | 65 ± 2, 76 ± 5 | |
| 2017 to 2019 | 100 ± 2 | 118 ± 3, 124 ± 3 | 107 ± 3, 115 ± 2 | 124 ± 8 |
| 2020 to 2021 | | | 120 ± 2, 121 ± 5 | 153 ± 10 |
| 2022 to 2024 | 138 ± 2 | | 135 ± 2, 124 ± 5, 132 ± 4 | 168 ± 8 |
| 2025 to 2026 | | | 129 ± 4, 116 ± 3 | 140 ± 9 |

- **The rise is real.** Four independent instruments see it.
- **The rise has stopped, or nearly so.** From 2015 to 2020, ASAS-SN grows from 65 to 120%. From 2022 to 2026 it does not grow further. TESS in 2025 is not deeper than in 2023.
- **The absolute scale differs.** TESS gives higher values than ASAS-SN. Other stars mix into both, and the brightness we assumed for the star may be a little off. So compare the values down a column, not across.

It is too early to say that the eclipses of pair B are shrinking again. The last ASAS-SN value (116%) is lower, but this same data set also shows a drop in pair A that TESS does not see (next section).

### Pair A

Its eclipses stay near the depth of 2015 to 2024. TESS gives 112 ± 8, 108 ± 6, 112 ± 5 and 110 ± 11% for 2018 to 2019, 2020 to 2021, 2023 and 2025.

ASAS-SN shows a drop to 78 and 71% in 2025 and 2026. A shifted clock does not explain it. But TESS does not confirm it, with 97 ± 6% in June 2025 and 119 ± 4% in autumn 2025. We think it is an effect in the ASAS-SN data.

### Do the pairs circle each other?

The entry says this is likely but not measured. If they do, their eclipses must come early and late in opposite sense, because light needs time to cross the orbit. We searched the clocks of both pairs for all periods from 12 to 4,000 days, in 2,600 MACHO and OGLE values.

We found nothing: chance did better in all 150 shuffled data sets. But this test is weak here. A shift had to reach about 13 minutes to be found in 95% of the planted cases. For four stars with a total of 40 Suns, that excludes only orbits longer than about 320 days (tested up to 2,500 days). A shorter orbit stays possible.

## Controls

- **Wrong moments.** The errors for ASAS-SN and for each TESS sector come from fits at 20 to 25 wrong moments per pair.
- **Shuffled data and planted orbits** set the limit for the clock test.
- **The entry's own numbers.** We ran its script and got the same values.

## Limits

- Only 12 of 36 usable TESS cutouts pass our limit for stray light, and only two of them are from 2025. The spread between good sectors is larger than their single errors, so we used the spread.
- The shape of the eclipses of pair B may change as they get deeper. We fit one fixed shape.
- One percent here means one percent of the entry's reference depth, not of the star's light.
- The total of 40 Suns is a rough guess for four hot stars, not a measurement.
- In V light, ASAS-SN covers the years up to 2018, and in g light the later ones. A small step between the two colours is possible.

## Next steps

- Two more years of OGLE or ASAS-SN data will show whether pair B stays level or fades again.
- Spectra are needed for the mutual orbit. For this star the clocks alone are too coarse.
