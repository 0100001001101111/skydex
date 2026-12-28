---
parent: gaia-dr4-three-bright-detached-dark-companions
id: hd-18220-is-not-a-single-cool-star
title: "HD 18220 is far too bright in the ultraviolet for a single cool star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry says the light of HD 18220 fits one cool star, so its 1.9-sun companion is dark. But it is 1.5 mag brighter in the near ultraviolet than giants of its colour. A hidden F or G star with about 3% of the light explains this. The orbit itself is right."
reproduce:
  command: cd findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star && bash fetch.sh && python3 cold.py && python3 need.py && python3 kap.py && python3 dil.py && python3 xpfit.py
  files:
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/tap.py
      label: "Helper: Gaia archive queries"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/names.csv
      label: "Gaia numbers of the tested stars"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/galex.py
      label: "Ultraviolet brightness from MAST"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/orbit.py
      label: "Helper: Gaia scan positions"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/rv.py
      label: "Gaia speeds per visit"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/cold.py
      label: "Ultraviolet test for HD 18220"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/cold.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/extra.py
      label: "Other giants, and companions of the bright controls"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/extra.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/need.py
      label: "Hidden light needed for the ultraviolet"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/need.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/dwarfs1_nuv.csv
      label: "Dwarfs used in need.py"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/kap.py
      label: "Orbit fit and light share"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/kap.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/pick.py
      label: "Picks the twin giants"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/lab.json
      label: "Twins and ultraviolet-bright giants"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/ca.py
      label: "Calcium lines"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/ca.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/dil.py
      label: "Extra light in the line spectrum"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/dil.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/xpfit.py
      label: "Extra light in the blue-red spectrum"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/xpfit.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/dw.csv
      label: "Dwarfs used in xpfit.py"
    - path: findings/followups/gaia-dr4-three-bright-detached-dark-companions/code/hd-18220-is-not-a-single-cool-star/points_giants.csv
      label: "Control giants in the plot"
  data_inputs: "GALEX all-sky survey (MAST), Gaia DR3 and DR4 tables, Gaia DR4 scan positions, visit speeds and average spectra, pulsating giants (Hon et al. 2021)"
