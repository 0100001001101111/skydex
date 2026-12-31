---
parent: gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik
id: rejected-gaia-passes-raise-the-lowest-mass-above-five-suns
title: "Four Gaia passes that were left out raise the lowest mass above 5 Suns, and ZTF points to 9.6 years"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Gaia rejected four 2014 passes for this star only. With them, Gaia alone gives a companion of 9 Suns (95%: 5.4 to 20). ZTF shows a drift to the east that favours a period near 9.6 years. A dormant black hole becomes more likely. No radial velocity exists."
reproduce:
  command: cd findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/tap.py
      label: "Gaia archive query"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/orbit.py
      label: "Orbit fits, mass and period"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/orbits1.txt
      label: "Gaia only"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/orbits2.txt
      label: "All data and parts left out"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/nb.txt
      label: "Neighbour stars"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/nb2.py
      label: "Rejected 2014 passes on neighbour stars"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/nb2.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/ps1.py
      label: "Pan-STARRS single images"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/ps1.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/pairlist.txt
      label: "Pairs like the star and its neighbour"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/pull.py
      label: "How far a neighbour drags a star"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/pull.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/pull.csv
      label: "All pairs"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/zlist.txt
      label: "ZTF comparison stars"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/ztfpos.py
      label: "ZTF single positions"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/late.py
      label: "ZTF in 2025"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/late.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/trend.py
      label: "ZTF drift and predictions"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/trend.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/mkground.py
      label: "Makes ground.csv"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/ground.csv
      label: "Ground positions used"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/longp.py
      label: "Best fit per period range"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/longp.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/planted.py
      label: "Planted companions, Gaia only"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/planted_light.csv
      label: "Light ones"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/planted_heavy.csv
      label: "Heavy ones"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/planted2.py
      label: "Planted orbits, all data"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/planted_all.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/rv.py
      label: "Predicted speeds"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/rv.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/predict.py
      label: "Path of each orbit"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/plot.py
      label: "Plot data"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/p_ps1.csv
      label: "Plot: Pan-STARRS"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/p_g.csv
      label: "Plot: ZTF g"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/p_r.csv
      label: "Plot: ZTF r"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/p_orbit.csv
      label: "Plot: orbit"
    - path: findings/followups/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/code/rejected-gaia-passes-raise-the-lowest-mass-above-five-suns/p_long.csv
      label: "Plot: long orbit"
  data_inputs: "Gaia DR4 (ESA), Pan-STARRS DR2 (MAST), ZTF (IRSA)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Offset to the east from the straight Gaia path (mas)"
  series:
    - label: "Pan-STARRS, pull of the neighbour removed"
      color: "#059669"
      style: points
      points:
        - [2011.6, -11.0]
    - label: "ZTF g"
      color: "#0891B2"
      style: points
      points:
        - [2018.574, 0.983]
        - [2019.621, 2.168]
        - [2020.641, -6.966]
        - [2021.562, -1.159]
        - [2022.61, -3.161]
        - [2023.607, 0.084]
        - [2024.636, 2.931]
        - [2025.544, 4.813]
    - label: "ZTF r"
      color: "#DC2626"
      style: points
      points:
        - [2018.563, -2.341]
        - [2019.57, -0.532]
        - [2020.564, 0.252]
        - [2021.383, -3.32]
        - [2022.551, -1.913]
        - [2023.587, -1.053]
        - [2024.526, 0.255]
        - [2025.457, 9.937]
    - label: "Typical orbit, all data (9.6 years)"
      color: "#2563EB"
      style: line
      points:
        - [2010.0, -7.551]
        - [2010.1, -7.61]
        - [2010.2, -7.669]
        - [2010.3, -7.727]
        - [2010.4, -7.784]
        - [2010.5, -7.84]
        - [2010.6, -7.895]
        - [2010.7, -7.948]
        - [2010.8, -8.0]
        - [2010.9, -8.051]
        - [2011.0, -8.1]
        - [2011.1, -8.147]
        - [2011.2, -8.192]
        - [2011.3, -8.234]
        - [2011.4, -8.275]
        - [2011.5, -8.312]
        - [2011.6, -8.348]
        - [2011.7, -8.38]
        - [2011.8, -8.409]
        - [2011.9, -8.435]
        - [2012.0, -8.457]
        - [2012.1, -8.476]
        - [2012.2, -8.491]
        - [2012.3, -8.502]
        - [2012.4, -8.508]
        - [2012.5, -8.509]
        - [2012.6, -8.505]
        - [2012.7, -8.496]
        - [2012.8, -8.481]
        - [2012.9, -8.46]
        - [2013.0, -8.431]
        - [2013.1, -8.396]
        - [2013.2, -8.353]
        - [2013.3, -8.301]
        - [2013.4, -8.241]
        - [2013.5, -8.17]
        - [2013.6, -8.089]
        - [2013.7, -7.996]
        - [2013.8, -7.89]
        - [2013.9, -7.769]
        - [2014.0, -7.633]
        - [2014.1, -7.48]
        - [2014.2, -7.307]
        - [2014.3, -7.112]
        - [2014.4, -6.893]
        - [2014.5, -6.646]
        - [2014.6, -6.368]
        - [2014.7, -6.054]
        - [2014.8, -5.702]
        - [2014.9, -5.305]
        - [2015.0, -4.863]
        - [2015.1, -4.374]
        - [2015.2, -3.847]
        - [2015.3, -3.296]
        - [2015.4, -2.745]
        - [2015.5, -2.22]
        - [2015.6, -1.744]
        - [2015.7, -1.327]
        - [2015.8, -0.972]
        - [2015.9, -0.672]
        - [2016.0, -0.423]
        - [2016.1, -0.217]
        - [2016.2, -0.047]
        - [2016.3, 0.091]
        - [2016.4, 0.204]
        - [2016.5, 0.294]
        - [2016.6, 0.364]
        - [2016.7, 0.418]
        - [2016.8, 0.458]
        - [2016.9, 0.484]
        - [2017.0, 0.5]
        - [2017.1, 0.507]
        - [2017.2, 0.505]
        - [2017.3, 0.495]
        - [2017.4, 0.479]
        - [2017.5, 0.456]
        - [2017.6, 0.429]
        - [2017.7, 0.397]
        - [2017.8, 0.36]
        - [2017.9, 0.321]
        - [2018.0, 0.277]
        - [2018.1, 0.231]
        - [2018.2, 0.183]
        - [2018.3, 0.132]
        - [2018.4, 0.079]
        - [2018.5, 0.024]
        - [2018.6, -0.032]
        - [2018.7, -0.089]
        - [2018.8, -0.147]
        - [2018.9, -0.206]
        - [2019.0, -0.265]
        - [2019.1, -0.325]
        - [2019.2, -0.385]
        - [2019.3, -0.446]
        - [2019.4, -0.506]
        - [2019.5, -0.566]
        - [2019.6, -0.626]
        - [2019.7, -0.685]
        - [2019.8, -0.743]
        - [2019.9, -0.801]
        - [2020.0, -0.858]
        - [2020.1, -0.913]
        - [2020.2, -0.968]
        - [2020.3, -1.021]
        - [2020.4, -1.072]
        - [2020.5, -1.123]
        - [2020.6, -1.171]
        - [2020.7, -1.217]
        - [2020.8, -1.261]
        - [2020.9, -1.303]
        - [2021.0, -1.343]
        - [2021.1, -1.38]
        - [2021.2, -1.414]
        - [2021.3, -1.446]
        - [2021.4, -1.474]
        - [2021.5, -1.499]
        - [2021.6, -1.52]
        - [2021.7, -1.538]
        - [2021.8, -1.551]
        - [2021.9, -1.561]
        - [2022.0, -1.565]
        - [2022.1, -1.565]
        - [2022.2, -1.56]
        - [2022.3, -1.549]
        - [2022.4, -1.532]
        - [2022.5, -1.509]
        - [2022.6, -1.478]
        - [2022.7, -1.441]
        - [2022.8, -1.395]
        - [2022.9, -1.341]
        - [2023.0, -1.277]
        - [2023.1, -1.204]
        - [2023.2, -1.119]
        - [2023.3, -1.022]
        - [2023.4, -0.912]
        - [2023.5, -0.787]
        - [2023.6, -0.646]
        - [2023.7, -0.487]
        - [2023.8, -0.308]
        - [2023.9, -0.106]
        - [2024.0, 0.121]
        - [2024.1, 0.377]
        - [2024.2, 0.665]
        - [2024.3, 0.99]
        - [2024.4, 1.355]
        - [2024.5, 1.765]
        - [2024.6, 2.222]
        - [2024.7, 2.723]
        - [2024.8, 3.259]
        - [2024.9, 3.813]
        - [2025.0, 4.359]
        - [2025.1, 4.871]
        - [2025.2, 5.33]
        - [2025.3, 5.728]
        - [2025.4, 6.067]
        - [2025.5, 6.35]
        - [2025.6, 6.586]
        - [2025.7, 6.781]
        - [2025.8, 6.94]
        - [2025.9, 7.071]
        - [2026.0, 7.176]
        - [2026.1, 7.26]
        - [2026.2, 7.325]
        - [2026.3, 7.375]
        - [2026.4, 7.41]
        - [2026.5, 7.434]
        - [2026.6, 7.447]
        - [2026.7, 7.45]
        - [2026.8, 7.446]
        - [2026.9, 7.434]
        - [2027.0, 7.416]
        - [2027.1, 7.392]
        - [2027.2, 7.363]
        - [2027.3, 7.33]
        - [2027.4, 7.292]
        - [2027.5, 7.251]
        - [2027.6, 7.207]
        - [2027.7, 7.16]
        - [2027.8, 7.111]
        - [2027.9, 7.059]
        - [2028.0, 7.006]
        - [2028.1, 6.951]
        - [2028.2, 6.895]
        - [2028.3, 6.837]
        - [2028.4, 6.779]
        - [2028.5, 6.72]
        - [2028.6, 6.66]
        - [2028.7, 6.6]
        - [2028.8, 6.54]
        - [2028.9, 6.48]
        - [2029.0, 6.419]
        - [2029.1, 6.36]
        - [2029.2, 6.3]
        - [2029.3, 6.241]
        - [2029.4, 6.183]
        - [2029.5, 6.125]
        - [2029.6, 6.069]
        - [2029.7, 6.014]
        - [2029.8, 5.96]
        - [2029.9, 5.907]
        - [2030.0, 5.856]
    - label: "Typical orbit longer than 15 years, Gaia alone"
      color: "#D97706"
      style: line
      points:
        - [2010.0, -7.723]
        - [2010.1, -7.755]
        - [2010.2, -7.785]
        - [2010.3, -7.813]
        - [2010.4, -7.84]
        - [2010.5, -7.866]
        - [2010.6, -7.89]
        - [2010.7, -7.912]
        - [2010.8, -7.932]
        - [2010.9, -7.951]
        - [2011.0, -7.968]
        - [2011.1, -7.983]
        - [2011.2, -7.996]
        - [2011.3, -8.006]
        - [2011.4, -8.015]
        - [2011.5, -8.022]
        - [2011.6, -8.026]
        - [2011.7, -8.028]
        - [2011.8, -8.027]
        - [2011.9, -8.023]
        - [2012.0, -8.017]
        - [2012.1, -8.008]
        - [2012.2, -7.996]
        - [2012.3, -7.98]
        - [2012.4, -7.961]
        - [2012.5, -7.939]
        - [2012.6, -7.913]
        - [2012.7, -7.883]
        - [2012.8, -7.849]
        - [2012.9, -7.81]
        - [2013.0, -7.767]
        - [2013.1, -7.718]
        - [2013.2, -7.664]
        - [2013.3, -7.605]
        - [2013.4, -7.539]
        - [2013.5, -7.466]
        - [2013.6, -7.386]
        - [2013.7, -7.298]
        - [2013.8, -7.201]
        - [2013.9, -7.094]
        - [2014.0, -6.977]
        - [2014.1, -6.848]
        - [2014.2, -6.706]
        - [2014.3, -6.55]
        - [2014.4, -6.376]
        - [2014.5, -6.183]
        - [2014.6, -5.968]
        - [2014.7, -5.727]
        - [2014.8, -5.456]
        - [2014.9, -5.148]
        - [2015.0, -4.797]
        - [2015.1, -4.395]
        - [2015.2, -3.935]
        - [2015.3, -3.413]
        - [2015.4, -2.842]
        - [2015.5, -2.26]
        - [2015.6, -1.717]
        - [2015.7, -1.251]
        - [2015.8, -0.87]
        - [2015.9, -0.565]
        - [2016.0, -0.322]
        - [2016.1, -0.129]
        - [2016.2, 0.026]
        - [2016.3, 0.149]
        - [2016.4, 0.247]
        - [2016.5, 0.324]
        - [2016.6, 0.383]
        - [2016.7, 0.427]
        - [2016.8, 0.459]
        - [2016.9, 0.48]
        - [2017.0, 0.492]
        - [2017.1, 0.495]
        - [2017.2, 0.491]
        - [2017.3, 0.48]
        - [2017.4, 0.464]
        - [2017.5, 0.442]
        - [2017.6, 0.415]
        - [2017.7, 0.385]
        - [2017.8, 0.35]
        - [2017.9, 0.312]
        - [2018.0, 0.271]
        - [2018.1, 0.227]
        - [2018.2, 0.18]
        - [2018.3, 0.131]
        - [2018.4, 0.079]
        - [2018.5, 0.025]
        - [2018.6, -0.031]
        - [2018.7, -0.088]
        - [2018.8, -0.148]
        - [2018.9, -0.209]
        - [2019.0, -0.271]
        - [2019.1, -0.335]
        - [2019.2, -0.4]
        - [2019.3, -0.467]
        - [2019.4, -0.534]
        - [2019.5, -0.603]
        - [2019.6, -0.672]
        - [2019.7, -0.743]
        - [2019.8, -0.814]
        - [2019.9, -0.886]
        - [2020.0, -0.959]
        - [2020.1, -1.033]
        - [2020.2, -1.107]
        - [2020.3, -1.182]
        - [2020.4, -1.257]
        - [2020.5, -1.333]
        - [2020.6, -1.41]
        - [2020.7, -1.487]
        - [2020.8, -1.565]
        - [2020.9, -1.643]
        - [2021.0, -1.721]
        - [2021.1, -1.8]
        - [2021.2, -1.879]
        - [2021.3, -1.958]
        - [2021.4, -2.038]
        - [2021.5, -2.118]
        - [2021.6, -2.198]
        - [2021.7, -2.278]
        - [2021.8, -2.359]
        - [2021.9, -2.44]
        - [2022.0, -2.521]
        - [2022.1, -2.602]
        - [2022.2, -2.683]
        - [2022.3, -2.765]
        - [2022.4, -2.846]
        - [2022.5, -2.928]
        - [2022.6, -3.01]
        - [2022.7, -3.092]
        - [2022.8, -3.173]
        - [2022.9, -3.255]
        - [2023.0, -3.337]
        - [2023.1, -3.419]
        - [2023.2, -3.501]
        - [2023.3, -3.583]
        - [2023.4, -3.665]
        - [2023.5, -3.747]
        - [2023.6, -3.829]
        - [2023.7, -3.91]
        - [2023.8, -3.992]
        - [2023.9, -4.074]
        - [2024.0, -4.155]
        - [2024.1, -4.237]
        - [2024.2, -4.318]
        - [2024.3, -4.399]
        - [2024.4, -4.48]
        - [2024.5, -4.561]
        - [2024.6, -4.642]
        - [2024.7, -4.723]
        - [2024.8, -4.803]
        - [2024.9, -4.883]
        - [2025.0, -4.964]
        - [2025.1, -5.044]
        - [2025.2, -5.123]
        - [2025.3, -5.203]
        - [2025.4, -5.282]
        - [2025.5, -5.361]
        - [2025.6, -5.44]
        - [2025.7, -5.519]
        - [2025.8, -5.597]
        - [2025.9, -5.676]
        - [2026.0, -5.753]
        - [2026.1, -5.831]
        - [2026.2, -5.908]
        - [2026.3, -5.986]
        - [2026.4, -6.062]
        - [2026.5, -6.139]
        - [2026.6, -6.215]
        - [2026.7, -6.291]
        - [2026.8, -6.366]
        - [2026.9, -6.442]
        - [2027.0, -6.516]
        - [2027.1, -6.591]
        - [2027.2, -6.665]
        - [2027.3, -6.739]
        - [2027.4, -6.812]
        - [2027.5, -6.885]
        - [2027.6, -6.958]
        - [2027.7, -7.03]
        - [2027.8, -7.102]
        - [2027.9, -7.173]
        - [2028.0, -7.244]
        - [2028.1, -7.315]
        - [2028.2, -7.385]
        - [2028.3, -7.454]
        - [2028.4, -7.523]
        - [2028.5, -7.592]
        - [2028.6, -7.66]
        - [2028.7, -7.728]
        - [2028.8, -7.795]
        - [2028.9, -7.861]
        - [2029.0, -7.927]
        - [2029.1, -7.993]
        - [2029.2, -8.058]
        - [2029.3, -8.122]
        - [2029.4, -8.186]
        - [2029.5, -8.249]
        - [2029.6, -8.311]
        - [2029.7, -8.373]
        - [2029.8, -8.435]
        - [2029.9, -8.495]
        - [2030.0, -8.555]
