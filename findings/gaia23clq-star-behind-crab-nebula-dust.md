---
id: gaia23clq-star-behind-crab-nebula-dust
name: "A dusty filament of the Crab Nebula is probably passing in front of a star (Gaia23clq)"
short_description: "Gaia and ZTF independently detected deep fades of a star at the tip of a dusty filament of the Crab Nebula"
claim: "Gaia and ZTF independently detected the same fade of a star 56 arcseconds from the Crab pulsar in September 2023 (1.35 mag in G, 1.15 in r), and Hubble alone shows an earlier one of 0.42 mag in March 2012. The likely cause is dust in a filament of the Crab Nebula that has moved onto the star; if the star lies behind the nebula, which is probable but not proven, the filament's brightest part should cross it in about 2030 to 2038."
claim_type: characterization
kind: Star dimmed by dust of a supernova remnant
uat:
  - Supernova remnants
  - Interstellar dust extinction
  - Stellar occultation
  - Variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/gaia23clq-star-behind-crab-nebula-dust/figure.webp"
  figure_caption: "Top: the filament in the light of neutral oxygen in 1999 and 2024 (Hubble) and at 21 micrometres (Webb); the circle marks the star. Middle: the star from 2010 to 2026. Below left: the drop of September 2023; the bar spans the range of the green value. Below right: brightness of the gas that passes the star, read from old images and the measured motion; grey: when the star was dimmed."
coords:
  ra_deg: 83.61764
  dec_deg: 22.00854
  epoch_mjd: null
identifiers:
  - "Gaia23clq"
  - "AT 2023tfp"
  - "ZTF22abmstyc"
  - "Gaia DR4 3403818138212572032"
  - "Gaia DR3 3403818138212572032"
  - "2MASS J05342822+2200307"
summary_rows:
  - label: September 2023
    value: "1.35 mag in G, 1.15 in r"
    dim: "Gaia and ZTF, one day apart; about 2 to 2.5 in g"
  - label: March 2012
    value: "0.42 ± 0.02 mag"
    dim: "Hubble alone, 550 nm"
  - label: Gas at the star
    value: "0.071 arcsec per year"
    dim: "670 km/s across the sky at 2 kpc; receding at about 570 km/s"
  - label: Forecast
    value: "about 2030 to 2038"
    dim: "The brightest gas of the filament crosses the star, peak near 2033 to 2036"
  - label: Star
    value: "G 16.86"
    dim: "Type unknown: no spectrum known to us. Behind the nebula at 1.5 standard errors"
reproduce:
  command: "python3 findings/code/gaia23clq-star-behind-crab-nebula-dust/verify.py"
  files:
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/results.json
      label: "Measured values that verify.py takes as given"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/ztf.csv
      label: "ZTF light curves of the star and a neighbour star"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gaia_alerts.csv
      label: "Gaia light curve from the alert page"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_f550m.csv
      label: "Hubble brightness of the star and a neighbour, 2010 to 2016"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_2024.csv
      label: "Hubble, February 2024 against 2015, seven stars"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_1994_2008.csv
      label: "Hubble brightness of the star, 1994 to 2008, and three narrow bands in 2024"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/soar.csv
      label: "SOAR images of 2010 to 2013"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/jwst_stars.csv
      label: "JWST brightness of the star and its neighbours, 1.6 to 11.3 micrometres"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/sitelle_spectrum.csv
      label: "CFHT SITELLE spectrum at the star and around it"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gas_path.csv
      label: "Brightness of the gas along the way to the star, 2008 to 2042"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/map_oi_1999.csv
      label: "Oxygen gas around the star, Hubble 1999"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/map_oi_2024.csv
      label: "Oxygen gas around the star, Hubble 2024"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/map_jwst_21um_2023.csv
      label: "JWST image at 21 micrometres, 2023"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gaia_dr4_stars_near_crab.csv
      label: "Gaia DR4 stars brighter than G 17.5 within 2.5 arcminutes"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gaia_fading_alerts.csv
      label: "Fading alerts of Gaia for stars brighter than G 17.5"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/image_measurements.py
      label: "From the Hubble and JWST images to maps, brightness and gas path"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/early_hubble.py
      label: "From the Hubble exposures of 1994 to 2008 to the table"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_1999.py
      label: "The Hubble image of 24 October 1999 with full pixels in the star"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/sitelle_reader.py
      label: "Reads the few needed pixels of the public SITELLE cube and fits the velocity"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/soar_photometry.py
      label: "From the SOAR images to the table"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/searches.json
      label: "Log of the catalogue, archive and literature searches"
  data_inputs: "Gaia Science Alerts; Gaia DR4; ZTF light curves (IRSA); Hubble programmes 5206, 5354, 6129, 7407, 8222, 11234, 12434, 12748, 12912, 13109, 13196, 13510, 13772, 14329 and 17500 and JWST programme 1714 (MAST); CFHT SITELLE cube 2826976 (CADC); SOAR images (NOIRLab Astro Data Archive)"