plot:
  mode: scatter
  x_label: "Gaia colour BP-RP"
  y_label: "Near ultraviolet minus Gaia G (mag, smaller is brighter)"
  series:
    - label: "Control giants (450 of 1,254)"
      color: "#3aa0ff"
      style: points
      points:
        - [1.2, 8.581]
        - [1.2006, 7.884]
        - [1.201, 8.286]
        - [1.2012, 8.619]
        - [1.2015, 8.591]
        - [1.202, 8.424]
        - [1.202, 8.606]
        - [1.2024, 8.206]
        - [1.2024, 8.726]
        - [1.2026, 8.608]
        - [1.2027, 8.511]
        - [1.2027, 8.578]
        - [1.2027, 8.656]
        - [1.2029, 8.506]
        - [1.2031, 8.688]
        - [1.2032, 8.588]
        - [1.2035, 8.625]
        - [1.2037, 8.668]
        - [1.2042, 7.777]
        - [1.2043, 8.349]
        - [1.2043, 8.6]
        - [1.2045, 8.667]
        - [1.2066, 8.714]
        - [1.2073, 8.518]
        - [1.2075, 8.648]
        - [1.2077, 8.743]
        - [1.2079, 8.605]
        - [1.2084, 8.546]
        - [1.2092, 8.417]
        - [1.2093, 8.648]
        - [1.2106, 8.523]
        - [1.2108, 8.733]
        - [1.2109, 8.586]
        - [1.211, 8.491]
        - [1.2111, 8.37]
        - [1.2114, 8.39]
        - [1.2117, 8.748]
        - [1.212, 8.81]
        - [1.2124, 8.946]
        - [1.2129, 8.713]
        - [1.2132, 8.796]
        - [1.2139, 8.382]
        - [1.2142, 8.845]
        - [1.2151, 8.573]
        - [1.2151, 8.59]
        - [1.2151, 8.631]
        - [1.216, 8.646]
        - [1.2164, 8.499]
        - [1.2167, 8.549]
        - [1.2173, 8.624]
        - [1.2173, 8.652]
        - [1.2174, 8.615]
        - [1.2178, 8.718]
        - [1.2179, 8.849]
        - [1.2183, 8.838]
        - [1.2186, 8.561]
        - [1.2188, 6.29]
        - [1.219, 8.805]
        - [1.219, 8.887]
        - [1.2193, 9.084]
        - [1.2195, 8.72]
        - [1.2196, 8.452]
        - [1.2196, 8.584]
        - [1.2198, 8.599]
        - [1.2199, 8.287]
        - [1.2204, 8.72]
        - [1.2209, 8.635]
        - [1.221, 8.452]
        - [1.2215, 8.275]
        - [1.222, 8.904]
        - [1.223, 8.707]
        - [1.2235, 8.491]
        - [1.2238, 8.471]
        - [1.2242, 8.987]
        - [1.2244, 8.723]
        - [1.2248, 8.769]
        - [1.2251, 8.79]
        - [1.2252, 8.815]
        - [1.2256, 8.78]
        - [1.2259, 8.866]
        - [1.2262, 8.407]
        - [1.2268, 8.749]
        - [1.2274, 8.615]
        - [1.2274, 8.846]
        - [1.2274, 8.91]
        - [1.2298, 8.625]
        - [1.2304, 8.979]
        - [1.2307, 8.834]
        - [1.2308, 8.53]
        - [1.2308, 8.891]
        - [1.2312, 8.376]
        - [1.2313, 8.501]
        - [1.2318, 8.708]
        - [1.232, 8.938]
        - [1.2321, 8.466]
        - [1.2326, 8.476]
        - [1.2328, 8.798]
        - [1.2331, 8.918]
        - [1.2333, 8.705]
        - [1.2335, 9.016]
        - [1.2336, 8.277]
        - [1.2336, 8.77]
        - [1.2341, 8.419]
        - [1.2347, 8.653]
        - [1.2349, 8.357]
        - [1.2352, 8.911]
        - [1.2353, 9.069]
        - [1.2358, 8.317]
        - [1.2372, 8.651]
        - [1.2375, 8.834]
        - [1.2379, 8.154]
        - [1.2382, 8.732]
        - [1.2387, 8.906]
        - [1.2392, 8.627]
        - [1.2392, 9.012]
        - [1.2396, 8.858]
        - [1.2398, 8.966]
        - [1.24, 8.991]
        - [1.2402, 8.607]
        - [1.2405, 8.846]
        - [1.2406, 8.866]
        - [1.2413, 8.638]
        - [1.2413, 9.005]
        - [1.2414, 9.097]
        - [1.2416, 8.577]
        - [1.2422, 8.787]
        - [1.2423, 8.709]
        - [1.2427, 8.69]
        - [1.2449, 8.98]
        - [1.245, 8.773]
        - [1.2454, 9.179]
        - [1.2463, 8.756]
        - [1.2479, 8.501]
        - [1.2487, 8.863]
        - [1.2492, 8.606]
        - [1.2494, 9.018]
        - [1.25, 8.975]
        - [1.2502, 8.719]
        - [1.2503, 9.062]
        - [1.2503, 9.086]
        - [1.2507, 8.929]
        - [1.2519, 8.687]
        - [1.2526, 9.211]
        - [1.2527, 8.667]
        - [1.2528, 8.893]
        - [1.2529, 8.015]
        - [1.2532, 8.96]
        - [1.2533, 8.919]
        - [1.254, 9.106]
        - [1.2542, 8.749]
        - [1.2547, 9.008]
        - [1.2551, 8.908]
        - [1.2552, 8.302]
        - [1.2556, 8.411]
        - [1.256, 9.163]
        - [1.2562, 8.927]
        - [1.2564, 8.711]
        - [1.2574, 8.866]
        - [1.2575, 8.826]
        - [1.2576, 9.072]
        - [1.2578, 8.81]
        - [1.2586, 8.898]
        - [1.2597, 9.0]
        - [1.2605, 8.658]
        - [1.2608, 9.106]
        - [1.2611, 8.948]
        - [1.2612, 9.109]
        - [1.2617, 9.148]
        - [1.2617, 9.162]
        - [1.2623, 8.979]
        - [1.2626, 8.97]
        - [1.2634, 8.878]
        - [1.2637, 8.902]
        - [1.264, 8.996]
        - [1.264, 9.237]
        - [1.2653, 9.211]
        - [1.2654, 9.301]
        - [1.2657, 8.784]
        - [1.2658, 9.299]
        - [1.2659, 9.292]
        - [1.2661, 9.115]
        - [1.2664, 9.268]
        - [1.2666, 9.306]
        - [1.267, 9.174]
        - [1.267, 9.335]
        - [1.2683, 9.102]
        - [1.2685, 8.922]
        - [1.2698, 8.954]
        - [1.2703, 9.271]
        - [1.2709, 9.186]
        - [1.2716, 8.926]
        - [1.2719, 8.973]
        - [1.2723, 9.017]
        - [1.2728, 9.42]
        - [1.274, 8.945]
        - [1.2742, 9.274]
        - [1.2747, 9.259]
        - [1.2762, 8.972]
        - [1.2762, 9.021]
        - [1.2766, 9.143]
        - [1.2766, 9.399]
        - [1.2767, 8.852]
        - [1.2768, 9.009]
        - [1.2775, 9.35]
        - [1.2778, 9.13]
        - [1.2782, 9.194]
        - [1.2783, 9.226]
        - [1.2785, 9.3]
        - [1.2787, 9.175]
        - [1.279, 9.38]
        - [1.2795, 8.821]
        - [1.2795, 9.426]
        - [1.2798, 9.353]
        - [1.2802, 8.888]
        - [1.2803, 8.896]
        - [1.2803, 9.155]
        - [1.2816, 9.432]
        - [1.2817, 8.627]
        - [1.2817, 9.1]
        - [1.2817, 9.254]
        - [1.2819, 9.095]
        - [1.2836, 9.155]
        - [1.2839, 9.222]
        - [1.2839, 9.269]
        - [1.2839, 9.518]
        - [1.2843, 8.919]
        - [1.2846, 8.997]
        - [1.2854, 8.993]
        - [1.2862, 9.178]
        - [1.2862, 9.468]
        - [1.2869, 8.992]
        - [1.2872, 9.411]
        - [1.2888, 9.073]
        - [1.289, 9.134]
        - [1.289, 9.445]
        - [1.2904, 9.508]
        - [1.2906, 9.393]
        - [1.2917, 9.424]
        - [1.2926, 9.241]
        - [1.2932, 9.472]
        - [1.2935, 8.897]
        - [1.2936, 9.169]
        - [1.2949, 9.321]
        - [1.2954, 9.279]
        - [1.2955, 8.852]
        - [1.2957, 9.59]
        - [1.2958, 9.218]
        - [1.296, 9.091]
        - [1.297, 9.192]
        - [1.2985, 9.017]
        - [1.3008, 9.149]
        - [1.3008, 9.176]
        - [1.3018, 9.557]
        - [1.3025, 9.011]
        - [1.3035, 8.387]
        - [1.3036, 9.535]
        - [1.3037, 9.163]
        - [1.3038, 9.353]
        - [1.3039, 9.476]
        - [1.3044, 9.187]
        - [1.3047, 9.56]
        - [1.305, 9.11]
        - [1.3051, 9.419]
        - [1.3061, 9.624]
        - [1.3064, 9.509]
        - [1.3075, 9.304]
        - [1.308, 9.278]
        - [1.309, 9.489]
        - [1.309, 9.626]
        - [1.3091, 9.48]
        - [1.3096, 9.223]
        - [1.3097, 9.122]
        - [1.3111, 9.2]
        - [1.3115, 9.436]
        - [1.3119, 9.414]
        - [1.3119, 9.607]
        - [1.3128, 9.593]
        - [1.3134, 9.261]
        - [1.3137, 9.613]
        - [1.3138, 9.248]
        - [1.3145, 9.305]
        - [1.3158, 9.596]
        - [1.316, 9.285]
        - [1.316, 9.635]
        - [1.3163, 9.371]
        - [1.3167, 9.618]
        - [1.3174, 9.565]
        - [1.3176, 9.263]
        - [1.3178, 9.676]
        - [1.3204, 9.702]
        - [1.321, 9.271]
        - [1.3217, 9.378]
        - [1.3227, 9.538]
        - [1.3234, 9.269]
        - [1.3251, 9.542]
        - [1.3275, 8.507]
        - [1.3297, 9.236]
        - [1.3299, 9.636]
        - [1.3325, 9.34]
        - [1.3329, 9.613]
        - [1.3341, 9.189]
        - [1.3347, 9.761]
        - [1.3413, 9.6]
        - [1.3417, 9.308]
        - [1.343, 9.56]
        - [1.3435, 9.664]
        - [1.3465, 9.704]
        - [1.3468, 9.597]
        - [1.347, 9.835]
        - [1.3473, 9.61]
        - [1.3476, 9.504]
        - [1.3479, 9.446]
        - [1.349, 9.69]
        - [1.3493, 9.672]
        - [1.3498, 9.352]
        - [1.3507, 9.545]
        - [1.352, 9.883]
        - [1.3545, 9.501]
        - [1.3547, 9.461]
        - [1.356, 9.596]
        - [1.3569, 9.596]
        - [1.3582, 9.566]
        - [1.3613, 9.675]
        - [1.3626, 9.709]
        - [1.3632, 9.548]
        - [1.3646, 9.8]
        - [1.3658, 8.659]
        - [1.3681, 9.946]
        - [1.3685, 8.844]
        - [1.3689, 9.843]
        - [1.3692, 9.987]
        - [1.371, 9.601]
        - [1.3712, 9.678]
        - [1.3724, 9.861]
        - [1.3729, 9.573]
        - [1.3745, 9.709]
        - [1.375, 9.703]
        - [1.3769, 9.816]
        - [1.3792, 9.513]
        - [1.3794, 9.718]
        - [1.3803, 9.747]
        - [1.3817, 9.679]
        - [1.3817, 9.749]
        - [1.383, 9.702]
        - [1.3832, 9.931]
        - [1.3844, 9.575]
        - [1.3854, 9.815]
        - [1.3865, 9.753]
        - [1.3872, 9.803]
        - [1.3881, 9.761]
        - [1.3883, 9.741]
        - [1.3893, 9.728]
        - [1.3927, 8.721]
        - [1.393, 9.753]
        - [1.3935, 9.867]
        - [1.3977, 10.077]
        - [1.3982, 9.849]
        - [1.3991, 10.012]
        - [1.4, 9.925]
        - [1.4001, 9.923]
        - [1.4021, 9.734]
        - [1.4026, 9.928]
        - [1.4026, 10.167]
        - [1.403, 9.833]
        - [1.4036, 10.06]
        - [1.404, 10.014]
        - [1.4054, 9.938]
        - [1.4056, 9.99]
        - [1.4062, 9.957]
        - [1.4063, 9.789]
        - [1.4067, 9.795]
        - [1.4068, 9.71]
        - [1.4076, 9.562]
        - [1.4083, 9.789]
        - [1.4098, 9.986]
        - [1.4108, 9.943]
        - [1.4109, 9.887]
        - [1.4112, 9.957]
        - [1.4127, 9.957]
        - [1.4139, 9.922]
        - [1.4161, 9.151]
        - [1.4163, 10.125]
        - [1.4174, 10.044]
        - [1.4176, 10.041]
        - [1.4185, 9.988]
        - [1.4198, 9.998]
        - [1.4201, 10.045]
        - [1.4202, 10.036]
        - [1.4234, 9.96]
        - [1.4236, 9.948]
        - [1.424, 10.047]
        - [1.4258, 10.097]
        - [1.4266, 10.077]
        - [1.4271, 9.92]
        - [1.4276, 9.745]
        - [1.4276, 10.218]
        - [1.4279, 10.137]
        - [1.428, 10.056]
        - [1.4287, 10.219]
        - [1.4331, 9.922]
        - [1.4339, 10.081]
        - [1.4368, 10.276]
        - [1.4384, 10.231]
        - [1.439, 10.265]
        - [1.4406, 10.146]
        - [1.4411, 10.081]
        - [1.4412, 10.196]
        - [1.4415, 10.213]
        - [1.4423, 10.042]
        - [1.4433, 10.066]
        - [1.4437, 10.197]
        - [1.4443, 9.279]
        - [1.4452, 10.243]
        - [1.4491, 10.267]
        - [1.451, 9.916]
        - [1.4517, 10.219]
        - [1.4532, 8.423]
        - [1.4536, 10.03]
        - [1.4551, 10.203]
        - [1.4564, 10.205]
        - [1.4566, 10.326]
        - [1.4584, 10.147]
        - [1.4586, 10.23]
        - [1.4594, 10.304]
        - [1.4607, 10.231]
        - [1.4615, 10.544]
        - [1.4642, 10.24]
        - [1.466, 10.305]
        - [1.4663, 10.203]
        - [1.4687, 10.313]
        - [1.4695, 10.268]
        - [1.4741, 10.34]
        - [1.4742, 10.348]
        - [1.4742, 10.432]
        - [1.4746, 10.362]
        - [1.4766, 10.259]
        - [1.4796, 10.32]
        - [1.4801, 10.252]
        - [1.4826, 10.33]
        - [1.4833, 10.285]
        - [1.4834, 10.404]
        - [1.4858, 10.428]
        - [1.4883, 10.359]
        - [1.4905, 10.376]
        - [1.494, 10.315]
        - [1.4942, 10.294]
        - [1.4947, 10.471]
        - [1.4961, 10.426]
        - [1.4974, 10.421]
        - [1.499, 10.321]
    - label: "HD 18220"
      color: "#ff9f43"
      style: points
      points:
        - [1.35, 8.27]
    - label: "BD-05 4107, dropped by the entry"
      color: "#e0524d"
      style: points
      points:
        - [1.39, 8.72]
