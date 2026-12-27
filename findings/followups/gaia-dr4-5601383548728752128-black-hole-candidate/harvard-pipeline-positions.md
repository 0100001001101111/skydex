---
parent: gaia-dr4-5601383548728752128-black-hole-candidate
id: harvard-pipeline-positions
title: "Black hole candidate Gaia DR4 5601383548728752128: Harvard's own plate positions confirm the shift of 1.2 arcsec"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The weight of the unseen body rests on old plates. I used positions from Harvard's own pipeline, not the entry's measurements, and my own orbit fit. The star is 1.2 arcsec off its Gaia path in 1902, more than any of 87 neighbours. The body weighs at least 5.2 Suns (99.7%)."
reproduce:
  command: cd findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions && python3 pos2.py && python3 orb.py all_plates 4 && python3 ctl.py
  files:
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/fetch.py
      label: "Loads plate positions from DASCH"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/fetch_gaia.txt
      label: "Gaia query for the neighbours"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/pos.py
      label: "Offset of every star on every plate"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/split.py
      label: "Makes the small tables"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/load.py
      label: "Reads the small tables"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_a.csv
      label: "Offsets, series a (24-inch)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_b.csv
      label: "Offsets, series b and bi (8-inch)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_mf.csv
      label: "Offsets, series mf (10-inch)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_small.csv
      label: "Offsets, small cameras (not used)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/stars.csv
      label: "The stars"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/pos2.py
      label: "Mean offsets by series and time"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/pos2.txt
      label: "Output of pos2.py"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb.py
      label: "Orbit fit for each weight"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb.txt
      label: "Output of orb.py, all runs"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_all_plates.json
      label: "Best orbits, all plates"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_a_series.json
      label: "Best orbits, series a"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_other_series.json
      label: "Best orbits, series b and mf"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_all_doubled.json
      label: "Best orbits, errors doubled"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_star_080.json
      label: "Best orbits, star of 0.80 Msun"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_star_110.json
      label: "Best orbits, star of 1.10 Msun"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/ctl.py
      label: "Controls, speeds, plot data"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/ctl.txt
      label: "Output of ctl.py"
  data_inputs: "Harvard plates, DASCH DR7 light curve service (positions per plate); Gaia DR3 gaia_source; Gaia DR4 nss_acceleration_astro"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Distance from the straight Gaia DR3 path (thousandths of an arcsecond)"
  series:
    - label: "Unseen body of 8 Suns (fit)"
      color: "#dc2626"
      style: line
      points:
        - [1890.0, 1315]
        - [1892.0, 1304]
        - [1894.0, 1289]
        - [1896.0, 1272]
        - [1898.0, 1254]
        - [1900.0, 1234]
        - [1902.0, 1213]
        - [1904.0, 1191]
        - [1906.0, 1169]
        - [1908.0, 1147]
        - [1910.0, 1124]
        - [1912.0, 1101]
        - [1914.0, 1077]
        - [1916.0, 1054]
        - [1918.0, 1030]
        - [1920.0, 1007]
        - [1922.0, 983]
        - [1924.0, 959]
        - [1926.0, 935]
        - [1928.0, 911]
        - [1930.0, 887]
        - [1932.0, 863]
        - [1934.0, 839]
        - [1936.0, 814]
        - [1938.0, 790]
        - [1940.0, 766]
        - [1942.0, 742]
        - [1944.0, 718]
        - [1946.0, 694]
        - [1948.0, 670]
        - [1950.0, 646]
        - [1952.0, 623]
        - [1954.0, 599]
        - [1956.0, 575]
        - [1958.0, 552]
        - [1960.0, 528]
        - [1962.0, 505]
        - [1964.0, 481]
        - [1966.0, 458]
        - [1968.0, 435]
        - [1970.0, 412]
        - [1972.0, 389]
        - [1974.0, 367]
        - [1976.0, 344]
        - [1978.0, 322]
        - [1980.0, 300]
        - [1982.0, 278]
        - [1984.0, 256]
        - [1986.0, 235]
        - [1988.0, 214]
        - [1990.0, 193]
        - [1992.0, 173]
        - [1994.0, 153]
        - [1996.0, 133]
        - [1998.0, 114]
        - [2000.0, 96]
        - [2002.0, 78]
        - [2004.0, 61]
        - [2006.0, 46]
        - [2008.0, 31]
        - [2010.0, 19]
        - [2012.0, 8]
        - [2014.0, 1]
        - [2016.0, 1]
        - [2018.0, 3]
        - [2020.0, 14]
    - label: "Unseen body of 1.4 Suns (fit)"
      color: "#9ca3af"
      style: line
      points:
        - [1890.0, 413]
        - [1892.0, 410]
        - [1894.0, 407]
        - [1896.0, 402]
        - [1898.0, 397]
        - [1900.0, 391]
        - [1902.0, 385]
        - [1904.0, 379]
        - [1906.0, 373]
        - [1908.0, 366]
        - [1910.0, 360]
        - [1912.0, 353]
        - [1914.0, 347]
        - [1916.0, 340]
        - [1918.0, 333]
        - [1920.0, 326]
        - [1922.0, 319]
        - [1924.0, 312]
        - [1926.0, 305]
        - [1928.0, 298]
        - [1930.0, 291]
        - [1932.0, 284]
        - [1934.0, 277]
        - [1936.0, 270]
        - [1938.0, 262]
        - [1940.0, 255]
        - [1942.0, 248]
        - [1944.0, 241]
        - [1946.0, 234]
        - [1948.0, 226]
        - [1950.0, 219]
        - [1952.0, 212]
        - [1954.0, 204]
        - [1956.0, 197]
        - [1958.0, 190]
        - [1960.0, 183]
        - [1962.0, 175]
        - [1964.0, 168]
        - [1966.0, 161]
        - [1968.0, 153]
        - [1970.0, 146]
        - [1972.0, 139]
        - [1974.0, 132]
        - [1976.0, 124]
        - [1978.0, 117]
        - [1980.0, 110]
        - [1982.0, 103]
        - [1984.0, 95]
        - [1986.0, 88]
        - [1988.0, 81]
        - [1990.0, 74]
        - [1992.0, 67]
        - [1994.0, 60]
        - [1996.0, 53]
        - [1998.0, 46]
        - [2000.0, 40]
        - [2002.0, 33]
        - [2004.0, 27]
        - [2006.0, 21]
        - [2008.0, 15]
        - [2010.0, 9]
        - [2012.0, 4]
        - [2014.0, 1]
        - [2016.0, 1]
        - [2018.0, 3]
        - [2020.0, 13]
    - label: "Harvard 24-inch, pipeline positions"
      color: "#2563eb"
      style: points
      points:
        - [1902.3, 1200, 136]
        - [1924.4, 1024, 206]
        - [1933.1, 863, 102]
    - label: "Harvard 8-inch and 10-inch, pipeline positions"
      color: "#f59e0b"
      style: points
      points:
        - [1901.0, 1280, 391]
        - [1941.6, 827, 329]
        - [1924.1, 1162, 613]
        - [1943.2, 850, 286]
