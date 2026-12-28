---
parent: gaia-dr4-five-missed-ellipsoidal-dark-companions
id: three-companions-shine-and-get-eclipsed
title: "Three of the five dark companions are not dark: they shine and get eclipsed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "In three of the five systems the light drops sharply when the unseen star passes behind the giant. A dark star cannot do that. The companions, with the 3-sun X-ray case among them, give 12 to 35% of the light and are normal stars of 1.6 to 2.4 suns. The lead target stays open."
reproduce:
  command: cd findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/run.sh
      label: "Runs every fit"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/ep.py
      label: "Gaia brightness of each visit"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/orbit.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/lcget.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/fold.py
      label: "Folds Gaia brightness on the speed orbit"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/fold.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/depth.py
      label: "Dip depth without a star model"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/depth.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/model.py
      label: "Two-star light-curve model"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/model_np.py
      label: "Plain version of the model, for checking"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/lcfit.py
      label: "Fits Gaia and TESS together"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/all_lc.txt
      label: "Best fits, companion may shine"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/all_dk.txt
      label: "Best fits, dark companion"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/all_mc.txt
      label: "Masses, sizes and errors"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/all_al.txt
      label: "Fits with other darkening laws"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/plant.py
      label: "Planted dark and shining companions"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/all_pl.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/size.py
      label: "Giant size from distance; repeated dip of 6721"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/size.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/two.py
      label: "Search for a second star in the spectra"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/all_two.txt
      label: "Its output (no clear result)"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/points_gaia.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/points_model.csv
      label: "Shining model of the plot"
    - path: findings/followups/gaia-dr4-five-missed-ellipsoidal-dark-companions/code/three-companions-shine-and-get-eclipsed/points_dark.csv
      label: "Dark model of the plot"
  data_inputs: "Gaia DR4 orbits, visit brightness and visit spectra; TESS QLP light curves from MAST"
