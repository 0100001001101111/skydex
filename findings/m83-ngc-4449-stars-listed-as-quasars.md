---
id: m83-ngc-4449-stars-listed-as-quasars
name: "Two luminous blue variable candidates that Gaia lists as quasars: J133654.85-294815.3 in M83 and J122809.11+440640.3 (AT 2019ejn) in NGC 4449"
batch_count: 2
short_description: "Hubble and Gaia independently detected big swings of a likely unstable star in M83 that Gaia lists as a quasar."
claim: "Hubble (1.22 mag brighter in green light from 2004 to 2012) and Gaia (0.7 mag brighter from 2017 to the turn of 2019/20) independently detected big swings of J133654.85-294815.3 in M83, and in NGC 4449 Gaia saw J122809.11+440640.3 (the transient AT 2019ejn, already suspected to be a luminous blue variable) brighten by 1.15 mag and ZTF saw it fade again by 0.4 mag. Gaia lists both as quasars (redshifts 4.35 and 4.40 in DR3, 1.36 and 1.62 in DR4), but ultraviolet light rules out the first pair, and extra light at Hα, the swings and missing X-rays point to luminous blue variable candidates; neither has a spectrum."
claim_type: measurement
kind: luminous blue variable candidates
uat:
  - Luminous blue variable stars
  - Massive stars
  - Emission line stars
  - Quasars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/m83-ngc-4449-stars-listed-as-quasars/figure.webp"
  figure_caption: "Top: brightness in Hubble's filters; the open symbols are filters around Hα, the bars show the width of each filter. Bottom: brightness over the years; diamonds, triangles and squares are green light, dots Gaia's broad band. Data: NASA/ESA Hubble through MAST, Gaia DR4, ZTF through IRSA, NOIRLab Source Catalog DR2."
coords:
  ra_deg: 204.228560
  dec_deg: -29.804244
  epoch_mjd: null
identifiers:
  - "J133654.85-294815.3"
  - "Gaia DR4 6175803882318179456"
  - "Gaia DR3 6175803882318179456"
  - "M83-9306"
  - "TIC 1055725116"
  - "J122809.11+440640.3"
  - "AT 2019ejn"
  - "kait-19Q"
  - "Gaia DR4 1535630033011362048"
  - "Gaia DR3 1535630033011362048"
  - "TIC 950286231"
summary_rows:
  - label: Star in M83
    value: "1.22 mag brighter, 2004 to 2012 (Hubble); 0.6 to 0.7 fainter, 2013 to 2018 (DECam); 0.7 brighter, 2017 to 2020 (Gaia)"
    dim: "Each telescope alone. RA 204.228560, Dec -29.804244"
  - label: Star in NGC 4449
    value: "1.15 mag brighter, 2015 to 2019 (Gaia); 0.4 fainter, 2023 to 2025 (ZTF)"
    dim: "Each telescope alone. RA 187.037950, Dec +44.111196; AT 2019ejn"
  - label: Light at Hα
    value: "1.1 mag (M83) and 0.8 mag (NGC 4449) above the light beside it"
    dim: "Hubble alone, 2012 and 2005; for NGC 4449 a broad quasar line would fit too"
  - label: Gaia's redshifts
    value: "4.350, 4.396 (DR3); 1.360, 1.624 (DR4)"
    dim: "DR3 ruled out by ultraviolet light; DR4 very unlikely"
  - label: Known stars in the same lists
    value: "428 of 1,006 cataclysmic variables (DR3), 583 (DR4)"
    dim: "Ordinary stars of like brightness and colour: about 1%"
