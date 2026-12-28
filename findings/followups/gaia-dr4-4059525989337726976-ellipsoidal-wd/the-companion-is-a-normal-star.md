---
parent: gaia-dr4-4059525989337726976-ellipsoidal-wd
id: the-companion-is-a-normal-star
title: "The white-dwarf candidate is a normal star: it shines and gets eclipsed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The orbit and the mass of this entry are right. But the light dips when the companion goes behind the giant, in Gaia and TESS. So it shines. A normal star of about 1.1 to 1.5 suns fits much better than a white dwarf, which would give almost no light."
reproduce:
  command: cd findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star && bash fetch.sh && bash run_wd.sh
  files:
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/ep.py
      label: "Gaia brightness of each visit"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/orbit.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/lcget.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/ktic.py
      label: "TIC numbers and K brightness"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/ztf.sh
      label: "ZTF light curves"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/candidates_summary.csv
      label: "Periods and speeds to compare with"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/rvtest.py
      label: "Orbits from the speeds alone"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/rvtest.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/setup.py
      label: "Joins speeds and double wave"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/setup.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/mk.py
      label: "K brightness and temperatures"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/fold.py
      label: "Folds Gaia brightness on the orbit"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/dip.py
      label: "Dip search without a star model"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/model.py
      label: "Two-star light-curve model"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/model_np.py
      label: "Plain version of the model"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/lcfit.py
      label: "Helper for the fits"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/extra.py
      label: "Adds ZTF and TESS"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/con.py
      label: "Model with both stars"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/cmp.py
      label: "Compact object against normal star"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/plant.py
      label: "Planted compact objects and stars"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/run_wd.sh
      label: "Runs every fit"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/dip_wd.txt
      label: "Output of the dip search"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/compare_wd.txt
      label: "Output of the comparison"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/plant_wd.txt
      label: "Output of the planted tests"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/masses_wd.txt
      label: "Masses and errors"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/colour.py
      label: "Colour ratio of the double wave"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/colour.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/points.py
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/points_gaia.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/points_tess.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/points_ms.csv
      label: "Star model of the plot"
    - path: findings/followups/gaia-dr4-4059525989337726976-ellipsoidal-wd/code/the-companion-is-a-normal-star/points_compact.csv
      label: "Compact model of the plot"
  data_inputs: "Gaia DR4 visit speeds and brightness; TESS QLP from MAST; 2MASS from the TESS input catalog"
