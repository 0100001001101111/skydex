---
id: m94-massive-star-listed-as-quasar
name: "J125045.84+410408.3, a massive star in the galaxy M94 (B[e] supergiant or luminous blue variable candidate) that surveys had listed as a quasar"
short_description: "Gaia and ZTF independently detected brightness swings of a massive star in M94 that surveys mistook for a quasar."
claim: "Gaia (0.51 mag fainter from 2015 to 2019) and ZTF (the end of that fading, then 0.35 mag brighter by 2022) independently detected the swings of J125045.84+410408.3, a massive star in the galaxy M94: a B[e] supergiant or luminous blue variable candidate. Its DESI spectrum shows hydrogen, helium, iron and calcium at about +320 km/s, close to the galaxy's speed. Gaia had listed it as a quasar at redshift 4.37 (DR3) and 1.35 (DR4), DESI as a galaxy at 0.31; a colour catalogue of 2026 had guessed B[e] supergiant."
claim_type: measurement
kind: B[e] supergiant or luminous blue variable candidate
uat:
  - Luminous blue variable stars
  - B(e) stars
  - Emission line stars
  - Variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/m94-massive-star-listed-as-quasar/figure.webp"
  figure_caption: "Top: the DESI spectrum of 13 May 2022 with the strong line at 657 nm and how it was read. Middle: the same line up close (logarithmic scale); the dip may mark a slow wind, the small peak at 659.2 nm is nitrogen, probably of gas in M94. Bottom: Gaia measurements and ZTF medians of three months; grey, a neighbour 46 arcsec away, shifted to fit. Data: DESI DR1, Gaia DR4, ZTF through IRSA."
coords:
  ra_deg: 192.691002
  dec_deg: 41.068977
  epoch_mjd: null
identifiers:
  - "J125045.84+410408.3"
  - "Gaia DR4 1527951898500731776"
  - "Gaia DR3 1527951898500731776"
  - "USNO-A2.0 1275-08148804"
  - "USNO-B1.0 1310-0232409"
  - "ZTFJ125045.84+410408.4"
  - "TIC 950220672"
  - "CatWISE J125045.83+410408.4"
  - "SSTSL2 J125045.81+410408.3"
  - "NGC_4736-120"
  - "DESI 39633095476908100"
summary_rows:
  - label: Fading
    value: "0.51 mag, from G 18.72 (August 2015) to 19.24 (2019)"
    dim: "Gaia alone, 131 measurements; six neighbours stay within 0.02 mag"
  - label: Recovery
    value: "0.35 mag, from g 19.44 (2019) to 19.09 (2022); 19.23 in 2024"
    dim: "ZTF alone; the same neighbours stay within 0.05 mag"
  - label: H alpha
    value: "equivalent width 15 nm, peak 25 times the starlight, broad wings"
    dim: "DESI, 13 May 2022"
  - label: Speed
    value: "about +320 km/s (nine lines, 310 to 342)"
    dim: "M94: +308 km/s"
  - label: Listed redshifts
    value: "4.366 (Gaia DR3, quasar), 1.348 (Gaia DR4, quasar), 0.3123 (DESI, galaxy)"
    dim: "All wrong: H alpha read as another line"
  - label: Brightness in M94
    value: "absolute magnitude -9.6, about 500,000 Suns or more (estimate)"
    dim: "At 4.6 million parsecs, foreground dust corrected"
