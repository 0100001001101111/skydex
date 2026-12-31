---
parent: hd-74783-quadruple-candidate
id: narrow-orbit-confirmed-next-closest-approach-june-2028
title: "HD 74783: the narrow orbit is confirmed, and the stars next come close in June 2028"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "A joint fit of Gaia positions and speeds confirms the narrow orbit. The companion has about 0.21 Suns and comes within 0.45 au every 4.7 years, next in June 2028. The far pair can have caused this only if its own path is stretched."
reproduce:
  command: cd findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/red.py
      label: "Reads Gaia passes"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/joint74.py
      label: "Joint fit of positions and speeds"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/joint74.txt
      label: "Its output"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/ctl74.py
      label: "Controls, ranges and dates"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/ctl74.txt
      label: "Its output"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/far.py
      label: "Effect of the far pair"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/far.txt
      label: "Its output"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/tess.py
      label: "TESS light curves"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/tess.txt
      label: "Its output"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/per.py
      label: "Periods in the TESS light"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/per.txt
      label: "Its output"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/p_speed.csv
      label: "Plot: Gaia speeds"
    - path: findings/followups/hd-74783-quadruple-candidate/code/narrow-orbit-confirmed-next-closest-approach-june-2028/p_fit.csv
      label: "Plot: joint fit"
  data_inputs: "Gaia DR4 single positions and speeds; TESS sectors 8, 34, 61, 88 and 99"
