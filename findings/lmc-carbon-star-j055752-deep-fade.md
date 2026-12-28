---
id: lmc-carbon-star-j055752-deep-fade
name: "A carbon star in the Large Magellanic Cloud that sank to a 170th of its light (2MASS J05575213-6527148)"
short_description: "Gaia and VISTA each saw a carbon star in the Large Magellanic Cloud fade deeply behind what looks like soot"
claim: "Gaia saw the carbon star 2MASS J05575213-6527148 fall by 5.6 mag during 2017, to a 170th of its light; VISTA independently shows the same fade in the infrared (4.4 mag at 1.25 microns, 2.7 mag at 2.1 microns), as does NEOWISE (1.1 mag at 3.4 microns), and the star is missing from SkyMapper's image of 14 February 2018. The fade shrinks with wavelength as it would behind fine soot, and OGLE-IV caught the end of an earlier one in 2010: a candidate DY Persei star; R Coronae Borealis, the tag of Gaia DR4's automatic sorter, is less likely because the star has the colours of DY Persei and of ordinary carbon giants, and such a giant behind dust stays possible."
claim_type: archival candidate
kind: variable-star-candidate
uat:
  - R Coronae Borealis variable stars
  - Carbon stars
  - Circumstellar dust
  - Large Magellanic Cloud
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 90
  survey: auto
  figure: "findings/assets/lmc-carbon-star-j055752-deep-fade/figure.webp"
  figure_caption: "Top: light of the star in magnitudes below its usual level; the first fade ended in 2011, the second began in spring 2017. Middle: SkyMapper images of 10 seconds, the star's place circled. Bottom: depth of the fade in early March 2018 against wavelength. The dashed line is light blocked in inverse proportion to wavelength, as by very fine grains, scaled to VISTA's J value."
coords:
  ra_deg: 89.467261
  dec_deg: -65.454147
  epoch_mjd: null
identifiers:
  - "2MASS J05575213-6527148"
  - "LMC-BM 46-3"
  - "Gaia DR4 4755949644880473600"
  - "Gaia DR3 4755949644880473600"
  - "VMC J055752.14-652714.95"
  - "OGLE LMC571.25.5430"
  - "TIC 149932430"
  - "AllWISE J055752.14-652715.0"
  - "DENIS J055752.1-652715"
  - "DCMC J055752.13-652715.3"
summary_rows:
  - label: Gaia, visible light
    value: "5.6 mag fainter on 13 December 2017"
    dim: "a 170th of its usual light, near Gaia's limit, so perhaps deeper; at the steepest 1.4 mag in 30 days. Usual G 15.4"
  - label: VISTA, infrared
    value: "4.4 mag in J, 2.7 mag in Ks"
    dim: "J on 7 January 2018, Ks on 23 November 2017; 16 Ks points. Eight neighbours steady to 0.05 mag in Ks"
  - label: NEOWISE, 3.4 and 4.6 microns
    value: "1.1 and 0.5 mag"
    dim: "11 September 2017; 1.0 and 0.3 mag on 4 March 2018"
  - label: SkyMapper, i
    value: "not seen on 14 February 2018"
    dim: "at least 4.1 mag fainter than in 2014 (3 sigma)"
  - label: Earlier fade
    value: "2010"
    dim: "OGLE-IV: I 16.8 in March 2010, 14.1 from August 2011"
  - label: Known before
    value: "carbon star; tagged R CrB by Gaia DR4's sorter"
    dim: "Class probability 0.96. VSX: slow irregular. OGLE-IV: semi-regular, 178 days"
  - label: Speaks against R CrB
    value: "colours like those of DY Persei"
    dim: "J−H 1.22, H−K 0.74, BP−RP 3.05 (DY Persei 1.18, 0.78, 3.01). Ordinary carbon giants look the same"
  - label: Not tested
    value: "hydrogen"
    dim: "R CrB stars have almost none, ordinary carbon giants plenty"