viewer_data:
  # graph drawn from findings/code/m83-ngc-4449-stars-listed-as-quasars/ztf_ngc4449_star.csv
  export_pill: "Two luminous blue variable candidates in M83 and NGC 4449 that Gaia lists as quasars"
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.28205, 18.7975, 0.0403], [2018.30818, 18.882, 0.0496], [2018.34324, 18.87, 0.0169], [2018.36925, 18.8275, 0.057], [2018.39268, 18.926, 0.0819], [2018.42308, 18.9015, 0.0978], [2018.44377, 18.901, 0.0252], [2018.47573, 18.8455], [2018.5043, 18.81], [2018.5482, 18.835], [2018.8379, 18.8055], [2018.86665, 18.833], [2018.89392, 18.837, 0.0319], [2018.9212, 18.769], [2018.94947, 18.75], [2018.97893, 18.708], [2019.00707, 18.783], [2019.02087, 18.732], [2019.06432, 18.713], [2019.0743, 18.791], [2019.10885, 18.732], [2019.1372, 18.632], [2019.1618, 18.778], [2019.2029, 18.669], [2019.22952, 18.7925], [2019.25288, 18.7745, 0.0409], [2019.28091, 18.762, 0.0325], [2019.30807, 18.794, 0.0251], [2019.34083, 18.8025, 0.0324], [2019.3634, 18.862], [2019.398, 18.82], [2019.41879, 18.8835, 0.0183], [2019.45305, 18.947], [2019.47485, 18.8415], [2019.505, 18.896], [2019.5331, 18.9175, 0.0322], [2019.5638, 18.88], [2019.5748, 18.899], [2019.8344, 18.8825], [2019.8631, 18.954], [2019.9479, 18.3905], [2019.9644, 18.88], [2020.0084, 18.841], [2020.03296, 18.822, 0.0311], [2020.06144, 18.8055, 0.0623], [2020.08546, 18.7895, 0.0291], [2020.11463, 18.814, 0.0432], [2020.14228, 18.795, 0.0172], [2020.17027, 18.811, 0.021], [2020.24951, 18.7675, 0.0273], [2020.28863, 18.7805, 0.0226], [2020.3129, 18.831], [2020.33688, 18.881, 0.024], [2020.35888, 18.8655, 0.0574], [2020.39232, 18.913, 0.0199], [2020.41, 18.825, 0.0462], [2020.44135, 18.84], [2020.47287, 18.932], [2020.4994, 18.873], [2020.52763, 18.848], [2020.5631, 18.728], [2020.585, 18.9105, 0.0196], [2020.60963, 18.851, 0.0218], [2020.6373, 18.829, 0.0229], [2020.84055, 18.823], [2020.86243, 18.9], [2020.8872, 18.817], [2020.9254, 18.855], [2020.9487, 18.8315], [2020.9611, 18.798], [2021.00743, 18.87], [2021.0256, 18.861], [2021.0458, 18.888], [2021.0923, 18.998], [2021.103, 18.832], [2021.1381, 18.898, 0.125], [2021.16965, 18.881, 0.0303], [2021.20685, 18.9155], [2021.21741, 18.857, 0.0259], [2021.24911, 18.923, 0.0358], [2021.2697, 18.932, 0.0146], [2021.30147, 18.919, 0.0202], [2021.3379, 18.917, 0.0211], [2021.35882, 18.902, 0.0163], [2021.39102, 18.91, 0.0447], [2021.41269, 18.9245, 0.0152], [2021.44685, 18.929], [2021.47224, 18.964, 0.0446], [2021.49526, 18.915, 0.0169], [2021.5146, 18.9305], [2021.60964, 18.964, 0.0401], [2021.6418, 18.9535], [2021.8699, 18.831], [2021.8863, 19.053], [2021.9193, 18.954], [2022.1187, 18.91], [2022.1315, 18.822], [2022.16438, 18.916, 0.0661], [2022.25467, 18.904, 0.0204], [2022.26854, 18.8405, 0.0258], [2022.30465, 18.914], [2022.3239, 18.901], [2022.35421, 18.887, 0.0598], [2022.38397, 18.882], [2022.41566, 18.944, 0.0281], [2022.43867, 18.963], [2022.46333, 18.918], [2022.60828, 19.026, 0.0336], [2022.63971, 18.933, 0.0243], [2022.8911, 18.883], [2022.9019, 18.974], [2022.97053, 18.935], [2023.0335, 19.243], [2023.0636, 18.922], [2023.09958, 18.909, 0.0371], [2023.1341, 18.93], [2023.1949, 18.909], [2023.21118, 18.879, 0.02], [2023.23964, 18.869, 0.0232], [2023.2716, 18.864, 0.0371], [2023.30404, 18.915, 0.0231], [2023.3259, 18.937], [2023.3642, 18.886], [2023.38585, 18.885], [2023.4398, 18.957], [2023.4627, 18.862], [2023.49275, 18.9635], [2023.5146, 18.946], [2023.6048, 18.9035], [2023.6404, 18.998, 0.05], [2023.8576, 18.925], [2023.94607, 19.037], [2023.959, 18.876], [2024.02942, 19.0385], [2024.0418, 18.977], [2024.1588, 19.025], [2024.2149, 19.187], [2024.24603, 19.091], [2024.26655, 19.07], [2024.2952, 18.995], [2024.37445, 19.101], [2024.4704, 19.273], [2025.3873, 19.569], [2025.4477, 19.564], [2025.4779, 19.55]]
    - label: "g (binned)"
      color: "#c83232"
      style: "points"
      points: [[2018.23293, 19.1045], [2018.3019, 19.066], [2018.3235, 19.057], [2018.3517, 19.0865], [2018.37695, 19.112], [2018.4195, 19.0975], [2018.43397, 19.125, 0.0284], [2018.45785, 19.093], [2018.49337, 19.075], [2018.5126, 19.143], [2018.5864, 19.105], [2018.5946, 19.174], [2018.8337, 18.827], [2018.85007, 19.011], [2018.8788, 18.9265], [2018.9076, 19.033], [2018.94175, 18.9985], [2018.9624, 19.007], [2018.99805, 18.9465], [2019.0178, 18.944], [2019.10867, 18.9605], [2019.16242, 18.9085], [2019.2273, 19.009], [2019.24216, 19.052, 0.0321], [2019.27468, 19.0035, 0.0266], [2019.30362, 19.027, 0.0196], [2019.32384, 19.049, 0.0325], [2019.35178, 19.0845], [2019.38185, 19.093], [2019.4161, 19.1325, 0.0199], [2019.43725, 19.103], [2019.47085, 19.0705], [2019.4927, 19.167], [2019.52617, 19.0735], [2019.54819, 19.072, 0.0418], [2019.56935, 19.0765], [2019.844, 19.149], [2019.87555, 19.0415], [2019.9481, 19.207], [2019.9646, 19.06], [2020.00015, 19.0555], [2020.02501, 19.008, 0.022], [2020.05026, 19.051, 0.0248], [2020.07789, 19.039, 0.037], [2020.10717, 18.951, 0.0486], [2020.13455, 19.0785, 0.0126], [2020.16381, 19.019, 0.027], [2020.1792, 19.1225], [2020.24225, 19.1075, 0.0295], [2020.2599, 19.117], [2020.29558, 19.0615, 0.0236], [2020.33329, 19.118, 0.047], [2020.35359, 19.124, 0.0599], [2020.38471, 19.1845, 0.0258], [2020.40709, 19.165, 0.0152], [2020.4373, 18.992], [2020.4648, 19.106], [2020.49335, 19.1475], [2020.52217, 19.115], [2020.857, 19.098], [2020.8761, 19.1205], [2020.9091, 18.981], [2020.9309, 19.211], [2020.9556, 19.023], [2021.0074, 19.166], [2021.02563, 19.114], [2021.0457, 19.084], [2021.0923, 19.124], [2021.1088, 19.1215], [2021.1387, 19.135], [2021.16751, 19.095, 0.0621], [2021.1793, 18.977], [2021.2143, 19.104, 0.0235], [2021.24928, 19.171, 0.0545], [2021.2689, 19.116, 0.0236], [2021.30217, 19.1225, 0.0245], [2021.33711, 19.1085, 0.0254], [2021.3573, 19.1295, 0.0165], [2021.38973, 19.111, 0.048], [2021.41391, 19.162, 0.0178], [2021.44765, 19.166], [2021.4695, 19.192, 0.0275], [2021.49558, 19.103], [2021.51465, 19.0915], [2021.8426, 19.137], [2021.8522, 19.1995], [2021.9192, 19.084], [2022.1186, 19.049], [2022.135, 19.206], [2022.16322, 19.057], [2022.25521, 19.0955, 0.0204], [2022.26757, 19.073, 0.0768], [2022.31, 19.124], [2022.32797, 18.998], [2022.3593, 19.134], [2022.4004, 19.11], [2022.4167, 19.15], [2022.4387, 19.176], [2022.46747, 19.064], [2022.8474, 19.04], [2022.8829, 18.709], [2023.0745, 18.993], [2023.1067, 18.644], [2023.1402, 19.044], [2023.2052, 19.092], [2023.2303, 18.887], [2023.2494, 19.089], [2023.27488, 19.109, 0.0257], [2023.30665, 19.044], [2023.32745, 19.063], [2023.367, 19.1005], [2023.38603, 19.1185], [2023.4028, 19.089], [2023.438, 19.167], [2023.46535, 19.054], [2023.4954, 18.845], [2023.594, 19.104], [2023.8385, 19.126], [2023.94617, 19.223], [2024.0465, 19.325], [2024.1259, 19.255], [2024.16587, 19.399], [2024.2496, 19.325], [2024.2752, 19.424], [2024.3116, 19.424], [2024.36607, 19.335], [2024.40995, 19.325], [2025.2151, 19.715], [2025.2648, 19.502], [2025.3081, 19.592], [2025.3929, 19.457], [2025.4257, 19.735], [2025.45175, 19.3715]]
    - label: "i"
      color: "#d97706"
      style: "points"
      points: [[2018.3102, 18.803, 0.069], [2018.3404, 18.863, 0.072], [2018.3509, 18.971, 0.078], [2018.3701, 19.02, 0.081], [2018.3784, 19.047, 0.082], [2018.3784, 18.952, 0.077], [2018.3952, 18.833, 0.071], [2018.4059, 18.992, 0.079], [2018.4254, 18.964, 0.078], [2018.4358, 19.015, 0.08], [2018.4468, 18.966, 0.078], [2018.4577, 18.923, 0.075], [2018.4742, 18.977, 0.078], [2019.1617, 18.777, 0.068], [2019.173, 18.703, 0.065], [2019.2028, 18.943, 0.076], [2019.2275, 18.859, 0.072], [2019.2409, 18.803, 0.069], [2019.2657, 18.82, 0.07], [2019.2765, 18.781, 0.068], [2019.293, 18.49, 0.056], [2019.3069, 18.803, 0.069], [2019.3368, 18.942, 0.076], [2019.3613, 18.899, 0.074], [2019.3941, 18.962, 0.077], [2019.4242, 18.982, 0.079], [2019.4352, 19.088, 0.085], [2019.4491, 18.964, 0.078], [2019.4599, 18.912, 0.075], [2019.9398, 18.837, 0.071], [2019.9398, 18.852, 0.072], [2019.9398, 18.807, 0.07], [2019.9398, 18.899, 0.074], [2019.9425, 18.826, 0.071], [2019.948, 18.902, 0.074], [2019.948, 18.812, 0.07], [2019.9507, 18.823, 0.07], [2020.0161, 18.708, 0.065], [2020.0162, 18.834, 0.071], [2020.0271, 18.834, 0.071], [2020.0326, 18.807, 0.07], [2020.0326, 18.835, 0.071], [2020.0358, 18.873, 0.073], [2020.0358, 18.842, 0.071], [2020.0382, 18.847, 0.072], [2020.0384, 18.861, 0.072], [2020.0412, 18.838, 0.071], [2020.0412, 18.849, 0.072], [2020.0464, 18.856, 0.072], [2020.0494, 18.873, 0.073], [2020.0494, 18.885, 0.073], [2020.0598, 18.849, 0.072], [2020.0599, 18.839, 0.071], [2020.0629, 18.85, 0.072], [2020.0629, 18.844, 0.071], [2020.0655, 18.869, 0.073], [2020.0657, 18.812, 0.07], [2020.0707, 18.737, 0.066], [2020.0708, 18.881, 0.073], [2020.0737, 18.829, 0.071], [2020.0738, 18.77, 0.068], [2020.0764, 18.781, 0.068], [2020.0765, 18.855, 0.072], [2020.0792, 18.744, 0.067], [2020.0793, 18.814, 0.07], [2020.0819, 18.701, 0.065], [2020.0819, 18.688, 0.064], [2020.0845, 18.82, 0.07], [2020.0846, 18.753, 0.067], [2020.0874, 18.869, 0.073], [2020.0874, 18.857, 0.072], [2020.0927, 18.741, 0.066], [2020.0928, 18.871, 0.073], [2020.0954, 18.759, 0.067], [2020.0955, 18.841, 0.071], [2020.0981, 18.878, 0.073], [2020.0982, 18.824, 0.07], [2020.1009, 18.777, 0.068], [2020.101, 18.837, 0.071], [2020.1034, 18.908, 0.075], [2020.1035, 18.896, 0.074], [2020.1063, 18.86, 0.072], [2020.1065, 18.848, 0.072], [2020.1118, 18.843, 0.071], [2020.1119, 18.785, 0.069], [2020.1146, 19.003, 0.08], [2020.1147, 18.82, 0.07], [2020.1176, 18.904, 0.074], [2020.1177, 18.876, 0.073], [2020.1201, 18.811, 0.07], [2020.1202, 18.864, 0.072], [2020.1229, 18.811, 0.07], [2020.1231, 18.842, 0.071], [2020.1255, 18.836, 0.071], [2020.1256, 18.82, 0.07], [2020.1283, 18.864, 0.072], [2020.1284, 18.844, 0.071], [2020.1502, 18.852, 0.072], [2020.1503, 18.829, 0.071], [2020.1557, 18.812, 0.07], [2020.1557, 18.756, 0.067], [2020.1583, 18.819, 0.07], [2020.1612, 18.798, 0.069], [2020.1612, 18.777, 0.068], [2020.1639, 18.987, 0.079], [2020.1691, 18.652, 0.063], [2020.1693, 18.843, 0.071], [2020.172, 18.822, 0.07], [2020.1722, 18.869, 0.073], [2020.1748, 18.857, 0.072], [2020.1749, 18.687, 0.064], [2020.1774, 18.818, 0.07], [2020.1801, 18.791, 0.069], [2020.1802, 18.842, 0.071], [2020.2378, 18.814, 0.07], [2020.2457, 18.798, 0.069], [2020.2458, 18.862, 0.072], [2020.2514, 18.799, 0.069], [2020.2514, 18.788, 0.069], [2020.2596, 18.734, 0.066], [2020.2596, 18.831, 0.071], [2020.287, 18.917, 0.075], [2020.287, 18.84, 0.071], [2020.2898, 18.907, 0.075], [2020.3143, 18.897, 0.074], [2020.3253, 18.79, 0.069], [2020.3362, 19.07, 0.083], [2020.361, 18.815, 0.07], [2020.3772, 18.99, 0.079], [2020.4511, 19.062, 0.083], [2020.4646, 18.938, 0.076], [2020.4757, 18.989, 0.079], [2020.4895, 19.144, 0.088], [2020.5141, 18.888, 0.074], [2020.5248, 19.04, 0.082], [2020.5357, 18.913, 0.075], [2020.5469, 18.89, 0.074], [2020.5631, 18.814, 0.07], [2020.5633, 18.811, 0.07], [2020.5658, 19.032, 0.081], [2020.5686, 19.115, 0.086], [2020.5687, 19.076, 0.084], [2020.5741, 18.925, 0.075], [2020.5851, 18.852, 0.072], [2020.6123, 19.159, 0.089], [2020.6342, 19.022, 0.081], [2020.8624, 18.995, 0.079], [2020.8735, 19.091, 0.085], [2020.931, 19.02, 0.081], [2020.9582, 18.905, 0.074], [2020.9664, 18.833, 0.071], [2021.0048, 18.929, 0.076], [2021.0238, 18.98, 0.078], [2021.0485, 18.981, 0.078], [2021.1003, 19.022, 0.081], [2021.1085, 18.968, 0.078], [2021.1248, 19.017, 0.08], [2021.133, 18.691, 0.064], [2021.1413, 18.729, 0.066], [2021.1497, 19.0, 0.08], [2021.1577, 19.169, 0.089], [2021.1659, 19.033, 0.081], [2021.1822, 18.838, 0.071], [2021.2068, 19.024, 0.081], [2021.2207, 18.997, 0.079], [2021.2397, 19.06, 0.083], [2021.2481, 19.057, 0.083], [2021.2561, 18.977, 0.078], [2021.2642, 19.023, 0.081], [2021.2726, 19.075, 0.084], [2021.2862, 19.037, 0.082], [2021.2942, 19.073, 0.084], [2021.3025, 19.047, 0.082], [2021.3273, 18.972, 0.078], [2021.3407, 19.082, 0.084], [2021.3489, 19.04, 0.082], [2021.3792, 19.156, 0.089], [2021.3876, 19.207, 0.092], [2021.4146, 18.987, 0.079], [2021.4286, 19.003, 0.08], [2021.4393, 18.956, 0.077], [2021.4504, 18.979, 0.078], [2021.4695, 18.941, 0.076], [2021.5105, 18.875, 0.073], [2021.5406, 19.087, 0.084], [2021.5734, 19.087, 0.084], [2021.8673, 18.85, 0.072], [2022.1217, 18.974, 0.078], [2022.1544, 19.088, 0.085], [2022.1625, 18.904, 0.074], [2022.2502, 18.889, 0.074], [2022.2583, 19.001, 0.08], [2022.2663, 18.993, 0.079], [2022.2939, 18.981, 0.078], [2022.3022, 19.08, 0.084], [2022.3127, 19.084, 0.084], [2022.3292, 19.061, 0.083], [2022.3623, 19.153, 0.088], [2022.3705, 18.988, 0.079], [2022.3921, 19.041, 0.082], [2022.4139, 19.003, 0.08], [2022.4224, 18.868, 0.073], [2022.4305, 18.973, 0.078], [2022.4388, 19.351, 0.101], [2022.4716, 19.072, 0.084], [2022.4797, 19.039, 0.082], [2022.4879, 19.125, 0.087], [2022.5017, 18.92, 0.075], [2022.5864, 19.305, 0.098], [2022.6001, 19.187, 0.09], [2022.8693, 19.217, 0.092], [2022.9157, 19.102, 0.085], [2022.9652, 18.981, 0.078], [2022.976, 19.047, 0.082], [2023.066, 19.0, 0.08], [2023.0744, 19.031, 0.081], [2023.0935, 19.09, 0.085], [2023.1099, 18.831, 0.071], [2023.1317, 18.939, 0.076], [2023.1947, 19.107, 0.086], [2023.2304, 19.013, 0.08], [2023.2495, 18.939, 0.076], [2023.2687, 18.937, 0.076], [2023.2763, 18.943, 0.076], [2023.2876, 18.874, 0.073], [2023.2959, 18.879, 0.073], [2023.3042, 18.987, 0.079], [2023.3151, 18.923, 0.075], [2023.367, 19.014, 0.08], [2023.3779, 19.113, 0.086], [2023.3889, 18.946, 0.077], [2023.4078, 18.985, 0.079], [2023.4327, 18.903, 0.074], [2023.4709, 18.95, 0.077], [2023.531, 19.01, 0.08], [2023.5448, 18.968, 0.078], [2023.8357, 19.109, 0.086], [2023.8604, 19.106, 0.086], [2024.0106, 19.276, 0.096], [2024.0384, 19.178, 0.09], [2024.0682, 19.089, 0.085], [2024.2378, 19.492, 0.111], [2024.2543, 19.278, 0.096]]
