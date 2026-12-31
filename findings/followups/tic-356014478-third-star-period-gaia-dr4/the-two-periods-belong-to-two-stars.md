---
parent: tic-356014478-third-star-period-gaia-dr4
id: the-two-periods-belong-to-two-stars
title: "The 328.6-day period is real, but it belongs to the neighbour, which has the eclipses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "TESS pixels and Gaia show that the eclipses come from TIC 356014480, 6.2 arcsec away. Its eclipse times swing by 44 minutes every 328.6 days. The 248-day orbit belongs to TIC 356014478. So Gaia and the eclipse times do not disagree, and no star of 10 Suns is needed."
reproduce:
  command: cd findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/lc.py
      label: "Reads and flattens TESS light"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/who.py
      label: "Eclipse clock; both stars in Gaia"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/who.txt
      label: "Its output"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/pix.py
      label: "Lost light in the TESS pixels"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/pix.txt
      label: "Its output"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/etv.py
      label: "Times of single eclipses, period search"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/etv.txt
      label: "Its output"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/times_TARS.csv
      label: "Eclipse times, TARS"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/times_QLP.csv
      label: "Eclipse times, QLP"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/model.py
      label: "Light travel and pull of the third star"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/model.txt
      label: "Its output"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/params.txt
      label: "Model used for the plot"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/check.py
      label: "Gaia on the corrected clock; light and masses"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/check.txt
      label: "Its output"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/ap.py
      label: "Path and parallax from Gaia passes"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/sky.py
      label: "Motion on the sky, planted orbits"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/sky.txt
      label: "Its output"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/p_times.csv
      label: "Plot: eclipse times"
    - path: findings/followups/tic-356014478-third-star-period-gaia-dr4/code/the-two-periods-belong-to-two-stars/p_model.csv
      label: "Plot: model"
  data_inputs: "TESS light curves (TARS, QLP) and full-frame images (MAST), Gaia DR4 epoch photometry, astrometry and radial velocities (ESA)"
