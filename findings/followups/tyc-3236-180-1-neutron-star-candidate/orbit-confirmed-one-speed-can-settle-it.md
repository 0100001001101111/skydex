---
parent: tyc-3236-180-1-neutron-star-candidate
id: orbit-confirmed-one-speed-can-settle-it
title: "The heavy companion holds up, and one new speed could settle it"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own fit gives the same orbit and a companion of 1.76 suns. White dwarfs planted in real Gaia data never look this heavy. A white dwarf at the limit would need a 9.5-year orbit, and a single speed measured now would differ by about 13 km/s. A close pair is still possible."
reproduce:
  command: cd findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/run.sh
      label: "Runs every test"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/orbit.py
      label: "Helper: Gaia passes"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/ktic.py
      label: "TIC numbers and K brightness"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/lcq.py
      label: "TESS light curves"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/nbq.py
      label: "Quiet neighbour stars"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/jf.py
      label: "Joint orbit of positions and speeds"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/jf.txt
      label: "Its output"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/plantwd.py
      label: "White dwarfs planted in real Gaia data"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/plantwd.txt
      label: "Its output"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/seis.py
      label: "Oscillations of the giants"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/seis.txt
      label: "Its output"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/final.py
      label: "Masses, and tests with less data"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/final.txt
      label: "Its output"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/space.py
      label: "Giant mass without a distance"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/space.txt
      label: "Its output"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/drift.py
      label: "Drift of the Gaia speeds"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/drift.txt
      label: "Its output"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/ahead.py
      label: "Speeds to expect"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/ahead.txt
      label: "Its output"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/points_t3236_speed.csv
      label: "Points of the plot"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/points_t3236_best.csv
      label: "Best orbit of the plot"
    - path: findings/followups/tyc-3236-180-1-neutron-star-candidate/code/orbit-confirmed-one-speed-can-settle-it/points_t3236_wd.csv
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
        - [2014.642, 22.005]
        - [2014.861, 20.585]
        - [2014.889, 21.244]
        - [2014.89, 21.013]
        - [2015.079, 20.216]
        - [2015.141, 21.846]
        - [2015.565, 19.281]
        - [2015.885, 18.574]
        - [2016.121, 17.528]
        - [2016.122, 16.798]
        - [2016.169, 17.62]
        - [2016.169, 17.043]
        - [2016.349, 16.59]
        - [2016.502, 16.035]
        - [2016.912, 13.112]
        - [2016.964, 12.75]
        - [2017.052, 12.745]
        - [2017.177, 12.276]
        - [2017.177, 12.082]
        - [2017.178, 12.16]
        - [2017.178, 12.039]
        - [2017.179, 12.135]
        - [2017.179, 12.082]
        - [2017.179, 12.326]
        - [2017.179, 10.798]
        - [2017.18, 10.871]
        - [2017.18, 11.328]
        - [2017.181, 11.944]
        - [2017.181, 11.84]
        - [2017.181, 12.205]
        - [2017.181, 11.503]
        - [2017.182, 10.8]
        - [2017.182, 11.648]
        - [2017.183, 12.67]
        - [2017.183, 12.012]
        - [2017.183, 11.707]
        - [2017.184, 10.82]
        - [2017.184, 10.952]
        - [2017.184, 12.293]
        - [2017.185, 11.262]
        - [2017.185, 11.782]
        - [2017.185, 12.278]
        - [2017.186, 12.197]
        - [2017.186, 10.405]
        - [2017.186, 11.166]
        - [2017.187, 10.955]
        - [2017.187, 11.275]
        - [2017.188, 11.225]
        - [2017.378, 10.584]
        - [2017.442, 9.35]
        - [2017.442, 10.222]
        - [2017.533, 8.854]
        - [2017.939, 6.055]
        - [2018.001, 5.667]
        - [2018.408, 3.358]
        - [2018.563, 2.202]
        - [2018.685, 2.541]
        - [2018.696, 1.424]
        - [2018.697, 2.833]
        - [2018.697, 2.424]
        - [2018.697, 3.075]
        - [2018.84, 2.581]
        - [2018.84, 1.59]
        - [2018.84, 2.189]
        - [2018.849, 2.586]
        - [2018.849, 3.128]
        - [2018.85, 2.673]
        - [2018.966, 2.96]
        - [2019.039, 2.402]
        - [2019.44, 2.863]
        - [2019.621, 3.521]
        - [2019.946, 4.563]
    - label: "Best orbit"
      color: "#2ecc71"
      style: line
      points:
        - [2014.4, 21.281]
        - [2014.5, 21.192]
        - [2014.6, 21.092]
        - [2014.7, 20.979]
        - [2014.8, 20.853]
        - [2014.9, 20.713]
        - [2015.0, 20.558]
        - [2015.1, 20.388]
        - [2015.2, 20.201]
        - [2015.3, 19.997]
        - [2015.4, 19.775]
        - [2015.5, 19.533]
        - [2015.6, 19.271]
        - [2015.7, 18.989]
        - [2015.8, 18.683]
        - [2015.9, 18.354]
        - [2016.0, 18.001]
        - [2016.1, 17.622]
        - [2016.2, 17.216]
        - [2016.3, 16.781]
        - [2016.4, 16.318]
        - [2016.5, 15.826]
        - [2016.6, 15.303]
        - [2016.7, 14.75]
        - [2016.8, 14.166]
        - [2016.9, 13.552]
        - [2017.0, 12.909]
        - [2017.1, 12.239]
        - [2017.2, 11.544]
        - [2017.3, 10.828]
        - [2017.4, 10.095]
        - [2017.5, 9.35]
        - [2017.6, 8.6]
        - [2017.7, 7.853]
        - [2017.8, 7.116]
        - [2017.9, 6.4]
        - [2018.0, 5.714]
        - [2018.1, 5.067]
        - [2018.2, 4.471]
        - [2018.3, 3.933]
        - [2018.4, 3.462]
        - [2018.5, 3.063]
        - [2018.6, 2.742]
        - [2018.7, 2.502]
        - [2018.8, 2.341]
        - [2018.9, 2.26]
        - [2019.0, 2.255]
        - [2019.1, 2.322]
        - [2019.2, 2.454]
        - [2019.3, 2.647]
        - [2019.4, 2.892]
        - [2019.5, 3.184]
        - [2019.6, 3.515]
        - [2019.7, 3.879]
        - [2019.8, 4.27]
        - [2019.9, 4.682]
        - [2020.0, 5.111]
        - [2020.1, 5.552]
        - [2020.2, 6.002]
        - [2020.3, 6.456]
        - [2020.4, 6.913]
        - [2020.5, 7.37]
        - [2020.6, 7.824]
        - [2020.7, 8.274]
        - [2020.8, 8.72]
        - [2020.9, 9.159]
        - [2021.0, 9.59]
        - [2021.1, 10.014]
        - [2021.2, 10.43]
        - [2021.3, 10.836]
        - [2021.4, 11.234]
        - [2021.5, 11.622]
        - [2021.6, 12.001]
        - [2021.7, 12.371]
        - [2021.8, 12.731]
        - [2021.9, 13.082]
        - [2022.0, 13.424]
        - [2022.1, 13.757]
        - [2022.2, 14.081]
        - [2022.3, 14.396]
        - [2022.4, 14.703]
        - [2022.5, 15.001]
        - [2022.6, 15.291]
        - [2022.7, 15.572]
        - [2022.8, 15.846]
        - [2022.9, 16.112]
        - [2023.0, 16.371]
        - [2023.1, 16.622]
        - [2023.2, 16.866]
        - [2023.3, 17.103]
        - [2023.4, 17.333]
        - [2023.5, 17.556]
        - [2023.6, 17.772]
        - [2023.7, 17.982]
        - [2023.8, 18.186]
        - [2023.9, 18.383]
        - [2024.0, 18.574]
        - [2024.1, 18.759]
        - [2024.2, 18.938]
        - [2024.3, 19.112]
        - [2024.4, 19.279]
        - [2024.5, 19.441]
        - [2024.6, 19.597]
        - [2024.7, 19.747]
        - [2024.8, 19.892]
        - [2024.9, 20.031]
        - [2025.0, 20.164]
        - [2025.1, 20.292]
        - [2025.2, 20.415]
        - [2025.3, 20.531]
        - [2025.4, 20.643]
        - [2025.5, 20.748]
        - [2025.6, 20.849]
        - [2025.7, 20.943]
        - [2025.8, 21.032]
        - [2025.9, 21.115]
        - [2026.0, 21.192]
        - [2026.1, 21.263]
        - [2026.2, 21.328]
        - [2026.3, 21.387]
        - [2026.4, 21.439]
        - [2026.5, 21.485]
        - [2026.6, 21.525]
        - [2026.7, 21.557]
        - [2026.8, 21.583]
        - [2026.9, 21.602]
        - [2027.0, 21.613]
        - [2027.1, 21.616]
        - [2027.2, 21.611]
        - [2027.3, 21.599]
        - [2027.4, 21.577]
        - [2027.5, 21.547]
        - [2027.6, 21.507]
        - [2027.7, 21.458]
        - [2027.8, 21.398]
        - [2027.9, 21.328]
        - [2028.0, 21.246]
        - [2028.1, 21.153]
        - [2028.2, 21.048]
        - [2028.3, 20.93]
        - [2028.4, 20.798]
        - [2028.5, 20.652]
        - [2028.6, 20.491]
        - [2028.7, 20.314]
        - [2028.8, 20.121]
        - [2028.9, 19.909]
        - [2029.0, 19.679]
        - [2029.1, 19.43]
        - [2029.2, 19.16]
        - [2029.3, 18.868]
        - [2029.4, 18.553]
        - [2029.5, 18.215]
        - [2029.6, 17.851]
        - [2029.7, 17.461]
        - [2029.8, 17.044]
        - [2029.9, 16.598]
        - [2030.0, 16.123]
        - [2030.1, 15.618]
        - [2030.2, 15.083]
        - [2030.3, 14.518]
        - [2030.4, 13.921]
        - [2030.5, 13.296]
        - [2030.6, 12.642]
        - [2030.7, 11.961]
        - [2030.8, 11.257]
        - [2030.9, 10.534]
        - [2031.0, 9.795]
        - [2031.1, 9.047]
        - [2031.2, 8.297]
        - [2031.3, 7.553]
        - [2031.4, 6.824]
        - [2031.5, 6.119]
        - [2031.6, 5.447]
        - [2031.7, 4.82]
        - [2031.8, 4.246]
        - [2031.9, 3.734]
        - [2032.0, 3.292]
        - [2032.1, 2.924]
        - [2032.2, 2.636]
        - [2032.3, 2.427]
        - [2032.4, 2.299]
        - [2032.5, 2.249]
        - [2032.6, 2.274]
        - [2032.7, 2.368]
        - [2032.8, 2.525]
        - [2032.9, 2.74]
        - [2033.0, 3.005]
        - [2033.1, 3.313]
        - [2033.2, 3.658]
        - [2033.3, 4.034]
        - [2033.4, 4.434]
        - [2033.5, 4.854]
        - [2033.6, 5.288]
        - [2033.7, 5.733]
        - [2033.8, 6.185]
        - [2033.9, 6.641]
        - [2034.0, 7.098]
        - [2034.1, 7.553]
        - [2034.2, 8.006]
        - [2034.3, 8.455]
        - [2034.4, 8.898]
        - [2034.5, 9.334]
        - [2034.6, 9.762]
        - [2034.7, 10.183]
        - [2034.8, 10.595]
        - [2034.9, 10.998]
        - [2035.0, 11.392]
        - [2035.1, 11.776]
        - [2035.2, 12.152]
        - [2035.3, 12.518]
        - [2035.4, 12.874]
        - [2035.5, 13.222]
        - [2035.6, 13.56]
        - [2035.7, 13.889]
        - [2035.8, 14.209]
        - [2035.9, 14.521]
    - label: "Best orbit with a 1.38-sun white dwarf"
      color: "#ff9f43"
      style: line
      points:
        - [2014.4, 20.589]
        - [2014.5, 20.576]
        - [2014.6, 20.543]
        - [2014.7, 20.49]
        - [2014.8, 20.417]
        - [2014.9, 20.322]
        - [2015.0, 20.206]
        - [2015.1, 20.068]
        - [2015.2, 19.907]
        - [2015.3, 19.724]
        - [2015.4, 19.517]
        - [2015.5, 19.287]
        - [2015.6, 19.032]
        - [2015.7, 18.752]
        - [2015.8, 18.446]
        - [2015.9, 18.114]
        - [2016.0, 17.756]
        - [2016.1, 17.37]
        - [2016.2, 16.957]
        - [2016.3, 16.516]
        - [2016.4, 16.047]
        - [2016.5, 15.55]
        - [2016.6, 15.026]
        - [2016.7, 14.474]
        - [2016.8, 13.895]
        - [2016.9, 13.291]
        - [2017.0, 12.663]
        - [2017.1, 12.013]
        - [2017.2, 11.344]
        - [2017.3, 10.659]
        - [2017.4, 9.961]
        - [2017.5, 9.257]
        - [2017.6, 8.551]
        - [2017.7, 7.851]
        - [2017.8, 7.161]
        - [2017.9, 6.492]
        - [2018.0, 5.851]
        - [2018.1, 5.247]
        - [2018.2, 4.689]
        - [2018.3, 4.185]
        - [2018.4, 3.744]
        - [2018.5, 3.373]
        - [2018.6, 3.079]
        - [2018.7, 2.865]
        - [2018.8, 2.736]
        - [2018.9, 2.692]
        - [2019.0, 2.733]
        - [2019.1, 2.857]
        - [2019.2, 3.06]
        - [2019.3, 3.336]
        - [2019.4, 3.68]
        - [2019.5, 4.083]
        - [2019.6, 4.54]
        - [2019.7, 5.04]
        - [2019.8, 5.578]
        - [2019.9, 6.146]
        - [2020.0, 6.737]
        - [2020.1, 7.343]
        - [2020.2, 7.96]
        - [2020.3, 8.583]
        - [2020.4, 9.205]
        - [2020.5, 9.825]
        - [2020.6, 10.437]
        - [2020.7, 11.04]
        - [2020.8, 11.63]
        - [2020.9, 12.207]
        - [2021.0, 12.767]
        - [2021.1, 13.311]
        - [2021.2, 13.836]
        - [2021.3, 14.343]
        - [2021.4, 14.83]
        - [2021.5, 15.297]
        - [2021.6, 15.745]
        - [2021.7, 16.172]
        - [2021.8, 16.578]
        - [2021.9, 16.965]
        - [2022.0, 17.331]
        - [2022.1, 17.677]
        - [2022.2, 18.003]
        - [2022.3, 18.309]
        - [2022.4, 18.596]
        - [2022.5, 18.863]
        - [2022.6, 19.11]
        - [2022.7, 19.338]
        - [2022.8, 19.547]
        - [2022.9, 19.736]
        - [2023.0, 19.907]
        - [2023.1, 20.059]
        - [2023.2, 20.192]
        - [2023.3, 20.305]
        - [2023.4, 20.4]
        - [2023.5, 20.476]
        - [2023.6, 20.532]
        - [2023.7, 20.57]
        - [2023.8, 20.587]
        - [2023.9, 20.585]
        - [2024.0, 20.564]
        - [2024.1, 20.522]
        - [2024.2, 20.459]
        - [2024.3, 20.376]
        - [2024.4, 20.271]
        - [2024.5, 20.145]
        - [2024.6, 19.997]
        - [2024.7, 19.826]
        - [2024.8, 19.632]
        - [2024.9, 19.414]
        - [2025.0, 19.172]
        - [2025.1, 18.906]
        - [2025.2, 18.614]
        - [2025.3, 18.297]
        - [2025.4, 17.953]
        - [2025.5, 17.582]
        - [2025.6, 17.184]
        - [2025.7, 16.758]
        - [2025.8, 16.304]
        - [2025.9, 15.822]
        - [2026.0, 15.313]
        - [2026.1, 14.775]
        - [2026.2, 14.211]
        - [2026.3, 13.62]
        - [2026.4, 13.005]
        - [2026.5, 12.366]
        - [2026.6, 11.707]
        - [2026.7, 11.03]
        - [2026.8, 10.339]
        - [2026.9, 9.638]
        - [2027.0, 8.932]
        - [2027.1, 8.228]
        - [2027.2, 7.532]
        - [2027.3, 6.851]
        - [2027.4, 6.193]
        - [2027.5, 5.568]
        - [2027.6, 4.984]
        - [2027.7, 4.45]
        - [2027.8, 3.974]
        - [2027.9, 3.564]
        - [2028.0, 3.228]
        - [2028.1, 2.97]
        - [2028.2, 2.795]
        - [2028.3, 2.705]
        - [2028.4, 2.701]
        - [2028.5, 2.78]
        - [2028.6, 2.941]
        - [2028.7, 3.178]
        - [2028.8, 3.486]
        - [2028.9, 3.858]
        - [2029.0, 4.287]
        - [2029.1, 4.765]
        - [2029.2, 5.284]
        - [2029.3, 5.836]
        - [2029.4, 6.415]
        - [2029.5, 7.014]
        - [2029.6, 7.626]
        - [2029.7, 8.246]
        - [2029.8, 8.869]
        - [2029.9, 9.491]
        - [2030.0, 10.107]
        - [2030.1, 10.716]
        - [2030.2, 11.313]
        - [2030.3, 11.897]
        - [2030.4, 12.467]
        - [2030.5, 13.019]
        - [2030.6, 13.555]
        - [2030.7, 14.072]
        - [2030.8, 14.569]
        - [2030.9, 15.047]
        - [2031.0, 15.506]
        - [2031.1, 15.944]
        - [2031.2, 16.361]
        - [2031.3, 16.759]
        - [2031.4, 17.136]
        - [2031.5, 17.493]
        - [2031.6, 17.83]
        - [2031.7, 18.146]
        - [2031.8, 18.443]
        - [2031.9, 18.721]
        - [2032.0, 18.979]
        - [2032.1, 19.217]
        - [2032.2, 19.436]
        - [2032.3, 19.636]
        - [2032.4, 19.817]
        - [2032.5, 19.979]
        - [2032.6, 20.122]
        - [2032.7, 20.246]
        - [2032.8, 20.351]
        - [2032.9, 20.437]
        - [2033.0, 20.504]
        - [2033.1, 20.552]
        - [2033.2, 20.58]
        - [2033.3, 20.589]
        - [2033.4, 20.578]
        - [2033.5, 20.547]
        - [2033.6, 20.495]
        - [2033.7, 20.423]
        - [2033.8, 20.33]
        - [2033.9, 20.216]
        - [2034.0, 20.08]
        - [2034.1, 19.921]
        - [2034.2, 19.739]
        - [2034.3, 19.535]
        - [2034.4, 19.306]
        - [2034.5, 19.053]
        - [2034.6, 18.775]
        - [2034.7, 18.471]
        - [2034.8, 18.142]
        - [2034.9, 17.785]
        - [2035.0, 17.402]
        - [2035.1, 16.991]
        - [2035.2, 16.553]
        - [2035.3, 16.086]
        - [2035.4, 15.591]
        - [2035.5, 15.069]
        - [2035.6, 14.519]
        - [2035.7, 13.942]
        - [2035.8, 13.34]
        - [2035.9, 12.714]
