---
parent: two-eclipsing-star-pairs-orion-corot
id: gaia-confirms-both-pairs
title: "Gaia confirms both eclipsing pairs; Star A needs a new clock and Star B has a second rhythm"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Gaia DR4 sees each star alone and finds the dips on both. The period of Star A is 1.4667286 days; the old value is 49 minutes off in 2010. Star B also varies by 2.2% every 0.797 days, which hid its eclipses at first. The companion of Star A fits a small red dwarf."
reproduce:
  command: cd findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/run.sh
      label: "Runs every test"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/space.py
      label: "Prepares CoRoT and TESS light"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/starb.py
      label: "Star B: wave and eclipses"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/starb.txt
      label: "Its output"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/clock.py
      label: "Clocks of both stars"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/clock.txt
      label: "Its output"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/stara.py
      label: "Star A: dips and companion"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/stara.txt
      label: "Its output"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/neighbours.py
      label: "Neighbours of Star B in Gaia"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/neighbours.txt
      label: "Its output"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/p_gaia_b.csv
      label: "Plot: Star B, Gaia"
    - path: findings/followups/two-eclipsing-star-pairs-orion-corot/code/gaia-confirms-both-pairs/p_corot_b.csv
      label: "Plot: Star B, CoRoT"
  data_inputs: "Gaia DR4 epoch photometry, CoRoT light curves (NASA Exoplanet Archive), TESS full-frame images (MAST), ZTF (IRSA)"