reproduce:
  command: "python3 findings/code/m83-ngc-4449-stars-listed-as-quasars/verify.py"
  files:
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a few seconds)"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/stars.csv
      label: "The two stars: positions, names, Gaia's redshifts, distances"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/hubble.csv
      label: "Our magnitudes in 25 Hubble images"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/hubble_neighbours.csv
      label: "Neighbours in the same images"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/gaia_g.csv
      label: "Gaia DR4 light curves, 2014 to 2020, with a steady neighbour in M83"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/decam_m83.csv
      label: "DECam magnitudes of the star in M83 and of 62 neighbours, 2013 and 2018"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/ztf_ngc4449_star.csv
      label: "ZTF light curve of the star in NGC 4449, 2018 to 2025"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/gaia_low_resolution_spectra.csv
      label: "Gaia DR4 low-resolution spectra near Hα"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/gaia_line_test.csv
      label: "Strength of the Hα light in these spectra"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/chandra_neighbours.csv
      label: "Chandra sources within 90 arcsec of each star"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/known_stars.csv
      label: "2,711 known stars and whether they are in Gaia's quasar tables"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/comparison_stars.csv
      label: "The same count for ordinary stars nearby"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/make_figure.py
      label: "Draws the figure from the tables"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Hubble programmes 9774, 10522, 10585, 12513, 13364; Gaia DR3 and DR4 tables, epoch photometry and low-resolution spectra; NOIRLab Source Catalog DR2 (DECam); ZTF public light curves (IRSA); Chandra Source Catalog 2.1 (VizieR); catalogues of known stars (VizieR)"
