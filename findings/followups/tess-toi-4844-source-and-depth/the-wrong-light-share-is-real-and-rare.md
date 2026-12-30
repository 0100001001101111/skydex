---
parent: tess-toi-4844-source-and-depth
id: the-wrong-light-share-is-real-and-rare
title: "The wrong light share in Sector 110 is real, and almost no other star has it"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The Sector 110 file says 99.4% of the light comes from TOI-4844. Its brightness allows only 29%. We read every two-minute file of Sectors 88, 109 and 110 and found no second clear case. The true dip depth is steady at about 1.24%."
reproduce:
  command: cd findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/run.sh
      label: "Runs every test"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/lst.py
      label: "Lists the light curve files of a sector"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/head.py
      label: "Reads the start of every file"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/scan.py
      label: "Light share from brightness against the header"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/scan.txt
      label: "Its output"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/repeat.py
      label: "Stars seen in two sectors"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/repeat.txt
      label: "Its output"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/tap.py
      label: "Gaia archive queries"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/nb.py
      label: "Neighbours of the outliers"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/nb.txt
      label: "Its output"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/neighbours.csv
      label: "The same as a table"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/dip.py
      label: "Dips and their position in the raw pixels"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/dip.txt
      label: "Its output"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/p_all.csv
      label: "Plot: 150 random stars of Sector 110"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/p_110.csv
      label: "Plot: TOI-4844 in Sector 110"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/p_old.csv
      label: "Plot: TOI-4844 in earlier sectors"
    - path: findings/followups/tess-toi-4844-source-and-depth/code/the-wrong-light-share-is-real-and-rare/p_line.csv
      label: "Plot: agreement"
  data_inputs: "TESS SPOC two-minute light curves (Sectors 88, 109, 110) and target pixels (Sectors 61, 62, 88, 89, 110) from the public TESS bucket; Gaia DR3"