plot:
  mode: scatter
  x_label: "Fraction of the orbit of Star B"
  y_label: "Light change of Star B (percent)"
  series:
    - label: "Gaia visits, 0.797-day wave taken out"
      color: "#DC2626"
      style: points
      points:
        - [0.3863, -1.4216]
        - [0.2685, -0.8402]
        - [0.1459, -1.1935]
        - [0.1564, -1.4267]
        - [-0.1718, -0.1916]
        - [0.4748, -0.1143]
        - [0.4853, -0.9525]
        - [0.0613, 0.18]
        - [0.0978, 0.5388]
        - [0.1083, -0.634]
        - [0.4272, 0.0977]
        - [0.6332, -1.0201]
        - [0.6185, -0.2691]
        - [0.2763, -0.7045]
        - [0.0097, -1.534]
        - [0.0202, -0.0653]
        - [0.4295, 0.7925]
        - [0.4544, -1.1186]
        - [0.4649, -2.1981]
        - [0.5627, 0.4329]
        - [0.4818, -0.0687]
        - [0.6428, -1.1267]
        - [0.6532, -1.0594]
        - [0.5393, -2.7069]
        - [0.5498, -0.5534]
        - [0.2048, 0.0248]
        - [0.2152, 0.1601]
        - [0.5244, -4.8969]
        - [0.5494, 0.4838]
        - [0.4262, 0.3092]
        - [0.4617, -0.3883]
        - [0.4971, 0.6772]
        - [0.5076, 1.2444]
        - [0.5326, -3.8837]
        - [0.543, -1.5702]
        - [0.6034, 1.0158]
        - [0.6139, 0.9549]
        - [0.6389, 0.8357]
        - [0.6494, -0.3807]
        - [0.6743, -0.4395]
        - [0.6848, -0.3824]
        - [0.7098, 0.2042]
        - [0.7452, -0.5431]
        - [-0.2443, 0.305]
        - [-0.2193, 0.4315]
        - [-0.2089, 0.1092]
        - [-0.1839, -0.5715]
        - [-0.1485, -0.428]
        - [-0.113, 0.8615]
        - [-0.1014, 0.3877]
        - [-0.0909, 0.6294]
        - [-0.0659, 2.0911]
        - [-0.0554, 0.5682]
        - [0.5705, 2.5315]
        - [0.5809, 0.8987]
        - [0.6059, -0.7082]
        - [0.6413, -0.0472]
        - [0.2792, 0.2833]
        - [0.2897, 1.5194]
        - [0.3146, 0.5362]
        - [0.3251, -0.0565]
        - [0.3501, -0.4928]
        - [0.3606, 0.712]
        - [0.4701, 0.8072]
        - [0.4951, 0.1405]
        - [0.152, -0.1016]
        - [0.1624, 0.0186]
        - [-0.2106, -0.0615]
        - [-0.2161, -0.5322]
        - [-0.2056, 0.1901]
        - [0.7236, -0.7212]
        - [0.0066, -2.9873]
        - [0.0171, -2.3726]
        - [0.104, 0.9367]
        - [0.1289, 0.5614]
        - [0.1394, 0.7632]
        - [0.2249, -1.2662]
        - [0.5434, 0.1972]
    - label: "CoRoT 2010, scaled to Star B alone"
      color: "#2563EB"
      style: line
      points:
        - [-0.246, -0.593]
        - [-0.238, -0.5618]
        - [-0.23, -0.7981]
        - [-0.222, -0.6372]
        - [-0.2141, -0.7074]
        - [-0.206, 0.1077]
        - [-0.198, -0.6265]
        - [-0.19, -0.4938]
        - [-0.1818, -0.8977]
        - [-0.1739, -0.7084]
        - [-0.1659, -1.5269]
        - [-0.158, -1.0791]
        - [-0.1501, -0.5911]
        - [-0.142, -0.3963]
        - [-0.1339, -1.6315]
        - [-0.1259, -0.7268]
        - [-0.1179, -0.4818]
        - [-0.1099, -0.6548]
        - [-0.102, -0.4737]
        - [-0.094, -0.4363]
        - [-0.086, 0.3454]
        - [-0.078, 0.1109]
        - [-0.07, 0.5828]
        - [-0.062, 0.9707]
        - [-0.054, 0.6845]
        - [-0.046, 0.8821]
        - [-0.038, 0.2778]
        - [-0.03, 0.5616]
        - [-0.022, 0.5282]
        - [-0.014, 1.1479]
        - [-0.006, -2.4821]
        - [0.0021, -8.1506]
        - [0.01, -0.9183]
        - [0.0178, 0.4096]
        - [0.026, 0.7673]
        - [0.0339, 0.9751]
        - [0.042, 1.5242]
        - [0.0501, 0.2749]
        - [0.0581, -0.6069]
        - [0.066, 0.002]
        - [0.074, 0.3951]
        - [0.0819, 0.0745]
        - [0.0899, 0.0327]
        - [0.098, 0.0696]
        - [0.106, -0.2495]
        - [0.1141, 0.4224]
        - [0.1221, 1.131]
        - [0.1301, 1.1513]
        - [0.138, 2.0822]
        - [0.146, 1.9801]
        - [0.1541, 1.0125]
        - [0.1621, 0.9803]
        - [0.17, 0.5808]
        - [0.178, 0.0799]
        - [0.1861, 0.2415]
        - [0.194, 0.1617]
        - [0.2019, 0.5017]
        - [0.21, -0.3831]
        - [0.218, -0.5191]
        - [0.226, -0.0988]
        - [0.2341, 0.8101]
        - [0.2421, 0.8698]
        - [0.2501, 0.9828]
        - [0.258, -0.0582]
        - [0.2659, 0.1533]
        - [0.2738, -0.143]
        - [0.282, 0.4306]
        - [0.29, -0.3845]
        - [0.2981, 0.0038]
        - [0.3061, -0.1596]
        - [0.314, -0.1724]
        - [0.3219, 0.0118]
        - [0.3299, 0.1233]
        - [0.338, 0.214]
        - [0.346, -0.0816]
        - [0.3542, 0.6562]
        - [0.362, 0.0756]
        - [0.37, 0.1091]
        - [0.378, -0.064]
        - [0.386, -0.5164]
        - [0.3939, 0.1403]
        - [0.402, -0.0507]
        - [0.41, 0.2448]
        - [0.418, -0.2902]
        - [0.426, -0.8929]
        - [0.4342, -0.4305]
        - [0.442, -0.2769]
        - [0.45, 0.1218]
        - [0.4579, -0.4031]
        - [0.466, -0.0066]
        - [0.474, 0.4298]
        - [0.482, 0.853]
        - [0.4901, 1.3619]
        - [0.498, 0.9599]
        - [0.5059, 1.6682]
        - [0.5139, 1.0157]
        - [0.522, -2.0956]
        - [0.53, -4.6494]
        - [0.5381, -3.5834]
        - [0.546, -2.5344]
        - [0.5542, -0.9662]
        - [0.562, -0.872]
        - [0.5699, -0.0927]
        - [0.5781, -0.0221]
        - [0.5861, -0.1429]
        - [0.594, -0.2119]
        - [0.602, -0.3474]
        - [0.61, -0.1645]
        - [0.618, 0.1612]
        - [0.626, -0.4393]
        - [0.634, -0.9806]
        - [0.6422, -1.0929]
        - [0.6501, -0.8262]
        - [0.6579, -0.2853]
        - [0.6659, -0.1837]
        - [0.6739, 0.4081]
        - [0.6819, -0.9861]
        - [0.69, -0.4557]
        - [0.698, -0.7461]
        - [0.7061, -0.9203]
        - [0.714, -0.5759]
        - [0.7219, -0.7847]
        - [0.7299, -1.0296]
        - [0.7379, -0.1725]
        - [0.746, -0.8676]
evidence:
  - label: "Star A, dip in Gaia"
    value: "1.74 ± 0.20% (8.8 sigma)"
  - label: "Star A, new period"
    value: "1.4667286 ± 0.0000005 days (entry: 1.466718)"
  - label: "Star A, companion"
    value: "about 0.18 solar radii and 0.13 solar masses"
  - label: "Star B, second eclipse in Gaia"
    value: "up to 4.9%; 0 of 4,000 other start moments as good"
  - label: "Star B, second rhythm"
    value: "0.79697 days, ± 2.2%"
