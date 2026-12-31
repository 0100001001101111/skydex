---
parent: ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik
id: tess-shows-pair-a-gone-in-2025
title: "TESS shows that the eclipses of pair A are gone since mid-2025, as the entry predicted"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "TESS follows both pairs up to November 2025. Pair A shrinks from 100% in 2018 to nothing (-1 ± 5%) and pair B is gone too. The eclipse clocks show no mutual orbit; for about 16 Suns this excludes periods of about 160 to 1,500 days."
reproduce:
  command: cd findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/run.sh
      label: "Runs every test"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/timing.py
      label: "Shapes of the eclipses, Gaia depths"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/timing_12857.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/tess.py
      label: "Depths in TESS"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/tess_12857.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/tess_12857.csv
      label: "TESS depths, all sectors"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/planted.txt
      label: "Planted eclipses"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/orbit.py
      label: "Clock search for the mutual orbit"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/orbit_12857.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/limit.py
      label: "Shuffled data and planted orbits"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/limit_12857.txt
      label: "Its output"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/entry_12857.txt
      label: "Output of the entry script"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/p_12857_oldA.csv
      label: "Plot: pair A, entry"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/p_12857_oldB.csv
      label: "Plot: pair B, entry"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/p_12857_tessA.csv
      label: "Plot: pair A, TESS"
    - path: findings/followups/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/code/tess-shows-pair-a-gone-in-2025/p_12857_tessB.csv
      label: "Plot: pair B, TESS"
  data_inputs: "MACHO and OGLE light curves from the entry, TESS full-frame images (MAST), Gaia DR4 epoch photometry (ESA)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse depth (percent of full depth)"
  series:
    - label: "Pair A, MACHO and OGLE"
      color: "#DC2626"
      style: line
      points:
        - [1993.6, 3.0]
        - [1994.9, 8.0]
        - [1996.8, 17.0]
        - [1998.8, 60.0]
        - [2003.1, 108.0]
        - [2008.1, 100.0]
        - [2011.4, 98.0]
        - [2013.0, 100.0]
        - [2015.9, 104.0]
        - [2018.3, 94.0]
        - [2023.3, 33.0]
    - label: "Pair A, TESS"
      color: "#DC2626"
      style: points
      points:
        - [2018.6328, 110.7]
        - [2018.7802, 96.9]
        - [2018.8698, 101.7]
        - [2018.94, 94.9]
        - [2020.571, 73.8]
        - [2020.7051, 65.9]
        - [2020.867, 68.1]
        - [2021.1677, 74.3]
        - [2021.3926, 78.8]
        - [2023.2518, 43.6]
        - [2023.3984, 28.4]
        - [2023.4858, 26.4]
        - [2025.0267, 29.4]
        - [2025.104, 17.0]
        - [2025.2633, 21.9]
        - [2025.4898, -1.9]
        - [2025.8066, 1.3]
    - label: "Pair B, MACHO and OGLE"
      color: "#2563EB"
      style: line
      points:
        - [1993.6, 14.0]
        - [1994.9, 32.0]
        - [1996.8, 45.0]
        - [1998.8, 59.0]
        - [2003.1, 105.0]
        - [2008.1, 111.0]
        - [2011.4, 98.0]
        - [2013.0, 84.0]
        - [2015.9, 70.0]
        - [2018.3, 40.0]
        - [2023.3, 2.0]
    - label: "Pair B, TESS"
      color: "#2563EB"
      style: points
      points:
        - [2018.6328, 47.4]
        - [2018.7802, 19.2]
        - [2018.8698, 49.7]
        - [2018.94, 41.0]
        - [2020.571, 32.3]
        - [2020.7051, 11.8]
        - [2020.867, 25.7]
        - [2021.1677, 25.2]
        - [2021.3926, -3.4]
        - [2023.2518, 16.8]
        - [2023.3984, 8.1]
        - [2023.4858, 12.6]
        - [2025.0267, 30.7]
        - [2025.104, 5.7]
        - [2025.2633, -1.8]
        - [2025.4898, -6.4]
        - [2025.8066, 2.8]
evidence:
  - label: "Pair A in 2018, 2020-21, 2023"
    value: "100 ± 4%, 74 ± 4%, 32 ± 6% (TESS)"
  - label: "Pair A in January to April 2025"
    value: "22 ± 6%"
  - label: "Pair A in June to November 2025"
    value: "-1 ± 5%"
  - label: "Planted eclipses of 33%, pair A, same sectors"
    value: "36% and 28% found"
  - label: "Clock shift that would have been found"
    value: "6 minutes, for periods of 30 to 1,500 days"