plot:
  mode: scatter
  x_label: "Fraction of the 328-day orbit"
  y_label: "Eclipse early or late (minutes)"
  series:
    - label: "Single eclipses in TESS"
      color: "#2563EB"
      style: points
      points:
        - [0.0734, 33.6027]
        - [0.0878, 15.6573]
        - [0.1024, 28.2772]
        - [0.1169, 29.3959]
        - [0.1314, 31.4073]
        - [0.146, 31.0385]
        - [0.1605, 36.2986]
        - [0.175, 49.4543]
        - [0.2041, 53.2871]
        - [0.2186, 35.559]
        - [0.2476, 49.7167]
        - [0.2621, 35.9775]
        - [0.2767, 46.3654]
        - [0.2912, 35.9972]
        - [0.3057, 33.1429]
        - [0.3203, 54.4633]
        - [0.3347, 31.3914]
        - [0.3638, 29.2497]
        - [0.3928, 24.8415]
        - [0.4073, 18.033]
        - [0.4218, 5.3377]
        - [0.4363, 3.1847]
        - [0.4508, 5.9881]
        - [0.5524, -14.2568]
        - [0.567, -8.4035]
        - [0.5815, -19.3477]
        - [0.596, -41.6276]
        - [0.6105, -27.127]
        - [0.625, -39.733]
        - [0.6396, -22.6648]
        - [0.6541, -33.5615]
        - [0.6685, -52.7382]
        - [0.6831, -42.644]
        - [0.6976, -42.0812]
        - [0.7121, -38.5578]
        - [0.7266, -57.4738]
        - [0.7412, -36.1721]
        - [0.7557, -42.887]
        - [0.7702, -41.2802]
        - [0.7847, -38.6351]
        - [0.7992, -46.5424]
        - [0.8138, -44.2184]
        - [0.8283, -43.143]
        - [0.8428, -38.5582]
        - [0.8573, -40.5067]
        - [0.8719, -36.5656]
        - [0.8864, -21.6302]
        - [0.9009, -25.7589]
        - [0.9154, -30.0157]
        - [0.93, -17.7039]
        - [0.9445, -32.1229]
        - [0.959, -13.8941]
        - [0.9736, -1.7062]
        - [0.9882, 16.5644]
        - [0.0026, 2.8596]
        - [0.0317, 0.3234]
        - [0.0462, 14.7808]
        - [0.0753, 22.3879]
        - [0.0898, 16.2288]
        - [0.1043, 18.4131]
        - [0.1189, 28.176]
        - [0.1334, 51.789]
        - [0.2225, 42.5441]
        - [0.237, 48.2593]
        - [0.2516, 62.0442]
        - [0.266, 30.0271]
        - [0.2806, 42.0076]
        - [0.2951, 36.9199]
        - [0.3241, 34.6083]
        - [0.3386, 27.4153]
        - [0.3532, 32.9476]
        - [0.3677, 28.1492]
        - [0.3822, 31.3142]
        - [0.8032, -47.8891]
        - [0.8177, -46.5789]
        - [0.8322, -48.4583]
        - [0.8467, -48.7177]
        - [0.8613, -37.4413]
        - [0.8758, -17.4442]
        - [0.8903, -30.151]
        - [0.9048, -31.8792]
        - [0.9194, -20.4962]
        - [0.9339, -26.2578]
        - [0.9484, -15.9405]
        - [0.963, -5.5899]
        - [0.0646, -0.4334]
        - [0.0937, 25.528]
        - [0.1082, 3.6945]
        - [0.1228, 24.2776]
        - [0.1518, 28.8218]
        - [0.1664, 32.9545]
        - [0.1809, 51.4424]
        - [0.1954, 51.8886]
        - [0.2099, 37.8944]
        - [0.2245, 33.5627]
        - [0.239, 42.5553]
        - [0.2535, 32.5327]
        - [0.2681, 51.5534]
        - [0.2826, 42.4078]
        - [0.3116, 34.3304]
        - [0.3261, 44.1611]
        - [0.3406, 41.6582]
        - [0.3551, 26.9397]
        - [0.3697, 32.3366]
        - [0.3842, 26.6138]
        - [0.3987, 11.3468]
        - [0.4132, 22.9112]
        - [0.4277, 14.2609]
        - [0.4422, 7.4927]
        - [0.4712, -1.1132]
        - [0.4858, 2.5241]
        - [0.5148, 5.7276]
        - [0.5293, -1.3531]
        - [0.5583, -19.1879]
        - [0.5729, -18.8252]
        - [0.5874, -12.5111]
        - [0.6019, -33.433]
        - [0.6164, -26.1598]
        - [0.6309, -29.8636]
        - [0.6454, -36.534]
        - [0.66, -20.1412]
        - [0.6745, -31.8846]
        - [0.689, -39.3771]
        - [0.7035, -38.3262]
        - [0.7325, -52.5423]
        - [0.7471, -40.2477]
        - [0.7616, -44.1475]
        - [0.7761, -33.7912]
        - [0.7906, -38.9366]
        - [0.8052, -31.9052]
        - [0.8197, -29.9427]
        - [0.8342, -34.2932]
        - [0.8487, -29.6825]
        - [0.8633, -26.7537]
        - [0.8778, -29.2438]
        - [0.8923, -24.8634]
        - [0.9068, -30.8008]
        - [0.9213, -28.6698]
        - [0.9504, -4.4451]
        - [0.9523, -31.3402]
        - [0.9669, -10.5799]
        - [0.9814, -4.1188]
        - [0.996, -1.8668]
        - [0.025, 5.8727]
        - [0.0396, 23.3109]
        - [0.0541, 10.8936]
        - [0.0686, 15.8714]
        - [0.0831, 21.9495]
        - [0.0977, 18.571]
        - [0.1267, 31.6544]
        - [0.1413, 45.3544]
        - [0.1558, 54.1353]
        - [0.1703, 48.7538]
        - [0.1849, 50.1331]
        - [0.2865, 42.1872]
        - [0.301, 44.9849]
        - [0.3155, 33.636]
        - [0.3591, 38.072]
        - [0.4026, 24.6074]
        - [0.4171, 26.4172]
        - [0.4316, 6.1419]
        - [0.4462, 17.136]
        - [0.4607, 3.499]
        - [0.4752, 4.7746]
        - [0.4897, 4.2748]
        - [0.5042, 6.243]
        - [0.5332, -11.7027]
        - [0.5477, -15.4253]
        - [0.5622, -24.2585]
        - [0.5768, -17.2574]
        - [0.5913, -37.3197]
        - [0.6058, -35.7071]
        - [0.6348, -34.734]
        - [0.6494, -30.4978]
        - [0.6639, -25.0533]
        - [0.6784, -43.127]
        - [0.6929, -40.4992]
        - [0.7074, -40.9444]
        - [0.7219, -42.1959]
        - [0.7364, -51.4943]
        - [0.751, -52.3585]
        - [0.7655, -47.4656]
        - [0.78, -44.2186]
        - [0.7945, -46.7316]
        - [0.8091, -44.2622]
        - [0.8236, -45.7298]
        - [0.8527, -28.3768]
        - [0.8671, -52.6856]
        - [0.8817, -23.929]
        - [0.9108, -23.1173]
        - [0.9253, -18.9544]
        - [0.9398, -22.3488]
        - [0.9543, -24.4801]
        - [0.9689, -11.4887]
        - [0.9834, 0.6158]
        - [0.9979, -7.4744]
        - [0.0125, 16.4827]
        - [0.027, 20.3906]
        - [0.0415, 5.2992]
        - [0.0705, 1.503]
        - [0.0851, 30.8327]
    - label: "Model with a third star of 0.7 Suns"
      color: "#DC2626"
      style: line
      points:
        - [0.0026, 1.6944]
        - [0.0396, 14.4612]
        - [0.0686, 23.4741]
        - [0.0851, 27.9771]
        - [0.1024, 32.1079]
        - [0.1228, 36.1752]
        - [0.146, 39.6857]
        - [0.1703, 42.1226]
        - [0.2041, 43.4985]
        - [0.237, 42.8446]
        - [0.2621, 41.207]
        - [0.2826, 39.2473]
        - [0.3057, 36.4395]
        - [0.3261, 33.5098]
        - [0.3551, 28.7456]
        - [0.3822, 23.7758]
        - [0.4073, 18.8251]
        - [0.4316, 13.788]
        - [0.4607, 7.5615]
        - [0.5042, -1.9791]
        - [0.5524, -12.4249]
        - [0.5768, -17.4995]
        - [0.6019, -22.5006]
        - [0.6309, -27.9002]
        - [0.6541, -31.8182]
        - [0.6784, -35.483]
        - [0.7035, -38.6894]
        - [0.7325, -41.517]
        - [0.7557, -42.9866]
        - [0.78, -43.6602]
        - [0.8032, -43.3709]
        - [0.8197, -42.5558]
        - [0.8428, -40.4976]
        - [0.8613, -38.0504]
        - [0.8778, -35.2398]
        - [0.9009, -30.311]
        - [0.9194, -25.5969]
        - [0.9398, -19.6598]
        - [0.9543, -15.0453]
        - [0.9736, -8.5406]
        - [0.9979, 0.0177]
