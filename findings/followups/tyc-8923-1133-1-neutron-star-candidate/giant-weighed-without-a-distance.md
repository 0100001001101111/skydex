---
parent: tyc-8923-1133-1-neutron-star-candidate
id: giant-weighed-without-a-distance
title: "The heavy companion holds up, and the giant weighs the same without a distance"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own fit gives the same orbit and a companion of 1.64 suns. The spacing of the oscillations gives the giant 1.2 to 1.3 suns without its distance. White dwarfs planted in real Gaia data never look this heavy. A white dwarf at the limit would have a very different speed in 2029."
reproduce:
  command: cd findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/run.sh
      label: "Runs every test"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/orbit.py
      label: "Helper: Gaia passes"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/ktic.py
      label: "TIC numbers and K brightness"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/lcq.py
      label: "TESS light curves"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/jf.py
      label: "Joint orbit of positions and speeds"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/jf.txt
      label: "Its output"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/plantwd.py
      label: "White dwarfs planted in real Gaia data"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/plantwd.txt
      label: "Its output"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/seis.py
      label: "Oscillations of the giants"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/seis.txt
      label: "Its output"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/final.py
      label: "Masses, and tests with less data"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/final.txt
      label: "Its output"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/space.py
      label: "Giant mass without a distance"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/space.txt
      label: "Its output"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/drift.py
      label: "Drift of the Gaia speeds"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/drift.txt
      label: "Its output"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/ahead.py
      label: "Speeds to expect"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/ahead.txt
      label: "Its output"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/points_t8923_speed.csv
      label: "Points of the plot"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/points_t8923_best.csv
      label: "Best orbit of the plot"
    - path: findings/followups/tyc-8923-1133-1-neutron-star-candidate/code/giant-weighed-without-a-distance/points_t8923_wd.csv
      label: "White-dwarf orbit of the plot"
  data_inputs: "Gaia DR4 epoch astrometry and visit speeds of 6 giants and 96 neighbour stars; TESS QLP and SPOC from MAST; 2MASS"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Speed along the line of sight (km/s)"
  series:
    - label: "Gaia speeds"
      color: "#3aa0ff"
      style: points
      points:
        - [2014.629, -20.828]
        - [2014.63, -22.137]
        - [2014.63, -21.101]
        - [2014.63, -20.029]
        - [2014.631, -21.431]
        - [2014.631, -20.207]
        - [2014.632, -21.087]
        - [2014.632, -20.605]
        - [2014.632, -19.865]
        - [2014.632, -22.816]
        - [2014.633, -22.103]
        - [2014.634, -19.894]
        - [2014.635, -21.241]
        - [2015.012, -22.605]
        - [2015.543, -19.41]
        - [2015.616, -18.536]
        - [2015.616, -18.552]
        - [2015.719, -18.489]
        - [2016.579, -12.786]
        - [2016.816, -11.13]
        - [2017.161, -8.772]
        - [2017.339, -8.582]
        - [2017.615, -6.371]
        - [2017.947, -5.741]
        - [2018.196, -3.634]
        - [2018.548, -3.464]
        - [2018.65, -2.62]
        - [2018.716, -2.197]
        - [2018.716, -2.555]
        - [2019.143, -2.343]
        - [2019.41, -0.678]
        - [2019.654, -1.004]
        - [2019.746, -1.176]
        - [2020.008, -1.403]
        - [2020.008, -0.393]
    - label: "Best orbit"
      color: "#2ecc71"
      style: line
      points:
        - [2014.4, -19.613]
        - [2014.5, -20.372]
        - [2014.6, -20.983]
        - [2014.7, -21.433]
        - [2014.8, -21.719]
        - [2014.9, -21.843]
        - [2015.0, -21.813]
        - [2015.1, -21.643]
        - [2015.2, -21.35]
        - [2015.3, -20.95]
        - [2015.4, -20.461]
        - [2015.5, -19.902]
        - [2015.6, -19.288]
        - [2015.7, -18.632]
        - [2015.8, -17.948]
        - [2015.9, -17.246]
        - [2016.0, -16.534]
        - [2016.1, -15.82]
        - [2016.2, -15.109]
        - [2016.3, -14.405]
        - [2016.4, -13.712]
        - [2016.5, -13.034]
        - [2016.6, -12.371]
        - [2016.7, -11.725]
        - [2016.8, -11.098]
        - [2016.9, -10.489]
        - [2017.0, -9.9]
        - [2017.1, -9.331]
        - [2017.2, -8.781]
        - [2017.3, -8.25]
        - [2017.4, -7.739]
        - [2017.5, -7.247]
        - [2017.6, -6.774]
        - [2017.7, -6.319]
        - [2017.8, -5.883]
        - [2017.9, -5.464]
        - [2018.0, -5.064]
        - [2018.1, -4.681]
        - [2018.2, -4.315]
        - [2018.3, -3.967]
        - [2018.4, -3.636]
        - [2018.5, -3.321]
        - [2018.6, -3.023]
        - [2018.7, -2.743]
        - [2018.8, -2.479]
        - [2018.9, -2.232]
        - [2019.0, -2.002]
        - [2019.1, -1.79]
        - [2019.2, -1.596]
        - [2019.3, -1.419]
        - [2019.4, -1.261]
        - [2019.5, -1.122]
        - [2019.6, -1.003]
        - [2019.7, -0.904]
        - [2019.8, -0.827]
        - [2019.9, -0.771]
        - [2020.0, -0.739]
        - [2020.1, -0.731]
        - [2020.2, -0.749]
        - [2020.3, -0.794]
        - [2020.4, -0.867]
        - [2020.5, -0.971]
        - [2020.6, -1.108]
        - [2020.7, -1.279]
        - [2020.8, -1.488]
        - [2020.9, -1.736]
        - [2021.0, -2.027]
        - [2021.1, -2.363]
        - [2021.2, -2.747]
        - [2021.3, -3.184]
        - [2021.4, -3.675]
        - [2021.5, -4.225]
        - [2021.6, -4.837]
        - [2021.7, -5.513]
        - [2021.8, -6.256]
        - [2021.9, -7.068]
        - [2022.0, -7.948]
        - [2022.1, -8.895]
        - [2022.2, -9.905]
        - [2022.3, -10.973]
        - [2022.4, -12.088]
        - [2022.5, -13.238]
        - [2022.6, -14.404]
        - [2022.7, -15.565]
        - [2022.8, -16.698]
        - [2022.9, -17.775]
        - [2023.0, -18.769]
        - [2023.1, -19.654]
        - [2023.2, -20.406]
        - [2023.3, -21.009]
        - [2023.4, -21.451]
        - [2023.5, -21.729]
        - [2023.6, -21.845]
        - [2023.7, -21.808]
        - [2023.8, -21.632]
        - [2023.9, -21.332]
        - [2024.0, -20.927]
        - [2024.1, -20.435]
        - [2024.2, -19.873]
        - [2024.3, -19.256]
        - [2024.4, -18.599]
        - [2024.5, -17.914]
        - [2024.6, -17.211]
        - [2024.7, -16.499]
        - [2024.8, -15.784]
        - [2024.9, -15.073]
        - [2025.0, -14.37]
        - [2025.1, -13.678]
        - [2025.2, -13.0]
        - [2025.3, -12.338]
        - [2025.4, -11.693]
        - [2025.5, -11.067]
        - [2025.6, -10.46]
        - [2025.7, -9.871]
        - [2025.8, -9.303]
        - [2025.9, -8.754]
        - [2026.0, -8.224]
        - [2026.1, -7.714]
        - [2026.2, -7.223]
        - [2026.3, -6.751]
        - [2026.4, -6.297]
        - [2026.5, -5.861]
        - [2026.6, -5.444]
        - [2026.7, -5.045]
        - [2026.8, -4.662]
        - [2026.9, -4.298]
        - [2027.0, -3.95]
        - [2027.1, -3.619]
        - [2027.2, -3.306]
        - [2027.3, -3.009]
        - [2027.4, -2.729]
        - [2027.5, -2.466]
        - [2027.6, -2.22]
        - [2027.7, -1.991]
        - [2027.8, -1.78]
        - [2027.9, -1.586]
        - [2028.0, -1.411]
        - [2028.1, -1.254]
        - [2028.2, -1.116]
        - [2028.3, -0.998]
        - [2028.4, -0.9]
        - [2028.5, -0.823]
        - [2028.6, -0.769]
        - [2028.7, -0.738]
        - [2028.8, -0.731]
        - [2028.9, -0.75]
        - [2029.0, -0.797]
        - [2029.1, -0.872]
        - [2029.2, -0.977]
        - [2029.3, -1.116]
        - [2029.4, -1.289]
        - [2029.5, -1.499]
        - [2029.6, -1.75]
        - [2029.7, -2.042]
        - [2029.8, -2.381]
        - [2029.9, -2.768]
        - [2030.0, -3.207]
        - [2030.1, -3.701]
        - [2030.2, -4.254]
        - [2030.3, -4.869]
        - [2030.4, -5.549]
        - [2030.5, -6.295]
        - [2030.6, -7.11]
        - [2030.7, -7.993]
        - [2030.8, -8.944]
        - [2030.9, -9.957]
        - [2031.0, -11.027]
        - [2031.1, -12.145]
        - [2031.2, -13.295]
        - [2031.3, -14.462]
        - [2031.4, -15.623]
        - [2031.5, -16.753]
        - [2031.6, -17.827]
        - [2031.7, -18.816]
        - [2031.8, -19.694]
        - [2031.9, -20.44]
        - [2032.0, -21.035]
        - [2032.1, -21.469]
        - [2032.2, -21.738]
        - [2032.3, -21.846]
        - [2032.4, -21.802]
        - [2032.5, -21.619]
        - [2032.6, -21.314]
        - [2032.7, -20.905]
        - [2032.8, -20.409]
        - [2032.9, -19.843]
        - [2033.0, -19.224]
        - [2033.1, -18.566]
        - [2033.2, -17.879]
        - [2033.3, -17.176]
        - [2033.4, -16.463]
        - [2033.5, -15.749]
        - [2033.6, -15.038]
        - [2033.7, -14.335]
        - [2033.8, -13.644]
        - [2033.9, -12.967]
        - [2034.0, -12.306]
        - [2034.1, -11.662]
        - [2034.2, -11.036]
        - [2034.3, -10.43]
        - [2034.4, -9.843]
        - [2034.5, -9.275]
        - [2034.6, -8.727]
        - [2034.7, -8.198]
        - [2034.8, -7.689]
        - [2034.9, -7.199]
        - [2035.0, -6.728]
        - [2035.1, -6.275]
        - [2035.2, -5.84]
        - [2035.3, -5.424]
        - [2035.4, -5.025]
        - [2035.5, -4.644]
        - [2035.6, -4.28]
        - [2035.7, -3.933]
        - [2035.8, -3.603]
        - [2035.9, -3.291]
    - label: "Best orbit with a 1.38-sun white dwarf"
      color: "#ff9f43"
      style: line
      points:
        - [2014.4, -17.776]
        - [2014.5, -19.13]
        - [2014.6, -20.214]
        - [2014.7, -20.996]
        - [2014.8, -21.476]
        - [2014.9, -21.678]
        - [2015.0, -21.64]
        - [2015.1, -21.407]
        - [2015.2, -21.021]
        - [2015.3, -20.521]
        - [2015.4, -19.942]
        - [2015.5, -19.307]
        - [2015.6, -18.639]
        - [2015.7, -17.953]
        - [2015.8, -17.259]
        - [2015.9, -16.566]
        - [2016.0, -15.881]
        - [2016.1, -15.206]
        - [2016.2, -14.546]
        - [2016.3, -13.902]
        - [2016.4, -13.275]
        - [2016.5, -12.665]
        - [2016.6, -12.073]
        - [2016.7, -11.499]
        - [2016.8, -10.942]
        - [2016.9, -10.402]
        - [2017.0, -9.878]
        - [2017.1, -9.371]
        - [2017.2, -8.879]
        - [2017.3, -8.403]
        - [2017.4, -7.941]
        - [2017.5, -7.493]
        - [2017.6, -7.06]
        - [2017.7, -6.64]
        - [2017.8, -6.233]
        - [2017.9, -5.839]
        - [2018.0, -5.458]
        - [2018.1, -5.09]
        - [2018.2, -4.735]
        - [2018.3, -4.393]
        - [2018.4, -4.063]
        - [2018.5, -3.748]
        - [2018.6, -3.445]
        - [2018.7, -3.157]
        - [2018.8, -2.884]
        - [2018.9, -2.627]
        - [2019.0, -2.386]
        - [2019.1, -2.163]
        - [2019.2, -1.959]
        - [2019.3, -1.777]
        - [2019.4, -1.617]
        - [2019.5, -1.484]
        - [2019.6, -1.379]
        - [2019.7, -1.306]
        - [2019.8, -1.269]
        - [2019.9, -1.273]
        - [2020.0, -1.324]
        - [2020.1, -1.428]
        - [2020.2, -1.594]
        - [2020.3, -1.83]
        - [2020.4, -2.148]
        - [2020.5, -2.559]
        - [2020.6, -3.077]
        - [2020.7, -3.717]
        - [2020.8, -4.494]
        - [2020.9, -5.423]
        - [2021.0, -6.516]
        - [2021.1, -7.778]
        - [2021.2, -9.206]
        - [2021.3, -10.781]
        - [2021.4, -12.466]
        - [2021.5, -14.201]
        - [2021.6, -15.91]
        - [2021.7, -17.504]
        - [2021.8, -18.902]
        - [2021.9, -20.038]
        - [2022.0, -20.876]
        - [2022.1, -21.41]
        - [2022.2, -21.66]
        - [2022.3, -21.663]
        - [2022.4, -21.462]
        - [2022.5, -21.101]
        - [2022.6, -20.619]
        - [2022.7, -20.052]
        - [2022.8, -19.426]
        - [2022.9, -18.763]
        - [2023.0, -18.079]
        - [2023.1, -17.385]
        - [2023.2, -16.692]
        - [2023.3, -16.005]
        - [2023.4, -15.328]
        - [2023.5, -14.665]
        - [2023.6, -14.018]
        - [2023.7, -13.388]
        - [2023.8, -12.775]
        - [2023.9, -12.18]
        - [2024.0, -11.602]
        - [2024.1, -11.042]
        - [2024.2, -10.499]
        - [2024.3, -9.972]
        - [2024.4, -9.462]
        - [2024.5, -8.968]
        - [2024.6, -8.489]
        - [2024.7, -8.024]
        - [2024.8, -7.574]
        - [2024.9, -7.138]
        - [2025.0, -6.715]
        - [2025.1, -6.306]
        - [2025.2, -5.91]
        - [2025.3, -5.527]
        - [2025.4, -5.156]
        - [2025.5, -4.799]
        - [2025.6, -4.454]
        - [2025.7, -4.123]
        - [2025.8, -3.804]
        - [2025.9, -3.499]
        - [2026.0, -3.209]
        - [2026.1, -2.933]
        - [2026.2, -2.672]
        - [2026.3, -2.428]
        - [2026.4, -2.202]
        - [2026.5, -1.995]
        - [2026.6, -1.808]
        - [2026.7, -1.645]
        - [2026.8, -1.506]
        - [2026.9, -1.395]
        - [2027.0, -1.316]
        - [2027.1, -1.272]
        - [2027.2, -1.269]
        - [2027.3, -1.311]
        - [2027.4, -1.405]
        - [2027.5, -1.559]
        - [2027.6, -1.781]
        - [2027.7, -2.083]
        - [2027.8, -2.476]
        - [2027.9, -2.974]
        - [2028.0, -3.591]
        - [2028.1, -4.342]
        - [2028.2, -5.242]
        - [2028.3, -6.304]
        - [2028.4, -7.535]
        - [2028.5, -8.933]
        - [2028.6, -10.484]
        - [2028.7, -12.153]
        - [2028.8, -13.884]
        - [2028.9, -15.604]
        - [2029.0, -17.226]
        - [2029.1, -18.665]
        - [2029.2, -19.852]
        - [2029.3, -20.746]
        - [2029.4, -21.335]
        - [2029.5, -21.635]
        - [2029.6, -21.679]
        - [2029.7, -21.512]
        - [2029.8, -21.176]
        - [2029.9, -20.715]
        - [2030.0, -20.161]
        - [2030.1, -19.544]
        - [2030.2, -18.886]
        - [2030.3, -18.204]
        - [2030.4, -17.512]
        - [2030.5, -16.818]
        - [2030.6, -16.13]
        - [2030.7, -15.451]
        - [2030.8, -14.785]
        - [2030.9, -14.135]
        - [2031.0, -13.502]
        - [2031.1, -12.885]
        - [2031.2, -12.287]
        - [2031.3, -11.706]
        - [2031.4, -11.143]
        - [2031.5, -10.597]
        - [2031.6, -10.067]
        - [2031.7, -9.554]
        - [2031.8, -9.057]
        - [2031.9, -8.575]
        - [2032.0, -8.108]
        - [2032.1, -7.655]
        - [2032.2, -7.216]
        - [2032.3, -6.791]
        - [2032.4, -6.38]
        - [2032.5, -5.981]
        - [2032.6, -5.596]
        - [2032.7, -5.223]
        - [2032.8, -4.863]
        - [2032.9, -4.516]
        - [2033.0, -4.182]
        - [2033.1, -3.861]
        - [2033.2, -3.554]
        - [2033.3, -3.261]
        - [2033.4, -2.982]
        - [2033.5, -2.719]
        - [2033.6, -2.472]
        - [2033.7, -2.242]
        - [2033.8, -2.031]
        - [2033.9, -1.841]
        - [2034.0, -1.673]
        - [2034.1, -1.529]
        - [2034.2, -1.413]
        - [2034.3, -1.328]
        - [2034.4, -1.278]
        - [2034.5, -1.266]
        - [2034.6, -1.299]
        - [2034.7, -1.383]
        - [2034.8, -1.526]
        - [2034.9, -1.735]
        - [2035.0, -2.022]
        - [2035.1, -2.397]
        - [2035.2, -2.875]
        - [2035.3, -3.469]
        - [2035.4, -4.194]
        - [2035.5, -5.066]
        - [2035.6, -6.098]
        - [2035.7, -7.298]
        - [2035.8, -8.666]
        - [2035.9, -10.191]