evidence:
  - label: "Ultraviolet excess"
    value: "1.46 mag (1.3 to 1.7 for other metal contents)"
  - label: "Control giants as bright"
    value: "3 of 1,253"
  - label: "Hidden light needed"
    value: "2.9% of the visible light (68% range 2.3 to 3.9)"
  - label: "Extra light in the line spectrum"
    value: "2.3 +- 0.8%"
  - label: "Extra light from the orbit"
    value: "1.0 +- 0.7% (0.3 to 1.6 for other distance corrections)"
  - label: "Orbit"
    value: "209.650 +- 0.010 days, 33.07 km/s: agrees with the entry"
---

The entry lists three giants with companions of 1.8 to 2.7 suns. It says their light from the ultraviolet to the infrared fits single cool stars, and that this rules out a hot, bright companion. The brightest of the three is HD 18220. The entry gives its ultraviolet value (NUV - G = 8.2) as an example of a good fit. We compared this value with other giants.

## Findings

**HD 18220 does not look like a single cool star.** A giant of its colour should have NUV - G of about 9.7. It has 8.27, so it is about 1.5 mag, or four times, too bright in the near ultraviolet. Only 3 of 1,253 control giants are as bright for their colour and metal content.

**A hidden F or G star explains it.** Three tests look for extra light in different ways:

| Test | Extra visible light |
|---|---|
| Ultraviolet, one hidden dwarf | 2.9% needed (2.3 to 3.9) |
| Lines in the Gaia spectrum are too shallow | 2.3 +- 0.8% |
| Size of the light-centre orbit | 1.0 +- 0.7% |
| Blue and red Gaia spectrum | 1.0 +- 2.9%: cannot decide |

The first three agree within about two errors. The far ultraviolet fits too. The hidden light has FUV - NUV of 5.9, and normal F and G dwarfs have 6.3. A hot white dwarf would be much brighter in the far ultraviolet.

**The companion is then probably two objects.** The entry finds 1.93 suns for it. One normal star of that mass would give about 15% of the light, and this is excluded. A star with 3% of the light has roughly 1.2 suns. The rest, about 0.7 suns, could be a fainter star or a white dwarf. A neutron star is not needed.

**The orbit in the entry is right.** Our own fit to the Gaia positions and speeds gives 209.650 +- 0.010 days, 33.07 +- 0.03 km/s, and a companion of 1.93 suns for a giant of 1.23 suns.

**The other two giants are not tested.** Gaia DR4 2057359913992473344 lies behind thick dust, and its faint ultraviolet detection has a warning flag. GALEX has no detection at the position of Gaia DR4 6063600885398889344.