evidence:
  - label: "Orbit, own code"
    value: "P 13.6 years, e 0.31, tilt 64.8 deg, K 9.68 km/s (entry 13.5, 0.31, 64.8, 9.65)"
  - label: "Mass of the giant"
    value: "1.42 +- 0.10 suns (entry 1.47 +- 0.11)"
  - label: "Mass of the companion"
    value: "1.76 suns; below 1.38 suns excluded at 5.0 sigma, or 2.7 sigma with twice the error on the giant"
  - label: "White dwarfs planted in 16 quiet Gaia stars"
    value: "0 of 48 look as heavy; largest chi2 gain 7.4, real 77.6"
  - label: "Weak point"
    value: "Without the last 10% of the time span, 1.24 suns is allowed"
  - label: "Speed at 2027.0"
    value: "About 21.5 km/s for the best orbit, 8.9 km/s for a 1.38-sun white dwarf"
---

The entry says that the red giant TYC 3236-180-1 has an unseen companion of 1.78 suns. This is more than a white dwarf can have (1.38 suns), so it could be a neutron star. We fitted the same public Gaia data again with our own code, and tested how often noise could fool us.

## Findings

**The orbit is right.**

| | This work | Entry |
|---|---|---|
| Period (years) | 13.6 | 13.5 +- 1.3 |
| Eccentricity | 0.31 | 0.31 +- 0.04 |
| Tilt (degrees) | 64.8 | 64.8 +- 0.8 |
| Swing K (km/s) | 9.68 | 9.65 +- 0.14 |
| Companion, with the entry's giant of 1.47 suns | 1.79 suns | 1.78 +- 0.08 suns |