plot:
  mode: scatter
  x_label: "Target share of the light, from the file header"
  y_label: "Target share of the light, from its brightness"
  series:
    - label: "150 random stars, Sector 110"
      color: "#9CA3AF"
      style: points
      points:
        - [0.988, 0.97]
        - [0.971, 0.986]
        - [0.969, 0.972]
        - [0.985, 0.958]
        - [0.908, 0.867]
        - [0.983, 0.976]
        - [0.997, 0.984]
        - [0.884, 0.851]
        - [0.997, 0.877]
        - [0.894, 0.87]
        - [0.536, 0.554]
        - [0.986, 1.021]
        - [0.998, 0.988]
        - [0.862, 0.884]
        - [0.995, 0.993]
        - [0.896, 0.92]
        - [0.757, 0.772]
        - [0.977, 0.925]
        - [0.924, 0.906]
        - [0.989, 0.857]
        - [0.853, 0.91]
        - [0.997, 1.001]
        - [0.881, 0.864]
        - [0.575, 0.645]
        - [0.209, 0.209]
        - [0.757, 0.709]
        - [0.978, 0.986]
        - [0.961, 0.945]
        - [0.982, 1.014]
        - [0.986, 1.034]
        - [0.903, 0.93]
        - [0.972, 0.987]
        - [0.993, 0.966]
        - [0.631, 0.654]
        - [0.88, 0.834]
        - [0.997, 1.01]
        - [0.984, 0.99]
        - [0.959, 0.946]
        - [0.716, 0.524]
        - [0.967, 0.943]
        - [0.945, 0.894]
        - [0.994, 1.015]
        - [0.991, 0.962]
        - [0.793, 0.816]
        - [0.919, 0.916]
        - [0.86, 0.848]
        - [0.997, 0.957]
        - [0.969, 0.975]
        - [0.992, 1.012]
        - [0.995, 0.967]
        - [0.948, 0.955]
        - [0.995, 0.998]
        - [0.828, 0.858]
        - [1.0, 0.93]
        - [0.537, 0.577]
        - [0.849, 0.771]
        - [0.988, 0.986]
        - [0.995, 1.023]
        - [0.64, 0.756]
        - [0.998, 0.972]
        - [0.906, 0.993]
        - [0.999, 0.966]
        - [0.988, 0.994]
        - [0.992, 1.004]
        - [0.992, 1.0]
        - [0.958, 0.788]
        - [0.968, 0.887]
        - [0.984, 0.982]
        - [0.97, 0.989]
        - [0.992, 0.951]
        - [0.995, 0.988]
        - [0.817, 0.792]
        - [0.965, 0.963]
        - [0.997, 0.984]
        - [0.91, 0.938]
        - [0.986, 0.949]
        - [0.991, 0.992]
        - [0.974, 1.009]
        - [0.878, 0.838]
        - [0.697, 0.704]
        - [0.994, 1.012]
        - [0.913, 0.963]
        - [0.942, 0.911]
        - [0.778, 0.916]
        - [0.851, 0.848]
        - [0.987, 0.976]
        - [0.807, 0.796]
        - [0.989, 0.992]
        - [0.816, 0.82]
        - [0.999, 0.99]
        - [0.512, 0.525]
        - [0.848, 0.902]
        - [0.932, 0.926]
        - [0.995, 0.996]
        - [0.995, 0.969]
        - [0.941, 1.004]
        - [0.999, 1.052]
        - [0.968, 0.948]
        - [0.952, 0.93]
        - [0.978, 0.97]
        - [0.982, 0.975]
        - [0.968, 0.978]
        - [0.98, 0.963]
        - [0.988, 0.959]
        - [0.991, 0.995]
        - [0.979, 0.975]
        - [0.919, 0.924]
        - [0.991, 0.987]
        - [0.386, 0.375]
        - [0.351, 0.34]
        - [0.753, 0.865]
        - [0.638, 0.705]
        - [0.724, 0.746]
        - [0.973, 1.017]
        - [0.983, 0.972]
        - [0.995, 0.984]
        - [0.048, 0.084]
        - [0.294, 0.302]
        - [0.994, 0.959]
        - [0.994, 1.017]
        - [0.751, 0.783]
        - [0.996, 0.924]
        - [0.649, 0.688]
        - [0.813, 0.791]
        - [0.947, 0.906]
        - [0.987, 0.985]
        - [0.992, 1.034]
        - [0.804, 0.896]
        - [0.812, 0.809]
        - [0.569, 0.502]
        - [0.998, 1.003]
        - [0.995, 1.003]
        - [0.562, 0.546]
        - [0.913, 0.933]
        - [0.974, 1.125]
        - [0.998, 1.002]
        - [0.445, 0.446]
        - [0.993, 1.015]
        - [0.995, 1.008]
        - [0.998, 1.001]
        - [0.997, 1.005]
        - [0.862, 0.936]
        - [0.958, 0.945]
        - [0.595, 0.569]
        - [0.99, 1.0]
        - [0.923, 0.916]
        - [0.983, 0.983]
        - [0.839, 0.833]
        - [0.935, 0.941]
        - [0.884, 0.949]
    - label: "TOI-4844, Sector 110"
      color: "#C2410C"
      style: points
      points:
        - [0.994, 0.29]
    - label: "TOI-4844, Sectors 61 to 89"
      color: "#2855A7"
      style: points
      points:
        - [0.452, 0.442]
        - [0.314, 0.315]
        - [0.36, 0.362]
        - [0.342, 0.36]
    - label: "Agreement"
      color: "#444444"
      style: line
      points:
        - [0.0, 0.0]
        - [1.0, 1.0]
evidence:
  - label: "Target share of the light in Sector 110"
    value: "29% from brightness alone (entry 29.0%, file 99.4%)"
  - label: "Stars checked"
    value: "36,023 files in Sectors 88, 109 and 110; 10,626 could be tested"
  - label: "Other clear cases of this error"
    value: "none; one weak suspect in Sector 88"
  - label: "Dip depth in Sector 110"
    value: "1.10 ± 0.11% (0.32% with the header value)"
  - label: "Depth over five sectors"
    value: "1.24 ± 0.03%, chi-square 6.3 for 4"
  - label: "Position of the lost light"
    value: "2 to 3 arcsec from the target, 26 or more from both neighbours"
---

## Findings

**The entry is right: the file for Sector 110 gives a wrong light share for TOI-4844.01. We confirm this without a camera model. The mistake is not spread over the whole sector. The planet candidate's dip did not get shallower.**