---

## Findings

**Both stars are confirmed as eclipsing pairs. Gaia sees each of them alone, without the light of its neighbours, and both show dips at the expected times. The orbit of Star A needs a small correction. Star B also has a second, separate change of brightness that the entry does not mention.**

CoRoT and TESS mix the light of neighbouring stars. Gaia DR4 now gives the brightness of each star at every visit, and it separates stars that are this close. We also used the original CoRoT light, three TESS sectors and ZTF.

### Star A

| Light | Depth of the dip |
|---|---|
| Gaia, white light (G) | 1.74 ± 0.20% (5 visits in the dip) |
| Gaia, red light (RP) | 2.45 ± 0.65% |
| ZTF, red light | 2.16 ± 0.34% |
| CoRoT, mixed with neighbours | 1.37% |

**The clock.** With the entry's period, the dips of 2009/10 come 49 minutes too early (0.81 ± 0.02 hours). All six data sets fit one new clock:

- Period **1.4667286 ± 0.0000005 days** (entry: 1.466718)
- Middle of a dip at BJD 2456770.6128 ± 0.0005

The entry's date for 2024 is right to about 7 minutes, but its period makes the prediction drift by almost 4 minutes per year. The next dip after the start of 2027 comes on 1 January at about 10:36 UT.

**The companion.** The entry guessed a small red dwarf. Our numbers agree:

- The depth gives a radius of 0.18 Suns (0.16 to 0.20).
- The light rises and falls twice per orbit by 0.126 ± 0.018%, because the companion stretches the star. This gives a mass of about 0.13 Suns (0.09 to 0.20).

### Star B

**A second rhythm.** The brightness of Star B goes up and down by about 2.2% every **0.79697 days**. This has nothing to do with the orbit of 7.06 days. It is the strongest wave in Gaia, in CoRoT (2010) and in all three TESS sectors. The star is probably pulsating or spinning; we cannot tell which.

This wave hides the eclipses in Gaia at first: the visits near both eclipses looked much like all others. After we took the wave out, the scatter fell from 1.7% to 0.9%, and the second eclipse became clear:

| Place in the orbit | Gaia, wave taken out |
|---|---|
| 0.5244 | -4.9% |
| 0.5326 | -3.9% |
| 0.5393 | -2.7% |
| 0.5430 | -1.6% |
| 0.5434 | +0.2% |
| 0.5494 | +0.5% |

Only one Gaia visit falls into the main eclipse, on its edge (-3.0%). So Gaia confirms the second eclipse, but hardly tests the main one.

**The right star.** The wave is a fingerprint. Gaia shows it on Star B, and CoRoT and TESS show the same wave in the mixed light. Star B gives about 8% of the light in CoRoT's record.

**Depths.** With this share, the main eclipse takes about 10% of Star B's own light in its middle, and the second about 4%. The entry gives about 6% and two thirds of that. The main eclipse lasts about 2.7 hours and the second about twice as long, which also points to a stretched orbit.

**No change in 14 years.** The second eclipse comes 0.534 ± 0.002 of an orbit after the main one in CoRoT and 0.531 ± 0.001 in TESS. We see no turning of the orbit.

**Clock.** The main eclipses fit a period of 7.05856 ± 0.00001 days (entry: 7.058593).

## Controls

- **Other start moments.** We moved the clock to 4,000 other moments for each star. For Star B, no moment gave two dips as clear as the real ones (gain in ln L at most 5.8; real: 21.9). For Star A, none came close to the real 8.8 sigma.
- **Neighbours of Star B.** We looked at the Gaia brightness of five other stars within 21 arcsec. None drops at both eclipses. The faintest of them (magnitude 20.0) is too noisy for a firm answer, and two more faint stars were not tested.
- **Is the orbit of Star A twice as long?** Then every second dip could differ. In CoRoT, 47 even dips take 1.40 ± 0.07% and 47 odd dips 1.51 ± 0.04%. The difference is 1.3 sigma, so we see no sign of it.

## Limits

- The size and mass of Star A's companion rest on an assumed star of 1.45 ± 0.15 solar radii and 1.45 ± 0.12 solar masses, chosen from Gaia's temperature and brightness. The mass from the stretching is rough, and it could lie close to the limit between red dwarfs and brown dwarfs.
- Star B's share of the CoRoT light assumes that its wave was as strong in 2010 as in Gaia's years (2014 to 2020).
- We chose to look for a wave in Star B only after the first Gaia plot showed no clear eclipse. The test with 4,000 moments keeps this wave fixed.
- We left out single wild Gaia points (one of 66 in G for Star A).

## Next steps

- A spectrum of each star at two or more moments would give the masses.
- Star B needs the period from the full TESS light to decide between pulsation and spin.