evidence:
  - label: "Offset in 1902 from the Gaia DR3 path"
    value: "1.20 arcsec (entry: 1.25); farthest of 87 neighbours 0.74"
  - label: "Offset in 1924 and 1933"
    value: "1.02 and 0.86 arcsec; none of 103 neighbours is as far"
  - label: "Weight of the unseen body"
    value: "At least 6.1 Suns (95%), 5.2 (99.7%); no upper limit from my fit"
  - label: "With all plate errors doubled"
    value: "At least 4.6 (95%), 3.3 (99.7%)"
  - label: "Without the plates of the entry's telescope"
    value: "At least 4.0 (95%), 2.5 (99.7%)"
  - label: "Palomar 1956, not used in my fit"
    value: "Forecast +166 / -548 mas; the entry measured +189 / -527"
---

The entry says that an ordinary star is pulled by an unseen body of 5.7 to 15.6 Suns. Gaia alone cannot tell the weight. All depends on where the star stood on old photographs, and only the entry's own AI programs have measured them. So I tested this step with positions that others made.

## Findings

**Harvard's own pipeline shows the same shift.** The DASCH project scanned the plates and published a position for each star on each plate. These positions come from different software. I compared the star with its straight path in Gaia DR3. I removed the errors of each plate with neighbours of similar brightness.