credit:
  observed_by: "NASA/ESA Hubble (programmes 9774, 10522, 10585, 12513, 13364); ESA Gaia; Dark Energy Camera on the Blanco telescope (NOIRLab); Zwicky Transient Facility; NASA Chandra"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "AT 2019ejn (kait-19Q): Lick Observatory Supernova Search, 30 April 2019; possible luminous blue variable: Tranin et al. 2025 (A&A 695, A226). Star in M83 as yellow supergiant candidate: Tranin et al. 2025, Maravelias et al. 2026 (A&A 709, A218). Quasar tables, light curves and flag as variable (class active galaxy): Gaia DR3 and DR4. DECam photometry: NOIRLab Source Catalog DR2 (Nidever et al. 2021, AJ 161, 192). False redshifts, Hubble photometry, joint light curves: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hubble; Gaia; DECam; ZTF; Chandra"
  release: "MAST, Gaia DR4 (December 2026), NOIRLab Source Catalog DR2, ZTF light curves at IRSA, Chandra Source Catalog 2.1"
  usage_rules: "Public data. Credit NASA/ESA Hubble and MAST, ESA/Gaia/DPAC, NSF NOIRLab and Astro Data Lab, the Dark Energy Survey collaboration (DECam), ZTF/IRSA, NASA Chandra, VizieR; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD (mirror)", "NED", "VizieR (Harvard copy)", "Gaia DR3 and DR4", "VSX (VizieR copy)", "Latest Supernovae lists 2000 to 2026", "NASA ADS", "arXiv", "Zenodo", "Skydex"]
  result: "M83, J133654.85-294815.3: yellow supergiant candidate by colour in Tranin et al. 2025 (A&A 695, A226) and in Maravelias et al. 2026 (A&A 709, A218, M83-9306), infrared source in Williams et al. 2015 (A&A 578, A100). NGC 4449, J122809.11+440640.3: known as the transient AT 2019ejn = kait-19Q (Lick Observatory Supernova Search, 30 April 2019, type unknown); Tranin et al. 2025 have it as a yellow supergiant candidate and note that the transient may be a luminous blue variable; it is none of the four stars of Solovyeva et al. 2021 (MNRAS 507, 4352). Gaia DR4 marks both as variable, class active galaxy. We found no earlier report of the false redshifts, of the Hα light, or of the star in M83 as changing except Gaia's flag. Neither is in VSX, in the quasar catalogue Milliquas or in Skydex. NASA ADS full text (23 December 2026) by the J names, the Gaia and TIC numbers and M83-9306: no paper; AT 2019ejn stands in its discovery report and in Tranin et al. 2025. The Transient Name Server was not asked. Full log: findings/code/m83-ngc-4449-stars-listed-as-quasars/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Gaia's lists of distant quasars hold two objects that are most likely brilliant, unstable stars in the galaxies M83 and NGC 4449. Each shines like roughly 180,000 Suns or more and swings in brightness within a few years.

