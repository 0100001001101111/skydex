---
parent: validated-planets-batch-006-part-3
id: 232-more-dips-hold-one-period-is-open
title: "232 more validated planets checked: every dip is real, 12 periods beat ExoFOP, and TOI-4318.01 has an open period"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We tested the 236 planets of batches 3 to 7 in other light curves. All 232 that we could measure show their dip. Twelve periods that differ from ExoFOP are right. The period of TOI-4318.01 is not settled: two other values fit about as well."
reproduce:
  command: cd findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/run.sh
      label: "Runs every test"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/load.py
      label: "Reads the catalogs"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/gq.py
      label: "Gaia DR4 tables"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/lst2.py
      label: "Lists the TESS light curves"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/dl2.py
      label: "Downloads QLP light curves"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/dlk.py
      label: "Downloads K2 light curves"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/n3w.py
      label: "Downloads SPOC light curves of doubtful cases"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/n4.py
      label: "The same for more cases"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/verdict.py
      label: "Official verdicts"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/verdict.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/lc.py
      label: "Helper: first filter"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/all.py
      label: "Helper: first method"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/loc.py
      label: "Helper: curve around each transit, planted dips"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/k2.py
      label: "Helper: K2 light curves"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/k2.txt
      label: "Its output, first filter"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/ep2.py
      label: "EPIC 211645912.01 with planted dips"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/ep2.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/full.py
      label: "Main test of all planets"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/full.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/full.csv
      label: "Its table"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/spocjob.py
      label: "Weak cases in SPOC data"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/spocjob.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/per2.py
      label: "Entry against ExoFOP periods"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/per2.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/mod3.py
      label: "TOI-5633.01"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/mod3.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/alias2.py
      label: "Quick test of miscounted orbits"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/alias2.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/second.py
      label: "The same in SPOC data"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/second.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/ali.py
      label: "Closer test of miscounted orbits"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/ali.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/t4318.py
      label: "Every period for TOI-4318.01"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/t4318.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/dens.py
      label: "Transit lengths against the stars"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/dens.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/dur2.py
      label: "Helper: durations"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/boot.py
      label: "Durations with errors"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/boot.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/p_tess.csv
      label: "Plot: TESS"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/p_k2.csv
      label: "Plot: K2"
    - path: findings/followups/validated-planets-batch-006-part-3/code/232-more-dips-hold-one-period-is-open/p_line.csv
      label: "Plot: line"
  data_inputs: "QLP, SPOC and TESS-SPOC light curves (MAST); EVEREST and K2SFF light curves; catalogs of the 13 entries; ExoFOP and NASA Exoplanet Archive lists of 30 Dec 2026; Gaia DR4"