credit:
  observed_by: "ESA Gaia; ZTF; NASA/ESA Hubble; NASA/ESA/CSA JWST; CFHT; SOAR"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "The fade of September 2023: Gaia Science Alerts (Gaia23clq, AT 2023tfp). The fade of 2012, the filament at the star and the forecast: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; ZTF; Hubble; JWST"
  release: "Gaia Science Alerts, Gaia DR4, ZTF public light curves, MAST archive in December 2026"
  usage_rules: "Public data. Cite ESA Gaia, DPAC and the Photometric Science Alerts Team, ZTF and IRSA, the Hubble and JWST programmes through MAST, CFHT and CADC, SOAR and NOIRLab"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv", "SIMBAD (Harvard mirror)", "VizieR", "VSX (VizieR copy)", "Gaia Science Alerts", "Skydex"]
  result: "Known: the Gaia alert of September 2023 (dimming and reddening of a source in the Crab), the same object as AT 2023tfp and ZTF22abmstyc, and a VSX entry with the guess NL/VY: (cataclysmic). NASA ADS has only the discovery report of the alert. SIMBAD lists a plain star. The fade of 2012, the filament at the star and the forecast were found nowhere. No spectrum of the star in the archives of MAST, ESO, Keck, Gemini, CADC and LAMOST. Full log: findings/code/gaia23clq-star-behind-crab-nebula-dust/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/gaia23clq-star-behind-crab-nebula-dust/ztf.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "ZTF r (mag)"
    invert_y: true
    series:
    - label: "ZTF r"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.2659, 16.944], [2018.2687, 16.912], [2018.2742, 16.905], [2018.2743, 16.931], [2018.6119, 16.88], [2018.6201, 16.865], [2018.6366, 16.885], [2018.6446, 16.857], [2018.6528, 16.901], [2018.6612, 16.923], [2018.6692, 16.861], [2018.6776, 16.901], [2018.6859, 16.87], [2018.6941, 16.89], [2018.7023, 16.872], [2018.7105, 16.893], [2018.7215, 16.861], [2018.7297, 16.884], [2018.732, 16.867], [2018.7321, 16.854], [2018.7623, 16.879], [2018.8306, 16.986], [2018.8333, 16.852], [2018.8333, 16.855], [2018.8359, 16.911], [2018.8359, 16.915], [2018.8361, 16.913], [2018.8389, 16.879], [2018.847, 16.936], [2018.8471, 16.93], [2018.8497, 16.838], [2018.8497, 16.865], [2018.8551, 17.277], [2018.8551, 17.022], [2018.8552, 17.008], [2018.8579, 16.977], [2018.8579, 16.988], [2018.8634, 16.937], [2018.8687, 17.027], [2018.8687, 16.99], [2018.8716, 16.894], [2018.8716, 16.868], [2018.8716, 16.918], [2018.8825, 16.863], [2018.8825, 16.793], [2018.8881, 16.866], [2018.9016, 16.908], [2018.9019, 16.857], [2018.9019, 16.878], [2018.9042, 16.941], [2018.9044, 16.864], [2018.9207, 16.893], [2018.9208, 16.866], [2018.9208, 16.92], [2018.9209, 16.865], [2018.9261, 16.964], [2018.9261, 16.968], [2018.9399, 16.874], [2018.9481, 16.965], [2018.9563, 16.897], [2018.9644, 16.874], [2018.9648, 16.894], [2018.9783, 16.883], [2018.9892, 16.952], [2018.9944, 16.898], [2018.9944, 16.905], [2019.0082, 16.915], [2019.0163, 16.883], [2019.0191, 16.945], [2019.0192, 16.886], [2019.0247, 16.88], [2019.0273, 16.913], [2019.0548, 16.881], [2019.0548, 16.899], [2019.0602, 16.908], [2019.063, 16.879], [2019.063, 16.878], [2019.0657, 16.908], [2019.0657, 16.864], [2019.0712, 16.921], [2019.0712, 16.947], [2019.0818, 16.843], [2019.1039, 16.869], [2019.1148, 16.891], [2019.1721, 16.827], [2019.2024, 16.901], [2019.2762, 16.925], [2019.3091, 16.868], [2019.3173, 16.887], [2019.3173, 16.881], [2019.6057, 16.884], [2019.6303, 16.814], [2019.6386, 16.868], [2019.6523, 16.827], [2019.6605, 16.822], [2019.6742, 16.872], [2019.6797, 16.852], [2019.6879, 16.86], [2019.6962, 16.862], [2019.6988, 16.859], [2019.6988, 16.818], [2019.7014, 16.864], [2019.7014, 16.837], [2019.7042, 16.875], [2019.7124, 16.863], [2019.7152, 16.862], [2019.7152, 16.867], [2019.729, 16.868], [2019.729, 16.862], [2019.7454, 16.895], [2019.7536, 16.888], [2019.7589, 16.887], [2019.7589, 16.845], [2019.7645, 16.887], [2019.7672, 16.88], [2019.7672, 16.822], [2019.7698, 16.839], [2019.7698, 16.846], [2019.7728, 16.879], [2019.7807, 16.813], [2019.7807, 16.823], [2019.7808, 16.906], [2019.7833, 16.848], [2019.7833, 16.853], [2019.7861, 16.863], [2019.7861, 16.847], [2019.7893, 16.896], [2019.7999, 16.853], [2019.7999, 16.877], [2019.8, 16.897], [2019.8027, 16.899], [2019.8027, 16.863], [2019.8079, 16.833], [2019.8139, 17.116], [2019.8139, 17.184], [2019.8163, 16.826], [2019.8163, 16.808], [2019.819, 16.838], [2019.819, 16.861], [2019.8247, 16.888], [2019.8272, 17.096], [2019.8272, 17.138], [2019.8298, 17.402], [2019.8325, 16.885], [2019.8411, 16.862], [2019.8439, 16.831], [2019.8439, 16.88], [2019.8598, 16.873], [2019.8598, 16.836], [2019.8598, 16.846], [2019.8627, 16.843], [2019.8627, 16.83], [2019.8627, 16.865], [2019.8763, 16.883], [2019.8764, 16.821], [2019.8764, 16.851], [2019.8792, 16.868], [2019.8792, 16.829], [2019.8792, 16.835], [2019.9172, 16.859], [2019.9555, 16.923], [2019.9614, 17.072], [2019.9912, 16.894], [2020.0017, 16.941], [2020.01, 16.847], [2020.0101, 16.938], [2020.0269, 16.901], [2020.0292, 16.912], [2020.0293, 16.965], [2020.032, 16.905], [2020.0348, 16.871], [2020.0486, 16.878], [2020.0595, 16.912], [2020.0648, 16.881], [2020.0677, 16.821], [2020.0757, 16.912], [2020.0757, 16.861], [2020.0784, 17.069], [2020.084, 16.913], [2020.084, 16.881], [2020.0894, 16.915], [2020.1003, 16.873], [2020.1114, 16.918], [2020.1277, 16.903], [2020.1331, 16.939], [2020.1359, 16.829], [2020.1389, 16.859], [2020.1469, 16.896], [2020.1552, 16.906], [2020.1632, 16.656], [2020.1633, 17.179], [2020.1743, 16.865], [2020.251, 17.013], [2020.3084, 16.9], [2020.3084, 16.887], [2020.3084, 16.868], [2020.3084, 16.945], [2020.3139, 16.842], [2020.3139, 16.89], [2020.3139, 16.86], [2020.3139, 16.858], [2020.3194, 16.957], [2020.5804, 16.883], [2020.5804, 16.87], [2020.5804, 16.83], [2020.5859, 16.926], [2020.5859, 16.909], [2020.5859, 16.922], [2020.5859, 16.867], [2020.5913, 16.918], [2020.5913, 16.933], [2020.5914, 16.904], [2020.5914, 16.897], [2020.6706, 16.866], [2020.6734, 16.87], [2020.676, 16.881], [2020.7091, 16.882], [2020.7118, 16.879], [2020.7145, 16.865], [2020.7173, 16.878], [2020.72, 16.862], [2020.7228, 16.848], [2020.7255, 16.857], [2020.7255, 16.863], [2020.7308, 16.822], [2020.7335, 16.875], [2020.7366, 16.841], [2020.7419, 16.861], [2020.742, 16.882], [2020.7474, 16.873], [2020.7498, 16.894], [2020.7525, 16.826], [2020.7556, 16.88], [2020.7581, 16.856], [2020.7611, 16.884], [2020.7801, 16.863], [2020.7857, 16.884], [2020.7992, 16.889], [2020.8048, 16.857], [2020.81, 16.853], [2020.8212, 16.889], [2020.8267, 16.93], [2020.8321, 16.897], [2020.8376, 16.841], [2020.8624, 16.894], [2020.8677, 16.902], [2020.873, 16.924], [2020.8786, 16.885], [2020.8922, 16.875], [2020.8922, 16.861], [2020.895, 16.9], [2020.903, 16.868], [2020.903, 16.88], [2020.9059, 17.083], [2020.9084, 16.9], [2020.9084, 16.94], [2020.9114, 16.896], [2020.9251, 16.937], [2020.9276, 16.872], [2020.9276, 16.93], [2020.9302, 16.898], [2020.9412, 16.847], [2020.9412, 16.906], [2020.9441, 16.933], [2020.9494, 17.084], [2020.9549, 16.902], [2020.9549, 16.941], [2020.9576, 16.925], [2020.9685, 16.936], [2020.9739, 16.895], [2021.0013, 16.957], [2021.0124, 16.863], [2021.0177, 16.841], [2021.0233, 16.901], [2021.0288, 16.888], [2021.0342, 16.866], [2021.045, 16.94], [2021.0506, 16.879], [2021.0943, 16.872], [2021.0998, 16.874], [2021.1055, 16.866], [2021.1109, 16.916], [2021.1163, 16.905], [2021.1299, 16.907], [2021.1353, 16.886], [2021.1464, 16.934], [2021.1517, 16.921], [2021.1573, 16.899], [2021.1629, 17.211], [2021.1681, 16.885], [2021.1791, 16.888], [2021.2093, 16.863], [2021.2229, 16.929], [2021.2258, 16.94], [2021.2283, 16.897], [2021.2366, 16.9], [2021.2421, 16.866], [2021.2504, 16.869], [2021.2558, 16.872], [2021.2613, 16.91], [2021.2667, 16.907], [2021.2722, 16.884], [2021.2777, 16.858], [2021.3269, 16.823], [2021.3269, 16.853], [2021.3269, 16.888], [2021.3269, 16.902], [2021.3269, 16.879], [2021.3296, 16.863], [2021.3296, 16.876], [2021.3296, 16.919], [2021.3297, 16.96], [2021.5688, 16.871], [2021.5688, 16.916], [2021.5688, 16.914], [2021.5688, 16.81], [2021.5715, 16.937], [2021.5715, 16.842], [2021.5715, 16.835], [2021.5742, 16.901], [2021.5742, 16.9], [2021.5743, 16.894], [2021.5743, 16.894], [2021.5824, 16.875], [2021.5824, 16.906], [2021.5824, 16.909], [2021.5824, 16.871], [2021.5824, 16.857], [2021.5852, 16.982], [2021.5852, 16.862], [2021.5852, 16.925], [2021.5852, 16.855], [2021.5852, 16.869], [2021.5879, 16.86], [2021.5879, 16.852], [2021.5879, 16.867], [2021.5879, 16.868], [2021.5879, 16.867], [2021.5906, 16.853], [2021.5906, 16.926], [2021.5906, 16.885], [2021.5907, 16.882], [2021.5907, 16.916], [2021.6563, 16.871], [2021.6755, 16.822], [2021.6838, 16.837], [2021.6892, 16.888], [2021.6947, 16.886], [2021.7001, 16.879], [2021.7028, 16.915], [2021.7083, 16.876], [2021.7165, 16.899], [2021.7193, 16.906], [2021.7221, 16.893], [2021.7247, 16.878], [2021.7275, 16.883], [2021.7467, 16.89], [2021.7521, 16.923], [2021.7712, 16.819], [2021.7766, 16.889], [2021.7903, 16.891], [2021.8066, 16.854], [2021.8397, 16.89], [2021.8453, 16.862], [2021.8504, 16.87], [2021.8641, 16.877], [2021.8697, 16.902], [2022.1184, 16.887], [2022.1236, 16.846], [2022.1537, 16.83], [2022.1594, 16.967], [2022.1649, 16.881], [2022.2496, 16.913], [2022.2689, 16.882], [2022.318, 16.873], [2022.318, 16.871], [2022.318, 16.922], [2022.318, 16.883], [2022.318, 16.908], [2022.3207, 16.903], [2022.3207, 16.882], [2022.3207, 16.888], [2022.3207, 16.872], [2022.3208, 16.931], [2022.3262, 16.917], [2022.3262, 16.882], [2022.3262, 16.853], [2022.3262, 16.953], [2022.3262, 16.89], [2022.3289, 16.903], [2022.329, 16.894], [2022.329, 16.881], [2022.329, 16.885], [2022.329, 16.917], [2022.5708, 16.84], [2022.5708, 16.896], [2022.5708, 16.895], [2022.5708, 16.908], [2022.5845, 16.986], [2022.5845, 16.861], [2022.5845, 16.902], [2022.5845, 16.894], [2022.5845, 16.854], [2022.5927, 16.877], [2022.5927, 16.914], [2022.5927, 16.861], [2022.5927, 16.846], [2022.5954, 16.9], [2022.5954, 16.908], [2022.5954, 16.904], [2022.5954, 16.894], [2022.5954, 16.893], [2022.672, 16.906], [2022.6776, 16.883], [2022.7213, 16.926], [2022.7295, 16.9], [2022.7351, 16.89], [2022.7406, 16.849], [2022.7485, 16.938], [2022.7542, 16.901], [2022.7595, 16.912], [2022.7652, 16.912], [2022.7734, 16.872], [2022.7786, 16.902], [2022.7923, 16.877], [2022.7952, 16.887], [2022.7978, 16.966], [2022.8006, 16.892], [2022.8115, 16.938], [2022.8172, 16.907], [2022.8197, 16.905], [2022.8226, 16.926], [2022.8281, 16.915], [2022.8306, 16.882], [2022.8469, 16.916], [2022.8471, 16.947], [2022.8661, 17.011], [2022.8717, 16.901], [2022.8826, 16.932], [2022.888, 16.898], [2022.8883, 16.928], [2022.8934, 16.892], [2022.8936, 16.929], [2022.8989, 16.889], [2022.9018, 16.886], [2022.9125, 16.93], [2022.94, 16.941], [2022.9672, 16.923], [2022.97, 16.896], [2022.9727, 16.901], [2022.9754, 16.9], [2022.9755, 16.927], [2022.978, 16.88], [2022.9865, 16.919], [2023.0327, 16.92], [2023.2078, 17.012], [2023.2489, 16.946], [2023.3173, 16.948], [2023.3173, 16.937], [2023.3173, 16.94], [2023.3173, 16.96], [2023.3173, 16.931], [2023.3228, 16.907], [2023.3228, 16.912], [2023.3228, 16.941], [2023.3228, 16.918], [2023.3228, 16.91], [2023.3255, 17.006], [2023.3255, 16.978], [2023.3255, 16.945], [2023.3255, 16.989], [2023.3283, 16.957], [2023.3283, 16.919], [2023.3283, 16.976], [2023.3283, 16.964], [2023.5701, 16.969], [2023.5756, 17.09], [2023.5756, 17.081], [2023.5756, 17.061], [2023.5756, 17.127], [2023.5756, 17.136], [2023.5865, 17.089], [2023.5865, 17.07], [2023.5865, 17.112], [2023.5865, 17.161], [2023.5866, 17.088], [2023.5893, 16.998], [2023.5893, 17.045], [2023.5893, 16.974], [2023.5893, 17.037], [2023.5893, 17.021], [2023.592, 17.005], [2023.592, 16.972], [2023.592, 17.014], [2023.592, 17.007], [2023.592, 17.005], [2023.5947, 16.965], [2023.5947, 17.006], [2023.5948, 16.987], [2023.5948, 16.991], [2023.5948, 17.004], [2023.6193, 17.067], [2023.6386, 17.108], [2023.6495, 17.02], [2023.6603, 16.986], [2023.663, 16.995], [2023.6741, 16.986], [2023.6877, 17.12], [2023.696, 17.587], [2023.7014, 18.032], [2023.7096, 17.053], [2023.7289, 16.994], [2023.7344, 17.019], [2023.7395, 16.993], [2023.7426, 17.072], [2023.7449, 17.1], [2023.7618, 16.975], [2023.7673, 16.985], [2023.7836, 17.019], [2023.7891, 17.0], [2023.7945, 17.035], [2023.7998, 17.037], [2023.8054, 17.056], [2023.8189, 17.005], [2023.8247, 17.053], [2023.8382, 17.07], [2023.8436, 17.043], [2023.8546, 17.306], [2023.8602, 17.159], [2023.8657, 17.076], [2023.8847, 17.292], [2023.9449, 17.218], [2023.9585, 17.116], [2023.9886, 16.901], [2024.0101, 17.058], [2024.0131, 17.011], [2024.035, 17.26], [2024.0405, 17.124], [2024.0457, 17.128], [2024.0708, 17.368], [2024.076, 17.175], [2024.0816, 17.078], [2024.084, 17.195], [2024.1142, 17.071], [2024.1195, 17.146], [2024.161, 17.046], [2024.1852, 16.987], [2024.2128, 17.024], [2024.2181, 17.059], [2024.2236, 17.122], [2024.3248, 16.871], [2024.3249, 16.856], [2024.3249, 16.898], [2024.3358, 16.946], [2024.3495, 16.943], [2024.3495, 16.985], [2024.3495, 16.862], [2024.5694, 17.583], [2024.5694, 17.424], [2024.5694, 17.524], [2024.5722, 18.148], [2024.5722, 18.374], [2024.5749, 17.198], [2024.5749, 17.207], [2024.5749, 17.184], [2024.5776, 16.955], [2024.5776, 16.905], [2024.5777, 16.914], [2024.5804, 16.934], [2024.5804, 16.871], [2024.5804, 16.862], [2024.6487, 17.799], [2024.6679, 16.875], [2024.6761, 16.858], [2024.6815, 16.867], [2024.6898, 16.797], [2024.6981, 16.868], [2024.7061, 16.869], [2024.7144, 16.884], [2024.7693, 16.86], [2024.7746, 16.873], [2024.78, 16.859], [2024.7854, 16.846], [2024.791, 16.846], [2024.7991, 16.943], [2024.81, 16.86], [2024.8157, 16.851], [2024.8295, 16.847], [2024.8376, 16.857], [2024.8567, 16.87], [2024.862, 16.81], [2024.8673, 16.838], [2024.87, 16.886], [2024.8895, 16.883], [2024.8948, 16.821], [2024.9142, 16.866], [2024.9252, 16.84], [2024.9302, 16.88], [2024.9355, 16.872], [2024.9687, 16.832], [2024.974, 16.798], [2024.9957, 16.952], [2025.0042, 16.839], [2025.0096, 16.884], [2025.0151, 16.863], [2025.0258, 17.089], [2025.0398, 16.969], [2025.045, 16.881], [2025.0505, 16.874], [2025.0642, 16.941], [2025.0942, 16.812], [2025.0943, 16.844], [2025.1272, 16.857], [2025.1384, 16.835], [2025.1436, 16.846], [2025.149, 16.858], [2025.1546, 16.832], [2025.1737, 16.841], [2025.1846, 16.855], [2025.2067, 16.796], [2025.2256, 16.853], [2025.2311, 16.823], [2025.2613, 16.852], [2025.2668, 16.829], [2025.2722, 16.835], [2025.5606, 16.838], [2025.5606, 16.862], [2025.5633, 16.808], [2025.5633, 16.825], [2025.566, 16.858], [2025.5661, 16.803], [2025.5688, 16.841], [2025.5688, 16.781], [2025.5715, 16.797], [2025.5715, 16.806], [2025.5743, 16.817], [2025.5743, 16.826], [2025.5743, 16.833], [2025.577, 16.825], [2025.577, 16.927], [2025.577, 16.807], [2025.5797, 16.871], [2025.5797, 16.868], [2025.5797, 16.865], [2025.5797, 16.816], [2025.5797, 16.857], [2025.5798, 16.847], [2025.5824, 16.826], [2025.5825, 16.849], [2025.5825, 16.829], [2025.5852, 16.897], [2025.5852, 16.847], [2025.5852, 16.855], [2025.5907, 16.826], [2025.5907, 16.823], [2025.5907, 16.819], [2025.5934, 16.844], [2025.5934, 16.863], [2025.5934, 16.816], [2025.5989, 16.864], [2025.5989, 16.843], [2025.5989, 16.837], [2025.6016, 16.823], [2025.6016, 16.848], [2025.6016, 16.838], [2025.6044, 16.827], [2025.6044, 16.854], [2025.6044, 16.865], [2025.6071, 16.755], [2025.6071, 16.824], [2025.6071, 16.813], [2025.6098, 16.842], [2025.6098, 16.814], [2025.6099, 16.792], [2025.6589, 16.864], [2025.6809, 16.833], [2025.6893, 16.841], [2025.6973, 16.831], [2025.7084, 16.854], [2025.7219, 16.855], [2025.7303, 16.92], [2025.7467, 16.844], [2025.752, 16.853], [2025.7574, 16.856], [2025.7631, 16.836], [2025.7682, 16.849], [2025.7822, 16.866], [2025.7958, 16.878], [2025.8014, 16.888]]