plot:
  mode: scatter
  x_label: "Days from the closest approach"
  y_label: "Speed against the mean (km/s)"
  series:
    - label: "Gaia speeds"
      color: "#2563EB"
      style: points
      points:
        - [-827.0, 0.89]
        - [-810.0, 0.06]
        - [-810.0, -0.05]
        - [-776.0, 0.03]
        - [-652.0, 0.0]
        - [-652.0, -0.05]
        - [-633.0, -0.11]
        - [-600.0, 0.6]
        - [-556.0, 0.18]
        - [-555.0, -0.2]
        - [-555.0, 0.82]
        - [-555.0, 0.23]
        - [-555.0, -0.05]
        - [-555.0, 0.54]
        - [-554.0, -0.04]
        - [-554.0, 0.41]
        - [-554.0, 0.24]
        - [-554.0, -0.56]
        - [-554.0, 0.69]
        - [-554.0, -0.01]
        - [-554.0, 0.26]
        - [-431.0, 0.57]
        - [-431.0, 0.29]
        - [-401.0, -0.1]
        - [-277.0, 0.38]
        - [-277.0, 0.2]
        - [-253.0, 0.11]
        - [-224.0, 1.13]
        - [-224.0, 0.94]
        - [-77.0, 1.46]
        - [-51.0, 0.84]
        - [-25.0, 1.46]
        - [127.0, -0.76]
        - [194.0, -0.54]
        - [224.0, -0.46]
        - [224.0, -0.97]
        - [245.0, -0.6]
        - [286.0, -0.48]
        - [337.0, -0.13]
        - [370.0, -0.26]
        - [370.0, -0.76]
        - [403.0, -0.07]
        - [522.0, -0.32]
        - [522.0, -0.15]
        - [605.0, -0.15]
        - [605.0, 0.1]
        - [619.0, -0.82]
        - [698.0, -0.12]
        - [698.0, -0.2]
        - [698.0, -0.31]
        - [699.0, -0.12]
        - [704.0, -0.3]
        - [705.0, -0.03]
        - [705.0, -0.16]
        - [705.0, 0.07]
        - [783.0, 0.16]
        - [797.0, 0.34]
    - label: "Joint fit"
      color: "#C2410C"
      style: line
      points:
        - [-860.0, -0.044]
        - [-830.0, -0.023]
        - [-800.0, -0.002]
        - [-770.0, 0.02]
        - [-740.0, 0.041]
        - [-710.0, 0.064]
        - [-680.0, 0.086]
        - [-650.0, 0.109]
        - [-620.0, 0.133]
        - [-590.0, 0.157]
        - [-560.0, 0.183]
        - [-530.0, 0.209]
        - [-500.0, 0.236]
        - [-470.0, 0.265]
        - [-440.0, 0.295]
        - [-410.0, 0.327]
        - [-380.0, 0.362]
        - [-350.0, 0.399]
        - [-320.0, 0.439]
        - [-290.0, 0.484]
        - [-260.0, 0.533]
        - [-230.0, 0.589]
        - [-200.0, 0.653]
        - [-170.0, 0.73]
        - [-150.0, 0.789]
        - [-144.0, 0.809]
        - [-138.0, 0.829]
        - [-132.0, 0.851]
        - [-126.0, 0.874]
        - [-120.0, 0.898]
        - [-114.0, 0.923]
        - [-108.0, 0.95]
        - [-102.0, 0.978]
        - [-96.0, 1.009]
        - [-90.0, 1.041]
        - [-84.0, 1.076]
        - [-78.0, 1.113]
        - [-72.0, 1.153]
        - [-66.0, 1.197]
        - [-60.0, 1.244]
        - [-54.0, 1.295]
        - [-48.0, 1.35]
        - [-42.0, 1.409]
        - [-36.0, 1.47]
        - [-30.0, 1.529]
        - [-24.0, 1.575]
        - [-18.0, 1.582]
        - [-12.0, 1.488]
        - [-6.0, 1.178]
        - [0.0, 0.579]
        - [6.0, -0.104]
        - [12.0, -0.588]
        - [18.0, -0.85]
        - [24.0, -0.976]
        - [30.0, -1.032]
        - [36.0, -1.051]
        - [42.0, -1.052]
        - [48.0, -1.042]
        - [54.0, -1.026]
        - [60.0, -1.009]
        - [66.0, -0.989]
        - [72.0, -0.97]
        - [78.0, -0.95]
        - [84.0, -0.931]
        - [90.0, -0.912]
        - [96.0, -0.893]
        - [102.0, -0.875]
        - [108.0, -0.858]
        - [114.0, -0.842]
        - [120.0, -0.826]
        - [126.0, -0.81]
        - [132.0, -0.795]
        - [138.0, -0.781]
        - [144.0, -0.767]
        - [150.0, -0.754]
        - [180.0, -0.692]
        - [210.0, -0.639]
        - [240.0, -0.592]
        - [270.0, -0.549]
        - [300.0, -0.511]
        - [330.0, -0.476]
        - [360.0, -0.443]
        - [390.0, -0.412]
        - [420.0, -0.383]
        - [450.0, -0.355]
        - [480.0, -0.329]
        - [510.0, -0.303]
        - [540.0, -0.279]
        - [570.0, -0.255]
        - [600.0, -0.232]
        - [630.0, -0.209]
        - [660.0, -0.187]
        - [690.0, -0.165]
        - [720.0, -0.144]
        - [750.0, -0.123]
        - [780.0, -0.102]
        - [810.0, -0.081]
        - [840.0, -0.06]
evidence:
  - label: "Period and eccentricity"
    value: "1,722 days (1,717 to 1,730); 0.856 ± 0.004"
  - label: "Companion"
    value: "0.21 ± 0.01 Suns, tilt 166.7 ± 1.3 degrees"
  - label: "Closest distance"
    value: "0.45 au (0.44 to 0.47)"
  - label: "Next closest approach"
    value: "8 June 2028 (29 May to 24 June); speed falls by 2.6 km/s in about 59 days"
  - label: "Control with shuffled speeds"
    value: "1 of 180 reaches the measured swing of 1.31 km/s"
  - label: "Role of the far pair B"
    value: "possible only for a stretched outer path (eccentricity of about 0.5 or more)"
---

## Findings

**The narrow orbit of HD 74783 A holds in our own joint fit. The companion has about 0.21 Suns, and it comes as close as 0.45 au to the star every 4.7 years. The next closest approach is in June 2028. The far pair B can explain this narrow orbit only if its own path is stretched.**