**The giant is heavy enough.** We found its oscillations in four TESS sectors, at 40.8 +- 1.7 microhertz. An earlier catalogue (Hon et al. 2021) has 40.9 +- 3.0. With the K brightness and the distance this gives 1.42 +- 0.10 suns. The entry has 1.47 +- 0.11.

**The companion is then 1.76 suns.** With all errors, a mass below 1.38 suns is excluded at 5.0 sigma. If the error on the giant is twice as large, it is 2.7 sigma. The entry has 5.1 and 2.8. The giant would have to be lighter than about 1.04 suns to allow a white dwarf at 3 sigma.

**Noise does not make such a signal.** We took 16 quiet stars near this one, with the same brightness, and used their real Gaia measurements. We added the orbit of a 1.38-sun white dwarf to each and fitted it, three times with new speed errors. None of the 48 cases looked as heavy as the real one. The heaviest was 1.51 suns. The largest chi2 gain over 1.38 suns was 7.4. The real gain is 77.6.

**One new speed could settle it.** A white dwarf of 1.38 suns can only fit the data if the orbit is shorter, 9.5 years. The two orbits agree until 2020, when the Gaia DR4 data end, and then move apart:

| Date | Best orbit | White dwarf of 1.38 suns |
|---|---|---|
| 2027.0 | 21 to 22 km/s | 9 km/s |
| 2028.0 | 20 to 22 km/s | 3 km/s |
| 2029.0 | 17 to 21 km/s | 4 km/s |