viewer_data:
  # graph drawn from findings/code/m94-massive-star-listed-as-quasar/ztf_star.csv
  export_pill: "Massive star in M94, B[e] supergiant or luminous blue variable candidate: 0.5 mag fading and recovery, H alpha 15 nm wide in equivalent width, once listed as a quasar"
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "g (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.23743, 19.229, 0.0197], [2018.2663, 19.2925], [2018.29982, 19.1815, 0.0173], [2018.3219, 19.289, 0.043], [2018.35024, 19.3595, 0.0162], [2018.37997, 19.332, 0.0311], [2018.41374, 19.287, 0.0364], [2018.43873, 19.248], [2018.4633, 19.351], [2018.49195, 19.369], [2018.5153, 19.38], [2018.5864, 19.29], [2018.8364, 19.322], [2018.8488, 19.409], [2018.87885, 19.369], [2018.9076, 19.451], [2018.94595, 19.454], [2018.96333, 19.358], [2019.00283, 19.3995], [2019.024, 19.3575, 0.0296], [2019.0545, 19.379], [2019.07028, 19.37, 0.0331], [2019.11012, 19.384, 0.0175], [2019.16103, 19.456, 0.0167], [2019.19993, 19.49, 0.0633], [2019.21704, 19.4935, 0.0297], [2019.24532, 19.442, 0.0214], [2019.27366, 19.477, 0.0168], [2019.30436, 19.396, 0.0154], [2019.331, 19.401, 0.0194], [2019.3599, 19.402, 0.0481], [2019.38862, 19.3525, 0.0261], [2019.41631, 19.476, 0.0144], [2019.4297, 19.475], [2019.4681, 19.4155], [2019.4995, 19.561], [2019.52923, 19.446], [2019.55184, 19.4865, 0.0224], [2019.5722, 19.367], [2019.6459, 19.541], [2019.83995, 19.5705], [2019.8768, 19.175], [2019.9468, 19.502], [2020.00695, 19.46], [2020.02978, 19.42, 0.0263], [2020.05565, 19.319, 0.0151], [2020.08398, 19.448, 0.0229], [2020.11408, 19.3515, 0.0233], [2020.14402, 19.3635, 0.0283], [2020.17025, 19.304, 0.0225], [2020.2377, 19.57], [2020.2529, 19.394, 0.0266], [2020.2883, 19.3005, 0.0209], [2020.31243, 19.325], [2020.33754, 19.287, 0.0322], [2020.36427, 19.426, 0.0339], [2020.39744, 19.44, 0.0195], [2020.4158, 19.386, 0.0265], [2020.44145, 19.316], [2020.4715, 19.3585], [2020.49615, 19.2605], [2020.53035, 19.387], [2020.5673, 19.198], [2020.58323, 19.327], [2020.86925, 19.2475], [2020.89617, 19.251], [2020.92205, 19.2815], [2020.94922, 19.2385, 0.0244], [2020.9679, 19.289], [2021.01015, 19.241], [2021.0334, 19.257], [2021.0949, 19.2195], [2021.1169, 19.236], [2021.14427, 19.1435], [2021.1701, 19.105, 0.127], [2021.20963, 19.067, 0.00792], [2021.22986, 19.059, 0.0223], [2021.2591, 19.217, 0.0167], [2021.28102, 19.191, 0.0166], [2021.3083, 19.17], [2021.34122, 19.1115, 0.016], [2021.3664, 19.084, 0.0274], [2021.3971, 19.181, 0.0296], [2021.41946, 19.24, 0.0289], [2021.447, 19.189, 0.0226], [2021.47706, 19.163, 0.0429], [2021.50626, 19.12, 0.0229], [2021.5735, 19.327], [2021.5845, 19.296], [2021.8562, 19.255], [2021.8672, 19.291], [2022.12497, 18.959], [2022.15253, 19.105], [2022.1682, 19.22], [2022.26272, 19.043, 0.0162], [2022.2867, 19.146, 0.0487], [2022.31943, 19.172], [2022.34127, 19.116], [2022.3677, 18.937], [2022.39905, 19.034], [2022.42776, 19.149, 0.0221], [2022.45862, 19.2175], [2022.4862, 19.009], [2022.5153, 19.003], [2022.8802, 19.1235], [2022.90895, 19.1625], [2022.9403, 19.026], [2022.96635, 18.928], [2022.9787, 19.066], [2023.0335, 19.228], [2023.206, 19.08], [2023.2367, 19.037, 0.0122], [2023.27061, 19.0095, 0.0155], [2023.2932, 19.192], [2023.32118, 19.2215], [2023.3787, 19.12], [2023.4028, 19.091], [2023.4215, 19.019], [2023.46125, 19.222], [2023.48647, 19.237], [2023.594, 19.333], [2024.0025, 19.096], [2024.0217, 19.268], [2024.0355, 19.273], [2024.2212, 19.1835], [2024.24195, 19.268], [2024.29697, 19.154], [2024.3799, 19.2265], [2024.8844, 19.237], [2025.0621, 19.028], [2025.371, 19.225], [2025.3849, 19.209], [2025.4518, 19.1555], [2025.47168, 19.139]]
    - label: "r (binned)"
      color: "#c83232"
      style: "points"
      points: [[2018.21855, 18.985], [2018.26992, 18.939, 0.0123], [2018.28429, 18.893, 0.0168], [2018.30739, 18.91, 0.0164], [2018.34587, 19.024, 0.0151], [2018.37509, 19.029, 0.00853], [2018.40276, 19.028, 0.0135], [2018.4223, 18.942, 0.0277], [2018.4551, 18.9425], [2018.48385, 19.037], [2018.5152, 19.023], [2018.5565, 18.99], [2018.5947, 19.061], [2018.8365, 18.924], [2018.8804, 19.11], [2018.89786, 19.119, 0.0248], [2018.9378, 19.092], [2018.95655, 19.083, 0.0126], [2018.97883, 19.028], [2019.01398, 19.019, 0.0217], [2019.05097, 18.977], [2019.06873, 19.0605, 0.0499], [2019.13012, 19.0025, 0.0755], [2019.15557, 19.072, 0.0287], [2019.1726, 19.0835], [2019.20531, 19.08, 0.0155], [2019.23635, 19.075, 0.0154], [2019.27175, 19.064, 0.0129], [2019.29624, 19.043, 0.0222], [2019.3211, 19.034], [2019.34336, 19.043, 0.0189], [2019.40253, 19.082], [2019.4298, 19.1135, 0.0116], [2019.4737, 19.103], [2019.4956, 19.129], [2019.5118, 19.201], [2019.53653, 18.983], [2019.8659, 19.05], [2019.877, 19.047], [2019.9506, 18.987], [2019.9589, 19.087], [2020.02162, 19.098, 0.0153], [2020.04844, 18.995, 0.0313], [2020.07709, 19.017, 0.0146], [2020.10425, 19.046, 0.0228], [2020.13367, 19.016, 0.00815], [2020.15702, 18.993, 0.0132], [2020.17773, 18.984, 0.0225], [2020.24475, 19.018, 0.024], [2020.25977, 18.918], [2020.29195, 18.9935, 0.0102], [2020.33303, 18.981, 0.0115], [2020.3525, 19.008, 0.0338], [2020.38578, 19.096, 0.00759], [2020.40998, 19.049, 0.0274], [2020.44135, 19.0585], [2020.46335, 19.0115], [2020.5045, 18.9105], [2020.5258, 19.124], [2020.57957, 18.918], [2020.61508, 18.963, 0.0147], [2020.63857, 18.98, 0.0269], [2020.66316, 18.9265, 0.0226], [2020.86245, 18.9895], [2020.88263, 18.918], [2020.91588, 18.9245], [2020.94377, 18.966, 0.029], [2020.96373, 18.96], [2021.0046, 19.031], [2021.02606, 18.962, 0.0489], [2021.0923, 18.872], [2021.10303, 18.949], [2021.1414, 18.882, 0.029], [2021.16923, 18.8635, 0.0258], [2021.2071, 18.882], [2021.21897, 18.853, 0.0098], [2021.25326, 18.915, 0.0286], [2021.27197, 18.924, 0.0162], [2021.30447, 18.892], [2021.3346, 18.875, 0.0139], [2021.36009, 18.837, 0.0138], [2021.38877, 18.851, 0.0254], [2021.41347, 18.9065, 0.00994], [2021.44667, 18.9005, 0.0125], [2021.47362, 18.919, 0.0389], [2021.50233, 18.9, 0.0184], [2021.62115, 18.852, 0.0249], [2021.63416, 18.943, 0.0445], [2021.67471, 18.901, 0.034], [2021.6892, 19.011, 0.0303], [2021.8809, 18.942], [2022.12155, 18.7855], [2022.1326, 18.712], [2022.1624, 18.908], [2022.26487, 18.861], [2022.28426, 18.8815, 0.0327], [2022.34927, 18.806], [2022.36863, 18.823], [2022.4442, 18.968], [2022.67935, 18.702, 0.0482], [2022.8583, 18.59], [2023.2357, 18.907], [2023.4219, 18.902], [2023.67525, 18.7295], [2025.371, 18.931], [2025.3847, 18.935], [2025.4517, 18.915], [2025.47406, 18.956, 0.0168]]
    - label: "i"
      color: "#d97706"
      style: "points"
      points: [[2018.3103, 19.024, 0.07], [2018.3404, 19.135, 0.076], [2018.3509, 19.197, 0.079], [2018.3784, 19.053, 0.072], [2018.3952, 19.023, 0.07], [2018.4059, 19.094, 0.074], [2018.4198, 18.968, 0.067], [2018.4331, 18.989, 0.068], [2018.4632, 19.156, 0.077], [2018.4742, 19.03, 0.07], [2019.173, 19.114, 0.075], [2019.1976, 19.063, 0.072], [2019.2028, 19.297, 0.085], [2019.2082, 19.353, 0.088], [2019.2275, 19.165, 0.077], [2019.2409, 19.16, 0.077], [2019.2765, 19.151, 0.077], [2019.3069, 19.33, 0.087], [2019.3502, 19.091, 0.073], [2019.3941, 19.168, 0.077], [2019.4352, 19.257, 0.082], [2019.4491, 19.106, 0.074], [2019.9397, 19.313, 0.086], [2019.9397, 19.224, 0.081], [2019.9397, 19.293, 0.084], [2019.9425, 19.243, 0.082], [2019.948, 19.203, 0.079], [2019.9507, 19.231, 0.081], [2019.9919, 19.143, 0.076], [2020.0161, 19.339, 0.087], [2020.0162, 19.345, 0.088], [2020.0271, 19.14, 0.076], [2020.0326, 19.243, 0.082], [2020.0326, 19.297, 0.085], [2020.0358, 19.041, 0.071], [2020.0358, 19.095, 0.074], [2020.0464, 19.081, 0.073], [2020.0465, 19.063, 0.072], [2020.0494, 19.142, 0.076], [2020.0494, 19.13, 0.076], [2020.0599, 19.012, 0.07], [2020.0599, 19.057, 0.072], [2020.063, 19.037, 0.071], [2020.0656, 19.091, 0.073], [2020.0657, 19.048, 0.071], [2020.0708, 19.092, 0.074], [2020.0709, 19.254, 0.082], [2020.0738, 19.079, 0.073], [2020.0739, 19.062, 0.072], [2020.0765, 19.068, 0.072], [2020.0766, 19.106, 0.074], [2020.0793, 19.101, 0.074], [2020.0793, 19.154, 0.077], [2020.0819, 19.078, 0.073], [2020.082, 19.369, 0.089], [2020.0846, 19.187, 0.078], [2020.0874, 19.165, 0.077], [2020.0874, 19.135, 0.076], [2020.0925, 19.093, 0.074], [2020.0955, 19.228, 0.081], [2020.0956, 19.059, 0.072], [2020.0982, 19.039, 0.071], [2020.0983, 19.078, 0.073], [2020.1009, 19.118, 0.075], [2020.101, 19.139, 0.076], [2020.1035, 19.128, 0.075], [2020.1064, 19.241, 0.081], [2020.1065, 19.06, 0.072], [2020.1118, 19.16, 0.077], [2020.1119, 19.165, 0.077], [2020.1146, 19.07, 0.072], [2020.1147, 19.168, 0.077], [2020.1177, 19.095, 0.074], [2020.1202, 19.151, 0.077], [2020.1229, 19.07, 0.072], [2020.1231, 19.163, 0.077], [2020.1254, 19.092, 0.074], [2020.1256, 19.097, 0.074], [2020.1283, 19.117, 0.075], [2020.1284, 19.095, 0.074], [2020.1502, 19.113, 0.075], [2020.1502, 19.089, 0.073], [2020.153, 19.188, 0.079], [2020.1558, 19.11, 0.074], [2020.1558, 19.119, 0.075], [2020.1612, 19.12, 0.075], [2020.1613, 19.074, 0.073], [2020.1693, 19.175, 0.078], [2020.1693, 19.128, 0.075], [2020.172, 19.026, 0.07], [2020.1721, 19.068, 0.072], [2020.1748, 19.119, 0.075], [2020.1774, 18.982, 0.068], [2020.1775, 19.104, 0.074], [2020.1801, 19.039, 0.071], [2020.1802, 19.065, 0.072], [2020.1857, 19.171, 0.078], [2020.2457, 19.098, 0.074], [2020.2457, 19.231, 0.081], [2020.2514, 19.112, 0.075], [2020.2514, 19.112, 0.075], [2020.2594, 18.992, 0.069], [2020.2596, 19.067, 0.072], [2020.287, 19.123, 0.075], [2020.2871, 19.166, 0.077], [2020.2898, 19.106, 0.074], [2020.2898, 19.132, 0.076], [2020.3474, 19.36, 0.088], [2020.3582, 19.06, 0.072], [2020.4591, 19.1, 0.074], [2020.4812, 19.171, 0.078], [2020.4919, 18.984, 0.068], [2020.5031, 19.249, 0.082], [2020.5141, 19.087, 0.073], [2020.5358, 19.101, 0.074], [2020.5469, 19.123, 0.075], [2020.5741, 19.102, 0.074], [2020.5851, 18.931, 0.066], [2020.6123, 19.162, 0.077], [2020.6342, 19.193, 0.079], [2020.6452, 19.09, 0.073], [2020.6562, 18.994, 0.069], [2020.8679, 19.108, 0.074], [2020.8817, 19.043, 0.071], [2020.9281, 19.079, 0.073], [2021.0048, 19.05, 0.071], [2021.0132, 19.07, 0.072], [2021.0212, 19.085, 0.073], [2021.0292, 19.146, 0.076], [2021.0378, 19.087, 0.073], [2021.0459, 19.004, 0.069], [2021.1111, 19.131, 0.076], [2021.1304, 19.026, 0.07], [2021.1385, 19.089, 0.073], [2021.1468, 19.074, 0.073], [2021.155, 18.958, 0.067], [2021.1631, 19.074, 0.073], [2021.1742, 18.979, 0.068], [2021.2207, 18.941, 0.066], [2021.2481, 19.055, 0.072], [2021.2562, 19.042, 0.071], [2021.2726, 19.007, 0.069], [2021.2862, 19.027, 0.07], [2021.2942, 18.995, 0.069], [2021.3792, 19.041, 0.071], [2021.3876, 18.976, 0.068], [2021.4338, 19.055, 0.072], [2021.4614, 19.142, 0.076], [2021.4695, 18.878, 0.063], [2021.6281, 19.35, 0.088], [2022.8829, 18.883, 0.064]]
