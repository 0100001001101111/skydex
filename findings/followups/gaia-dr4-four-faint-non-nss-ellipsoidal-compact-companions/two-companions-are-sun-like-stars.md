---
parent: gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions
id: two-companions-are-sun-like-stars
title: "Two of the four compact companions are ordinary sun-like stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The orbits of this entry are real. But in two of the four systems the light dips each time the companion goes behind the giant, in Gaia and in ZTF. So these companions shine. Ordinary stars of 1.1 to 1.2 suns fit much better than a neutron star. The other two stay open."
reproduce:
  command: cd findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/run.sh
      label: "Runs every fit"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/ep.py
      label: "Gaia brightness of each visit"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/orbit.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/lcget.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/rvtest.py
      label: "Orbits from the speeds alone"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/rvtest.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/orb.csv
      label: "Orbits for the next steps"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/setup.py
      label: "Joins speeds and double wave"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/setup.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/mk.py
      label: "K brightness and temperatures"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/fold.py
      label: "Folds Gaia brightness on the orbit"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/colour.py
      label: "Colour ratio of the double wave"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/colour.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/dip.py
      label: "Dip search without a star model"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/dip.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/model.py
      label: "Two-star light-curve model"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/model_np.py
      label: "Plain version of the model"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/lcfit.py
      label: "Helper for the fits"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/radius.py
      label: "Radius from K brightness and distance"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/extra.py
      label: "Adds ZTF and TESS"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/con.py
      label: "Weighs both stars"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/masses.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/cmp.py
      label: "Compact object against normal star"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/compare.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/plant.py
      label: "Planted compact objects and stars"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/plant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/points.py
      label: "Points of the plot, next dates of the lead star"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/next.txt
      label: "Next dates"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/points_gaia.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/points_ztf.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/points_ms.csv
      label: "Star model of the plot"
    - path: findings/followups/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/code/two-companions-are-sun-like-stars/points_compact.csv
      label: "Compact model of the plot"
  data_inputs: "Gaia DR4 visit speeds and brightness; ZTF DR24 from IRSA; TESS QLP from MAST; 2MASS"
