---
id: j1716p2202-galaxy-flare-2018
name: 'J171627+220237: a galaxy''s centre brightened by 0.64 mag in spring 2018 and was quiet by December'
short_description: A galaxy's centre brightened by 0.64 mag in 2018, just when the ZTF survey took its comparison images there
claim: 'Gaia DR4, ZTF and DECam show one flare in eleven years of data at the centre of the star-forming galaxy J171627.00+220237.2 (z = 0.1638), in spring 2018. It was absent on 22 January and present on 16 March, stood 0.64 mag above the quiet level at Gaia''s brightest visit (G band, 28 April), reached an absolute magnitude of about -20.9 near 410 nm, and faded by a factor e every 63 to 80 days, to within 3% of the old level in December. The added light lay about 0.01 arcsec or less from the galaxy''s light centre and stayed blue (g-r between -0.4 and -0.1) for at least four months. All 1,082 detections in ZTF''s public alerts say "fainter", because its comparison images were taken during the flare. We found no report of it, but could not search the Transient Name Server by position. The cause is open.'
claim_type: archival discovery
kind: nuclear flare of unknown cause
uat:
- Transient sources
- Galaxy nuclei
- Starburst galaxies
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/j1716p2202-galaxy-flare-2018/figure.webp
  figure_caption: 'Top: light of the galaxy''s centre, 2014 to 2025. Middle: added light in 2018. Bottom: its colour, corrected for dust in our Galaxy. Bars: 1 sigma.'
coords:
  ra_deg: 259.112521
  dec_deg: 22.043671
  epoch_mjd: null
identifiers:
- Gaia DR4 4567591242766801664
- WISEA J171627.00+220237.2
- ZTF18aazzeum
- ZTF18adkhppq
summary_rows:
- label: Brightest Gaia visit
  value: G 17.78 on 2018-04-28
  dim: quiet level 18.42
- label: Absolute magnitude
  value: about -20.9 near 410 nm
  dim: average of March and April 2018; redshift 0.1638 from DESI
- label: Fall by a factor e
  value: 63 to 80 days
  dim: as seen from Earth, depending on the band
- label: Colour of the added light
  value: g-r between -0.4 and -0.1
  dim: no reddening seen from late March to late August 2018
- label: Distance from the light centre
  value: about 0.01 arcsec or less
  dim: 25 parsecs; Gaia epoch astrometry
- label: Detections in public ZTF alerts
  value: 1,082, all "fainter"
  dim: from ALeRCE, June 2018 to February 2026
reproduce:
  command: 'cd findings/code/j1716p2202-galaxy-flare-2018/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/j1716p2202-galaxy-flare-2018/README.md
    label: What each file is, the same quantities from four analyses, limits of the tests
  - path: findings/code/j1716p2202-galaxy-flare-2018/measure.py
    label: Recomputes the quoted numbers
  - path: findings/code/j1716p2202-galaxy-flare-2018/gaia_epochs.csv
    label: The 199 Gaia passes
  - path: findings/code/j1716p2202-galaxy-flare-2018/gaia_positions.csv
    label: Gaia's position measurement for each pass
  - path: findings/code/j1716p2202-galaxy-flare-2018/ztf.csv
    label: ZTF light curves, 2018 to 2025
  - path: findings/code/j1716p2202-galaxy-flare-2018/ztf_alerts.csv
    label: All 1,082 detections in ZTF's public alerts
  - path: findings/code/j1716p2202-galaxy-flare-2018/ztf_references.csv
    label: Dates of ZTF's comparison images
  - path: findings/code/j1716p2202-galaxy-flare-2018/decam.csv
    label: DECam brightness against field stars, 2015 to 2025
  - path: findings/code/j1716p2202-galaxy-flare-2018/colour_controls.csv
    label: Late colours of published disruptions, supernovae and active-nucleus flares
  - path: findings/code/j1716p2202-galaxy-flare-2018/steadiness.csv
    label: Yearly steadiness of active nuclei and starburst galaxies in ZTF
  - path: findings/code/j1716p2202-galaxy-flare-2018/desi_spectrum.csv
    label: Parts of the DESI spectrum of 2021
  - path: findings/code/j1716p2202-galaxy-flare-2018/numbers.json
    label: Output of measure.py
  - path: findings/code/j1716p2202-galaxy-flare-2018/series.csv
    label: What the figure shows
  - path: findings/code/j1716p2202-galaxy-flare-2018/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. The DECam images are not attached.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; DECam; DESI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Chen et al. (2020) had already listed the galaxy as a suspected variable in ZTF, without describing a flare.'