---

## Plain-language summary

A star seen close to the heart of the Crab Nebula has faded and recovered at least twice. A dusty filament thrown out by the supernova of 1054 is now drifting over its position, and is probably the cause.

## Introduction

Dust in the Crab is known from its glow (arXiv:2406.00172) and as dark globules, 400 to 2,000 au in radius (arXiv:1610.08449), seen mainly on the near side (arXiv:2512.11103). A star behind the nebula tests much finer dust. Gaia announced the fade of September 2023 as "dimming and reddening of a Gaia source in the Crab nebula" (Gaia23clq, AT 2023tfp). VSX suspects a cataclysmic variable.

## Methods

We measured the star in public Gaia, ZTF, Hubble, JWST and SOAR data against neighbour stars, and the gas in Hubble images and a CFHT SITELLE spectral cube.

## Results

| Date | Telescope | Fainter than usual (mag) |
|---|---|---|
| 12 March 2012 | Hubble, 550 nm | 0.42 ± 0.02 |
| 14 September 2023 | ZTF | 1.15 in r, about 2 to 2.5 in g |
| 15 September 2023 | Gaia | 1.35 in G; 1.15 under two hours later |
| 23 February 2024 | Hubble, 547 nm | 0.28 ± 0.02 |
| 28 July 2024 | ZTF | 1.3 to 1.5 in r |