This difference is so large that a small telescope with a simple spectrograph can measure it.

**The same test on five sister entries.** The same author has published five similar candidates. Our code gives the same companion masses:

| Star | This work (suns) | Entry (suns) | chi2 gain over 1.38 suns, real | Largest gain, planted |
|---|---|---|---|---|
| TYC 3236-180-1 | 1.79 | 1.78 | 77.6 | 7.4 |
| TYC 8923-1133-1 | 1.66 | 1.68 | 34.2 | 1.8 |
| BD+48 95 | 1.54 | 1.59 | 38.3 | 5.2 |
| TYC 1068-2128-1 | 1.72 | 1.79 | 55.9 | 5.3 |
| TYC 1179-1576-1 | 1.39 | 1.45 | 0.2 | 3.0 |
| TYC 8694-2085-1 | 1.80 | not given for this giant | 309.3 | 4.9 |

Here the giants have the masses from the entries, without their errors. TYC 1179-1576-1 is a white dwarf as easily as a neutron star. Its entry also says that a white dwarf is possible.

## How we did it

- We fitted the Gaia positions and speeds together. The companion gives no light in this model. Position, motion, parallax and mean speed are free.
- We used 124 passes and 72 speeds. A few passes were dropped by our own quality cuts.
- Extra noise is added until the fit has a normal chi2 (0.024 mas and 0.15 km/s).
- The giant's mass comes from its oscillation frequency and its radius. The radius comes from the K brightness, so dust matters little.