reproduce:
  command: "python3 findings/code/m94-massive-star-listed-as-quasar/verify.py"
  files:
    - path: findings/code/m94-massive-star-listed-as-quasar/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a few seconds)"
    - path: findings/code/m94-massive-star-listed-as-quasar/gaia_g.csv
      label: "Gaia DR4 light curves of the star and six neighbours, 2014 to 2019"
    - path: findings/code/m94-massive-star-listed-as-quasar/ztf_star.csv
      label: "ZTF measurements of the star in g, r and i, 2018 to 2025"
    - path: findings/code/m94-massive-star-listed-as-quasar/ztf_neighbours.csv
      label: "ZTF yearly medians of the same six neighbours"
    - path: findings/code/m94-massive-star-listed-as-quasar/desi_spectrum_2022.csv
      label: "DESI DR1 spectrum, 13 May 2022"
    - path: findings/code/m94-massive-star-listed-as-quasar/infrared.csv
      label: "Visible and infrared fluxes from public catalogues"
    - path: findings/code/m94-massive-star-listed-as-quasar/quasar_lists.csv
      label: "What quasar and galaxy lists say about the star"
    - path: findings/code/m94-massive-star-listed-as-quasar/known_luminous_blue_variables.csv
      label: "Gaia DR3 redshifts of 13 known luminous blue variables"
    - path: findings/code/m94-massive-star-listed-as-quasar/hubble_2005.csv
      label: "Width of the star in Hubble's images of 2005"
    - path: findings/code/m94-massive-star-listed-as-quasar/published_candidates.csv
      label: "Positions of the three published candidates in M94"
    - path: findings/code/m94-massive-star-listed-as-quasar/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/m94-massive-star-listed-as-quasar/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Gaia DR4 epoch photometry; ZTF public light curves (IRSA); DESI DR1 spectrum and redshift tables; Hubble programme 10402; Spitzer catalogues SSTSL2 and J/ApJS/228/5; VizieR"