data:
  survey: Gaia DR4; ZTF; DECam; DESI
  release: 'Gaia DR4 epoch photometry and epoch astrometry; ZTF DR24 light curves, public alerts and reference-image table; public DECam images of 2015 to 2025 from the NOIRLab Astro Data Archive; DESI DR1 spectrum (target 39628308089930020)'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves through the SNAD ZTF viewer (Malanchev et al. 2023), alerts through ALeRCE (Förster et al. 2021), reference dates from the NASA/IPAC Infrared Science Archive. DECam: Flaugher et al. 2015; Astro Data Archive at NSF NOIRLab. DESI DR1 (CC BY 4.0): DESI Collaboration, through SPARCL at the Astro Data Lab. Comparison supernovae: ZTF Bright Transient Survey (Fremling et al. 2020; Perley et al. 2020). Comparison disruptions: manyTDE v0.7 (Mummery et al. 2024) and the discovery papers named in the README. Comparison galaxies: Sloan Digital Sky Survey spectra.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries (3,005, copy of 2026-12-27 19:28 UTC) by Gaia number, names and position; its live list and pull requests up to 4517 (2026-12-27 22:00 UTC) by Gaia number, names and topic
  - 'Transient Name Server: a public copy of March 2026 (193,098 objects) and D. Bishop''s Latest Supernovae pages for 2014 to 2026 (the 2018 page fetched again on 2026-12-27), by position'
  - Gaia Photometric Science Alerts and the alerts table in DR4; ALeRCE; Fink; NED
  - NASA ADS full text, arXiv, GitHub code, a local Zenodo index, a copy of the SCI archive (github.com/ag8/sci-archive) and web searches, by names and topic
  - 'VizieR (Harvard mirror, data to October 2026): all journal tables, by position'
  result: 'No report of the flare found. The nearest object in the March copy of the Transient Name Server is 6.7 arcmin away. Chen et al. (2020) list the galaxy among suspected ZTF variables, with periods of 381 and 390 days and no mention of a flare (their data include it). Gaia DR4''s automatic variability classes call it an active nucleus (0.9999). It is not named in Quintin et al. (2026), 19 overlooked nuclear transients from the ZTF archive, nor in Majumdar et al. (arXiv:2612.10806), Gaia DR4 light curves of known nuclear transients. Other archival transients from Gaia DR4: Fazal (TNS AstroNote 2026-374) and McDermott (2026-378). Not checked: a position search at the Transient Name Server itself, WISeREP, the Astronomer''s Telegram, SIMBAD (offline), ATLAS photometry.'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/j1716p2202-galaxy-flare-2018/ztf.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.2177, 17.4539], [2018.27278, 17.3879, 0.0102], [2018.2969, 17.4255], [2018.3106, 17.429], [2018.3498, 17.433], [2018.37147, 17.4853], [2018.4075, 17.5303], [2018.44025, 17.5759], [2018.46357, 17.5602], [2018.49365, 17.6281], [2018.51817, 17.619], [2018.55743, 17.6508], [2018.5905, 17.6461], [2018.61373, 17.6591], [2018.64123, 17.7257], [2018.66985, 17.6994], [2018.69853, 17.6934], [2018.7314, 17.6945], [2019.00772, 17.7263, 0.0197], [2019.1158, 17.769], [2019.1541, 17.755], [2019.2047, 17.7689], [2019.228, 17.7886], [2019.2516, 17.7889], [2019.2799, 17.8083], [2019.31267, 17.7351], [2019.34087, 17.7473], [2019.3618, 17.7173], [2019.40823, 17.7505, 0.00276], [2019.43003, 17.7605], [2019.4547, 17.768], [2019.48205, 17.7594], [2019.51477, 17.7128], [2019.5393, 17.765], [2019.5748, 17.6915], [2019.6012, 17.7035], [2019.6216, 17.8608], [2019.66385, 17.7535], [2019.68435, 17.7585], [2019.7115, 17.6669], [2019.758, 17.7701], [2019.8072, 17.6942], [2019.8442, 17.7987], [2019.86652, 17.7652, 0.0229], [2020.01055, 17.7677, 0.0189], [2020.0767, 17.77], [2020.10275, 17.7432], [2020.1301, 17.7702], [2020.16067, 17.7604], [2020.178, 17.7291], [2020.24775, 17.8116], [2020.2846, 17.7715], [2020.31055, 17.7225], [2020.33103, 17.754], [2020.36783, 17.7186], [2020.39387, 17.7444, 0.0111], [2020.41383, 17.7641], [2020.45077, 17.7557, 0.00922], [2020.4798, 17.744, 0.0132], [2020.50773, 17.766, 0.0109], [2020.5373, 17.7416], [2020.56195, 17.7494], [2020.60085, 17.7366, 0.0148], [2020.62748, 17.7274, 0.0163], [2020.65578, 17.7685, 0.0319], [2020.67815, 17.7805, 0.0143], [2020.71388, 17.7629, 0.00877], [2020.73861, 17.7729, 0.0163], [2020.7683, 17.788], [2020.79472, 17.7616, 0.0168], [2020.823, 17.7219], [2020.86675, 17.7441, 0.0166], [2020.8856, 17.778, 0.0104], [2021.01102, 17.7469, 0.0138], [2021.02318, 17.7539, 0.0274], [2021.09703, 17.727], [2021.1334, 17.6616], [2021.15293, 17.7816, 0.0226], [2021.17315, 17.7563], [2021.21363, 17.7578], [2021.23945, 17.7418], [2021.2647, 17.77], [2021.29383, 17.7463], [2021.3239, 17.7744], [2021.35015, 17.7647], [2021.3859, 17.7102], [2021.41244, 17.7816, 0.00775], [2021.4431, 17.7623], [2021.46845, 17.7591], [2021.49987, 17.7537], [2021.52716, 17.7758, 0.0207], [2021.5531, 17.7634], [2021.59125, 17.6947], [2021.61663, 17.7777], [2021.64962, 17.7857, 0.0196], [2021.6748, 17.7598], [2021.7068, 17.7504, 0.0258], [2021.73355, 17.8045], [2021.7613, 17.7517], [2021.7896, 17.7274], [2021.8142, 17.7779], [2021.84748, 17.7923, 0.00494], [2022.0562, 17.7255], [2022.1218, 17.7726], [2022.1356, 17.7655], [2022.16358, 17.7662], [2022.26397, 17.7583], [2022.29043, 17.768], [2022.31873, 17.7599], [2022.34812, 17.7272, 0.0146], [2022.37886, 17.7625, 0.00956], [2022.40488, 17.7206], [2022.43897, 17.7667], [2022.4608, 17.7454], [2022.4923, 17.7294], [2022.52739, 17.7903, 0.0146], [2022.54359, 17.7475, 0.0259], [2022.57632, 17.7311], [2022.6064, 17.7624], [2022.6405, 17.7364], [2022.66845, 17.7419], [2022.73005, 17.7914], [2022.75697, 17.763], [2022.78433, 17.8178], [2022.8094, 17.7961], [2022.84315, 17.7808, 0.0113], [2023.02414, 17.7546, 0.026], [2023.0747, 17.7402], [2023.1349, 17.7666], [2023.2088, 17.7456], [2023.2387, 17.7262], [2023.2715, 17.7757], [2023.30714, 17.7393, 0.016], [2023.3237, 17.7596], [2023.3719, 17.7062], [2023.39466, 17.7145, 0.0079], [2023.4247, 17.7796], [2023.45833, 17.7295], [2023.48488, 17.7738, 0.0104], [2023.5139, 17.7627], [2023.54265, 17.7303, 0.009], [2023.56678, 17.7433], [2023.59825, 17.7651, 0.0106], [2023.6214, 17.714], [2023.65437, 17.7966], [2023.68847, 17.7524], [2023.71602, 17.7679, 0.0174], [2023.7472, 17.7649], [2023.77657, 17.7888], [2023.7991, 17.7775], [2023.84009, 17.7765, 0.00639], [2023.8538, 17.7326, 0.013], [2024.01403, 17.7554, 0.0245], [2024.02937, 17.7535, 0.00994], [2024.1192, 17.7351], [2024.1588, 17.7564], [2024.21625, 17.763], [2024.2381, 17.7901], [2024.27495, 17.7233], [2024.29997, 17.752], [2024.33235, 17.7441], [2024.35684, 17.7576, 0.00827], [2024.3912, 17.7793], [2024.41307, 17.7267], [2024.44722, 17.7393], [2024.47702, 17.7335, 0.0269], [2024.50605, 17.748], [2024.53438, 17.7682, 0.0234], [2024.56334, 17.773, 0.0154], [2024.5934, 17.7486], [2024.61983, 17.7988], [2024.65086, 17.7763, 0.0162], [2024.67605, 17.7801], [2024.7064, 17.7494], [2024.7274, 17.8058], [2024.7794, 17.636], [2024.79207, 17.7563], [2024.8149, 17.7547], [2025.14537, 17.7395], [2025.1813, 17.756], [2025.2184, 17.7739], [2025.2265, 17.7411], [2025.26747, 17.7733], [2025.303, 17.799], [2025.3194, 17.7153], [2025.3523, 17.7459], [2025.3815, 17.7554], [2025.40147, 17.7376], [2025.43796, 17.7402, 0.0164], [2025.47377, 17.7333], [2025.49704, 17.7476, 0.0309], [2025.5244, 17.7904, 0.0153], [2025.5408, 17.7504], [2025.5791, 17.7393], [2025.62005, 17.7621], [2025.6473, 17.7581], [2025.672, 17.7714, 0.014], [2025.69935, 17.7681], [2025.7253, 17.7625], [2025.75844, 17.7634, 0.00829], [2025.79295, 17.7491]]
    - label: "g (binned)"
      color: "#c83232"
      style: "points"
      points: [[2018.23952, 17.5237], [2018.3065, 17.5054], [2018.32522, 17.5768, 0.0149], [2018.36337, 17.5866], [2018.3857, 17.6821], [2018.4157, 17.7319], [2018.44717, 17.7398], [2018.47983, 17.7937], [2018.50983, 17.8109], [2018.53725, 17.7869], [2018.5727, 17.8477], [2018.5906, 17.8824], [2018.61785, 17.9326], [2018.6659, 17.8739], [2018.68227, 17.9602], [2018.711, 17.951], [2018.7396, 17.9656], [2019.0678, 17.8942], [2019.1539, 18.0385], [2019.20465, 18.0615], [2019.23475, 18.0712], [2019.26745, 18.0555], [2019.2799, 18.0316], [2019.31698, 18.0361, 0.0157], [2019.35095, 18.0427], [2019.41377, 18.0427], [2019.44225, 18.0333], [2019.47107, 18.0596], [2019.4983, 18.0471], [2019.5272, 18.1017], [2019.5475, 18.0276], [2019.5885, 18.0319], [2019.6115, 18.0527], [2019.63635, 18.0279], [2019.67325, 18.0429], [2019.69987, 18.045], [2019.7238, 18.0404], [2019.7581, 18.0882], [2019.7936, 18.0212], [2019.81825, 17.9816], [2019.8552, 18.1017], [2020.11227, 18.063], [2020.1507, 18.0126], [2020.1658, 18.0654], [2020.2382, 18.0441], [2020.2572, 18.0424], [2020.28595, 18.032], [2020.3187, 18.0091], [2020.3394, 18.0414], [2020.37485, 18.0282], [2020.40025, 18.0485, 0.00982], [2020.4287, 18.0394, 0.017], [2020.46121, 18.0457, 0.00685], [2020.49109, 18.0652, 0.0118], [2020.50575, 18.0529], [2020.54555, 18.0416], [2020.57565, 18.0279], [2020.60288, 18.0359, 0.00822], [2020.63363, 18.0555, 0.0186], [2020.66487, 18.0373, 0.0142], [2020.6789, 18.0639], [2020.72003, 18.0553, 0.00888], [2020.75293, 18.057, 0.021], [2020.78631, 18.0293, 0.0139], [2020.81217, 18.0331], [2020.8285, 18.1744], [2021.0979, 18.0324], [2021.12873, 18.0253], [2021.15654, 18.0544, 0.0186], [2021.1798, 17.9978], [2021.21412, 18.0228], [2021.2469, 18.044], [2021.2763, 18.0303], [2021.30203, 18.0055], [2021.3372, 18.0514], [2021.36047, 18.0533], [2021.3915, 18.0199], [2021.41915, 18.0539], [2021.4466, 18.0316], [2021.482, 18.0758], [2021.51018, 18.0515, 0.00911], [2021.53598, 18.0201], [2021.57365, 18.0357], [2021.5942, 18.0397], [2021.62563, 18.0925], [2021.6515, 18.0356], [2021.683, 18.0431, 0.00803], [2021.71064, 18.0723, 0.0309], [2021.739, 18.0292], [2021.7758, 18.0157], [2021.7896, 18.035], [2022.0563, 17.9594], [2022.12553, 17.9842], [2022.1382, 18.0315], [2022.16695, 18.0502], [2022.2649, 18.0336], [2022.28595, 18.0373], [2022.32594, 18.0672, 0.0145], [2022.35887, 18.0434], [2022.38337, 18.0442], [2022.41717, 18.0488], [2022.43543, 18.0421], [2022.46895, 18.0752], [2022.49453, 18.0025, 0.0155], [2022.51885, 18.0532, 0.00913], [2022.55605, 18.0164, 0.0168], [2022.58317, 18.0376], [2022.62207, 18.0385], [2022.6467, 18.0164], [2022.68225, 18.088], [2022.71235, 18.0452], [2022.73148, 18.0297], [2022.76153, 18.0683], [2022.79048, 18.0552, 0.00823], [2023.0637, 18.0073], [2023.0747, 18.0648], [2023.1076, 18.1253], [2023.1349, 17.9979], [2023.195, 18.0681], [2023.266, 18.1436], [2023.2922, 18.0005], [2023.31264, 18.0443, 0.0181], [2023.34555, 18.0107], [2023.37468, 18.0436], [2023.39747, 18.0347], [2023.42165, 18.0157], [2023.4618, 18.0438], [2023.48758, 18.0335, 0.0376], [2023.52313, 18.0122], [2023.54726, 18.0491, 0.0152], [2023.57687, 18.0683], [2023.60124, 18.0321, 0.0152], [2023.62685, 18.0084], [2023.65695, 18.0598], [2023.69337, 18.036], [2023.7192, 18.0418], [2023.75267, 18.0348], [2023.78277, 18.0622], [2023.8019, 18.0382], [2023.8348, 17.8649], [2024.1124, 18.0181], [2024.12325, 18.0273], [2024.1588, 18.0654], [2024.21895, 18.0586], [2024.24447, 18.0671], [2024.30003, 18.0316], [2024.33833, 18.0158], [2024.35893, 18.0427, 0.00901], [2024.39064, 18.0471, 0.0228], [2024.4157, 18.0319], [2024.44735, 18.0544], [2024.475, 18.0397], [2024.5167, 18.0263], [2024.53413, 18.0774], [2024.56344, 18.0712, 0.0202], [2024.59355, 18.0389], [2024.61807, 18.0433], [2024.65355, 18.0665, 0.0227], [2024.68298, 18.0502], [2024.7054, 18.0828], [2024.7273, 18.0361], [2024.7792, 17.9616], [2024.79937, 18.0767], [2025.0542, 17.9397], [2025.0816, 18.0491], [2025.15077, 18.0228], [2025.2182, 18.0933], [2025.2265, 18.019], [2025.26733, 18.0186], [2025.3028, 18.0365], [2025.3222, 18.0342], [2025.3524, 18.0165], [2025.38143, 18.0144], [2025.40557, 18.0369], [2025.43802, 18.0307, 0.0259], [2025.46773, 18.043], [2025.49714, 18.0249, 0.0153], [2025.52693, 18.0455, 0.0108], [2025.5792, 18.0451], [2025.6227, 18.0102], [2025.6528, 18.0555], [2025.67207, 18.0578, 0.0224], [2025.70017, 18.0468], [2025.732, 18.0598], [2025.75832, 18.0695, 0.0138], [2025.7978, 18.0265]]
    - label: "i"
      color: "#d97706"
      style: "points"
      points: [[2018.2998, 17.2665], [2018.3104, 17.2198], [2018.3381, 17.2114], [2018.3485, 17.2285], [2018.3895, 17.3033], [2018.406, 17.3239], [2018.4199, 17.3599], [2018.4419, 17.2978], [2018.4578, 17.3434], [2018.4801, 17.4161], [2018.5015, 17.3876], [2018.5289, 17.3929], [2018.551, 17.3706], [2018.5813, 17.4586], [2018.5973, 17.4827], [2018.6169, 17.4305], [2018.6275, 17.4337], [2018.6275, 17.492], [2018.6661, 17.4497], [2018.677, 17.4232], [2018.6907, 17.4585], [2018.7122, 17.4851], [2019.1979, 17.4292], [2019.2663, 17.5458], [2019.28, 17.5478], [2019.2932, 17.5477], [2019.307, 17.5187], [2019.3319, 17.5172], [2019.3616, 17.5633], [2019.3921, 17.5617], [2019.4163, 17.5325], [2019.4272, 17.4878], [2019.438, 17.4621], [2019.4492, 17.5092], [2019.4492, 17.4985], [2019.46, 17.4931], [2019.4789, 17.4467], [2019.4899, 17.5461], [2019.5009, 17.5511], [2019.5118, 17.5047], [2019.5229, 17.5154], [2019.5339, 17.5485], [2019.5505, 17.5239], [2019.5642, 17.5122], [2019.5803, 17.4996], [2019.5994, 17.4694], [2019.6187, 17.5815], [2019.6432, 17.5217], [2019.6814, 17.5265], [2020.2899, 17.4941], [2020.3092, 17.5275], [2020.3203, 17.4681], [2020.3312, 17.526], [2020.334, 17.5296], [2020.3475, 17.5413], [2020.3583, 17.4904], [2020.372, 17.5092], [2020.3883, 17.5152], [2020.4047, 17.4612], [2020.4157, 17.5467], [2020.4377, 17.5096], [2020.4541, 17.5022], [2020.4649, 17.4294], [2020.4786, 17.5082], [2020.4896, 17.4966], [2020.5004, 17.5228], [2020.5115, 17.5381], [2020.5248, 17.4976], [2020.5361, 17.5098], [2020.5469, 17.4765], [2020.5579, 17.4747], [2020.5743, 17.5411], [2020.5851, 17.4987], [2020.5961, 17.5407], [2020.6099, 17.5387], [2020.6208, 17.4584], [2020.6318, 17.5381], [2020.6426, 17.5577], [2020.6535, 17.4977], [2020.6673, 17.5143], [2020.6755, 17.5228], [2020.6756, 17.5289], [2020.6782, 17.5752], [2020.6782, 17.5455], [2020.6783, 17.5059], [2020.681, 17.4982], [2020.6811, 17.5041], [2020.6838, 17.5724], [2020.6838, 17.5445], [2020.7027, 17.5232], [2020.7029, 17.5643], [2020.7055, 17.5195], [2020.7056, 17.587], [2020.7056, 17.5361], [2020.7108, 17.5338], [2020.7112, 17.5714], [2020.7137, 17.5169], [2020.7138, 17.4831], [2020.7164, 17.5489], [2020.7164, 17.5264], [2020.7165, 17.4639], [2020.7193, 17.5781], [2020.7194, 17.568], [2020.7218, 17.4879], [2020.722, 17.5257], [2020.7246, 17.5042], [2020.7246, 17.5114], [2020.7272, 17.5045], [2020.7272, 17.509], [2020.7274, 17.5066], [2020.73, 17.5398], [2020.7301, 17.5617], [2020.7328, 17.5231], [2020.7329, 17.513], [2020.7382, 17.4619], [2020.7382, 17.4794], [2020.7382, 17.4864], [2020.7436, 17.4461], [2020.7437, 17.5092], [2020.7494, 17.536], [2020.752, 17.5026], [2020.7521, 17.5654], [2020.763, 17.5857], [2020.763, 17.5033], [2020.793, 17.5378], [2020.793, 17.5515], [2020.8285, 17.6503], [2020.8749, 17.4428], [2021.0979, 17.439], [2021.1525, 17.4813], [2021.1609, 17.4399], [2021.2262, 17.5037], [2021.2509, 17.4739], [2021.2592, 17.5262], [2021.2673, 17.5204], [2021.2867, 17.4915], [2021.2976, 17.517], [2021.3112, 17.5464], [2021.3302, 17.5491], [2021.3384, 17.5107], [2021.3467, 17.5368], [2021.3549, 17.5431], [2021.3768, 17.5021], [2021.3877, 17.5423], [2021.3959, 17.5383], [2021.4041, 17.5338], [2021.4124, 17.4811], [2021.4233, 17.4856], [2021.445, 17.5475], [2021.4696, 17.5451], [2021.4915, 17.5191], [2021.5081, 17.4814], [2021.5187, 17.4895], [2021.5325, 17.5125], [2021.5822, 17.5591], [2021.6035, 17.428], [2021.6172, 17.4919], [2021.6255, 17.6233], [2021.6555, 17.4987], [2021.6691, 17.5275], [2021.6774, 17.5604], [2021.6856, 17.4866], [2021.7076, 17.5491], [2021.7156, 17.5154], [2021.7432, 17.5454], [2021.7512, 17.499], [2021.795, 17.5552], [2021.8415, 17.5352], [2022.1218, 17.4927], [2022.1356, 17.4978], [2022.1574, 17.5469], [2022.2477, 17.5434], [2022.2559, 17.4811], [2022.2693, 17.4851], [2022.2829, 17.5246], [2022.2942, 17.5983], [2022.3023, 17.4449], [2022.3104, 17.5022], [2022.3185, 17.5241], [2022.3622, 17.5342], [2022.4009, 17.5155], [2022.4197, 17.4652], [2022.4306, 17.5113], [2022.4389, 17.5291], [2022.4606, 17.5392], [2022.4798, 17.4664], [2022.4907, 17.4528], [2022.5017, 17.4944], [2022.5536, 17.5195], [2022.562, 17.4442], [2022.5838, 17.4577], [2022.5974, 17.5047], [2022.6138, 17.4867], [2022.6493, 17.486], [2022.6795, 17.5456], [2022.7205, 17.556], [2022.7971, 17.51], [2022.8052, 17.4903], [2022.8271, 17.5478], [2023.2334, 17.4542], [2023.2495, 17.5562], [2023.2688, 17.5197], [2023.277, 17.4613], [2023.2852, 17.4936], [2023.3018, 17.5088], [2023.3126, 17.4715], [2023.3208, 17.4828], [2023.3289, 17.4727], [2023.351, 17.5437], [2023.3617, 17.4686], [2023.3698, 17.5315], [2023.3811, 17.5681], [2023.389, 17.4878], [2023.4081, 17.4619], [2023.4165, 17.5248], [2023.449, 17.5194], [2023.4574, 17.5244], [2023.4657, 17.4398], [2023.4738, 17.4549], [2023.4822, 17.5257], [2023.4955, 17.5241], [2023.5284, 17.4652], [2023.5423, 17.4743], [2023.5529, 17.4741], [2023.5615, 17.5147], [2023.5939, 17.499], [2023.6021, 17.5484], [2023.616, 17.5326], [2023.6268, 17.4961], [2023.6487, 17.5369], [2023.6599, 17.5741], [2023.739, 17.5257], [2023.7745, 17.4976], [2023.7854, 17.5033], [2023.7991, 17.5599], [2024.0357, 17.5011], [2024.1233, 17.4874], [2024.1754, 17.5426], [2024.2135, 17.4983], [2024.2544, 17.5318], [2024.2654, 17.432], [2024.2791, 17.4449], [2024.2929, 17.4579], [2024.3008, 17.5597], [2024.3256, 17.4435], [2024.3337, 17.4793], [2024.3474, 17.4842], [2024.3501, 17.4937], [2024.3559, 17.5751], [2024.364, 17.5518], [2024.3773, 17.5444], [2024.3854, 17.5712], [2024.3993, 17.4933], [2024.4049, 17.4364], [2024.4158, 17.4308], [2024.4347, 17.4709], [2024.443, 17.5377], [2024.4537, 17.5127], [2024.462, 17.5], [2024.4704, 17.5043], [2024.4786, 17.4888], [2024.4871, 17.5276], [2024.5033, 17.449], [2024.5225, 17.5216], [2024.525, 17.5233], [2024.5387, 17.4769], [2024.5496, 17.5435], [2024.7247, 17.5378]]