viewer_data:
  # graph drawn from findings/code/lmc-carbon-star-j055752-deep-fade/lightcurve.csv
  export_pill: "Deep fade of a carbon star in the Large Magellanic Cloud, from Gaia, VISTA, NEOWISE, SkyMapper and OGLE-IV"
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "OGLE-IV"
      color: "#1d4ed8"
      style: "points"
      points: [[2010.1758, 16.774], [2010.1785, 16.798], [2010.1839, 16.568], [2010.1866, 16.636], [2010.1893, 16.708], [2010.1945, 16.567], [2010.1975, 16.633], [2010.2002, 16.572], [2010.203, 16.383], [2010.2084, 16.528], [2010.2139, 16.424], [2010.2248, 16.293], [2010.2303, 16.293], [2010.2385, 16.253], [2010.2466, 16.251], [2010.2547, 16.223], [2010.2631, 15.997], [2010.2685, 16.101], [2010.2714, 16.161], [2010.274, 16.128], [2010.2794, 16.132], [2010.285, 16.116], [2010.2957, 16.079], [2010.2986, 16.046], [2010.3041, 16.007], [2010.3096, 15.984], [2010.3175, 16.019], [2010.3232, 15.998], [2010.3422, 15.971], [2010.345, 15.965], [2010.3478, 15.917], [2010.3505, 15.918], [2010.3533, 16.005], [2010.3587, 15.945], [2010.3834, 15.849], [2010.397, 15.845], [2010.6554, 14.958], [2010.6746, 14.886], [2010.6801, 14.87], [2010.6965, 14.82], [2010.7074, 14.793], [2010.7075, 14.788], [2010.7127, 14.78], [2010.7264, 14.767], [2010.743, 14.75], [2010.7484, 14.739], [2010.7566, 14.74], [2010.7676, 14.722], [2010.7704, 14.722], [2010.7759, 14.736], [2010.7811, 14.738], [2010.7839, 14.726], [2010.7894, 14.733], [2010.7922, 14.742], [2010.7949, 14.73], [2010.8002, 14.73], [2010.8031, 14.735], [2010.8058, 14.746], [2010.8112, 14.753], [2010.8169, 14.741], [2010.8221, 14.755], [2010.8468, 14.768], [2010.8549, 14.77], [2010.8604, 14.786], [2010.8659, 14.779], [2010.8713, 14.794], [2010.8768, 14.785], [2010.888, 14.773], [2010.8935, 14.794], [2010.9016, 14.724], [2010.9069, 14.765], [2010.9098, 14.783], [2010.9126, 14.764], [2010.915, 14.759], [2010.9181, 14.737], [2010.9209, 14.76], [2010.9261, 14.743], [2010.9454, 14.701], [2010.9509, 14.692], [2010.9563, 14.673], [2010.9619, 14.668], [2010.9674, 14.652], [2010.9784, 14.627], [2010.9839, 14.612], [2010.9865, 14.612], [2010.9893, 14.606], [2010.9921, 14.607], [2010.9948, 14.604], [2010.9975, 14.589], [2011.0003, 14.582], [2011.0029, 14.58], [2011.0085, 14.578], [2011.0112, 14.571], [2011.0193, 14.559], [2011.0222, 14.548], [2011.0246, 14.558], [2011.0277, 14.562], [2011.0304, 14.556], [2011.0359, 14.552], [2011.0386, 14.553], [2011.0414, 14.552], [2011.044, 14.546], [2011.0468, 14.547], [2011.0494, 14.537], [2011.0522, 14.536], [2011.055, 14.532], [2011.0576, 14.541], [2011.0629, 14.523], [2011.0684, 14.532], [2011.074, 14.531], [2011.0767, 14.521], [2011.0822, 14.522], [2011.0849, 14.521], [2011.0877, 14.51], [2011.0904, 14.504], [2011.0958, 14.492], [2011.0987, 14.494], [2011.1014, 14.494], [2011.1151, 14.483], [2011.1205, 14.465], [2011.1232, 14.461], [2011.1368, 14.466], [2011.1423, 14.458], [2011.1451, 14.453], [2011.1668, 14.441], [2011.1695, 14.436], [2011.175, 14.42], [2011.1832, 14.436], [2011.1886, 14.437], [2011.1914, 14.427], [2011.1968, 14.42], [2011.2077, 14.42], [2011.2131, 14.425], [2011.2185, 14.422], [2011.2241, 14.425], [2011.2295, 14.436], [2011.235, 14.438], [2011.2405, 14.432], [2011.2461, 14.43], [2011.2488, 14.436], [2011.2515, 14.427], [2011.257, 14.438], [2011.2597, 14.449], [2011.2679, 14.448], [2011.2842, 14.486], [2011.2924, 14.493], [2011.298, 14.524], [2011.3062, 14.542], [2011.3089, 14.56], [2011.3144, 14.554], [2011.3171, 14.579], [2011.3307, 14.603], [2011.3362, 14.604], [2011.3417, 14.629], [2011.3526, 14.664], [2011.3581, 14.683], [2011.3608, 14.682], [2011.3635, 14.68], [2011.369, 14.696], [2011.3745, 14.72], [2011.3771, 14.721], [2011.3963, 14.769], [2011.6384, 14.149], [2011.6575, 14.092], [2011.6657, 14.073], [2011.6849, 14.04], [2011.6958, 14.034], [2011.704, 14.021], [2011.7122, 14.024], [2011.7177, 14.015], [2011.723, 14.02], [2011.7312, 14.02], [2011.7368, 14.037], [2011.7422, 14.031], [2011.7477, 14.029], [2011.7505, 14.037], [2011.7587, 14.035], [2011.767, 14.04], [2011.7998, 14.082], [2011.808, 14.078], [2011.8162, 14.088], [2011.8244, 14.09], [2011.8269, 14.088], [2011.8326, 14.09], [2011.8408, 14.098], [2011.8434, 14.104], [2011.8463, 14.111], [2011.8518, 14.106], [2011.8571, 14.113], [2011.868, 14.109], [2011.8764, 14.111], [2011.8791, 14.113], [2011.8846, 14.123], [2011.8953, 14.127], [2011.9008, 14.13], [2011.9038, 14.136], [2011.9064, 14.134], [2011.912, 14.14], [2011.9174, 14.136], [2011.9202, 14.135], [2011.9229, 14.135], [2011.9254, 14.136], [2011.9281, 14.142], [2011.9311, 14.142], [2011.9339, 14.128], [2011.9366, 14.131], [2011.9393, 14.135], [2011.9421, 14.131], [2011.9448, 14.133], [2011.9475, 14.136], [2011.9503, 14.137], [2011.953, 14.138], [2011.9556, 14.144], [2011.9584, 14.143], [2011.9611, 14.141], [2011.9639, 14.141], [2011.9667, 14.151], [2011.9694, 14.138], [2011.9721, 14.147], [2011.9831, 14.144], [2011.9859, 14.142], [2011.9886, 14.154], [2011.9913, 14.153], [2011.9941, 14.157], [2011.9968, 14.163], [2011.9995, 14.158], [2012.0049, 14.159], [2012.0079, 14.164], [2012.0132, 14.169], [2012.016, 14.172], [2012.0188, 14.18], [2012.0268, 14.19], [2012.0296, 14.187], [2012.0324, 14.18], [2012.0352, 14.197], [2012.0378, 14.193], [2012.0407, 14.183], [2012.0433, 14.193], [2012.046, 14.191], [2012.0488, 14.186], [2012.0542, 14.202], [2012.0569, 14.192], [2012.0597, 14.186], [2012.0621, 14.191], [2012.0649, 14.198], [2012.0678, 14.195], [2012.0704, 14.186], [2012.0733, 14.202], [2012.0761, 14.178], [2012.0788, 14.19], [2012.0843, 14.185], [2012.087, 14.176], [2012.0896, 14.188], [2012.0924, 14.189], [2012.0951, 14.183], [2012.0976, 14.188], [2012.1006, 14.185], [2012.1029, 14.176], [2012.1086, 14.184], [2012.1114, 14.174], [2012.1143, 14.175], [2012.1169, 14.171], [2012.1198, 14.16], [2012.1225, 14.152], [2012.1252, 14.156], [2012.128, 14.149], [2012.1335, 14.132], [2012.1361, 14.151], [2012.1389, 14.149], [2012.1412, 14.142], [2012.147, 14.132], [2012.1499, 14.129], [2012.1526, 14.13], [2012.1553, 14.13], [2012.1577, 14.129], [2012.1608, 14.117], [2012.1635, 14.104], [2012.1716, 14.12], [2012.1744, 14.12], [2012.1772, 14.112], [2012.1798, 14.121], [2012.1826, 14.119], [2012.1854, 14.112], [2012.188, 14.113], [2012.1908, 14.116], [2012.1936, 14.118], [2012.199, 14.118], [2012.2017, 14.123], [2012.2045, 14.115], [2012.207, 14.122], [2012.2099, 14.122], [2012.2126, 14.134], [2012.2152, 14.134], [2012.2181, 14.129], [2012.2236, 14.135], [2012.2263, 14.133], [2012.229, 14.136], [2012.2318, 14.14], [2012.2344, 14.138], [2012.2371, 14.131], [2012.2398, 14.138], [2012.2427, 14.134], [2012.2453, 14.129], [2012.2481, 14.135], [2012.2509, 14.139], [2012.2536, 14.13], [2012.2564, 14.141], [2012.2591, 14.137], [2012.2618, 14.144], [2012.2646, 14.159], [2012.2673, 14.138], [2012.27, 14.152], [2012.2753, 14.152], [2012.2833, 14.162], [2012.2891, 14.162], [2012.2972, 14.176], [2012.3027, 14.157], [2012.3055, 14.17], [2012.3082, 14.176], [2012.3137, 14.178], [2012.3273, 14.173], [2012.3301, 14.181], [2012.3328, 14.202], [2012.341, 14.185], [2012.3492, 14.192], [2012.3573, 14.213], [2012.3682, 14.212], [2012.382, 14.221], [2012.3902, 14.23], [2012.3957, 14.246], [2012.4175, 14.264], [2012.4311, 14.283]]
    - label: "Gaia"
      color: "#c83232"
      style: "points"
      points: [[2014.8489, 17.358], [2014.8489, 15.636, 0.001], [2014.8489, 14.147], [2015.0171, 17.345], [2015.0171, 15.66, 0.001], [2015.0171, 14.171], [2015.0924, 17.259], [2015.0924, 15.578, 0.001], [2015.0924, 14.097], [2015.1855, 17.253], [2015.1855, 15.587, 0.002], [2015.1855, 14.114], [2015.3591, 17.247], [2015.3591, 15.854, 0.035], [2015.3591, 14.071], [2015.5358, 16.996], [2015.5358, 15.371, 0.001], [2015.5358, 13.909], [2015.6144, 16.986], [2015.6144, 15.372, 0.001], [2015.6144, 13.901], [2015.7116, 17.054], [2015.7116, 15.419, 0.002], [2015.7116, 13.958], [2015.8826, 17.164], [2015.8826, 15.478, 0.002], [2015.8826, 14.006], [2015.9586, 16.994], [2015.9586, 15.377, 0.008], [2015.9586, 13.907], [2016.0505, 16.962], [2016.0505, 15.33, 0.002], [2016.0505, 13.867], [2016.1261, 16.893], [2016.1261, 15.304, 0.001], [2016.1261, 13.84], [2016.2199, 17.038], [2016.2199, 15.432, 0.002], [2016.2199, 13.957], [2016.2964, 17.136], [2016.2964, 15.493, 0.001], [2016.2964, 14.014], [2016.3941, 17.244], [2016.3941, 15.546, 0.002], [2016.3941, 14.066], [2016.4721, 16.812], [2016.4721, 15.375, 0.001], [2016.5713, 16.571], [2016.5713, 15.11, 0.001], [2016.5713, 13.667], [2016.9163, 17.022], [2016.9163, 15.385, 0.001], [2016.9163, 13.922], [2016.9921, 16.729], [2016.9921, 15.219, 0.001], [2016.9921, 13.77], [2017.0841, 16.694], [2017.0841, 15.192, 0.002], [2017.0841, 13.757], [2017.1598, 16.931], [2017.1598, 15.4, 0.002], [2017.1598, 13.944], [2017.2542, 17.432], [2017.2542, 15.773, 0.002], [2017.2542, 14.308], [2017.3309, 17.773], [2017.3309, 16.08, 0.008], [2017.3309, 14.59], [2017.5074, 17.801], [2017.5074, 16.345, 0.002], [2017.5074, 14.907], [2017.6066, 18.894], [2017.6066, 17.295, 0.003], [2017.6066, 15.853], [2017.6847, 20.364], [2017.6847, 18.643, 0.016], [2017.6847, 17.131], [2017.95, 21.987], [2017.95, 20.967, 0.04], [2017.95, 19.233], [2018.1936, 20.222, 0.017], [2018.1936, 19.055], [2018.2892, 20.542], [2018.2892, 19.541, 0.022], [2018.2892, 17.815], [2018.3659, 21.338], [2018.3659, 19.059, 0.008], [2018.3659, 17.073], [2018.465, 21.175], [2018.465, 18.419, 0.01], [2018.465, 16.877], [2018.5432, 19.836], [2018.5432, 17.847, 0.006], [2018.5432, 16.31], [2018.6417, 18.89], [2018.6417, 17.211, 0.04], [2018.6417, 15.727], [2018.7197, 18.59], [2018.7197, 16.897, 0.002], [2018.7197, 15.391], [2018.8148, 18.58], [2018.8148, 16.839, 0.005], [2018.8148, 15.319], [2018.8914, 18.653], [2018.8914, 16.837, 0.011], [2018.8914, 15.325], [2018.9836, 18.751], [2018.9836, 16.755, 0.005], [2018.9836, 15.241], [2019.0589, 18.382], [2019.0589, 16.573, 0.002], [2019.0589, 15.054], [2019.1519, 18.071], [2019.1519, 16.297, 0.003], [2019.1519, 14.625], [2019.3238, 17.963], [2019.3238, 16.202, 0.003], [2019.3238, 14.685], [2019.4011, 18.013], [2019.4011, 16.216, 0.003], [2019.4011, 14.704], [2019.5003, 18.02], [2019.5003, 16.207, 0.003], [2019.5003, 14.696], [2019.5648, 17.918], [2019.5648, 16.136, 0.003], [2019.5648, 14.628], [2019.6628, 16.579], [2019.6628, 16.067, 0.002], [2019.6628, 14.147], [2019.7404, 17.905], [2019.7404, 16.099, 0.002], [2019.7404, 14.594], [2019.8357, 17.938], [2019.8357, 16.149, 0.003], [2019.8357, 14.631], [2019.91, 17.938], [2019.91, 16.163, 0.002], [2019.91, 14.663]]
    - label: "NEOWISE"
      color: "#d97706"
      style: "points"
      points: [[2014.1798, 9.477, 0.001], [2014.1798, 9.076, 0.001], [2014.6979, 9.4, 0.001], [2014.6979, 9.024, 0.001], [2015.1724, 9.347, 0.001], [2015.1724, 9.008, 0.001], [2015.6832, 9.333, 0.001], [2015.6832, 8.963, 0.001], [2016.1647, 9.297, 0.001], [2016.1647, 8.933, 0.001], [2016.6959, 9.271, 0.001], [2016.6959, 8.939, 0.003], [2017.166, 9.367, 0.003], [2017.166, 9.021, 0.002], [2017.6953, 10.411, 0.009], [2017.6953, 9.482, 0.004], [2018.1718, 10.354, 0.003], [2018.1718, 9.357, 0.003], [2018.693, 9.701, 0.004], [2018.693, 9.086, 0.002], [2019.2045, 9.557, 0.002], [2019.2045, 9.029, 0.003], [2019.6975, 9.445, 0.001], [2019.6975, 8.947, 0.001], [2020.1866, 9.406, 0.003], [2020.1866, 8.955, 0.003], [2020.6962, 9.323, 0.002], [2020.6962, 8.933, 0.002], [2021.165, 9.435, 0.002], [2021.165, 9.018, 0.003], [2021.6968, 9.462, 0.001], [2021.6968, 9.069, 0.001], [2022.1991, 9.498, 0.002], [2022.1991, 9.111, 0.004], [2022.6963, 9.416, 0.001], [2022.6963, 9.045, 0.002], [2023.1796, 9.383, 0.003], [2023.1796, 9.015, 0.006], [2023.6952, 9.425, 0.002], [2023.6952, 9.062, 0.001], [2024.1443, 9.454, 0.004], [2024.1443, 9.105, 0.004]]
    - label: "SkyMapper"
      color: "#047857"
      style: "points"
      points: [[2014.9624, 18.022, 0.046], [2014.9624, 14.627, 0.009], [2014.9624, 16.071, 0.026], [2014.9624, 13.928, 0.007], [2014.965, 18.017, 0.088], [2014.965, 14.626, 0.018], [2014.965, 13.92, 0.004], [2014.9678, 14.652, 0.008], [2014.9678, 16.026, 0.018], [2014.9678, 13.928, 0.007], [2015.1565, 14.544, 0.003], [2015.1565, 13.851, 0.008], [2015.91, 14.418, 0.006], [2019.1513, 18.607, 0.018], [2019.2495, 18.515, 0.012], [2019.2496, 16.646, 0.012], [2019.7048, 15.057, 0.007], [2019.7048, 14.285, 0.005], [2019.795, 15.093, 0.014], [2019.795, 16.634, 0.127], [2019.795, 14.318, 0.003], [2019.8059, 18.408, 0.033], [2019.9316, 15.099, 0.007], [2019.9316, 14.327, 0.004], [2020.7095, 17.522, 0.233], [2020.7096, 15.995, 0.031], [2020.7423, 14.63, 0.005], [2020.7423, 13.913, 0.004], [2021.0677, 14.97, 0.021]]
    - label: "VISTA"
      color: "#7c3aed"
      style: "points"
      points: [[2014.1619, 10.743, 0.001], [2017.8941, 18.194, 0.02], [2017.8942, 12.911, 0.003], [2017.9158, 18.191, 0.019], [2017.916, 18.188, 0.019], [2017.9455, 12.856, 0.002], [2018.0169, 16.613, 0.008], [2018.017, 16.615, 0.008], [2018.0171, 17.931, 0.016], [2018.0172, 16.61, 0.01], [2018.0305, 16.599, 0.009], [2018.0416, 12.73, 0.002], [2018.0663, 17.726, 0.021], [2018.0664, 16.256, 0.011], [2018.1454, 12.481, 0.002], [2018.1535, 15.995, 0.006], [2018.1536, 12.453, 0.002], [2018.1536, 17.255, 0.01], [2018.1537, 15.993, 0.006], [2018.1646, 12.42, 0.002], [2018.1891, 12.368, 0.002], [2018.2411, 12.264, 0.002], [2018.293, 12.12, 0.002], [2018.6855, 11.431, 0.001], [2018.7347, 11.038, 0.001], [2018.7837, 10.783, 0.001], [2018.7864, 11.22, 0.001], [2022.2493, 10.486, 0.001], [2022.9421, 10.379, 0.001]]