evidence:
  - label: "Orbit, own code"
    value: "P 8.70 years, e 0.261, K 10.56 km/s (entry 8.80, 0.256, 10.55)"
  - label: "Mass of the giant, with distance"
    value: "1.21 +- 0.08 suns (entry 1.24 +- 0.08)"
  - label: "Mass of the giant, oscillations only"
    value: "1.32 +- 0.12 suns, or 1.19 with the usual correction for rising red giants"
  - label: "Mass of the companion"
    value: "1.64 suns; below 1.38 suns excluded at 3.6 sigma, or 2.2 sigma with twice the error on the giant"
  - label: "White dwarfs planted in 16 quiet Gaia stars"
    value: "0 of 48 look as heavy; largest chi2 gain 1.8, real 34.2"
  - label: "Speed at 2029.0"
    value: "About -1 km/s for the best orbit, -17 km/s for a 1.38-sun white dwarf"
---

The entry says that the red giant TYC 8923-1133-1 has an unseen companion of 1.68 suns. This is more than a white dwarf can have (1.38 suns), so it could be a neutron star. The result depends on the orbit and on the mass of the giant. We tested both.

## Findings

**The orbit is right.** We fitted the public Gaia positions and speeds with our own code:

| | This work | Entry |
|---|---|---|
| Period (years) | 8.70 | 8.80 (+0.63, -0.51) |
| Eccentricity | 0.261 | 0.256 +- 0.030 |
| Swing K (km/s) | 10.56 | 10.55 +- 0.21 |
| Companion, with the entry's giant of 1.24 suns | 1.66 suns | 1.68 +- 0.08 suns |