plot:
  mode: scatter
  x_label: "Orbit phase (0 = giant in front, companion hidden)"
  y_label: "Brightness change (mag, larger is fainter)"
  series:
    - label: "Gaia G, 4067241124914043008"
      color: "#3aa0ff"
      style: points
      points:
        - [-0.2419, -0.05]
        - [-0.2399, -0.0555]
        - [-0.2343, -0.0536]
        - [-0.2323, -0.0558]
        - [-0.1811, -0.034]
        - [-0.1774, -0.0165]
        - [-0.1735, -0.0285]
        - [-0.1698, -0.0106]
        - [-0.1525, -0.0102]
        - [-0.1269, 0.0062]
        - [-0.1241, 0.0052]
        - [-0.1194, 0.0105]
        - [-0.1014, 0.0196]
        - [-0.0938, 0.0219]
        - [-0.0851, 0.0245]
        - [-0.083, 0.0199]
        - [-0.0807, 0.0041]
        - [-0.0758, 0.0274]
        - [-0.0754, 0.0248]
        - [-0.0683, 0.0343]
        - [-0.0672, 0.0295]
        - [-0.0574, 0.0328]
        - [-0.0366, 0.0617]
        - [-0.029, 0.0747]
        - [-0.0127, 0.1029]
        - [0.0807, 0.0129]
        - [0.0883, 0.0069]
        - [0.1108, -0.008]
        - [0.1129, -0.012]
        - [0.1184, -0.0136]
        - [0.1205, -0.0185]
        - [0.2985, -0.0562]
        - [0.306, -0.0528]
        - [0.346, -0.0465]
        - [0.3491, -0.0463]
        - [0.364, -0.0294]
        - [0.4718, 0.0787]
        - [0.4898, 0.0839]
        - [0.4943, 0.0735]
        - [0.4963, 0.0655]
        - [0.4974, 0.0861]
        - [0.5018, 0.0712]
        - [0.5039, 0.0634]
        - [0.5062, 0.0699]
        - [0.5138, 0.0696]
        - [0.5154, 0.0816]
        - [0.5229, 0.0782]
        - [0.5297, 0.0814]
        - [0.5392, 0.0556]
        - [0.5409, 0.065]
        - [0.5485, 0.0589]
        - [0.5665, 0.0506]
        - [0.6181, -0.0123]
        - [0.6257, -0.0196]
        - [0.6272, 0.0047]
        - [0.6347, 0.0]
        - [0.6827, -0.0503]
        - [0.6861, -0.0455]
        - [0.6863, -0.0575]
        - [0.6903, -0.0542]
        - [0.6937, -0.0513]
        - [0.7023, -0.0546]
        - [0.7034, -0.0482]
        - [0.7166, -0.0484]
        - [0.7203, -0.0343]
        - [0.7278, -0.0593]
        - [0.7312, -0.0556]
        - [0.7346, -0.0547]
        - [0.7388, -0.0543]
        - [0.7401, -0.0548]
        - [0.7421, -0.0594]
    - label: "ZTF r, 6-hour means"
      color: "#9aa7b5"
      style: points
      points:
        - [-0.2436, -0.0495]
        - [-0.2266, -0.0661]
        - [-0.2234, -0.0507]
        - [-0.2138, -0.0278]
        - [-0.206, -0.0867]
        - [-0.2024, -0.0555]
        - [-0.1891, -0.03]
        - [-0.1852, -0.0624]
        - [-0.1797, -0.0001]
        - [-0.1744, -0.0252]
        - [-0.1687, -0.0337]
        - [-0.1652, 0.0019]
        - [-0.1548, -0.005]
        - [-0.1509, -0.038]
        - [-0.1403, -0.0239]
        - [-0.1322, 0.0062]
        - [-0.1305, 0.0076]
        - [-0.125, 0.0114]
        - [-0.113, -0.0442]
        - [-0.1118, 0.0198]
        - [-0.1083, 0.0182]
        - [-0.0929, 0.0399]
        - [-0.0915, 0.0166]
        - [-0.0826, 0.0204]
        - [-0.0654, 0.0]
        - [-0.0568, 0.0084]
        - [-0.0378, 0.0792]
        - [-0.0228, 0.117]
        - [-0.0166, 0.0887]
        - [-0.0083, 0.1089]
        - [-0.0019, 0.1136]
        - [0.0024, 0.1166]
        - [0.0046, 0.1043]
        - [0.0128, 0.0812]
        - [0.0267, 0.0948]
        - [0.0415, 0.0401]
        - [0.0514, 0.0467]
        - [0.0597, 0.0448]
        - [0.0771, 0.0245]
        - [0.0812, 0.0309]
        - [0.0922, 0.0433]
        - [0.0982, 0.0028]
        - [0.117, 0.0517]
        - [0.1232, 0.0078]
        - [0.1342, 0.0061]
        - [0.1442, 0.0071]
        - [0.1551, -0.0164]
        - [0.1617, -0.023]
        - [0.1749, -0.038]
        - [0.1817, -0.0121]
        - [0.1899, -0.0517]
        - [0.1933, -0.0334]
        - [0.2004, -0.0601]
        - [0.2126, -0.0544]
        - [0.2191, -0.0662]
        - [0.2239, -0.0685]
        - [0.2314, -0.0975]
        - [0.2334, -0.0351]
        - [0.2429, -0.038]
        - [0.2517, -0.0439]
        - [0.2562, -0.0937]
        - [0.2618, -0.0798]
        - [0.2664, -0.0795]
        - [0.2841, -0.0638]
        - [0.3174, -0.0352]
        - [0.3234, -0.0139]
        - [0.3281, -0.053]
        - [0.3306, -0.065]
        - [0.3414, -0.0053]
        - [0.3451, -0.0539]
        - [0.35, -0.0267]
        - [0.3528, -0.0216]
        - [0.37, 0.0098]
        - [0.3746, -0.0238]
        - [0.378, -0.0034]
        - [0.3877, -0.0059]
        - [0.3934, 0.0138]
        - [0.4028, 0.0023]
        - [0.4087, 0.0237]
        - [0.4325, 0.0298]
        - [0.4392, 0.0485]
        - [0.4478, 0.0385]
        - [0.4505, 0.0537]
        - [0.46, 0.0797]
        - [0.4619, 0.0621]
        - [0.4686, 0.0626]
        - [0.4801, 0.0906]
        - [0.484, 0.0553]
        - [0.5, 0.0987]
        - [0.5036, 0.0963]
        - [0.5258, 0.0565]
        - [0.5348, 0.0631]
        - [0.5384, 0.0977]
        - [0.55, 0.0567]
        - [0.5613, 0.0157]
        - [0.5695, 0.0298]
        - [0.5787, 0.0479]
        - [0.5835, 0.0317]
        - [0.5905, 0.0359]
        - [0.5966, 0.0526]
        - [0.6041, 0.0188]
        - [0.6066, 0.0182]
        - [0.6086, 0.027]
        - [0.6182, 0.019]
        - [0.6318, -0.0173]
        - [0.6373, -0.0088]
        - [0.6547, -0.0045]
        - [0.6563, -0.0323]
        - [0.667, -0.0575]
        - [0.6857, 0.0027]
        - [0.6883, -0.0523]
        - [0.7004, -0.0499]
        - [0.7066, -0.032]
        - [0.7226, -0.0412]
        - [0.7329, -0.0582]
        - [0.7397, -0.042]
    - label: "Companion is a sun-like star"
      color: "#2ecc71"
      style: line
      points:
        - [-0.25, -0.0512]
        - [-0.24, -0.0499]
        - [-0.23, -0.0473]
        - [-0.22, -0.0436]
        - [-0.21, -0.0399]
        - [-0.2, -0.0353]
        - [-0.19, -0.0304]
        - [-0.18, -0.0254]
        - [-0.17, -0.02]
        - [-0.16, -0.0144]
        - [-0.15, -0.0088]
        - [-0.14, -0.0033]
        - [-0.13, 0.002]
        - [-0.12, 0.0074]
        - [-0.11, 0.012]
        - [-0.1, 0.0165]
        - [-0.09, 0.021]
        - [-0.08, 0.0248]
        - [-0.07, 0.028]
        - [-0.06, 0.0308]
        - [-0.05, 0.0333]
        - [-0.04, 0.0547]
        - [-0.03, 0.088]
        - [-0.02, 0.1019]
        - [-0.01, 0.1025]
        - [0.0, 0.1023]
        - [0.01, 0.1015]
        - [0.02, 0.0998]
        - [0.03, 0.0849]
        - [0.04, 0.0505]
        - [0.05, 0.0282]
        - [0.06, 0.0249]
        - [0.07, 0.0214]
        - [0.08, 0.0174]
        - [0.09, 0.013]
        - [0.1, 0.0081]
        - [0.11, 0.0031]
        - [0.12, -0.0019]
        - [0.13, -0.0074]
        - [0.14, -0.013]
        - [0.15, -0.0185]
        - [0.16, -0.0242]
        - [0.17, -0.0298]
        - [0.18, -0.0352]
        - [0.19, -0.0401]
        - [0.2, -0.045]
        - [0.21, -0.0494]
        - [0.22, -0.0531]
        - [0.23, -0.0568]
        - [0.24, -0.0593]
        - [0.25, -0.0606]
        - [0.26, -0.0619]
        - [0.27, -0.0616]
        - [0.28, -0.0601]
        - [0.29, -0.0585]
        - [0.3, -0.0554]
        - [0.31, -0.0514]
        - [0.32, -0.0472]
        - [0.33, -0.0415]
        - [0.34, -0.0351]
        - [0.35, -0.0286]
        - [0.36, -0.021]
        - [0.37, -0.0131]
        - [0.38, -0.0051]
        - [0.39, 0.0031]
        - [0.4, 0.0113]
        - [0.41, 0.0197]
        - [0.42, 0.0276]
        - [0.43, 0.035]
        - [0.44, 0.0418]
        - [0.45, 0.048]
        - [0.46, 0.0575]
        - [0.47, 0.0695]
        - [0.48, 0.0778]
        - [0.49, 0.0809]
        - [0.5, 0.0828]
        - [0.51, 0.082]
        - [0.52, 0.0799]
        - [0.53, 0.0726]
        - [0.54, 0.0616]
        - [0.55, 0.053]
        - [0.56, 0.0477]
        - [0.57, 0.0417]
        - [0.58, 0.035]
        - [0.59, 0.0277]
        - [0.6, 0.0198]
        - [0.61, 0.0119]
        - [0.62, 0.0041]
        - [0.63, -0.0037]
        - [0.64, -0.0114]
        - [0.65, -0.0188]
        - [0.66, -0.0253]
        - [0.67, -0.0317]
        - [0.68, -0.0375]
        - [0.69, -0.0416]
        - [0.7, -0.0458]
        - [0.71, -0.049]
        - [0.72, -0.0506]
        - [0.73, -0.0522]
        - [0.74, -0.0525]
        - [0.75, -0.0512]
    - label: "Companion is compact"
      color: "#ff9f43"
      style: line
      points:
        - [-0.25, -0.0546]
        - [-0.24, -0.0539]
        - [-0.23, -0.0517]
        - [-0.22, -0.0483]
        - [-0.21, -0.0447]
        - [-0.2, -0.0401]
        - [-0.19, -0.0347]
        - [-0.18, -0.0293]
        - [-0.17, -0.023]
        - [-0.16, -0.0163]
        - [-0.15, -0.0095]
        - [-0.14, -0.0025]
        - [-0.13, 0.0046]
        - [-0.12, 0.0119]
        - [-0.11, 0.0185]
        - [-0.1, 0.0252]
        - [-0.09, 0.0319]
        - [-0.08, 0.0378]
        - [-0.07, 0.0431]
        - [-0.06, 0.0479]
        - [-0.05, 0.052]
        - [-0.04, 0.0554]
        - [-0.03, 0.058]
        - [-0.02, 0.0598]
        - [-0.01, 0.0607]
        - [0.0, 0.0608]
        - [0.01, 0.0601]
        - [0.02, 0.0585]
        - [0.03, 0.056]
        - [0.04, 0.0528]
        - [0.05, 0.0487]
        - [0.06, 0.044]
        - [0.07, 0.0386]
        - [0.08, 0.0325]
        - [0.09, 0.026]
        - [0.1, 0.0186]
        - [0.11, 0.0113]
        - [0.12, 0.004]
        - [0.13, -0.0039]
        - [0.14, -0.0116]
        - [0.15, -0.0192]
        - [0.16, -0.0266]
        - [0.17, -0.0338]
        - [0.18, -0.0406]
        - [0.19, -0.0465]
        - [0.2, -0.0522]
        - [0.21, -0.0572]
        - [0.22, -0.0609]
        - [0.23, -0.0646]
        - [0.24, -0.0669]
        - [0.25, -0.0676]
        - [0.26, -0.0682]
        - [0.27, -0.0671]
        - [0.28, -0.0645]
        - [0.29, -0.0619]
        - [0.3, -0.0577]
        - [0.31, -0.0524]
        - [0.32, -0.0473]
        - [0.33, -0.0404]
        - [0.34, -0.033]
        - [0.35, -0.0256]
        - [0.36, -0.0172]
        - [0.37, -0.0086]
        - [0.38, 0.0001]
        - [0.39, 0.0087]
        - [0.4, 0.0174]
        - [0.41, 0.0261]
        - [0.42, 0.0342]
        - [0.43, 0.0417]
        - [0.44, 0.0485]
        - [0.45, 0.0546]
        - [0.46, 0.0613]
        - [0.47, 0.0658]
        - [0.48, 0.0698]
        - [0.49, 0.0718]
        - [0.5, 0.0759]
        - [0.51, 0.0725]
        - [0.52, 0.071]
        - [0.53, 0.0677]
        - [0.54, 0.0638]
        - [0.55, 0.0578]
        - [0.56, 0.0524]
        - [0.57, 0.0462]
        - [0.58, 0.0394]
        - [0.59, 0.032]
        - [0.6, 0.0239]
        - [0.61, 0.0159]
        - [0.62, 0.0079]
        - [0.63, -0.0001]
        - [0.64, -0.0081]
        - [0.65, -0.0159]
        - [0.66, -0.0227]
        - [0.67, -0.0296]
        - [0.68, -0.036]
        - [0.69, -0.0407]
        - [0.7, -0.0455]
        - [0.71, -0.0495]
        - [0.72, -0.0518]
        - [0.73, -0.0542]
        - [0.74, -0.0552]
        - [0.75, -0.0546]