reproduce:
  command: "python3 findings/code/lmc-carbon-star-j055752-deep-fade/verify.py"
  files:
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/README.md
      label: "What each file is, tests and limits"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/verify.py
      label: "Recomputes the quoted numbers (standard library, a second)"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/lightcurve.csv
      label: "Light in Gaia, VISTA, NEOWISE, SkyMapper and OGLE-IV, 2010 to 2024"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/older.csv
      label: "Infrared brightness before 2014 from 2MASS, DENIS and AllWISE"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/colours.csv
      label: "Colours of the star, DY Persei, 28 known R CrB stars and 147 carbon stars"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/comparison_stars.csv
      label: "Eight ordinary stars nearby on the same VISTA nights"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/skymapper_i.csv
      label: "Counts of the star, of empty spots and of a neighbour in six SkyMapper images"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/cutouts.csv
      label: "Three SkyMapper cutouts shown in the figure"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/spectra.csv
      label: "Gaia DR4 low-resolution spectrum of the star and of an M giant"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/results.csv
      label: "All measured numbers"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/measure.py
      label: "Makes results.csv (standard library)"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/make_figure.py
      label: "Draws the figure"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 epoch photometry and low-resolution spectrum; VMC DR7 photometry night by night (ESO catalogue facility); NEOWISE single exposures (IRSA); SkyMapper DR4 photometry and images; OGLE-IV light curve (Gaia South Ecliptic Pole field); 2MASS and Gaia DR3 colours of comparison stars"