evidence:
  - label: "Companion, Gaia alone with the four passes"
    value: "9.2 Suns (95%: 5.4 to 20)"
  - label: "Companion, all data"
    value: "8.5 Suns (95%: 5.3 to 17); 6.9 (4.5 to 13) with a parallax 0.04 mas larger"
  - label: "Period, all data"
    value: "9.6 years (95%: 8.7 to 10.6); without ZTF 7 to 52"
  - label: "The four 2014 dates on neighbour stars"
    value: "156 of 156 passes used by Gaia, scatter 0.14 to 0.15 mas"
  - label: "Planted companions below 3 Suns taken for more than 3"
    value: "0 of 18"
---

## Findings

**The case for a black hole becomes stronger. Gaia did not use four good passes from late 2014 for this star. With them, Gaia alone puts the companion at 9.2 Suns, and above 5.4 at 97.5%. A light companion no longer fits. ZTF positions add a period of about 9.6 years, shorter than the 11 to 15 years in the entry.**

### Four passes were missing

The entry has 75 passes. The Gaia archive has 79. The other four are from 2014.83 and 2014.98, and Gaia marks all their measurements as not used. The entry left them out as well.

We looked at 40 neighbour stars of similar brightness on the same dates:

| Date | Neighbour passes | Used by Gaia | Typical miss of a straight path | The star's miss |
|---|---|---|---|---|
| 2014.83 | 79 | 79 | 0.14 mas | 4.9 mas |
| 2014.98 | 77 | 77 | 0.15 mas | 4.8 to 5.0 mas |