evidence:
  - label: "Not compact"
    value: "Gaia DR4 4067241124914043008 and 4172758850638309504"
  - label: "Dip when the companion is hidden, Gaia G"
    value: "68 +- 8 and 49 +- 7 mmag; ZTF r 78 +- 10 and 33 +- 11"
  - label: "Sun-like star against compact object"
    value: "chi2 689 / 887 and 1084 / 1157"
  - label: "Companion masses"
    value: "1.15 +- 0.05 and 1.09 +- 0.05 suns (entry minimum: 1.39 and 1.08)"
  - label: "Speed orbits"
    value: "Confirmed for all four; at most 1 of 400 shuffles as good"
  - label: "Still open"
    value: "Lead 4059904358752983296 (no data at the key phase) and 4062725701241034624"
---

The entry gives the first speed orbits for four faint giant stars that are stretched by an unseen companion. It calls the companions compact-object candidates, such as neutron stars. We tested the orbits, and then we asked if the companions are really dark.

## Findings

**The orbits are real.** We used only the Gaia speeds and fitted them with our own code:

| Star | Good speeds | Period (days) | Speed swing K (km/s), ours / entry | Shuffled cases as good |
|---|---|---|---|---|
| 4059904358752983296 (lead) | 9 | 15.620 | 72 +- 6 / 73 +- 5 | 0 of 400 |
| 4067241124914043008 | 11 | 9.795 | 70 +- 10 / 69 +- 11 | 1 of 400 |
| 4172758850638309504 | 15 | 20.269 | 51 +- 5 / 51 +- 4 | 0 of 400 |
| 4062725701241034624 | 27 | 8.661 | 50 +- 5 / 51 +- 4 | 0 of 400 |