| Plates | Mean year | East / north (mas) | Entry, east / north (mas) | Neighbours farther off |
|---|---|---|---|---|
| Series a, 4 plates | 1902 | +535 / -1074 (+- 183 / 122) | +681 / -1051 (1901) | 0 of 87 |
| Series a, 15 plates | 1924 | +344 / -964 (+- 105 / 215) | +454 / -826 | 0 of 103 |
| Series a, 10 plates | 1933 | +388 / -771 (+- 107 / 101) | +371 / -803 (1934) | 0 of 103 |

The errors are the scatter of the neighbours after the same steps. The unit is one thousandth of an arcsecond (mas).

**Two other telescopes agree, with larger errors.** The entry used only the 24-inch telescope (series a).

| Plates | Mean year | East / north (mas) | Neighbours farther off |
|---|---|---|---|
| Series b and bi (8-inch), 11 plates | 1901 | +624 / -1118 (+- 535 / 330) | 5 of 86 |
| Series b and bi, 35 plates | 1942 | +170 / -809 (+- 211 / 333) | 18 of 100 |
| Series mf (10-inch), 5 plates | 1924 | -302 / -1123 (+- 663 / 609) | 20 of 99 |
| Series mf, 20 plates | 1943 | +298 / -796 (+- 239 / 292) | 13 of 97 |

None of these four is strong alone. But all four are shifted to the south, by about the amount that the heavy orbit needs.

**The body is heavy.** I fitted one orbit to the acceleration of Gaia DR4, its change, and the pipeline positions. I did this for each weight from 0.5 to 45 Suns.

| Data | At least (95%) | At least (99.7%) | Cost of 1.4 Suns, in chi2 |
|---|---|---|---|
| Gaia acceleration only | no limit | no limit | 0 |
| Gaia and series a | 6.0 | 5.0 | 92 |
| Gaia and the other two telescopes | 4.0 | 2.5 | 16 |
| **Gaia and all plates** | **6.1** | **5.2** | **106** |
| The same, all plate errors doubled | 4.6 | 3.3 | 27 |

The entry has at least 5.7 Suns (99.7%), and 5.2 with doubled errors. So its lower limit holds. The heaviest known neutron stars have about 2.3 Suns, which costs 60 in chi2.

**The Palomar photographs fit too.** I did not use them. My orbit with 8 Suns puts the star at +166 / -548 mas in 1956. The entry measured +189 / -527, and its blind checker +200 / -530. An orbit with 1.4 Suns gives +40 / -192.

## Controls

- **Neighbours as test stars.** Each neighbour went through the same steps. In series a, the farthest is at 736, 618 and 633 mas in the three time ranges. The star is at 1200, 1024 and 863.
- **Similar stars.** The 16 neighbours closest in brightness and colour are 44 to 417 mas off.
- **Colour, brightness and place.** I looked for trends of the offset with each of these. A normal star with the values of this one should show less than 12 mas.
- **Plate by plate.** 28 of the 29 plates of series a are nearer to the 8-Sun orbit than to the 1.4-Sun orbit. The entry finds the same number.
- **Mass of the star.** With 0.80 or 1.10 Suns for the visible star, the limit (99.7%) is 5.0 or 5.4 Suns.

## Limits

- The plates of series a are the same glass that the entry used. Only the measurement and the analysis are independent. A real flaw of the plates would affect both.
- I have no upper limit. The entry gets one from the single Gaia passes. The Gaia server did not deliver these to me, so I used the published acceleration and its change.
- I could not test the speeds of single passes for the same reason.
- With all errors doubled, a pair of two very heavy neutron stars (4.6 Suns together) costs only 4 in chi2. My data alone do not exclude it firmly.
- Plates of the small Harvard cameras are too coarse for this star. I did not use them.
- I did not test if the unseen side is one body or several.

## Next steps

- Take one spectrum. My orbits with 6 to 14 Suns put the star at 44 to 50 km/s in January 2027. The entry says 43 (37 to 45.5). My values start from the mean speed in Gaia DR4 (29.2 +- 0.8 km/s) and are less exact.
- Measure the original plates of series a again by hand or with other software, above all the four from 1897 to 1908.