One neighbour pass of the 156 is off by 4 mas, all others by less than 1 mas. So the dates are fine. Gaia most likely rejected the passes because this star does not follow a straight path, which is the effect we are looking for. An orbit fits them well.

### Mass of the companion

We wrote our own orbit fit. It tries periods of 3 to 60 years and all shapes, and takes 0.95 Suns for the star.

| Data | Companion (Suns, 95% range) | Below 3 Suns |
|---|---|---|
| Passes used by Gaia only | 7.8 (2.7 to 180) | 4% |
| Same, without the strongest pass | 8.0 (2.1 to 720) | 11% |
| **With the four passes** | **9.2 (5.4 to 20)** | none |
| Same, their errors set to 0.3 mas | 9.5 (5.4 to 29) | none |
| Same, without the strongest pass | 23 (6.5 to 2,700) | none |
| With the four passes, Pan-STARRS and ZTF | 8.5 (5.3 to 17) | none |

The entry's result rested on one pass and on the ground positions. This is no longer so. "None" means none of 4,000 random draws.

A normal star of 5 Suns would be about 100 times brighter than the star we see. One neutron star or white dwarf, or a pair of them, is too light.

### The ground positions agree

**Pan-STARRS.** We get an offset of 15.7 mas west and 5.4 mas south from single images. The faint neighbour 1.6 arcsec away does pull such positions. We measured this on 24 other pairs with the same distance and brightness ratio:

| | Along the neighbour's direction | Across it |
|---|---|---|
| 24 pairs | 9.4 mas, scatter 3.4 | 0.1 mas, scatter 1.7 |
| This star | 12.5 mas | 10.9 mas |

The part across cannot come from the neighbour. With the usual pull removed, the star is 11.0 mas west and 2.7 mas north. Gaia alone predicts 6 west (2 to 16) and 2 north (0 to 4).

**ZTF.** We measured 1,876 single exposures from 2018 to 2025 against stars in the same image. There is a constant offset towards the neighbour, which we left free. The star also drifts to the east:

| Band | Drift of the star | Similar stars |
|---|---|---|
| g | +0.98 mas per year | +0.16, scatter 0.31 (22 stars) |
| r | +0.66 mas per year | -0.04, scatter 0.42 (48 stars) |

Gaia-only orbits longer than 15 years almost always predict a drift to the west. All data together give these best fits:

| Period (years) | 7 to 8 | 8 to 9 | 9 to 10 | 10 to 11 | 11 to 13 | 13 to 15 | 15 to 20 |
|---|---|---|---|---|---|---|---|
| Chi-square (112 values) | 73.9 | 65.0 | **63.1** | 64.6 | 71.1 | 81.7 | 88.3 |

The period is 9.6 years (95%: 8.7 to 10.6), the eccentricity 0.59. The last closest approach was then around the end of 2024 (2024.0 to 2025.8).