plot:
  mode: scatter
  x_label: "Orbit phase (0 = giant in front, companion hidden)"
  y_label: "Gaia G brightness change (mag, larger is fainter)"
  series:
    - label: "Gaia DR4 5833310404020514432"
      color: "#3aa0ff"
      style: points
      points:
        - [0.0015, 0.3703]
        - [0.0034, 0.3714]
        - [0.0086, 0.3695]
        - [0.0106, 0.3689]
        - [0.0131, 0.3819]
        - [0.0177, 0.376]
        - [0.0249, 0.3813]
        - [0.0287, 0.3418]
        - [0.055, 0.0664]
        - [0.0569, 0.0658]
        - [0.0586, 0.079]
        - [0.0606, 0.0779]
        - [0.0652, 0.0732]
        - [0.1209, -0.033]
        - [0.1228, -0.0352]
        - [0.1236, 0.0036]
        - [0.1255, 0.0]
        - [0.1275, -0.0473]
        - [0.1295, -0.0508]
        - [0.1302, -0.0102]
        - [0.1321, -0.0144]
        - [0.1368, -0.0224]
        - [0.1387, -0.0229]
        - [0.1434, -0.029]
        - [0.15, -0.0373]
        - [0.1827, -0.1122]
        - [0.1897, -0.1046]
        - [0.1963, -0.1195]
        - [0.1966, -0.1213]
        - [0.1982, -0.1231]
        - [0.2029, -0.1273]
        - [0.2048, -0.1289]
        - [0.2095, -0.1345]
        - [0.2115, -0.1344]
        - [0.2348, -0.167]
        - [0.2395, -0.1658]
        - [0.2415, -0.1652]
        - [0.2757, -0.1717]
        - [0.3277, -0.1042]
        - [0.3297, -0.1023]
        - [0.3343, -0.0968]
        - [0.3409, -0.0856]
        - [0.3465, -0.0643]
        - [0.4051, 0.0547]
        - [0.4098, 0.0684]
        - [0.4252, 0.1384]
        - [0.4272, 0.143]
        - [0.4481, 0.1659]
        - [0.45, 0.1679]
        - [0.5123, 0.2967]
        - [0.514, 0.2688]
        - [0.516, 0.2671]
        - [0.5459, 0.203]
        - [0.5505, 0.1825]
        - [0.5525, 0.1771]
        - [0.5576, 0.1604]
        - [0.5596, 0.1535]
        - [0.5763, 0.119]
        - [0.581, 0.1079]
        - [0.5946, 0.0961]
        - [0.5993, 0.0832]
        - [0.6114, 0.038]
        - [0.6161, 0.0235]
        - [0.6203, 0.0153]
        - [0.6222, 0.0096]
        - [0.651, -0.0535]
        - [0.6553, -0.0828]
        - [0.6576, -0.0712]
        - [0.6599, -0.0885]
        - [0.6643, -0.0863]
        - [0.6701, -0.1015]
        - [0.6709, -0.0951]
        - [0.6721, -0.1007]
        - [0.7223, -0.1512]
        - [0.7242, -0.1554]
        - [0.7246, -0.1538]
        - [0.7289, -0.1588]
        - [0.7678, -0.1492]
        - [0.7733, -0.1449]
        - [0.7779, -0.1415]
        - [0.824, -0.0948]
        - [0.826, -0.0985]
        - [0.8289, -0.0917]
        - [0.848, -0.0683]
        - [0.85, -0.0663]
        - [0.883, -0.0072]
        - [0.8877, 0.0021]
        - [0.9379, 0.0971]
        - [0.9575, 0.1421]
        - [0.9595, 0.1628]
        - [0.9641, 0.2207]
        - [0.9661, 0.245]
        - [0.9706, 0.3293]
        - [0.9837, 0.3712]
        - [0.9862, 0.3594]
        - [0.9883, 0.3742]
        - [0.9897, 0.3619]
        - [0.9903, 0.3731]
        - [0.9917, 0.3647]
    - label: "Companion that shines (17% of the light)"
      color: "#2ecc71"
      style: line
      points:
        - [0.0, 0.363]
        - [0.01, 0.362]
        - [0.02, 0.3589]
        - [0.03, 0.3105]
        - [0.04, 0.1567]
        - [0.05, 0.0774]
        - [0.06, 0.0688]
        - [0.07, 0.059]
        - [0.08, 0.0481]
        - [0.09, 0.0362]
        - [0.1, 0.0227]
        - [0.11, 0.0092]
        - [0.12, -0.0045]
        - [0.13, -0.0193]
        - [0.14, -0.0342]
        - [0.15, -0.049]
        - [0.16, -0.0634]
        - [0.17, -0.0778]
        - [0.18, -0.0914]
        - [0.19, -0.103]
        - [0.2, -0.1146]
        - [0.21, -0.1246]
        - [0.22, -0.1318]
        - [0.23, -0.139]
        - [0.24, -0.1435]
        - [0.25, -0.1448]
        - [0.26, -0.1462]
        - [0.27, -0.1441]
        - [0.28, -0.1391]
        - [0.29, -0.1341]
        - [0.3, -0.125]
        - [0.31, -0.1136]
        - [0.32, -0.1023]
        - [0.33, -0.0866]
        - [0.34, -0.0694]
        - [0.35, -0.0521]
        - [0.36, -0.0318]
        - [0.37, -0.0107]
        - [0.38, 0.0103]
        - [0.39, 0.0321]
        - [0.4, 0.054]
        - [0.41, 0.0759]
        - [0.42, 0.0967]
        - [0.43, 0.1163]
        - [0.44, 0.1342]
        - [0.45, 0.1503]
        - [0.46, 0.1846]
        - [0.47, 0.2355]
        - [0.48, 0.2603]
        - [0.49, 0.2501]
        - [0.5, 0.2673]
        - [0.51, 0.2501]
        - [0.52, 0.2603]
        - [0.53, 0.2355]
        - [0.54, 0.1846]
        - [0.55, 0.1503]
        - [0.56, 0.1342]
        - [0.57, 0.1163]
        - [0.58, 0.0967]
        - [0.59, 0.0759]
        - [0.6, 0.054]
        - [0.61, 0.0321]
        - [0.62, 0.0103]
        - [0.63, -0.0107]
        - [0.64, -0.0318]
        - [0.65, -0.0521]
        - [0.66, -0.0694]
        - [0.67, -0.0866]
        - [0.68, -0.1023]
        - [0.69, -0.1136]
        - [0.7, -0.125]
        - [0.71, -0.1341]
        - [0.72, -0.1391]
        - [0.73, -0.1441]
        - [0.74, -0.1462]
        - [0.75, -0.1448]
        - [0.76, -0.1435]
        - [0.77, -0.139]
        - [0.78, -0.1318]
        - [0.79, -0.1246]
        - [0.8, -0.1146]
        - [0.81, -0.103]
        - [0.82, -0.0914]
        - [0.83, -0.0778]
        - [0.84, -0.0634]
        - [0.85, -0.049]
        - [0.86, -0.0342]
        - [0.87, -0.0193]
        - [0.88, -0.0045]
        - [0.89, 0.0092]
        - [0.9, 0.0227]
        - [0.91, 0.0362]
        - [0.92, 0.0481]
        - [0.93, 0.059]
        - [0.94, 0.0688]
        - [0.95, 0.0774]
        - [0.96, 0.1567]
        - [0.97, 0.3105]
        - [0.98, 0.3589]
        - [0.99, 0.362]
        - [1.0, 0.363]
    - label: "Best dark companion"
      color: "#ff9f43"
      style: line
      points:
        - [0.0, 0.1312]
        - [0.01, 0.1301]
        - [0.02, 0.1269]
        - [0.03, 0.1218]
        - [0.04, 0.1146]
        - [0.05, 0.1056]
        - [0.06, 0.0948]
        - [0.07, 0.0825]
        - [0.08, 0.0687]
        - [0.09, 0.0537]
        - [0.1, 0.037]
        - [0.11, 0.0202]
        - [0.12, 0.0034]
        - [0.13, -0.0145]
        - [0.14, -0.0324]
        - [0.15, -0.05]
        - [0.16, -0.0667]
        - [0.17, -0.0834]
        - [0.18, -0.0991]
        - [0.19, -0.1125]
        - [0.2, -0.1258]
        - [0.21, -0.1372]
        - [0.22, -0.1454]
        - [0.23, -0.1535]
        - [0.24, -0.1586]
        - [0.25, -0.1601]
        - [0.26, -0.1615]
        - [0.27, -0.1589]
        - [0.28, -0.1531]
        - [0.29, -0.1472]
        - [0.3, -0.1368]
        - [0.31, -0.1237]
        - [0.32, -0.1106]
        - [0.33, -0.093]
        - [0.34, -0.0735]
        - [0.35, -0.0541]
        - [0.36, -0.0311]
        - [0.37, -0.0072]
        - [0.38, 0.0167]
        - [0.39, 0.0417]
        - [0.4, 0.0669]
        - [0.41, 0.0921]
        - [0.42, 0.1161]
        - [0.43, 0.1388]
        - [0.44, 0.1597]
        - [0.45, 0.1784]
        - [0.46, 0.1969]
        - [0.47, 0.2503]
        - [0.48, 0.2871]
        - [0.49, 0.2825]
        - [0.5, 0.2697]
        - [0.51, 0.2825]
        - [0.52, 0.2871]
        - [0.53, 0.2503]
        - [0.54, 0.1969]
        - [0.55, 0.1784]
        - [0.56, 0.1597]
        - [0.57, 0.1388]
        - [0.58, 0.1161]
        - [0.59, 0.0921]
        - [0.6, 0.0669]
        - [0.61, 0.0417]
        - [0.62, 0.0167]
        - [0.63, -0.0072]
        - [0.64, -0.0311]
        - [0.65, -0.0541]
        - [0.66, -0.0735]
        - [0.67, -0.093]
        - [0.68, -0.1106]
        - [0.69, -0.1237]
        - [0.7, -0.1368]
        - [0.71, -0.1472]
        - [0.72, -0.1531]
        - [0.73, -0.1589]
        - [0.74, -0.1615]
        - [0.75, -0.1601]
        - [0.76, -0.1586]
        - [0.77, -0.1535]
        - [0.78, -0.1454]
        - [0.79, -0.1372]
        - [0.8, -0.1258]
        - [0.81, -0.1125]
        - [0.82, -0.0991]
        - [0.83, -0.0834]
        - [0.84, -0.0667]
        - [0.85, -0.05]
        - [0.86, -0.0324]
        - [0.87, -0.0145]
        - [0.88, 0.0034]
        - [0.89, 0.0202]
        - [0.9, 0.037]
        - [0.91, 0.0537]
        - [0.92, 0.0687]
        - [0.93, 0.0825]
        - [0.94, 0.0948]
        - [0.95, 0.1056]
        - [0.96, 0.1146]
        - [0.97, 0.1218]
        - [0.98, 0.1269]
        - [0.99, 0.1301]
        - [1.0, 0.1312]