**The giant weighs the same in two ways.** TESS saw this star in 38 sectors, so its oscillations are very clear.

| Method | Mass of the giant |
|---|---|
| Oscillation frequency, K brightness and distance | 1.21 +- 0.08 suns |
| Oscillation frequency and spacing, without distance | 1.32 +- 0.12 suns |
| The same, with the usual correction for a rising red giant | 1.19 suns |
| Entry | 1.24 +- 0.08 suns |

The frequency is 38.2 +- 0.3 microhertz, and 38.8 +- 0.6 in a second set of light curves. An earlier catalogue (Hon et al. 2021) has 38.6 +- 4.5. The spacing is 4.29 +- 0.03 microhertz. The second method needs no distance and no brightness, so an error in the Gaia distance cannot hide in it.

A white dwarf is allowed at 3 sigma only if the giant is lighter than 1.04 suns. All values are above this.

**The companion is then 1.64 suns.** With all errors, a mass below 1.38 suns is excluded at 3.6 sigma. If the error on the giant is twice as large, it is 2.2 sigma. The entry has 4.2 sigma, and 3.5 to 3.7 for a lighter giant.

**Noise does not make such a signal.** The entry says that its error estimate was not tested for such a short piece of the orbit. We tested it. We took 16 quiet stars near this one, with the same brightness, and used their real Gaia measurements. We added the orbit of a 1.38-sun white dwarf to each and fitted it, three times with new speed errors. None of the 48 cases looked as heavy as the real one. The heaviest was 1.43 suns. The largest chi2 gain over 1.38 suns was 1.8. The real gain is 34.2. So the error estimate is good.