## Introduction

- **J133654.85-294815.3 (M83):** yellow supergiant candidate by its colours (Tranin et al. 2025, A&A 695, A226; Maravelias et al. 2026, A&A 709, A218).
- **J122809.11+440640.3 (NGC 4449):** reported on 30 April 2019 as the transient AT 2019ejn (kait-19Q) by the Lick Observatory Supernova Search, type unknown. Tranin et al. (2025) note that it may be a luminous blue variable.

Gaia DR4 marks both as variable, as active galaxies. We found no earlier report of the false redshifts or of the light at Hα.

## Methods

We measured the stars in Hubble's public images ourselves, took light curves from Gaia DR4, ZTF and the NOIRLab Source Catalog (DECam, against 62 neighbours), and looked for X-rays in the Chandra Source Catalog.

## Results

| Star in | Telescope | Dates | Change |
|---|---|---|---|
| M83 | Hubble | 2004 to 2012 | 1.10 mag (blue), 1.22 (green), 1.49 (near-infrared) brighter |
| M83 | DECam, green | May 2013 to March 2018 | 0.6 to 0.7 mag fainter |
| M83 | Gaia | early 2017 to turn of 2019/20 | 0.7 mag brighter |
| NGC 4449 | Gaia | late 2015 to 2019 | 1.15 mag brighter |
| NGC 4449 | ZTF, green | 2023 to 2025 | 0.4 mag fainter |