credit:
  observed_by: "ESA Gaia; Zwicky Transient Facility; Dark Energy Spectroscopic Instrument (DESI); NASA/ESA Hubble (programme 10402); NASA Spitzer"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Quasar candidate: Atlee & Gould 2007 (ApJ 664, 53). B[e] supergiant predicted from colours: Maravelias et al. 2026 (A&A 709, A218). Variable: Chen et al. 2020 (ApJS 249, 18, suspected), Gaia DR4. Spectrum: DESI DR1. Reading of the spectrum and swings: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; ZTF; DESI; Hubble; Spitzer"
  release: "Gaia DR4 (December 2026), ZTF light curves at IRSA, DESI DR1, public Hubble images in MAST, Spitzer catalogues"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, ZTF/IRSA, DESI, NASA/ESA Hubble, NASA/JPL-Caltech Spitzer, VizieR; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "VizieR (Harvard copy)", "Gaia DR3 and DR4", "VSX (VizieR copy)", "ZTF catalogue of periodic variables", "MAST", "Zenodo", "Crossref", "Skydex"]
  result: "One catalogue has the star as a massive star of M94: Maravelias et al. 2026 (A&A 709, A218, source NGC_4736-120) predict a B[e] supergiant from its colours by machine learning, without a spectrum or changes of brightness. We found no earlier report of its spectrum as that of a star, nor of its swings. Also known: quasar candidate in Atlee & Gould 2007 (ApJ 664, 53), the QUAC atlas, Gaia DR3 and DR4 (which also counts it among the sources of its reference frame), Quaia and CatNorth; variable in Gaia DR4 (class active galaxy, with the light curve used here); suspected variable in ZTF (Chen et al. 2020, ApJS 249, 18, with unrelated periods of 916 and 50 days); in Pan-STARRS a low-score RR Lyrae candidate (J/AJ/153/204). SIMBAD's name resolver calls it a blue object, USNO-A2.0 1275-08148804. The three candidates of Solovyeva et al. 2019 (arXiv:1901.05277) are other stars, at least 170 arcsec away; a fourth star with H alpha light in arXiv:2011.03324 lies in Hubble ACS images that do not contain ours. Not in VSX, 4XMM-DR13 or the Chandra catalogue CSC 2.1 (VizieR copies), nor in Skydex. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD's pages with references, NED; the Transient Name Server was not asked. Full log: findings/code/m94-massive-star-listed-as-quasar/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Lists of distant quasars have carried this point of light since 2007, but it is a star in M94, a galaxy 15 million light years away. It is probably one of two rare kinds of massive star: a B[e] supergiant, wrapped in a dusty disc, or a luminous blue variable, an unstable star whose light and colour swing over years.