credit:
  observed_by: "ESA Gaia; ESO VISTA (VMC survey); NASA WISE and NEOWISE; SkyMapper Southern Survey; OGLE; 2MASS; DENIS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Carbon star: Blanco and McCarthy 1990. Variable star: OGLE-IV (Soszynski et al. 2012) and Gaia DR2 to DR4; VMC DR7 lists it as variable in Ks. R CrB tag: Gaia DR4 variability classification. The fade in four telescopes together, and the one of 2010: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; VMC; NEOWISE; SkyMapper; OGLE"
  release: "Gaia DR4; VMC DR7; NEOWISE, 2014 to 2024; SkyMapper DR4; OGLE-IV GSEP, 2010 to 2012"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, ESO and the VMC team (Cioni et al. 2011, A&A 527, A116), NASA/JPL-Caltech/NEOWISE, the SkyMapper Southern Survey (ANU) and OGLE (Soszynski et al. 2012, AcA 62, 219)"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR3 and DR4 classes", "VSX (VizieR copy)", "SIMBAD", "R CrB lists of 2020, 2022, 2024 and 2026", "OGLE-IV", "VMC DR7 lists of variable stars", "all VizieR tables at the position", "Gaia alerts", "yearly transient lists 2000 to 2026", "NASA ADS", "Zenodo", "web search", "Skydex"]
  result: "Known carbon star with five papers in SIMBAD, all catalogues. Gaia DR4's sorter tags it R CrB (0.96), Gaia DR3's calls it a long-period variable, VSX (VizieR copy) slow irregular, OGLE-IV (J/AcA/62/219) semi-regular with 178.1 days; OGLE's remarks don't mention the fade of 2010. VMC DR7 lists it as variable with a range of 2.5 mag in Ks and gives no type; it is not in VMC's lists of AGB and long-period variables. It is not in the 2,356 R CrB candidates of J/A+A/635/A14 (chosen by infrared colours that leave out ordinary carbon stars), in J/A+A/667/A83 or in the HdC catalogue of November 2026 (doi:10.5281/zenodo.24200207, no DY Per stars in it). No transient alert within 30 arcsec. NASA ADS full text (23 December 2026): no paper on it under its catalogue names. We found no earlier report of either fade. Full log: findings/code/lmc-carbon-star-j055752-deep-fade/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In 2017 a giant star in the Large Magellanic Cloud, long known as a carbon star, sank to a 170th of its light within months and then climbed back. Most likely it puffed out a cloud of soot that hid it. Gaia DR4's automatic sorter already tags it as an R Coronae Borealis (R CrB) star; we add that three other telescopes saw the fade, and that it had happened before. Its colours fit the cooler DY Persei stars better.