**Gaia's DR3 redshifts are wrong.** Both stars are bright at 336 nm. At a redshift of 4.4, hydrogen on the way would swallow this light.

**Light at Hα.** Around 657 nm the star in M83 jumps up by 1.1 mag, the one in NGC 4449 by 0.8.

**No X-rays.** A typical quasar of this brightness would send 2 to 4 × 10⁻¹⁴ erg/s/cm² (Steffen et al. 2006, AJ 131, 2826). Chandra lists nothing at the two places, but sources some 70 or more times fainter close by.

**The mix-up is common.** Of 1,006 known cataclysmic variables, 428 sit in Gaia's DR3 table of quasar candidates and 583 in that of DR4; of 178 Wolf-Rayet stars 18 and 70. For ordinary stars it is about 1%. The Gaia team itself says that many stars remain in these tables (arXiv:2612.06191). Two more such stars are Skydex m94-massive-star-listed-as-quasar and ngc-253-j004717-star-listed-as-quasar.

## Discussion

**What still speaks for quasars?** At M83's DR4 redshift, 1.360, a quasar's magnesium line would fall into the same Hubble filters. But two filters of different width agree better with a narrow line, and the star turned redder as it brightened; quasars usually turn bluer. NGC 4449 is the weaker case: a neighbouring filter that hardly passes Hα is 0.6 mag brighter too. Nitrogen beside Hα could do this, but so could broad magnesium at redshift 1.34, which Gaia does not list. Against a quasar stands its light curve: a steep rise, then seven years almost flat.

**What kind of star?** Hydrogen light and swings over years suit luminous blue variables, unstable massive stars. The star in M83 behaves like the classical kind, redder when brighter (Weis & Bomans 2020, Galaxies 8, 20).

**Limits.** Neither has a spectrum. Gaia lists a motion for the star in NGC 4449 (5 sigma) that neither a star there nor a quasar can have; a fainter neighbour 0.5 arcsec away probably shifts the common centre.

One visible spectrum each would decide: hydrogen and iron lines near +510 km/s in M83 and +200 km/s in NGC 4449.