## Introduction

Atlee & Gould (2007, ApJ 664, 53) listed the star as a quasar candidate; later lists kept it, with redshifts from 1.3 to 4.4. Maravelias et al. (2026, A&A 709, A218) sorted a million sources in nearby galaxies by colour with machine learning and predicted a B[e] supergiant here, without a spectrum. ZTF lists a suspected variable (Chen et al. 2020, ApJS 249, 18), Gaia DR4 a variable active galaxy. We found no earlier report of the swing or of the spectrum as a star's.

## Methods

We compared the light curves of Gaia DR4 and ZTF with six steady neighbours and measured the lines in DESI's public spectrum of 13 May 2022. Infrared brightness comes from Spitzer catalogues.

## Results

| The line at 657 nm, read as | would make it | Read this way by |
|---|---|---|
| Lyman alpha (121.6 nm) | a quasar, redshift 4.41 | Gaia DR3, most likely (gives 4.366) |
| ionised magnesium (279.9 nm) | a quasar, redshift 1.348 | Gaia DR4 (gives 1.348) |
| ionised oxygen (500.7 nm) | a galaxy, redshift 0.3122 | DESI's pipeline (gives 0.3123) |
| **Hα (656.3 nm)** | **a star in M94** | this entry |

**Two surveys each see the swing.** Gaia watched the star fade from magnitude 18.72 (August 2015) to 19.24 (2019). ZTF saw the end of the fading, then a rise in green light from 19.44 (2019) to 19.09 (2022). The neighbours stay within 0.02 mag in Gaia and 0.05 in ZTF.