plot:
  mode: scatter
  x_label: "Orbit phase (0 = giant in front, companion hidden)"
  y_label: "Brightness change (mag, larger is fainter)"
  series:
    - label: "TESS, 3-hour means"
      color: "#9aa7b5"
      style: points
      points:
        - [-0.2444, -0.0226]
        - [-0.2396, -0.0027]
        - [-0.2395, 0.0072]
        - [-0.2324, -0.0096]
        - [-0.2275, 0.0083]
        - [-0.2271, 0.0006]
        - [-0.2205, -0.0104]
        - [-0.2156, 0.0054]
        - [-0.2155, 0.0132]
        - [-0.2085, 0.0003]
        - [-0.2036, 0.0157]
        - [-0.2032, 0.0092]
        - [-0.1965, 0.0007]
        - [-0.1916, 0.0264]
        - [-0.1914, 0.0207]
        - [-0.1846, 0.0145]
        - [-0.179, 0.0256]
        - [-0.1726, 0.0175]
        - [-0.1676, 0.0337]
        - [-0.1606, 0.033]
        - [-0.1559, 0.0406]
        - [-0.1487, 0.0341]
        - [-0.1435, 0.05]
        - [-0.1367, 0.0485]
        - [-0.1313, 0.0611]
        - [-0.1247, 0.0487]
        - [-0.1203, 0.067]
        - [-0.1128, 0.0638]
        - [-0.1082, 0.0713]
        - [-0.1008, 0.0635]
        - [-0.0957, 0.077]
        - [-0.0889, 0.0743]
        - [-0.0842, 0.0762]
        - [-0.0769, 0.0818]
        - [-0.0719, 0.0836]
        - [-0.0649, 0.0905]
        - [-0.0603, 0.0838]
        - [-0.053, 0.0985]
        - [-0.0477, 0.087]
        - [-0.041, 0.1109]
        - [-0.0361, 0.1126]
        - [-0.029, 0.1418]
        - [-0.0171, 0.1426]
        - [-0.0051, 0.1482]
        - [0.0069, 0.1465]
        - [0.0188, 0.1495]
        - [0.0302, 0.1196]
        - [0.0308, 0.1497]
        - [0.0475, 0.1131]
        - [0.0506, 0.1196]
        - [0.0562, 0.1211]
        - [0.0595, 0.0818]
        - [0.0619, 0.0909]
        - [0.0667, 0.0967]
        - [0.0715, 0.0771]
        - [0.0738, 0.0875]
        - [0.0786, 0.0954]
        - [0.0834, 0.0738]
        - [0.0858, 0.0826]
        - [0.0906, 0.0871]
        - [0.0954, 0.071]
        - [0.0977, 0.0797]
        - [0.1026, 0.0876]
        - [0.1074, 0.0653]
        - [0.1075, 0.0615]
        - [0.1097, 0.0702]
        - [0.1145, 0.0762]
        - [0.1186, 0.0561]
        - [0.1193, 0.0623]
        - [0.1217, 0.062]
        - [0.1265, 0.0658]
        - [0.1311, 0.0555]
        - [0.1313, 0.0544]
        - [0.1336, 0.0577]
        - [0.1384, 0.0506]
        - [0.1432, 0.0496]
        - [0.1432, 0.0459]
        - [0.1456, 0.0503]
        - [0.1504, 0.0505]
        - [0.1552, 0.0383]
        - [0.1555, 0.0387]
        - [0.1576, 0.0411]
        - [0.1624, 0.0378]
        - [0.1667, 0.0413]
        - [0.1672, 0.0278]
        - [0.1695, 0.0293]
        - [0.1743, 0.0276]
        - [0.1791, 0.025]
        - [0.1793, 0.0316]
        - [0.1815, 0.0255]
        - [0.1863, 0.02]
        - [0.191, 0.0254]
        - [0.1911, 0.0157]
        - [0.1934, 0.0157]
        - [0.1983, 0.0139]
        - [0.2031, 0.0144]
        - [0.2032, 0.0171]
        - [0.2054, 0.0135]
        - [0.2102, 0.01]
        - [0.2148, 0.0174]
        - [0.215, 0.0052]
        - [0.2173, 0.0047]
        - [0.2222, 0.0063]
        - [0.227, 0.0089]
        - [0.2271, 0.0114]
        - [0.2292, 0.0031]
        - [0.2342, -0.0022]
        - [0.2389, 0.0003]
        - [0.2391, 0.0102]
        - [0.2412, -0.0041]
        - [0.2461, 0.0037]
        - [0.2508, 0.0172]
        - [0.2509, 0.0005]
        - [0.2532, -0.003]
        - [0.2629, 0.0084]
        - [0.2629, -0.0013]
        - [0.2651, -0.0068]
        - [0.2748, 0.016]
        - [0.2748, 0.0048]
        - [0.2771, 0.0009]
        - [0.2868, 0.0127]
        - [0.2868, 0.0058]
        - [0.289, 0.0013]
        - [0.2988, 0.0118]
        - [0.301, 0.0116]
        - [0.3052, 0.0175]
        - [0.3107, 0.0171]
        - [0.313, 0.0088]
        - [0.3169, 0.0198]
        - [0.3214, 0.0217]
        - [0.3249, 0.0248]
        - [0.3286, 0.0169]
        - [0.3368, 0.0319]
        - [0.3406, 0.0309]
        - [0.3407, 0.0307]
        - [0.3488, 0.0426]
        - [0.3524, 0.0352]
        - [0.3526, 0.0341]
        - [0.3609, 0.0524]
        - [0.3646, 0.045]
        - [0.3651, 0.0454]
        - [0.3729, 0.0657]
        - [0.3763, 0.051]
        - [0.3765, 0.0546]
        - [0.3785, 0.0699]
        - [0.3885, 0.0693]
        - [0.3897, 0.0633]
        - [0.4004, 0.0818]
        - [0.4016, 0.0723]
        - [0.4124, 0.092]
        - [0.4136, 0.0777]
        - [0.4185, 0.0894]
        - [0.4244, 0.1049]
        - [0.4256, 0.0927]
        - [0.4256, 0.1059]
        - [0.4302, 0.0985]
        - [0.4363, 0.1075]
        - [0.4374, 0.1115]
        - [0.4375, 0.0979]
        - [0.4425, 0.1096]
        - [0.4483, 0.1199]
        - [0.4495, 0.1114]
        - [0.4496, 0.1176]
        - [0.4544, 0.1171]
        - [0.4603, 0.1244]
        - [0.4615, 0.1194]
        - [0.4615, 0.1302]
        - [0.4662, 0.1272]
        - [0.4722, 0.1365]
        - [0.4734, 0.1307]
        - [0.4735, 0.1284]
        - [0.4785, 0.1321]
        - [0.4842, 0.1376]
        - [0.4854, 0.1294]
        - [0.4854, 0.1317]
        - [0.4901, 0.1338]
        - [0.4961, 0.1396]
        - [0.4973, 0.1317]
        - [0.4974, 0.1363]
        - [0.5023, 0.135]
        - [0.5081, 0.1319]
        - [0.5093, 0.1323]
        - [0.5094, 0.1303]
        - [0.5149, 0.1413]
        - [0.5201, 0.1259]
        - [0.5209, 0.1313]
        - [0.5213, 0.1274]
        - [0.526, 0.1305]
        - [0.532, 0.1173]
        - [0.5331, 0.126]
        - [0.5332, 0.1246]
        - [0.5382, 0.1277]
        - [0.544, 0.1144]
        - [0.5449, 0.1254]
        - [0.5452, 0.1241]
        - [0.5499, 0.1175]
        - [0.556, 0.0947]
        - [0.5571, 0.1092]
        - [0.5572, 0.1083]
        - [0.5622, 0.1054]
        - [0.5676, 0.0882]
        - [0.5689, 0.0994]
        - [0.5691, 0.1022]
        - [0.5739, 0.0939]
        - [0.5811, 0.0947]
        - [0.5812, 0.0949]
        - [0.5859, 0.0803]
        - [0.5928, 0.0867]
        - [0.5931, 0.0839]
        - [0.5977, 0.065]
        - [0.6049, 0.0711]
        - [0.605, 0.0734]
        - [0.6169, 0.0657]
        - [0.617, 0.0661]
        - [0.6287, 0.0503]
        - [0.6289, 0.0558]
        - [0.6409, 0.0497]
        - [0.6411, 0.0407]
        - [0.6527, 0.0323]
        - [0.6529, 0.0388]
        - [0.6648, 0.0326]
        - [0.6651, 0.0265]
        - [0.6768, 0.0182]
        - [0.6769, 0.0132]
        - [0.6889, 0.0119]
        - [0.7007, 0.0079]
        - [0.7008, 0.0027]
        - [0.7127, 0.0085]
        - [0.7221, -0.0235]
        - [0.7246, 0.0026]
        - [0.7317, -0.0278]
        - [0.7366, 0.0083]
        - [0.7369, -0.0051]
        - [0.7437, -0.0192]
        - [0.7486, 0.0021]
        - [0.7487, -0.0067]
    - label: "Gaia RP"
      color: "#3aa0ff"
      style: points
      points:
        - [-0.248, -0.0163]
        - [-0.2444, -0.0151]
        - [-0.2236, -0.0032]
        - [-0.2104, 0.0163]
        - [-0.2068, 0.02]
        - [-0.1708, 0.0502]
        - [-0.1624, 0.0543]
        - [-0.0228, 0.1554]
        - [0.0016, 0.1205]
        - [0.0742, 0.076]
        - [0.1005, 0.0623]
        - [0.1041, 0.063]
        - [0.1277, 0.0747]
        - [0.1312, 0.0725]
        - [0.1425, 0.0313]
        - [0.1611, 0.0499]
        - [0.169, 0.0248]
        - [0.1725, 0.0216]
        - [0.1843, 0.0196]
        - [0.1878, 0.0164]
        - [0.2059, 0.0282]
        - [0.4029, 0.0663]
        - [0.4064, 0.0733]
        - [0.4595, 0.1175]
        - [0.4718, 0.1224]
        - [0.5228, 0.1428]
        - [0.5312, 0.1402]
        - [0.5687, 0.1086]
        - [0.5722, 0.1075]
        - [0.5891, 0.0848]
        - [0.5976, 0.0776]
        - [0.6007, 0.0666]
        - [0.6043, 0.0659]
        - [0.6516, 0.0239]
        - [0.6551, 0.0208]
        - [0.6906, 0.0172]
        - [0.7077, 0.0132]
        - [0.7113, 0.0113]
        - [0.7415, 0.0244]
        - [0.7437, -0.016]
        - [0.7445, 0.0034]
        - [0.745, 0.0564]
        - [0.748, 0.0035]
    - label: "Companion is a normal star"
      color: "#2ecc71"
      style: line
      points:
        - [-0.25, 0.0012]
        - [-0.24, 0.0021]
        - [-0.23, 0.0044]
        - [-0.22, 0.0079]
        - [-0.21, 0.0114]
        - [-0.2, 0.0159]
        - [-0.19, 0.0208]
        - [-0.18, 0.0258]
        - [-0.17, 0.0315]
        - [-0.16, 0.0374]
        - [-0.15, 0.0434]
        - [-0.14, 0.0493]
        - [-0.13, 0.0552]
        - [-0.12, 0.0611]
        - [-0.11, 0.0665]
        - [-0.1, 0.0717]
        - [-0.09, 0.077]
        - [-0.08, 0.0815]
        - [-0.07, 0.0856]
        - [-0.06, 0.0893]
        - [-0.05, 0.0925]
        - [-0.04, 0.1174]
        - [-0.03, 0.14]
        - [-0.02, 0.1418]
        - [-0.01, 0.1427]
        - [0.0, 0.143]
        - [0.01, 0.1427]
        - [0.02, 0.1418]
        - [0.03, 0.14]
        - [0.04, 0.1174]
        - [0.05, 0.0925]
        - [0.06, 0.0893]
        - [0.07, 0.0856]
        - [0.08, 0.0815]
        - [0.09, 0.077]
        - [0.1, 0.0717]
        - [0.11, 0.0665]
        - [0.12, 0.0611]
        - [0.13, 0.0552]
        - [0.14, 0.0493]
        - [0.15, 0.0434]
        - [0.16, 0.0374]
        - [0.17, 0.0315]
        - [0.18, 0.0258]
        - [0.19, 0.0208]
        - [0.2, 0.0159]
        - [0.21, 0.0114]
        - [0.22, 0.0079]
        - [0.23, 0.0044]
        - [0.24, 0.0021]
        - [0.25, 0.0012]
        - [0.26, 0.0004]
        - [0.27, 0.0012]
        - [0.28, 0.0033]
        - [0.29, 0.0055]
        - [0.3, 0.0091]
        - [0.31, 0.0137]
        - [0.32, 0.0183]
        - [0.33, 0.0244]
        - [0.34, 0.0311]
        - [0.35, 0.0379]
        - [0.36, 0.0455]
        - [0.37, 0.0534]
        - [0.38, 0.0614]
        - [0.39, 0.0692]
        - [0.4, 0.0771]
        - [0.41, 0.0851]
        - [0.42, 0.0924]
        - [0.43, 0.0992]
        - [0.44, 0.1054]
        - [0.45, 0.1108]
        - [0.46, 0.1196]
        - [0.47, 0.128]
        - [0.48, 0.1317]
        - [0.49, 0.1338]
        - [0.5, 0.1349]
        - [0.51, 0.1338]
        - [0.52, 0.1317]
        - [0.53, 0.128]
        - [0.54, 0.1196]
        - [0.55, 0.1108]
        - [0.56, 0.1054]
        - [0.57, 0.0992]
        - [0.58, 0.0924]
        - [0.59, 0.0851]
        - [0.6, 0.0771]
        - [0.61, 0.0692]
        - [0.62, 0.0614]
        - [0.63, 0.0534]
        - [0.64, 0.0455]
        - [0.65, 0.0379]
        - [0.66, 0.0311]
        - [0.67, 0.0244]
        - [0.68, 0.0183]
        - [0.69, 0.0137]
        - [0.7, 0.0091]
        - [0.71, 0.0055]
        - [0.72, 0.0033]
        - [0.73, 0.0012]
        - [0.74, 0.0004]
        - [0.75, 0.0012]
    - label: "Companion is compact"
      color: "#ff9f43"
      style: line
      points:
        - [-0.25, 0.0014]
        - [-0.24, 0.0023]
        - [-0.23, 0.0047]
        - [-0.22, 0.0082]
        - [-0.21, 0.0117]
        - [-0.2, 0.0165]
        - [-0.19, 0.022]
        - [-0.18, 0.0275]
        - [-0.17, 0.0338]
        - [-0.16, 0.0405]
        - [-0.15, 0.0473]
        - [-0.14, 0.0544]
        - [-0.13, 0.0615]
        - [-0.12, 0.0688]
        - [-0.11, 0.0755]
        - [-0.1, 0.0823]
        - [-0.09, 0.0891]
        - [-0.08, 0.095]
        - [-0.07, 0.1004]
        - [-0.06, 0.1052]
        - [-0.05, 0.1093]
        - [-0.04, 0.1127]
        - [-0.03, 0.1154]
        - [-0.02, 0.1174]
        - [-0.01, 0.1185]
        - [0.0, 0.1189]
        - [0.01, 0.1185]
        - [0.02, 0.1174]
        - [0.03, 0.1154]
        - [0.04, 0.1127]
        - [0.05, 0.1093]
        - [0.06, 0.1052]
        - [0.07, 0.1004]
        - [0.08, 0.095]
        - [0.09, 0.0891]
        - [0.1, 0.0823]
        - [0.11, 0.0755]
        - [0.12, 0.0688]
        - [0.13, 0.0615]
        - [0.14, 0.0544]
        - [0.15, 0.0473]
        - [0.16, 0.0405]
        - [0.17, 0.0338]
        - [0.18, 0.0275]
        - [0.19, 0.022]
        - [0.2, 0.0165]
        - [0.21, 0.0117]
        - [0.22, 0.0082]
        - [0.23, 0.0047]
        - [0.24, 0.0023]
        - [0.25, 0.0014]
        - [0.26, 0.0004]
        - [0.27, 0.001]
        - [0.28, 0.0029]
        - [0.29, 0.0047]
        - [0.3, 0.0081]
        - [0.31, 0.0124]
        - [0.32, 0.0168]
        - [0.33, 0.0226]
        - [0.34, 0.0291]
        - [0.35, 0.0356]
        - [0.36, 0.0432]
        - [0.37, 0.0511]
        - [0.38, 0.059]
        - [0.39, 0.0671]
        - [0.4, 0.0753]
        - [0.41, 0.0835]
        - [0.42, 0.0911]
        - [0.43, 0.0983]
        - [0.44, 0.1047]
        - [0.45, 0.1104]
        - [0.46, 0.1152]
        - [0.47, 0.119]
        - [0.48, 0.1218]
        - [0.49, 0.1235]
        - [0.5, 0.124]
        - [0.51, 0.1235]
        - [0.52, 0.1218]
        - [0.53, 0.119]
        - [0.54, 0.1152]
        - [0.55, 0.1104]
        - [0.56, 0.1047]
        - [0.57, 0.0983]
        - [0.58, 0.0911]
        - [0.59, 0.0835]
        - [0.6, 0.0753]
        - [0.61, 0.0671]
        - [0.62, 0.059]
        - [0.63, 0.0511]
        - [0.64, 0.0432]
        - [0.65, 0.0356]
        - [0.66, 0.0291]
        - [0.67, 0.0226]
        - [0.68, 0.0168]
        - [0.69, 0.0124]
        - [0.7, 0.0081]
        - [0.71, 0.0047]
        - [0.72, 0.0029]
        - [0.73, 0.001]
        - [0.74, 0.0004]
        - [0.75, 0.0014]