## Introduction

R CrB stars have almost no hydrogen, are probably merged white dwarfs, and fade without warning when soot forms in front of them. DY Persei stars are cooler: relatives, or just ordinary carbon giants (arXiv:2303.12436). Ordinary ones can hide in dust too: about a third of those that pulsate as Miras do (arXiv:astro-ph/0603504).

## Methods

We compared Gaia's light with public photometry of VISTA (VMC survey), NEOWISE and OGLE-IV, and measured the star in SkyMapper's images. The usual infrared level comes from 2MASS and DENIS and is good to 0.2 mag. Eight ordinary stars nearby stayed steady to 0.05 mag in Ks on the same VISTA nights.

## Results

**One fade, four telescopes.**

| Telescope | Wavelength (µm) | Deepest seen (mag) | Early March 2018 (mag) | Expected behind fine soot |
|---|---|---|---|---|
| Gaia G | 0.7 | 5.6, 13 Dec 2017 | 4.9 | 6.6 |
| SkyMapper i | 0.8 | at least 4.1, 14 Feb 2018 | | |
| VISTA J | 1.25 | 4.4, 7 Jan 2018 | 3.8 | 3.8 (set) |
| VISTA Ks | 2.1 | 2.7, 23 Nov 2017 | 2.2 | 2.2 |
| NEOWISE | 3.4 | 1.1, 11 Sep 2017 | 1.0 | 1.4 |
| NEOWISE | 4.6 | 0.5, 11 Sep 2017 | 0.3 | 1.0 |