evidence:
  - label: "Not dark"
    value: "Gaia DR4 5920216043594219904, 5199054342693839872, 5833310404020514432"
  - label: "Their share of the G light"
    value: "35%, 12%, 17%"
  - label: "Their masses"
    value: "2.4, 1.6, 1.6 suns (entry minimum: 3.03, 2.23, 2.32)"
  - label: "The giants"
    value: "Stripped stars of 0.27 to 0.38 suns"
  - label: "Best dark model against best shining model"
    value: "chi2 3611 / 2181, 1493 / 761, 2632 / 809"
  - label: "Still open"
    value: "Lead target 164926263130116736 (no eclipse); 6721476350561446784 (one deep dip, not tides)"
---

The entry says that five giant stars from Gaia are stretched by heavy, unseen companions, possibly neutron stars or light black holes. The main case is Gaia DR4 5920216043594219904, with a companion of at least 3 suns and an X-ray source. The entry also says that it cannot rule out grazing eclipses. We tested this with Gaia's visit-by-visit brightness and with TESS.

## Findings

**Three companions shine.** We folded the brightness on Gaia's own speed orbit. This tells us when the giant is in front and the companion is hidden. A dark companion takes no light away when it is hidden. But three stars drop sharply at exactly that time:

| Star | Drop in G when the companion is hidden, on top of the tidal wave | Best dark model, chi2 | Best shining model, chi2 |
|---|---|---|---|
| 5920216043594219904 | 0.41 +- 0.08 mag | 3611 | 2181 |
| 5199054342693839872 | 0.18 +- 0.01 mag | 1493 | 761 |
| 5833310404020514432 | 0.27 +- 0.01 mag | 2632 | 809 |