plot:
  mode: scatter
  x_label: "Depth in the entry (ppm)"
  y_label: "Depth measured here (ppm)"
  series:
    - label: "TESS planets (QLP)"
      color: "#2855A7"
      style: points
      points:
        - [1158.0, 680.0]
        - [1174.0, 1070.0]
        - [394.0, 324.0]
        - [833.0, 677.0]
        - [1104.0, 726.0]
        - [3378.0, 2543.0]
        - [2350.0, 1901.0]
        - [1456.0, 1172.0]
        - [1921.0, 1587.0]
        - [2249.0, 1791.0]
        - [1236.0, 988.0]
        - [1154.0, 1033.0]
        - [2227.0, 2125.0]
        - [1774.0, 1437.0]
        - [1613.0, 1402.0]
        - [1319.0, 717.0]
        - [1338.0, 1096.0]
        - [703.0, 622.0]
        - [497.0, 472.0]
        - [1266.0, 986.0]
        - [817.0, 737.0]
        - [352.0, 366.0]
        - [336.0, 282.0]
        - [682.0, 706.0]
        - [460.0, 255.0]
        - [581.0, 575.0]
        - [1021.0, 896.0]
        - [834.0, 575.0]
        - [660.0, 546.0]
        - [515.0, 403.0]
        - [1794.0, 1396.0]
        - [2320.0, 2092.0]
        - [2163.0, 1756.0]
        - [588.0, 438.0]
        - [293.0, 188.0]
        - [375.0, 219.0]
        - [1047.0, 903.0]
        - [721.0, 626.0]
        - [984.0, 980.0]
        - [1931.0, 1579.0]
        - [3132.0, 2682.0]
        - [2136.0, 1505.0]
        - [1354.0, 1135.0]
        - [982.0, 838.0]
        - [490.0, 367.0]
        - [1726.0, 1464.0]
        - [842.0, 689.0]
        - [780.0, 558.0]
        - [1021.0, 984.0]
        - [253.0, 242.0]
        - [808.0, 565.0]
        - [704.0, 706.0]
        - [592.0, 574.0]
        - [532.0, 502.0]
        - [515.0, 463.0]
        - [189.0, 157.0]
        - [868.0, 652.0]
        - [2224.0, 1648.0]
        - [1193.0, 1152.0]
        - [1202.0, 1036.0]
        - [457.0, 398.0]
        - [801.0, 806.0]
        - [473.0, 454.0]
        - [780.0, 726.0]
        - [1176.0, 920.0]
        - [1109.0, 877.0]
        - [520.0, 400.0]
        - [657.0, 583.0]
        - [832.0, 764.0]
        - [554.0, 511.0]
        - [1147.0, 842.0]
        - [570.0, 422.0]
        - [1110.0, 852.0]
        - [2052.0, 1749.0]
        - [1775.0, 1510.0]
        - [1935.0, 1403.0]
        - [544.0, 495.0]
        - [971.0, 781.0]
        - [161.0, 161.0]
        - [216.0, 206.0]
        - [1033.0, 770.0]
        - [571.0, 366.0]
        - [757.0, 531.0]
        - [820.0, 752.0]
        - [254.0, 228.0]
        - [1372.0, 1315.0]
        - [1415.0, 1154.0]
        - [2013.0, 1628.0]
        - [1608.0, 1515.0]
        - [1062.0, 908.0]
        - [326.0, 239.0]
        - [1229.0, 992.0]
        - [333.0, 304.0]
        - [350.0, 292.0]
        - [724.0, 723.0]
        - [383.0, 301.0]
        - [984.0, 758.0]
        - [633.0, 446.0]
        - [197.0, 158.0]
        - [702.0, 604.0]
        - [968.0, 720.0]
        - [1919.0, 1674.0]
        - [1395.0, 1116.0]
        - [977.0, 632.0]
        - [340.0, 346.0]
        - [594.0, 492.0]
        - [614.0, 566.0]
        - [440.0, 364.0]
        - [1231.0, 969.0]
        - [1102.0, 574.0]
        - [456.0, 395.0]
        - [709.0, 655.0]
        - [522.0, 375.0]
        - [442.0, 432.0]
        - [904.0, 888.0]
        - [976.0, 765.0]
        - [874.0, 708.0]
        - [503.0, 599.0]
        - [528.0, 481.0]
        - [1265.0, 1258.0]
        - [285.0, 252.0]
        - [781.0, 696.0]
        - [1380.0, 1134.0]
        - [798.0, 671.0]
        - [1290.0, 1140.0]
        - [892.0, 776.0]
        - [610.0, 563.0]
        - [680.0, 524.0]
        - [266.0, 223.0]
        - [1125.0, 862.0]
        - [763.0, 730.0]
        - [767.0, 647.0]
        - [850.0, 785.0]
        - [2172.0, 1740.0]
        - [1943.0, 1368.0]
        - [1024.0, 735.0]
        - [1036.0, 821.0]
        - [2105.0, 1749.0]
        - [605.0, 640.0]
        - [1251.0, 1162.0]
        - [407.0, 379.0]
        - [1964.0, 1702.0]
        - [2799.0, 2052.0]
        - [744.0, 606.0]
        - [460.0, 444.0]
        - [624.0, 540.0]
        - [3751.0, 2808.0]
        - [2736.0, 2693.0]
        - [1353.0, 1134.0]
        - [1097.0, 918.0]
        - [818.0, 911.0]
        - [767.0, 674.0]
        - [1438.0, 1247.0]
        - [1174.0, 861.0]
        - [1532.0, 1267.0]
        - [2115.0, 1645.0]
        - [1858.0, 1520.0]
        - [1781.0, 1602.0]
        - [1580.0, 1421.0]
        - [525.0, 374.0]
        - [686.0, 517.0]
        - [1823.0, 1810.0]
        - [1702.0, 1501.0]
        - [1796.0, 1238.0]
        - [728.0, 502.0]
        - [2431.0, 2366.0]
        - [1452.0, 1164.0]
        - [1462.0, 926.0]
        - [1310.0, 1223.0]
        - [2117.0, 1622.0]
        - [1393.0, 1094.0]
        - [1321.0, 1329.0]
        - [701.0, 650.0]
        - [1112.0, 853.0]
        - [2064.0, 1473.0]
        - [1702.0, 1247.0]
        - [2287.0, 1928.0]
    - label: "K2 planets (EVEREST)"
      color: "#C2410C"
      style: points
      points:
        - [738.0, 601.0]
        - [1656.0, 1225.0]
        - [509.0, 403.0]
        - [113.0, 56.0]
        - [233.0, 230.0]
        - [596.0, 455.0]
        - [1644.0, 1336.0]
        - [1309.0, 990.0]
        - [115.0, 100.0]
        - [754.0, 683.0]
        - [977.0, 696.0]
        - [355.0, 281.0]
        - [379.0, 264.0]
        - [892.0, 632.0]
        - [105.0, 101.0]
        - [452.0, 314.0]
        - [542.0, 425.0]
        - [2933.0, 1877.0]
        - [599.0, 460.0]
        - [677.0, 537.0]
        - [1339.0, 1112.0]
        - [247.0, 188.0]
        - [347.0, 291.0]
        - [1325.0, 966.0]
        - [292.0, 207.0]
        - [131.0, 105.0]
        - [243.0, 191.0]
        - [1016.0, 782.0]
        - [1411.0, 1061.0]
        - [1876.0, 1381.0]
        - [872.0, 688.0]
        - [429.0, 343.0]
        - [994.0, 756.0]
        - [801.0, 586.0]
        - [1226.0, 1033.0]
        - [715.0, 491.0]
        - [404.0, 302.0]
        - [1577.0, 1148.0]
        - [1278.0, 936.0]
        - [1625.0, 1326.0]
        - [612.0, 542.0]
        - [858.0, 669.0]
        - [653.0, 574.0]
        - [472.0, 346.0]
        - [2377.0, 1698.0]
        - [720.0, 587.0]
    - label: "Equal"
      color: "#6B7280"
      style: line
      points:
        - [0.0, 0.0]
        - [4000.0, 4000.0]