evidence:
  - label: "Compact companion against normal star"
    value: "chi2 737 against 533 (611 points)"
  - label: "Same with Gaia alone"
    value: "chi2 177 against 148 (140 points)"
  - label: "Dip when the companion is hidden"
    value: "Gaia G 84 +- 18 mmag; TESS 46 +- 5 mmag in sector 91"
  - label: "Light share of the companion"
    value: "4.6% in G (4.0 to 5.4)"
  - label: "Masses with a normal star"
    value: "Giant 1.5, companion 1.4 suns; with free size and light 1.1 and 1.1"
  - label: "Speed orbit"
    value: "Confirmed: 20.893 days, K 49.2 +- 1.3 km/s"
---

The entry says that a normal giant star has an unseen companion of 1.01 to 1.25 suns, probably a heavy white dwarf. It also says that a faint normal star could not be ruled out. We tested this.

## Findings

**The orbit is right.** From the 23 Gaia speeds we get a period of 20.893 days and a swing of 49.2 +- 1.3 km/s. The entry has 20.893 days and 48.7 +- 1.2. None of 400 shuffled cases was as good.

**The companion shines.** When the giant is in front and hides the companion, the light has a short extra dip on top of the double wave:

| Data | Extra dip |
|---|---|
| Gaia G | 84 +- 18 mmag |
| Gaia BP | 107 +- 27 mmag |
| TESS sector 39 | 32 +- 15 mmag |
| TESS sector 91 | 46 +- 5 mmag |
| TESS sector 92 | 61 +- 7 mmag |