**Fades.** From July 2023 to April 2024 the star was mostly 0.2 (r) to 0.4 mag (g) too faint, with drops of days on top. Hubble alone saw the fade of 2012, on four dates from January to April. SOAR images are normal on 28 December 2011, unclear on 5 February 2012 (0.09 ± 0.05).

**Before 2012.** On 18 Hubble dates from 1994 to 2001 the star was normal within 0.2 mag, as on 29 January 2008.

**The filament.** In 2024 its tip lay on the star; in 1999 the same gas was 1.7″ away. It moves 0.071″ per year (670 km/s at 2 kpc) away from the centre of the explosion and recedes at about 570 km/s, which puts it half a parsec behind that centre. At 21 μm, where warm dust and sulphur shine, JWST sees the filament reach the star.

**No warm dust of its own.** Its light at 11.3 against 4.8 μm (JWST) is 1.3 ± 0.3 times that of 15 neighbours.

**Small clumps.** The drop of September 2023 took about five days. A clump moving with the gas would be about 2 au wide; radio echoes of the pulsar show gas structures of 0.1 to 5 au (arXiv:2310.07007).

## Discussion

**Rivals.** Colour and brightness fit an ordinary F star, steady to 0.02 mag from 2015 to 2022, not a cataclysmic variable or dusty giant. An orbiting body that caused both fades should have dimmed it in 1999 to 2001; Hubble saw it normal on ten dates.

**Chance.** By January 2025 Gaia had published 308 fading alerts for the 218 million stars brighter than G 17.5. For the 41 such stars within 2.5′ of the Crab's centre, one unrelated fade has a chance of 1 in 17,000. This is no proof: it was estimated after the event and a look through 1,110 fading alerts.

**Limits.** The parallaxes (star 0.388 ± 0.054 mas, pulsar 0.498 ± 0.051) put the star behind the nebula at only 1.5 standard errors. In 2012 the filament's tip was still 0.8″ away: that fade needs a fainter wisp ahead of it. One star in ten there has gas as bright on it by chance. Green fades about twice as much as red, against 1.4 times for ordinary dust.

**What would settle it:** sodium absorption at +570 km/s in the star's spectrum, or new fades when the filament's brightest gas crosses it in about 2030 to 2038, peak near 2033 to 2036.