## How we did it

- We took 1,254 giants with similar colour and brightness from Gaia, away from the Milky Way, and their GALEX brightness.
- We fitted the ultraviolet against colour, brightness, dust and metal content. HD 18220 has no metal content in Gaia DR3. We used -0.10, which its spectrum suggests. With -0.3 to +0.2 the excess is 1.3 to 1.7 mag.
- For the lines, we compared its average Gaia spectrum with 32 twin giants. We let colour, metal content and brightness vary.
- For the light centre, we compared the orbit seen by Gaia (in angle) with the orbit from the speeds (in km). Extra light from the companion makes the first one smaller.

## Controls

- **Pulsating giants only.** Some giants without measured pulsations are bright in the ultraviolet for other reasons. Among 651 giants with pulsations, 1 or 2 are as bright as HD 18220.
- **A star the entry dropped.** The entry removed BD-05 4107 because a paper argued for a normal bright companion. It has an ultraviolet excess of 1.2 mag in our test.
- **Other giants with unseen partners.** BD-48 95, TYC 3236-180-1 and TYC 3134-244-1 have no excess (0.1 mag or less). So the test does not flag every such giant.
- **Bright controls have companions.** Of the 22 control giants with an excess above 0.8 mag, 7 show signs of a companion in Gaia DR4 (32%). Normal controls show them in 6%.
- **Planted light.** We added 3% of flat light to the twins' spectra and got back 3.0%.

## Limits

- Magnetic activity can also make a giant bright in the ultraviolet. The calcium lines are shallower than in the twins, which activity could cause too. Extra light explains the calcium lines and the weaker lines together, but we cannot exclude some activity.
- The light centre gives 0.3 to 1.6% for different corrections of the Gaia distance. At the low end it is about 3 errors below the 2.9% from the ultraviolet.
- We left out 4 of the 32 twins in the blue-red test, because their flux scale is clearly broken. HD 18220 is not affected.
- HD 18220 itself has no measured pulsations in the list we used.

## Next steps

- One ultraviolet or blue spectrum would show the lines of an F or G star if it is there.
- If its lines move with a second, shorter period, the companion is a close pair.
- We suggest to change the claim of the entry for HD 18220 from "single cool-star" light to "ultraviolet excess, hidden star likely".