A white dwarf next to this giant gives much less than 0.1% of the visible light. Hiding it would change nothing.

**A normal star fits much better.** We compared a compact companion without light and a normal star with the size, temperature and light that belong to its own mass. Both models have the same free numbers. Lower chi2 is better.

| Data | chi2, compact | chi2, normal star |
|---|---|---|
| Gaia and TESS (611 points) | 737 | 533 |
| Gaia alone (140 points) | 177 | 148 |

**The masses.**

| Model | Giant | Companion | Companion's share of the G light |
|---|---|---|---|
| Companion is a main-sequence star | 1.5 suns (1.2 to 1.8) | 1.4 suns (1.3 to 1.5) | 4.6% |
| Companion with free size and light | 1.1 suns | 1.1 suns, radius 1.4 suns | 4.8% |

The second row fits slightly better (chi2 527) and agrees with the masses in the entry. The companion may be a sun-like star that has already grown a little. The entry still allowed a normal star with 1 to 2% of the light. We find about 5%.

So this is a normal pair of a giant and a sun-like or slightly heavier star. It should not be used as an example of a heavy white dwarf.

## How we did it

- The orbit phase comes from the Gaia speeds, sharpened with the double wave in the Gaia brightness.
- Dips: a smooth wave (three harmonics) plus a narrow triangle at a chosen phase. This needs no star model.
- Models: a giant with tidal shape, gravity darkening and limb darkening, plus the companion, with eclipses. The giant's radius comes from the Gaia distance and the 2MASS K brightness.
- Each TESS sector has its own offset and slope. We allowed small extra waves at the full and at a third of the period.

## Controls

- **Planted compact objects.** We replaced the data by the best compact model plus the real scatter, twice. The normal star was then better by 10 and 8 in chi2. The real data give 204.
- **Planted star.** With a planted normal star, the normal star was better by 208.
- **Two independent telescopes.** Gaia alone prefers the normal star by 29.

## Limits

- Only four good Gaia visits lie inside the dip.
- One TESS sector covers half to one and a quarter orbits, so the dip values of single sectors depend on the smooth wave. At other phases the same search gives false signals of up to 5 sigma. The dips in sectors 91 and 92 have 8 to 9 sigma, and the comparison of the two star models is the main evidence.
- TESS sector 12 gave no usable points.
- The mass ranges come from the fit only.
- The colour test in the entry (a larger wave in blue) did not catch the companion. We found the same for other pairs, see entry tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants.

## Next steps

- Take a spectrum near the fastest motion. The companion should show its own lines, with about 5% of the light and a swing of roughly 50 km/s, opposite to the giant.
- Take this star off lists of heavy white dwarfs.