## Controls

- **Drift of the Gaia speeds.** In nine quiet neighbour stars we found no drift (mean -0.01 km/s per year). Adding a drift of 0.1 km/s per year to the real data changes the companion by 0.06 to 0.07 suns.
- **Light of the companion.** The light moves 1.00 times as far as the giant (0.88 to 1.12). So the companion gives less than about 7% of the light.
- **Less data.** Without the last 10% of the sky positions, the lightest companion (3 sigma) is 1.61 suns. Without the first 10% it is 1.51.

## Limits

- **The end of the data matters.** Without the last 10% of the time in both data sets, the best mass is 1.67 suns, but 1.24 suns is allowed. Without the last 20% it is 1.29. The Gaia data cover less than 40% of the orbit.
- This is a check of the same Gaia measurements, not new data. We found no older speeds of this star in the large surveys we searched.
- A close pair of small stars, or of white dwarfs, is still possible. Our tests cannot exclude it.
- The speeds in the table are for a giant of 1.42 suns. The ranges are 1 sigma.

## Next steps

- Measure one speed of this star soon, to 1 km/s. A value near 21 km/s rules out the 1.38-sun white dwarf. A value near 9 km/s means that the claim is wrong.
- Take that spectrum with high resolution and look for a second set of lines from a close pair.