**One line misled two surveys.** Hα peaks at 25 times the starlight. The other lines settle the case: hydrogen, helium, ionised iron and calcium all sit near +320 km/s, and M94 recedes at 308. The mistake is common: of 13 known luminous blue variables we looked up, nine carry a false quasar redshift in Gaia DR3.

**It is luminous:** absolute magnitude -9.6 at its brightest, about 500,000 Suns or more (estimate).

## Discussion

**Why a star.** If one star makes the swing, it alone gives at least 37% of the light, some 200,000 Suns. In Hubble's image of 2005 it is as sharp as a foreground star; other stars may hide within 2.6 parsecs. It is no glowing gas cloud: Hα is far too broad, and doubly ionised oxygen is absent. A sky survey plate of 1950 already shows it, so it is no nova or supernova.

**Which type?** For a B[e] supergiant speak the warm dust seen by Spitzer and glowing calcium at 730 nm: no confirmed luminous blue variable in Humphreys et al. (2017, ApJ 836, 64) shows either. Against it, neutral oxygen at 630 nm, usual for that type, is at most weak, and forbidden iron is not seen. The swing suits a luminous blue variable. Broad Hα wings and a narrow dip, perhaps a slow wind (about 150 km/s), occur in both types.

**Limits.** The star was redder when faint. A classical luminous blue variable does the opposite (Weis & Bomans 2020, Galaxies 8, 20); a thinning veil of dust would look like this. There is only one spectrum; temperature and mass are unknown.

A near-infrared spectrum would help decide: carbon monoxide at 2.3 µm would point to the disc of a B[e] supergiant. Visible spectra in the bright and the faint state would show whether the star itself changes, as a luminous blue variable must.