The double wave in the brightness agrees with the speeds in time, to 2% of an orbit or better.

**Two companions shine.** The light of two stars has a short extra dip on top of the double wave. It comes when the giant is in front and the companion is hidden. A compact object gives no visible light, so hiding it cannot make the system fainter. Each survey shows the dip on its own:

| Data | Dip in 4067241124914043008 | Dip in 4172758850638309504 |
|---|---|---|
| Gaia G | 68 +- 8 mmag | 49 +- 7 mmag |
| Gaia BP | 98 +- 12 mmag | 40 +- 16 mmag |
| Gaia RP | 64 +- 9 mmag | 47 +- 7 mmag |
| ZTF g | 125 +- 20 mmag | 58 +- 14 mmag |
| ZTF r | 78 +- 10 mmag | 33 +- 11 mmag |
| TESS, sector 91 / 92 | 63 +- 27 / 66 +- 13 mmag | no data |

**Ordinary stars fit much better.** We compared two models. In one, the companion is a compact object without light. In the other, it is a normal star with the size, temperature and light that belong to its own mass. The second model has no extra free numbers. Lower chi2 is better.

| Star | chi2, compact object | chi2, normal star | Mass of the normal star |
|---|---|---|---|
| 4067241124914043008 | 887 | 689 | 1.15 suns (1.06 to 1.26) |
| 4172758850638309504 | 1157 | 1084 | 1.09 suns (0.99 to 1.20) |
| 4059904358752983296 (lead) | 377 | 379 | open |
| 4062725701241034624 | 207 | 193 | open |