Two of these are clearly not grazing eclipses. In TESS, the drops of 5199054342693839872 and 5833310404020514432 have a flat floor: the companion is completely hidden. In 5833310404020514432 the light also turns redder by about 0.17 mag, because the hidden star is hotter than the giant.

**They are normal stars, and the giants are very light.** We fitted a two-star model to Gaia and TESS together and used Gaia's speed for the scale:

| | 5920216043594219904 | 5199054342693839872 | 5833310404020514432 |
|---|---|---|---|
| Companion's share of the G light | 35% | 12% | 17% |
| Companion mass (suns) | 2.42 +- 0.22 | 1.57 +- 0.11 | 1.63 +- 0.11 |
| Companion radius (suns) | 6.0 +- 0.3 | 5.4 +- 0.5 | 4.1 +- 0.2 |
| Giant mass (suns) | 0.38 +- 0.05 | 0.27 +- 0.06 | 0.27 +- 0.02 |
| Giant radius (suns) | 7.8 +- 0.3 | 15.6 +- 0.5 | 14.0 +- 0.3 |
| Entry's minimum companion mass with Gaia's giant mass | 3.03 | 2.23 | 2.32 |

This looks like a known kind of pair. The giant has lost most of its mass, probably to its partner, and the partner now is the heavier star. In 5920216043594219904 and 5833310404020514432 the giant still fills its space almost completely. The entry's masses for a light giant of 0.4 suns (2.43, 1.70 and 1.79) are close to ours. The masses were fine, but the companions are not dark.