## Controls

- **Light companions.** We planted 18 companions of 1.5 to 3 Suns on the star's own passes. None came out with a lower limit above 3 Suns. In every case at least 27% of the draws were below 3.
- **Heavy companions.** 18 planted companions from the Gaia-only answer: the true mass was inside the 95% range 17 times.
- **All data.** 18 planted orbits: the mass was inside 17 times, the period 15 times. So the period range is somewhat too narrow. No long period was mistaken for one below 11 years.
- **Parts left out.** The period stays the same, but the range can widen:

| Left out | Period (years, 95%) | Companion (Suns, 95%) |
|---|---|---|
| ZTF in 2025 | 9.7 (8.3 to 18.8) | 8.2 (5.2 to 15) |
| Pan-STARRS | 9.5 (8.5 to 10.6) | 8.3 (5.2 to 17) |
| ZTF r | 9.3 (7.6 to 13.5) | 8.1 (5.0 to 15) |
| ZTF g | 9.6 (8.6 to 10.6) | 8.6 (5.4 to 17) |
| The four 2014 passes | 9.7 (8.8 to 10.7) | 15 (5.4 to 64) |

## Tests that did not settle anything

- **ZTF in 2025.** In r the star is 10.9 mas further east than before, and none of 56 similar stars moves as much. In g it is 6.8 mas, and one of 25 similar stars moves as much. The g points within 2025 scatter widely.
- **ZTF in i.** The archive did not deliver these data.

## Limits

- **There is still no radial velocity.** The result rests on positions alone.
- Gaia's parallaxes are often slightly too small. If this one is 0.04 mas larger, the companion has 6.9 Suns (4.5 to 13).
- We left out one pass at 2019.78. In it Gaia rejected four of nine measurements, and our mean is 4 mas off. Another pass less than two hours later is fine.
- The method was not blind. We looked at the ZTF drift before we added ZTF to the fit.
- The pull of the neighbour in Pan-STARRS is an average. One of the 24 pairs also has an offset of 10.8 mas across.

## Next steps

- **Radial velocities.** The entry expects a test within one to two years. With our orbit the speed changes by about 6.5 km/s from 2027 to 2028 (95%: 3 to 8) and by about 12 km/s until 2029 (7 to 16). The star has magnitude 16, so a mid-size telescope can do this.
- The ZTF positions of 2026 should show the star still moving away from the long orbits.
- Other searches in Gaia DR4 passes should not simply drop passes that Gaia did not use. For stars with a curved path, the rejected ones can be the most useful.