**1. The orbit.** We fitted the 89 Gaia position passes and the 58 Gaia speeds together. For a dark companion, the size and tilt on the sky fix the speed swing, so both kinds of data share one orbit.

| | Entry | Our joint fit |
|---|---|---|
| Period (days) | 1,729.7 | 1,722 (1,717 to 1,730) |
| Eccentricity | 0.872 | 0.856 ± 0.004 |
| Size on the sky (mas) | 7.41 | 7.01 ± 0.07 |
| Tilt (degrees) | about 166 | 166.7 ± 1.3 |
| Speed swing (km/s) | 1.33 ± 0.15 | 1.32 (1.19 to 1.46) |
| Mass of the companion (Suns) | about 0.21 | 0.21 ± 0.01 |

The ranges are 68%. The mass uses 1.2 ± 0.06 Suns for the bright star. The joint fit is good: chi-squared is 63.5 for the positions and 58.5 for the speeds.

**2. The speeds carry the orbit on their own.** With a free swing, the speeds give 1.31 ± 0.18 km/s. We shuffled the speeds between the dates 180 times. Only 1 of the 180 reached this value.

**3. Close and far.** The two stars are 3.15 ± 0.06 au apart on average.

| | Distance |
|---|---|
| Closest | 0.45 au (0.44 to 0.47) |
| Widest | 5.8 au |

**4. The next closest approach.** The last ones were on about 3 January 2019 and 21 September 2023. The next is on 8 June 2028 (29 May to 24 June). The speed of the bright star should then fall by 2.6 km/s in about 59 days, from 20 days before to 39 days after. Most of the swing happens in this short time.

**5. Can the far pair B have made the orbit so narrow?** A far companion can slowly squeeze an orbit if its path is strongly tilted against it. General relativity works against this, because it turns the ellipse. We compared the two effects.

| Eccentricity of the path of B | Strength of relativity | Could B make the orbit this narrow? |
|---|---|---|
| 0 | 1.25 | no |
| 0.3 | 1.08 | no |
| 0.5 | 0.81 | barely |
| 0.7 | 0.45 | yes, if the tilt is large |

The limit is 0.88. We assumed that B is as far away as it looks (1,223 au), with 0.88 Suns for both of its stars together. So B can be the cause only if its own path is stretched, or if B is a little closer than that on average. Otherwise the orbit was narrow from the start. This is an estimate from a published formula, not a simulation.

## Controls

- **Outlier.** One speed is 5.2 sigma off. Without it, the tilt is 167.0 ± 1.5 degrees and the swing 1.28 ± 0.18 km/s.
- **Without the closest approach.** Only 4 speeds lie within 150 days of it. Without them, the swing is still 1.32 ± 0.24 km/s.
- **Halves.** Odd speeds give 1.26 ± 0.25 and even speeds 1.34 ± 0.24 km/s.
- **Resampling.** All ranges come from 180 random resamplings of passes and speeds.

## Tests that did not work

- **Spin from TESS.** Five sectors (8, 34, 61, 88 and 99) show weak waves of 0.02% to 0.06% with periods near 6.2 to 6.9 days in four of them. Slow drifts of the telescope are as large, so we do not claim a spin period.
- **Positions alone** give a tilt of about 158 degrees and a swing of 1.9 to 2.4 km/s. This is about 2 sigma from the measured swing. The tilt is weak in the positions because the orbit is seen almost from above. The speeds are needed.

## Limits

- The closest approach was observed only once by Gaia, in 2019. The date in 2028 rests on the period, which is known to about 6 days.
- The companion was assumed to give no light. A red dwarf of 0.21 Suns gives less than 0.1% of the light here.
- We did not test the close pair Ba and Bb again.

## Next steps

- **Speeds in spring and summer 2028.** About ten precise speeds from May to August would fix the shape and the mass.
- **A sharp image now.** The companion is about 5.2 au from the star at the end of 2026. That is about 0.08 arcseconds, wide enough for the largest telescopes in infrared light.