In the first two systems, the giants have about 1.4 suns (1.0 to 2.0) and 1.0 suns (0.7 to 1.4). The companions give about 5% and 3% of the G light. These are normal pairs of a giant and a sun-like star.

**The lead star stays open.** The surveys we used have almost no data at the time when its companion would be hidden. Gaia has fewer than three good visits within 5% of the orbit around this moment, and TESS stopped just before it in one sector. So an eclipse could be missed. Without this information, the companion has 1.9 suns (1.2 to 2.9) and a normal star of 1.4 suns fits as well as a compact object.

**The fourth star also stays open.** 4062725701241034624 slightly prefers a normal star (by 14 in chi2). Gaia G shows a dip of 29 +- 6 mmag, but BP and RP do not confirm it. The companion has about 1.0 suns (0.7 to 1.3), which is normal for a sun-like star.

## How we did it

- Speeds: a round orbit near the light-curve period, with extra scatter added until the fit is fair (10 to 16 km/s).
- Dips: a smooth wave (three harmonics) plus a narrow triangle at a chosen phase. This needs no star model.
- Models: a giant with tidal shape, gravity darkening and limb darkening, plus the companion. Eclipses are included. The giant's radius comes from the Gaia distance and the 2MASS K brightness.
- We allowed extra waves at the full and at a third of the period, for example from spots.

## Controls

- **Planted compact objects.** We replaced the data by the best compact model plus the real scatter, four times. The normal star was then better by -0.2, 3.6, 1.5 and 0.5. The real data give 198 and 73.
- **Planted stars.** With a planted sun-like star, the normal star was better by 279 and 108.
- **Other phases.** In Gaia G we put the dip at six other phases. The strongest positive value was 3.7 sigma for the first star and 1.3 sigma for the second. At the hidden phase, it is above 8 and about 7 sigma.
- **The opposite phase.** When the companion is in front, Gaia, TESS and ZTF g show no clear dip. ZTF r shows a weak one for the first star (38 +- 11 mmag), about half as deep as at the hidden phase. A shallow dip or none is expected for a small star in front of a large giant.

## Limits

- The speeds are few and their errors are large. For 4067241124914043008 our best mass needs a swing of about 59 km/s. This is 1 sigma below the measured value of 70 +- 10.
- The mass ranges assume that the companion is a normal main-sequence star.
- The entry preferred compact objects with its own model test, by 95 and 40 in its score for the two stars. We did not find out why its test missed the dips.
- ZTF data are missing for two of the stars, and TESS (QLP) data for the last two.

## Next steps

- Watch the lead star when its companion is hidden. The next good times are 24 March 2027 01:50, 8 April 16:40, 24 April 07:40 and 9 May 22:30 UTC, with an error of a few hours. A dip of 5% or more over about a day would show that the companion shines.
- Take a few spectra of the lead star near its fastest motion and look for a second set of lines.
- Take 4067241124914043008 and 4172758850638309504 off lists of compact-object candidates.