The infrared fade is the same event: NEOWISE saw the star normal in March 2017, dimmed in September 2017 and March 2018, and most of the way back in September 2018. VISTA watched it brighten by 1.9 mag from November 2017 to September 2018.

**An earlier fade.** OGLE-IV's first image, in March 2010, shows the star at I = 16.8. It rose to 14.1 by August 2011. AllWISE, in 2010, has it 0.6 mag too faint at 3.4 µm.

## Discussion

- **Why does the infrared fade, when soot should glow there?** Soot in the line of sight blocks infrared light too, only less. Light loss in inverse proportion to wavelength, as for very fine grains, fits Ks once scaled to J. At 3.4 and 4.6 µm the star is brighter than that: the glow of warm soot probably fills part of the gap. In visible light too it is brighter than expected, perhaps through scattered light.
- **Open:** at 3.4 µm the star had already lost its full 1.1 mag in September 2017, when Gaia had seen only 3.3. A glow that grew later could explain it; we can't show that.
- **Against R CrB:** the star has the colours of DY Persei, which are also those of ordinary carbon giants. The 28 known R CrB stars of the two Magellanic Clouds with 2MASS colours are at least a magnitude fainter in Ks and, for the 27 Gaia measured, bluer in BP−RP; the four with a similar J−H have far redder H−K, from hot dust. OGLE-IV's period of 178 days is also long for an R CrB star (usually 40 to 100 days, arXiv:2012.11629).
- **For the R CrB family:** the steep fall (up to 1.4 mag in 30 days), the slow return, small swings in between (0.5 mag) and a second fade within eight years.

One infrared spectrum (Ks 10.2) would decide: cool R CrB stars and DY Persei itself show heavy oxygen (¹⁸O) in the CO bands at 2.3 µm, ordinary carbon giants almost none (arXiv:2303.12436). In blue light, where hydrogen's CH band lies, the star is very faint.