---

## Plain-language summary
In spring 2018 the centre of a galaxy about two billion light-years away flared up, shone blue for months and was back to normal by the end of the year. ZTF finds new lights by comparing each picture with older ones. Here those had been taken during the flare, so its public alerts only ever said that the galaxy had become fainter. The cause is not known.

## Earlier work
[Chen et al. (2020)](https://ui.adsabs.harvard.edu/abs/2020ApJS..249...18C) list the galaxy as a suspected variable in ZTF, with periods of 381 and 390 days. We add the single flare, its place, colour and power, and why the public alerts missed it. [Quintin et al. (2026)](https://arxiv.org/abs/2511.19016) report 19 other flares from the ZTF archive. That a flare can sit in ZTF's comparison images is known: [Pomeroy & Norris (2024)](https://ui.adsabs.harvard.edu/abs/2024MNRAS.530.3043P) met eight ZTF objects, by their account supernovae active while those images were made in early 2018, whose alerts stayed "fainter", and set them aside.

## Method
We subtracted the galaxy's quiet level from Gaia and ZTF measurements, and compared it with field stars in 35 DECam images. Three AI agents repeated the main measurements, one without being told our result; the ranges cover all of them.

## Results
- **Light:** quiet on 22 January 2018. On 16 March DECam saw the galaxy 0.15 ± 0.02 mag brighter in the near infrared (z band). Gaia's brightest visit was on 28 April, 0.64 mag above the quiet level. On 16 May DECam still found 0.37 ± 0.02 mag in g and 0.22 ± 0.01 in r.
- **Other years:** no other flare in Gaia (2014 to 2020) or ZTF (2019 to 2025).
- **Colour:** g-r of the added light averaged between -0.4 and -0.1 in each of six periods from late March to late August (error 0.05 at first, 0.15 at the end), like a black body of 12,000 to 21,000 K. Later it is too faint to tell.
- **Power:** 1 to 2.5 × 10^44 erg/s at the peak, 30 to 60 billion Suns, if it shone like a black body and dust in its own galaxy took none of the light.
- **Alerts:** all 1,082 detections in the public alerts, since 12 June 2018, say "fainter". ZTF's g and r comparison images were taken from 9 March to 21 June 2018. Since 2020 the galaxy has been 93 (g) and 98 (r) microjansky fainter than in them; the flare added about 105 and 95 on average in those weeks.
- **Galaxy:** a DESI spectrum from June 2021 shows strong star formation and no clear broad line. H-alpha falls where our own air absorbs light, so a weak broad line could hide.

## What it could be
| Idea | Evidence |
|---|---|
| Star torn apart by the central black hole | Would fit the colour: 60 to 130 days after their peaks, 10 of 14 published cases were bluer than g-r = -0.1, like this flare. It would fit the place only if the true nucleus lies slightly off the light centre (see Limits) |
| Unusual supernova near the centre | Not excluded. None of 20 long-lived supernovae was that blue, but the bluest is less than 2 sigma from this flare. Of 202 flares with a spectrum in one ZTF search of galaxy centres, most [were supernovae](https://arxiv.org/abs/2610.18633), nearly all ordinary (Concepción et al. 2026) |
| Outburst of an active nucleus | Not excluded: one of three line-ratio diagrams allows a weak one, and Gaia DR4's automatic classes call the galaxy an active nucleus, perhaps because of the flare itself. But yearly ZTF medians vary by only 0.3%, against 2 to 23% in 14 active nuclei with broad lines (13 starburst galaxies: 0.3 to 6%) |
| Ordinary supernova | Too luminous, blue for too long |

## Limits
- We know of no spectrum taken during the flare; its type may stay unknown.
- We could not search the Transient Name Server itself by position; a public copy of March 2026 holds nothing within 6 arcmin.
- ZTF's own count of detections here starts on 24 April 2018, so the survey team may have had a brightening alert that we cannot see.
- We chose the colour limit of -0.1 after seeing the colours, and published disruptions were partly picked for being blue.
- Gaia puts the flare 8 to 9 ± 1 mas (thousandths of an arcsecond) from the light centre of this slightly lopsided galaxy, which may not be its true nucleus. Our rule, set before the tests, asked for no measurable offset, so we do not call the flare a disruption candidate.