evidence:
  - label: "Dips present in other light curves"
    value: "232 of 232 measured (236 on the pages), 210 above 5 sigma"
  - label: "Periods that differ from ExoFOP"
    value: "12; the light curves support the entry in all of them"
  - label: "Period still open"
    value: "TOI-4318.01: 1.1344, 1.1326 or 1.1361 days"
  - label: "TOI-5633.01"
    value: "5.762 days is right, not 17.284"
  - label: "Hosts in Gaia DR4 binary tables"
    value: "0 of 227"
---

## Findings

**We checked all 236 planets on the 13 pages of batches 3 to 7. For 232 of them we could measure the dip ourselves in light curves from other pipelines, and all 232 dips are there. Twelve periods that differ from ExoFOP are right. One period stays open: TOI-4318.01.**

This continues [our check of batches 1 and 2](https://skydex.org/validated-planets-batch-001).

| Test | Result |
|---|---|
| Dip present in QLP or K2 light curves | 232 of 232, all at 3 sigma or more; 210 above 5 |
| 12 weak or doubtful cases, again in SPOC or TESS-SPOC data | all at 4.9 sigma or more |
| Second dip at half phase, or unequal odd and even dips | none that shows in two pipelines |
| Listed as false positive by ExoFOP, or for K2 and Kepler by the NASA archive | none |
| Host star in the Gaia DR4 tables of binaries, accelerations or eclipsing stars | none of 227 |
| Gaia RUWE | 1.19 at most |

**1. Where ExoFOP gives another period, use the entry.** We measured the dip on both timetables, in SPOC or TESS-SPOC data. The last column says how far apart the two predictions are on 1 January 2027.

| Planet | Entry (days) | Dip (ppm) | ExoFOP (days) | Dip (ppm) | Apart |
|---|---|---|---|---|---|
| TOI-2454.01 | 8.50811 | 841 ± 68 | 8.50637 | 430 ± 107 | 11 h |
| TOI-2465.01 | 3.76013 | 692 ± 34 | 3.75921 | 159 ± 38 | 13 h |
| TOI-2495.01 | 7.78111 | 1624 ± 142 | 7.79538 | 1154 ± 191 | 91 h |
| TOI-2514.01 | 6.40390 | 468 ± 45 | 6.39514 | 112 ± 59 | 72 h |
| TOI-3398.01 | 6.21065 | 2606 ± 164 | 6.20884 | 417 ± 137 | 10 h |
| TOI-4637.01 | 14.35731 | 969 ± 52 | 14.35406 | 705 ± 93 | 11 h |
| TOI-5819.01 | 3.41757 | 647 ± 89 | 3.42001 | 363 ± 51 | 27 h |
| TOI-6048.01 | 5.49477 | 872 ± 97 | 5.49282 | 353 ± 81 | 13 h |
| TOI-6256.01 | 7.99254 | 502 ± 36 | 7.99455 | 117 ± 25 | 9 h |
| TOI-7822.01 | 4.49814 | 1817 ± 52 | 4.49730 | 249 ± 116 | 2 h |
| TOI-7851.01 | 11.00743 | 1416 ± 41 | 11.00080 | 498 ± 81 | 4 h |

The twelfth is TOI-5633.01. ExoFOP gives 17.284 days, the entry a third of it, 5.762. TESS saw five transits. One of them (2292 ± 297 ppm) falls where 17.284 days, and also half of that (8.64 days, a note on ExoFOP), predict nothing. The entry is right.

**2. TOI-4318.01: the period is not settled.** The dip is real (7.2 sigma in SPOC data). But TESS saw the star only twice, in sectors 5 and 32, two years apart. The number of orbits in between can be miscounted. We tried every period from 1.125 to 1.144 days:

| Period (days) | Strength, SPOC | Strength, QLP |
|---|---|---|
| 1.1344 (entry) | 5.2 | 4.9 |
| 1.1326 | 5.1 | 4.2 |
| 1.1361 | 5.0 | 4.4 |

The entry has the best value, but only just. Its quoted error of 0.00001 days holds only if the count is right. For 2027 the three values predict different times. This planet is on the page of batch 4, part 1.

**3. Other suspects are fine.**

- TOI-6652.01 first looked like an eclipsing pair, with odd and even dips of 78 and 489 ppm. The star has large spots, and our filter damaged the dips. A better method gives 420 and 401.
- TOI-4637.01 is marked "significant odd-even; possible EB" on ExoFOP. We find 888 and 1063 ppm, with errors near 100 each. That is no significant difference.
- EPIC 211645912.01 seemed to vanish (52 ppm, entry 355). This was our filter again. The better method finds 307 ± 14.
- For 168 planets we know the size and density of the star. Five transits seemed more than 10% too long for a round orbit. For four of them, our own duration agrees with the limit. For TOI-2465.01, ExoFOP's star (1.02 solar radii, 1.47 solar masses) does not fit its Gaia colour and brightness. A star of about 1.2 solar radii removes the problem.

#### On the word "validated"

With public TRICERATOPS alone, 54 of the 236 planets are below the limit of 1.5%. The others need the author's own limits, as the pages say openly. The public values add up to 8.3 expected false positives, those of the entries to 1.3. Our tests cannot tell which is right. They show that the dips are real and on schedule, not that each one is a planet.

## Controls

- **Planted dips:** in the doubtful cases we planted dips of the listed depth at other phases and got them back with 84 to 107% of their depth in the light curves of SPOC, QLP, EVEREST and K2SFF.
- **Other phases:** each dip was compared with 24 other places in its own orbit. The error is the scatter among them.
- **Second pipeline:** a second dip of TOI-1655.01 (3.6 sigma in QLP) is absent in SPOC (0.5 sigma). One of EPIC 211535327.01 in K2SFF is absent in EVEREST.
- **Two mistakes of ours:** a running median of one day eats dips on spotted stars. It also turned one scattered-light glitch into a "better" period for TIC 410900260.91. We now fit a smooth curve around each transit instead.

## Limits

- Four Kepler planets (KOI-914.01, KOI-2009.01, KOI-5632.01 and KOI-5854.01) were not measured. Kepler's last list has them as candidates with scores of 0.93 or more.
- The light curves come from the same pixels as those of the entries. A dip from a neighbour star on the same pixels would pass our tests.
- Our depths are about 20% below those of the entries. Part of this is dilution, the smooth curve and the 30-minute exposures.
- Miscounted orbits: a quick test covered 180 TESS planets. Only the 13 where another count fitted better, and a few others, got a closer look.
- We did not repeat the TRICERATOPS runs.

## Next steps

- The dip of TOI-4318.01 is only 0.03%, too shallow for most telescopes on the ground. The next TESS visit should fix the period.
- Send the twelve corrected periods to ExoFOP.