evidence:
  - label: "Lost light in TESS pixels"
    value: "4.6 ± 0.3 arcsec towards the neighbour, 15 of 15 sectors"
  - label: "Dip in Gaia, neighbour / TIC 356014478"
    value: "1.65 ± 0.41% / 0.56 ± 0.62%"
  - label: "Eclipse times, chi-square for 201 eclipses"
    value: "164 at 328.6 days, 2,686 at 248.4 days, 3,338 for a steady clock"
  - label: "Motion of the neighbour at 328.6 days"
    value: "below 0.05 mas"
  - label: "Third star of 0.9 Suns instead of 10"
    value: "chi-square 175 instead of 165"
---

## Findings

**The two periods belong to two different stars. The eclipses, and with them the 328.6-day period, come from the neighbour 6.2 arcsec away (TIC 356014480), not from TIC 356014478. The 248-day orbit that the entry found is real, but it belongs to the other star of the wide pair. So the entry's position test looked at the wrong star, and Gaia does not contradict the published period.**

The entry said that it had not checked which of the two stars shows the eclipses. That is the key point. TESS sees both stars as one.

| | TIC 356014478 | TIC 356014480 (neighbour) |
|---|---|---|
| Gaia DR4 number | 1636535307469148544 | 1636535307469149056 |
| Eclipses every 4.7657 days | no | **yes** |
| 328.6 days in the eclipse times | | **yes, ± 44 minutes** |
| Motion on the sky | **248 days, about 0.56 mas** | none found (below 0.05 mas at 328.6 days) |

### Which star has the eclipses?

**TESS pixels.** We looked at where the light goes missing during the eclipses. In all 15 sectors with a usable result, the place is shifted from the middle of the blend towards the neighbour. The mean shift is 4.6 ± 0.3 arcsec. We expected about +3.1 if the neighbour dims and -3.1 if TIC 356014478 dims.

**Gaia.** Gaia sees each star alone. One Gaia visit falls close to the middle of an eclipse (28 minutes away):