---

## Findings

**The entry is confirmed, and its prediction came true. TESS shows the eclipses of pair A shrinking and then gone by June 2025. No eclipses of either pair are left. The eclipse clocks also show that, if the two pairs circle each other, they probably do so in less than about 160 days.**

### Pair A has vanished

The entry ends in 2024, with pair A at 33% and pair B at 2% of full depth. It says that pair A should vanish too if the tipping goes on. We measured both pairs in TESS, which the entry did not use. Shapes and clock come from OGLE. Only the depth is fitted.

| Years | TESS sectors | Pair A | Pair B |
|---|---|---|---|
| 2018 | 4 | 100 ± 4% | 41 ± 7% |
| 2020 to 2021 | 5 | 74 ± 4% | 23 ± 6% |
| 2023 | 3 | 32 ± 6% | 13 ± 5% |
| January to April 2025 | 3 | 22 ± 6% | 7 ± 10% |
| June to November 2025 | 2 | -1 ± 5% | 0 ± 6% |

The values for 2018 and 2023 agree with OGLE (pair A 94 and 33%, pair B 40 and 2%). TESS also fills 2020 and 2021, for which the entry gives no depth.

Pair B in 2023 is 1.9 sigma above OGLE's value. The TESS errors are larger, so we trust OGLE there.

### Do the pairs circle each other?

The entry calls this the most likely cause but says it has not been shown. There is a test. If the pairs circle each other, each pair is sometimes nearer to us and sometimes farther away. Its eclipses then come early and late, and the two pairs do this in opposite sense.

We searched the clocks of both pairs in 2,453 MACHO and OGLE values, for all periods from 12 to 4,000 days.

- **No such rhythm was found.** The best period gives a gain of 23.0. In 16 of 150 shuffled data sets, chance did as well.
- **A shift of 6 minutes or more would have been found** at every period we tested between 30 and 1,500 days (95% of the planted orbits).

This limits the orbit:

| All four stars together | Shift reaches 6 minutes at a period of |
|---|---|
| 8 Suns | 224 days |
| 16 Suns | 158 days |
| 24 Suns | 129 days |

So for about 16 Suns, a mutual orbit between about 160 and 1,500 days is excluded. A longer orbit would be far too slow to tip the pairs in 30 years: at 1,500 days, one full turn takes about 8,000 years. At 100 to 160 days it takes about 35 to 90 years, which fits what we see. This assumes equal pairs, a nearly round orbit, and a view close to edge-on.

**We did not find the mutual orbit.** We only narrow down where it can be.

## Controls

- **Planted eclipses.** We added eclipses of 33% to the TESS data, a quarter of an orbit away from the real ones. In the two last sectors, where the real eclipses are missing, we got back 36 and 28% for pair A and 37 and 26% for pair B.
- **Wrong moments.** The errors for each sector come from 20 fits per pair at wrong moments of the orbit.
- **A shifted clock.** We let the eclipses of pair A come up to 1.5 hours early or late. In the last two sectors the best depth is still only 5 and 2%.
- **The entry's own numbers.** We ran its script and got the same values.
- **Gaia DR4.** Gaia saw pair A at about full depth in single visits up to 2018. In 2018 to 2020, pair B had 30 ± 12% left. Gaia has few visits in the eclipses, and a neighbour 0.4 arcsec away disturbs its brightness, so this is only weak support.

## Tests that did not settle anything

- Pair A alone shows a possible clock rhythm of 12.18 days with a shift of 6 minutes. Only 1 of 150 shuffled sets did as well, but this was the best of three searches. The shift is also almost six times what light travel allows for 16 Suns. We do not claim it.

## Limits

- Only 17 of 38 TESS sectors were usable. The others are spoiled by stray light, and in one the star lies almost off the detector. We set the quality limit after seeing the scatter of all sectors, but the same limit applies to all.
- We split 2025 into two parts after seeing the results. Without the split, 2025 would show a mean of 8 to 14%, depending on the weighting.
- The two last sectors measure less than about 10 to 15% of full depth. Very shallow, grazing eclipses may remain.
- We did not measure the masses. The total of 16 Suns is our rough guess from the brightness and the blue colour.

## Next steps

- New OGLE data from 2025 on should confirm that both pairs are now without eclipses.
- Spectra during about 160 days would show the two pairs moving against each other, if this orbit exists.