**When to look.** A white dwarf of 1.38 suns needs a shorter orbit, 7.3 years. In 2027 and early 2028 the two orbits give almost the same speed, so a measurement then does not help much. In 2029 and 2030 they are 16 to 17 km/s apart:

| Date | Best orbit | White dwarf of 1.38 suns |
|---|---|---|
| 2027.5 | -2.5 km/s | -1.6 km/s |
| 2028.0 | -1.4 km/s | -3.6 km/s |
| 2029.0 | -0.8 km/s | -17.2 km/s |
| 2030.0 | -3.2 km/s | -20.2 km/s |

## How we did it

- We fitted 57 Gaia passes and 35 speeds together. The companion gives no light in this model.
- For the oscillations we removed slow changes from each TESS sector, averaged the 38 spectra and fitted a bell shape on a smooth background.
- The spacing is the step at which the spectrum repeats itself.

## Controls

- **Spacing.** Odd and even sectors give 4.36 and 4.26. In 1,000 spectra without any pattern, none repeated itself as strongly (0.58 at most, 0.59 in the real one). This is only just above the strongest random case. But the value is also the one expected for this frequency (4.3).
- **Drift of the Gaia speeds.** In nine quiet neighbour stars we found no drift (mean 0.01 km/s per year). Adding a drift of 0.1 km/s per year changes the companion by 0.06 suns.
- **Five sister entries** gave the same orbits and masses in our code. The table is in our follow-up to TYC 3236-180-1.

## Limits

- **The end of the data matters, as the entry says.** Without the last 20% of the passes the best mass is 1.55 suns and the lightest (3 sigma) is 1.38. Without the last 20% of the time in both data sets it is 1.31.
- The correction of the spacing depends on whether the giant is still rising or already burns helium. We did not decide this.
- This is a check of the same Gaia measurements, not new data.
- A close pair of small stars, or of white dwarfs, is still possible.

## Next steps

- Measure the speed several times from late 2028 to 2030, to 1 km/s.
- Take one spectrum with high resolution and look for a second set of lines from a close pair.