| Light | TIC 356014478 | Neighbour |
|---|---|---|
| White (G) | -0.6% | **-2.2%** |
| Blue (BP) | +0.4% | **-2.7%** |
| Red (RP) | -0.4% | **-2.0%** |

Over all visits in white light, the neighbour's dip is 1.65 ± 0.41%, and none of 2,979 wrong moments is as good. For TIC 356014478 it is 0.56 ± 0.62%. TESS shows 0.94% because the light of both stars is mixed.

### The 328.6-day period is real

We measured 201 single eclipses in the TARS light curves, and 169 in the QLP light curves as a second set.

| Model for the eclipse times (TARS) | chi-square |
|---|---|
| Steady clock | 3,338 |
| 248.4 days | 2,686 |
| **328.6 days** | **164** |

QLP gives the same picture (3,651, 3,058 and 104). The entry suggested a new fit with the period held at 248 days. That fit fails clearly.

### There is no need for a star of 10 solar masses

The published third body has 9.58 ± 2.87 solar masses, and the authors call this unrealistic. If light travel time alone made the swing of 44 minutes, the body would need almost 190 solar masses. So most of the swing must come from the third star's gravity, which speeds up and slows down the eclipsing pair.

We fitted both effects together, for a pair of 1.0 solar mass:

| Third star | chi-square (TARS, 201 eclipses) | chi-square (QLP, 160 eclipses) |
|---|---|---|
| 0.5 Suns | 197 | 133 |
| 0.7 Suns | 182 | 118 |
| 0.9 Suns | 175 | 111 |
| 1.2 Suns | 170 | 107 |
| 3 Suns | 165 | 103 |
| 10 Suns | 165 | 102 |

The best fit alone gives 12 Suns, but with an error of a factor of six. The times hardly limit the mass from above. A star of about one Sun fits almost as well, with an orbit of eccentricity 0.12 to 0.16. Very light stars fit worse.

### What may be there

The neighbour does not move at 328.6 days, although a bright star with this partner should move by about 1.3 to 1.5 mas. So the bright star that Gaia sees is probably **not** the third star. A simple picture that fits:

- a bright star that gives most of the light, and
- next to it, unresolved, a faint group: two eclipsing red dwarfs of about 0.4 to 0.5 Suns each, and the third star on the 328.6-day orbit.

Two such dwarfs would eclipse for up to 3.5 to 3.9 hours (we measure 4.0). They would give 4 to 10% of the light, and could cause dips of up to 2 to 5%.

With the 248-day companion of TIC 356014478, the wide pair would then hold at least six stars. **This is a suggestion, not a result.** The faint group could also lie by chance behind the bright star. Three nearly equal stars, whose motion cancels in the mixed light, are also possible.

## Controls

- **Two light curve sets** made by different teams give the same period and the same swing.
- **QLP clock.** QLP times are known to be off in sectors 14, 15 and 80, so we left these sectors out of the QLP mass fits.
- **Planted orbits.** Orbits of 0.05 mas at 328.6 days, planted in the neighbour's Gaia data, always look larger than what we measure (0.018 mas). For TIC 356014478 the limit is 0.07 mas, so it does not have the 328.6-day motion either.
- **The entry's orbit.** Our own fit of the single passes finds the best period of TIC 356014478 at 250 days (entry: 248.4).

## Tests that did not settle anything

- Gaia's speeds of the neighbour seemed to follow the eclipse clock (22 ± 3 km/s). This rests on one odd value of 139 km/s, so we do not use it.
- One Gaia visit of the neighbour, 1.4 hours from the middle of an eclipse, is too bright by 1.4% instead of too faint. Red light is off by 4% in the same visit, so it is probably a bad measurement.

## Limits

- The shift in the TESS pixels is larger than expected (4.6 instead of 3.1 arcsec). Other stars in the pixels may pull on the centre. The direction is clear, the size is not.
- Our timing model assumes a flat system and a round inner orbit. A tilted orbit would change the masses.
- The chi-square is smaller than the number of eclipses, so our timing errors are somewhat too large.
- The masses of the eclipsing stars come from the length and depth of the dips and a table of normal dwarf stars. They are not measured.

## Next steps

- The published papers list this system as TIC 356014478. It should be TIC 356014480.
- A sharp image of the neighbour could show whether it is double.
- Spectra of the neighbour would show whether the faint pair moves with the bright star.