**1. The light share is wrong.** TESS adds up the light of several stars here. The file header (CROWDSAP) says how much of it belongs to the target. We tested this in a simple way. We took the target's catalogue brightness, worked out how much light it should give, and divided by the light that was measured.

| Sector | Share in the file | Share from brightness |
|---|---|---|
| 61 | 0.452 | 0.442 |
| 62 | 0.314 | 0.315 |
| 88 | 0.360 | 0.362 |
| 89 | 0.342 | 0.360 |
| 110 | **0.994** | **0.290** |

The entry got 29.0% for Sector 110 from a model of the camera. The two methods agree. The extra light equals 6.7% of the light of the bright star 46 arcsec to the west. The entry's model put 7.4% of that star's light in the aperture. So the file behaves as if this star had been left out.

**2. Is it a problem of the whole sector? No.** The entry looked at one star. We read the start of all 11,968 two-minute files of Sector 110, and all files of Sector 109 (11,062) and Sector 88 (12,993) for comparison.

| Magnitude 7 to 14, header share above 0.9 | Sector 88 | Sector 109 | Sector 110 |
|---|---|---|---|
| Stars | 3,673 | 3,432 | 3,521 |
| Brightness share below 0.8 of the header value | 17 | 37 | 42 |
| The same, only stars with a normal catalogue number | 17 | 12 | 19 |

We looked up the Gaia neighbours of all these outliers. Among stars with a normal catalogue number, TOI-4844 is the only one in Sector 110 with a neighbour within 60 arcsec that is clearly bright enough to explain the extra light. Many of the others lie in bright nebulae such as Orion, may vary, or have a very large or rounded catalogue brightness that we cannot trust. One star in Sector 88, TIC 404769034, is a weak suspect: the file says 0.91, brightness says 0.65, and an equally bright star is 56 arcsec away. We did not study it further.

A second test does not depend on the catalogue brightness. 2,264 stars were seen in Sector 110 and also in 109 or 88. For 13 of them the header share changed by more than a factor of 1.5. In 12 of the 13 the measured light changed in the same direction, as it should. TOI-4844 is the exception.

**3. The dip is as deep as before.** We measured it again from the raw pixels, with our own code.

| Sector | Dips | Light lost (e/s) | Depth with the header share | Depth with the brightness share |
|---|---|---|---|---|
| 61 | 5 | 9.1 ± 0.6 | 1.29% | 1.31 ± 0.08% |
| 62 | 5 | 14.0 ± 0.6 | 1.30% | 1.29 ± 0.05% |
| 88 | 5 | 10.8 ± 0.6 | 1.14% | 1.13 ± 0.07% |
| 89 | 6 | 12.2 ± 0.7 | 1.37% | 1.30 ± 0.08% |
| 110 | 4 | 12.6 ± 1.2 | **0.32%** | 1.10 ± 0.11% |

One depth of 1.24 ± 0.03% fits all five sectors (chi-square 6.3 for 4 degrees of freedom). Anyone who uses the corrected Sector 110 light curve as it is will get a radius about half of the true one.

**4. The lost light is at the target.** Its centre is 2 to 3 arcsec from the target in every sector, with an error of 1 to 3 arcsec. It is at least 26 arcsec from the eastern star and 44 arcsec from the western one. This agrees with the entry.

## Controls

- **All other stars.** In each sector the brightness share follows the header share with a typical scatter of 3 to 4%.
- **Times without a dip.** Halfway between the dips we measure a loss of 0 to 1 e/s, against 9 to 14 e/s in the dips.
- **Earlier sectors.** The same method agrees with the header in the four earlier sectors of this star.

## Limits

- We do not know why the file is wrong. The western star left out of the crowding model is our reading of the size of the error. Sector 110 was made with version 6.1.3 of the pipeline and Sector 88 with version 5.0.115, but Sector 109, made with 6.1.1, shows no such case.
- We used only the first half day of each file for the survey. Stars that vary slowly can be misjudged.
- Small errors are not excluded. The survey finds only cases where the share is wrong by more than about 20%, and only for stars where the header claims more than 90%.
- Moving objects and stars without a good catalogue brightness cannot be tested this way.
- The images cannot separate very close stars. The planet is still a candidate.

## Next steps

- The TESS pipeline team could check the crowding value of this target. We have not contacted them.
- Until then, use the raw Sector 110 light curve with a share of 0.29.