**The X-ray source needs no black hole.** 5920216043594219904 is a pair of two large, cool stars that turn around each other in 13 days. Such pairs are often X-ray sources. So the X-rays are no evidence for a compact object here.

**The lead target stays open.** Gaia DR4 164926263130116736 shows a smooth double wave and no eclipse. A dark and a shining companion fit equally well (chi2 543 and 543). The entry's claim is neither confirmed nor refuted for this star.

**The fifth star is something else.** 6721476350561446784 does not show a double tidal wave in Gaia. It has one deep dip of about 0.6 mag per orbit, when the companion is in front, and almost nothing half an orbit later. Gaia saw the dip in six different orbits. It lasts roughly 15 to 20% of the 146-day orbit. So something large passes in front of the giant, maybe a disk of dust or gas. We cannot say what is inside. The brightness of this star is no evidence for tides.

## How we did it

- Orbit times, periods and speeds come from Gaia DR4. Brightness comes from 71 to 99 Gaia visits per star in three colours, and from TESS (QLP, raw flux).
- First we fitted a smooth wave plus a dip at each of the two alignments. This needs no star model and gives the drops in the first table.
- Then we fitted a two-star model: a giant with tidal shape, gravity darkening and limb darkening, plus a round companion with free size and brightness in each colour. Both eclipses are included.
- For the dark model we set the companion's light to zero but let it be as large as it wants, so it may still cover the giant.

## Controls

- **Planted companions.** We made fake data with the same times and real scatter. With a dark companion, the fit gave it 0.3% of the G light or less. With a shining companion, the fit gave the right share back to within 0.1 points in G and 1.3 points in the other colours.
- **A star without eclipses.** The lead target went through the same code and gave the companion 0% of the light in G and RP and 2% in BP.
- **Size from the distance.** Gaia's distance, brightness and temperature give radii of 7.3, 18.6 and 15.0 suns for the three giants. The light curves give 7.8, 15.6 and 14.0. No orbit goes into the first set.
- **Other darkening laws.** The light shares changed by at most 1.5 points, and the mass ratio by at most 9%.
- **Gaia's own label.** Gaia's classifier calls 5920216043594219904 and 5199054342693839872 eclipsing binaries.

## Limits

- The errors in the table come from the fit only. The model has no star spots, and its chi2 is too high (1.5 to 3.6 per point), most of all for 5920216043594219904, where the light curve differs between TESS sectors. We widened the errors for this.
- For the lead target, the fitted time shift ran into our limit of 3% of the orbit, so its other fitted numbers are not reliable.
- We assumed round orbits. Gaia gives eccentricities of 0.01 to 0.07.
- If the companion's lines blend with the giant's, Gaia's speeds are a bit too small, and the masses would go up.
- We also searched the Gaia visit spectra for a second set of lines. The result was not clear, because small changes in the giant's own lines give a similar signal. We do not use it.
- The model does not fit 6721476350561446784 at all, so we give no numbers for its companion.

## Next steps

- Take spectra of the three eclipsing pairs near quadrature. The companion should move by only about 17, 10 and 11 km/s, opposite to the giant.
- Take a spectrum of 5833310404020514432 inside the eclipse at phase 0, which lasts about two days at full depth. It shows the giant alone.
- For the lead target, search for a second set of lines and for extra blue or ultraviolet light.
- Follow the next dip of 6721476350561446784 in several colours to see if it is dust.
