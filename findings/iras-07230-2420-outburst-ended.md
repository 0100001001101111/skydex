---
id: iras-07230-2420-outburst-ended
name: 'IRAS 07230-2420 faded to 1% of its red light after a bright phase of at least 12 years'
short_description: 'A young-star candidate, bright for at least 12 years, faded in 2018-2022 to 1% of its red light and stayed faint'
claim: '2MASS J07251365-2426285 = IRAS 07230-2420, a catalogued young-star candidate towards the dark cloud Lynds 1664, was faint on 2 February 1999 and in a bright phase from at least 30 December 2009 to early 2022. During that phase its visible or far-red light was at times more than 2 mag below its peak, for example in 2011, in late 2013, for much of 2015 to 2017 and in September 2020. Its 3.4 micron light began to fade in late 2018. Its red light collapsed in early 2022; from November 2022 to March 2026 it was about 5 mag below its level of 2018-19. In autumn 2025 its infrared light dropped again, and it was still low in early November 2026. We know of no classification spectrum and of no spectrum since the fall.'
claim_type: 'measurement: new behaviour of a catalogued star (no published report found as of 2026-12-27)'
kind: young star candidate, faded after a long bright phase
uat:
- Young stellar objects
- Variable stars
- Stellar accretion
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/iras-07230-2420-outburst-ended/2018-11.webp
    label: '8 November 2018, ZTF r: bright'
    crosshair: [0.5, 0.5]
  - src: findings/assets/iras-07230-2420-outburst-ended/2022-04.webp
    label: '2 April 2022, ZTF r: during the collapse'
    crosshair: [0.5, 0.5]
  - src: findings/assets/iras-07230-2420-outburst-ended/2025-12.webp
    label: '22 December 2025, ZTF r: still faint'
    crosshair: [0.5, 0.5]
  fov_arcsec: 90
  survey: auto
  scale_label: '90" across; N up, E left; same brightness scale in all three'
  figure: findings/assets/iras-07230-2420-outburst-ended/figure.webp
  figure_caption: 'Top: visible light since 1953. Bottom: infrared light since 1999, on a logarithmic scale. The time axis is cut between 2001 and 2009. The grey band marks January to early April 2022. SPHEREx and WISE measure slightly different bands. The ASAS-SN points are 8-day medians around the collapse, raised by 0.24 mJy to match ZTF.'
coords:
  ra_deg: 111.306862
  dec_deg: -24.441288
  epoch_mjd: null
identifiers:
- IRAS 07230-2420
- 2MASS J07251365-2426285
- Gaia DR4 5616795162696331520
- WISEA J072513.64-242628.6
- ASASSN-V J072513.71-242628.6
- ZTF18adauale
summary_rows:
- label: Before
  value: J 17.0, H 15.4, K 13.7 on 2 February 1999
  dim: 2MASS; i 19.3 on a plate of 20 February 1980, against i 15.0 on 30 December 2009
- label: Bright phase
  value: at least 12 years, at most 23
  dim: from 30 December 2009 at the latest to early 2022; at times more than 2 mag below its peak in visible or far-red light (for example 2011, late 2013, much of 2015 to 2017, September 2020)
- label: Fall in red light
  value: r 14.07 (2018-19), 14.77 (late 2021), 18.99 (from November 2022)
  dim: ZTF medians
- label: Fall at 3.4 micron
  value: 7.75 (October 2018), 9.18 (October 2021), 11.51 (March 2023)
  dim: WISE magnitudes
- label: Second infrared drop
  value: 13 to 8 mJy at 4.0 micron, 15 October to 11 November 2025
  dim: SPHEREx
- label: Latest
  value: red light still missing on 27 December 2026
  dim: ZTF alert; r fainter than about 16.9
reproduce:
  command: 'cd findings/code/iras-07230-2420-outburst-ended/ && uv run --with numpy,pandas python check_numbers.py'
  files:
  - path: findings/code/iras-07230-2420-outburst-ended/README.md
    label: What each file is and how the numbers were made
  - path: findings/code/iras-07230-2420-outburst-ended/check_numbers.py
    label: Works out the quoted numbers
  - path: findings/code/iras-07230-2420-outburst-ended/brightness.csv
    label: Brightness from 1953 to 2026, survey by survey
  - path: findings/code/iras-07230-2420-outburst-ended/asassn.csv
    label: ASAS-SN light curve
  - path: findings/code/iras-07230-2420-outburst-ended/spherex.csv
    label: SPHEREx brightness, image by image, with two comparison stars
  - path: findings/code/iras-07230-2420-outburst-ended/ztf_alerts.csv
    label: ZTF alerts to 27 December 2026
  - path: findings/code/iras-07230-2420-outburst-ended/midinfrared.csv
    label: Brightness at 8 to 12 micron, 1983 to 2010
  - path: findings/code/iras-07230-2420-outburst-ended/calcium.csv
    label: Calcium emission by year
  - path: findings/code/iras-07230-2420-outburst-ended/calcium.py
    label: How the calcium emission was measured (needs the spectra)
  - path: findings/code/iras-07230-2420-outburst-ended/make_tables.py
    label: How the other tables were made (needs the raw downloads)
  - path: findings/code/iras-07230-2420-outburst-ended/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. Images and spectra are not attached.
credit:
  observed_by: ZTF; ASAS-SN; ESA Gaia (DPAC); WISE and NEOWISE; SPHEREx; Pan-STARRS1; 2MASS; Digitized Sky Survey; IRAS; MSX; AKARI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents, in a search for Gaia stars that are missing in SPHEREx images
data:
  survey: ZTF; ASAS-SN; Gaia DR4; WISE and NEOWISE; SPHEREx; Pan-STARRS1; 2MASS; Digitized Sky Survey and SuperCOSMOS; IRAS; MSX; AKARI
  release: ZTF light curve (2018 to March 2025), public science images to 9 March 2026 and alerts to 27 December 2026; ASAS-SN Sky Patrol, release 85548276addd484b; Gaia DR4 light curve and 70 per-visit spectra; WISE and NEOWISE single exposures 2010 to 2024; SPHEREx DR1 (doi:10.26131/IRSA678) and QR3 (doi:10.26131/IRSA662) spectral images, October 2025 to November 2026; Pan-STARRS1 DR2; 2MASS point sources; Digitized Sky Survey scans of 1953 to 1995, Guide Star Catalog 2, SuperCOSMOS; IRAS, MSX6C and AKARI/IRC point sources
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; alerts via ALeRCE (Förster et al. 2021), light curve via the SNAD project. ASAS-SN: Shappee et al. 2014, Kochanek et al. 2017, Sky Patrol V3 (Shappee et al., in preparation); ASAS-SN is supported by the Gordon and Betty Moore Foundation through grants GBMF5490 and GBMF10501, by the Alfred P. Sloan Foundation through grants G-2021-14192 and G-2026-79678, and by the U.S. National Science Foundation through grant AST-2407205. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). WISE and NEOWISE: Wright et al. 2010, Mainzer et al. 2014. SPHEREx: accessed in December 2026; pipeline Akeson et al. 2026 (arXiv:2511.15823). This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This research has made use of the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology. Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016; via MAST at STScI. 2MASS: Skrutskie et al. 2006. Digitized Sky Survey: STScI, from plates of the Palomar Observatory and the UK Schmidt Telescope. SuperCOSMOS Science Archive: Wide-Field Astronomy Unit, University of Edinburgh. Guide Star Catalog 2: Lasker et al. 2008. IRAS Point Source Catalog; MSX: Egan et al. 2003; AKARI: Ishihara et al. 2010, a JAXA project with the participation of ESA. This research has made use of the VizieR catalogue service (CDS), through its mirror at Harvard.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex (2,993 entries by name, Gaia number, cloud and position within 1.5 degrees; pull requests by 12 searches), 2026-12-27
  - ADS full text by IRAS, 2MASS, WISE and Gaia names and by cloud, 2026-12-27
  - arXiv by name and cloud, and the texts of more than 40 papers on young-star outbursts and large infrared changes, 2026-12-27
  - VizieR, all journal tables (Harvard mirror, complete to 2026-10-14; 16 hold the star), 2026-12-27
  - AAVSO VSX (VizieR copy of 2026-10-18, nothing within 20 arcsec), 2026-12-27
  - VarWISE catalogue of infrared variables (Paz et al. 2026) at IRSA, no entry within 36 arcsec, 2026-12-27
  - ALeRCE (ZTF18adauale, unclassified), GitHub code by four names, Zenodo records by name, two web searches, 2026-12-27
  result: 'No report of the long bright phase or of its end found. The star is already listed as a variable of type YSO by ASAS-SN (Jayasinghe et al.), as an irregular variable by ATLAS (Heinze et al. 2018), as a large-amplitude variable by Mowlavi et al. 2021, as a young-star candidate by Marton et al. 2019 and in Gaia DR4, as an H-alpha source in Gaia-HELIX (Malhotra et al. 2026), as a long-period variable candidate (108 days) by Suresh et al. 2024, and as a quasar candidate by Secrest et al. 2015 and Paine et al. 2018. Not checked: SIMBAD and the VSX website (offline); the Transient Name Server; the list of variable WISE sources by Kang et al. (arXiv:2511.22071); the WISE Transients Project catalogue (De et al. 2026, arXiv:2611.38160).'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/iras-07230-2420-outburst-ended/asassn.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Flux"
    series:
    - label: "g (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.64995, 2.137], [2018.70127, 1.3875], [2018.72192, 1.603, 0.137], [2018.75886, 1.5125, 0.119], [2018.79477, 2.264, 0.0719], [2018.82703, 2.638, 0.173], [2018.84714, 3.135, 0.0993], [2018.88178, 2.079, 0.0672], [2018.9091, 1.935, 0.0517], [2018.9585, 2.075], [2018.97584, 2.102, 0.103], [2019.01162, 1.729, 0.0724], [2019.0379, 1.4875, 0.0587], [2019.07531, 1.526, 0.0493], [2019.10156, 1.327, 0.0549], [2019.13367, 1.4155, 0.0512], [2019.16994, 1.361, 0.0389], [2019.20103, 1.914, 0.109], [2019.22865, 2.1185, 0.0839], [2019.27156, 1.911, 0.0502], [2019.2948, 1.869, 0.0722], [2019.32517, 1.972, 0.0583], [2019.36995, 1.789, 0.131], [2019.38599, 1.825, 0.0704], [2019.41405, 1.5795, 0.0461], [2019.64656, 1.6005, 0.102], [2019.6728, 1.596, 0.0417], [2019.71104, 2.167, 0.106], [2019.74466, 1.7345, 0.0674], [2019.76676, 1.666, 0.0949], [2019.80364, 1.7965, 0.0677], [2019.83148, 1.559, 0.0651], [2019.87088, 1.892, 0.0988], [2019.89821, 2.033, 0.0688], [2019.9271, 2.083, 0.0643], [2019.96067, 2.1465, 0.0519], [2019.99362, 2.112, 0.0466], [2020.02507, 1.6975, 0.0739], [2020.05455, 1.717, 0.0886], [2020.0907, 2.393, 0.0795], [2020.11405, 2.216, 0.154], [2020.15492, 1.412, 0.0553], [2020.18515, 1.2895, 0.171], [2020.2051, 1.315], [2020.36374, 1.57, 0.0996], [2020.39217, 1.484, 0.092], [2020.6179, -0.068], [2020.7121, 0.372], [2020.75277, -0.2455, 0.108], [2020.77308, 0.038], [2020.81253, 0.301, 0.0681], [2020.84632, 0.8025, 0.121], [2020.8838, 0.953, 0.062], [2020.91544, 1.0305, 0.122], [2020.93117, 1.078, 0.0674], [2020.97444, 1.279, 0.0467], [2021.00098, 1.075, 0.0761], [2021.03752, 1.198, 0.0354], [2021.06959, 1.077, 0.0666], [2021.09917, 0.792, 0.0282], [2021.1267, 0.831, 0.118], [2021.1686, 0.712, 0.0863], [2021.19678, 1.092, 0.0682], [2021.22467, 0.851, 0.0554], [2021.26041, 0.916, 0.0672], [2021.28938, 0.884, 0.0475], [2021.3239, 1.242], [2021.3565, 1.061, 0.0554], [2021.38665, 0.869, 0.187], [2021.4099, 0.983], [2021.6854, 1.283], [2021.69983, 1.496], [2021.73275, 0.985, 0.091], [2021.7715, 1.095, 0.0354], [2021.79236, 1.112, 0.114], [2021.8302, 1.374, 0.0832], [2021.86541, 0.9825, 0.124], [2021.88991, 1.083, 0.112], [2021.92191, 0.892, 0.0768], [2021.95629, 1.33, 0.0885], [2021.99185, 1.6525], [2022.01816, 1.804, 0.0512], [2022.0517, 1.151, 0.269], [2022.08492, 0.782, 0.0696], [2022.1151, 0.4885, 0.109], [2022.1465, 0.504, 0.0722], [2022.17724, 0.3265, 0.0583], [2022.21392, -0.096, 0.0891], [2022.24244, -0.05, 0.0204], [2022.26778, -0.0915, 0.0421], [2022.30528, -0.075, 0.0414], [2022.33195, 0.059, 0.0401], [2022.36903, 0.2285, 0.0924], [2022.39721, 0.071, 0.0332], [2022.427, 0.351], [2022.6035, -0.154], [2022.6226, -0.183], [2022.65757, -0.012, 0.0914], [2022.67983, -0.127, 0.0649], [2022.71857, -0.0405, 0.146], [2022.74781, -0.138, 0.0497], [2022.78677, -0.217, 0.132], [2022.80723, -0.159, 0.0333], [2022.84181, -0.1475, 0.12], [2022.86998, -0.279, 0.0817], [2022.90869, -0.181, 0.0414], [2022.94386, -0.164, 0.0963], [2022.9681, -0.23, 0.0241], [2022.99, -0.163, 0.0475], [2023.03694, -0.246, 0.118], [2023.06235, -0.151, 0.021], [2023.0953, -0.0775, 0.105], [2023.12163, -0.1575, 0.0257], [2023.15675, -0.15, 0.0493], [2023.17988, -0.196, 0.146], [2023.2219, -0.136, 0.0285], [2023.26333, 0.005, 0.12], [2023.28357, -0.0905, 0.0472], [2023.31715, -0.103, 0.0534], [2023.3497, -0.1095, 0.0717], [2023.38138, -0.137, 0.0552], [2023.4044, -0.2815, 0.0823], [2023.64313, -0.238], [2023.66223, -0.19, 0.0489], [2023.70138, -0.233, 0.0613], [2023.725, -0.257], [2023.76173, -0.125, 0.062], [2023.78916, -0.168, 0.0293], [2023.82285, -0.1635, 0.0863], [2023.8547, -0.192, 0.0504], [2023.88792, -0.205, 0.0565], [2023.9251, -0.235, 0.0621], [2023.9369, -0.21], [2023.97797, -0.123, 0.114], [2024.01366, -0.185, 0.0329], [2024.04688, -0.189, 0.0272], [2024.07363, -0.241, 0.0589], [2024.1157, -0.181, 0.0402], [2024.14411, -0.087, 0.1], [2024.16823, -0.155, 0.0414], [2024.19897, -0.079, 0.0282], [2024.24073, -0.069, 0.126], [2024.26477, -0.168, 0.0171], [2024.29823, -0.251, 0.0696], [2024.33341, -0.2565, 0.038], [2024.36412, -0.228, 0.0263], [2024.39705, -0.11, 0.0583], [2024.4146, 0.17], [2024.61566, -0.156, 0.147], [2024.64584, -0.215, 0.132], [2024.67067, -0.129, 0.0466], [2024.70419, -0.108, 0.0572], [2024.73913, -0.043, 0.0982], [2024.76992, -0.223, 0.0558], [2024.81096, -0.203, 0.0448], [2024.83716, -0.169, 0.0277], [2024.86337, -0.122, 0.0446], [2024.89716, -0.1685, 0.0266], [2024.93307, -0.2095, 0.0344], [2024.95962, -0.132, 0.166], [2024.99818, -0.199, 0.0356], [2025.02578, -0.12, 0.115], [2025.0603, -0.151, 0.0369], [2025.09478, -0.1915, 0.0419], [2025.12231, -0.271, 0.084], [2025.15193, -0.1935, 0.039], [2025.19037, -0.266, 0.143], [2025.22247, -0.1755, 0.0402], [2025.24325, -0.1475, 0.0889], [2025.28457, -0.252, 0.0692], [2025.31451, -0.106, 0.0321], [2025.34599, -0.269, 0.0721], [2025.3738, -0.153, 0.0433], [2025.40661, -0.139, 0.0418], [2025.596, -0.149], [2025.6253, -0.161], [2025.66225, -0.1625, 0.0427], [2025.69434, -0.266, 0.0658], [2025.72071, -0.194, 0.0258], [2025.74858, -0.1115, 0.139], [2025.79623, -0.1705, 0.0832], [2025.82213, -0.2495, 0.0388], [2025.84891, -0.187, 0.161], [2025.88238, -0.1555, 0.0278], [2025.90869, -0.2615, 0.0776], [2025.94593, -0.24, 0.0421], [2025.97693, -0.16, 0.0364], [2026.00858, -0.097, 0.064], [2026.04426, -0.208, 0.0348], [2026.07095, -0.179, 0.0499], [2026.10321, -0.114, 0.0906], [2026.13845, -0.1545, 0.03], [2026.16998, 0.0105], [2026.19646, -0.211, 0.0595], [2026.23068, -0.302, 0.0597], [2026.26298, -0.2205, 0.0647], [2026.29314, -0.175, 0.0334], [2026.32092, -0.324, 0.079], [2026.3423, -0.0925], [2026.38444, -0.124, 0.0545], [2026.41435, -0.3315], [2026.64619, -0.1325, 0.0334], [2026.67833, -0.204], [2026.69669, -0.207, 0.058], [2026.7337, -0.1185, 0.062], [2026.7743, -0.2015, 0.0304], [2026.79918, -0.272, 0.0712], [2026.83405, -0.192, 0.132], [2026.86533, -0.211, 0.0324]]
    - label: "V (binned)"
      color: "#c83232"
      style: "points"
      points: [[2016.0882, 2.4675], [2016.0977, 2.823], [2016.1307, 2.078], [2016.1471, 3.438], [2016.1523, 2.4095], [2016.16253, 2.298], [2016.1744, 1.229], [2016.1877, 0.663], [2016.1963, 0.209], [2016.2427, 0.345], [2016.2535, 0.074], [2016.2672, 0.309], [2016.6049, -0.205], [2016.6098, -0.002, 0.178], [2016.6268, -0.397], [2016.6377, 0.199], [2016.6459, 0.0735, 0.176], [2016.6595, 0.065], [2016.6677, 0.213], [2016.6841, -0.028], [2016.6896, -0.297], [2016.6979, -0.174], [2016.7087, 0.004], [2016.7143, 0.242], [2016.72515, 0.529, 0.189], [2016.74094, 0.244, 0.119], [2016.7552, 0.036], [2016.76603, 0.014], [2016.7716, 0.065], [2016.7827, -0.011], [2016.81533, -0.087], [2016.8234, 0.07], [2016.84, 0.042], [2016.8482, 0.018], [2016.85625, 0.0975], [2016.8645, 0.472], [2016.8783, -0.059], [2016.9054, 0.409], [2016.9137, 0.461], [2016.9315, 0.3195, 0.0768], [2016.9716, 0.048], [2016.9796, 0.072], [2016.9901, 0.2845], [2016.9984, 0.129], [2017.0096, -0.009], [2017.01735, 0.0355, 0.179], [2017.02617, -0.009], [2017.03462, 0.014, 0.249], [2017.04665, 0.002, 0.126], [2017.0503, 0.1], [2017.0695, -0.077, 0.0656], [2017.0778, 0.36], [2017.08735, -0.0195, 0.15], [2017.0972, -0.24], [2017.10247, 0.239], [2017.1216, -0.0015, 0.189], [2017.131, -0.158, 0.0718], [2017.1437, -0.064], [2017.1492, -0.196], [2017.1626, -0.2785], [2017.1734, 0.108], [2017.1955, 0.0275], [2017.21034, 0.341, 0.0859], [2017.21743, 0.32, 0.0941], [2017.2255, 0.142], [2017.2337, -0.06], [2017.2474, -0.06], [2017.2556, -0.013], [2017.2635, 0.115], [2017.27715, -0.012, 0.141], [2017.2993, 0.461], [2017.30605, 0.0565, 0.12], [2017.3157, 0.255], [2017.3237, 0.744], [2017.3374, 0.795], [2017.3457, 0.21], [2017.3539, 1.06], [2017.373, 0.438], [2017.384, 0.061], [2017.4031, 0.124], [2017.4112, 0.286], [2017.7162, 1.876], [2017.72985, 1.7475, 0.147], [2017.7381, 1.351], [2017.7628, 1.74], [2017.771, 1.676], [2017.7872, 1.639], [2017.7981, 2.455], [2017.80495, 2.096, 0.0599], [2017.8173, 2.073], [2017.82445, 2.2795, 0.112], [2017.8693, 2.557], [2017.8761, 2.0465, 0.0898], [2017.8843, 1.835, 0.141], [2017.89512, 1.819, 0.148], [2017.9022, 2.043], [2017.9103, 2.463], [2017.9214, 2.606], [2017.9321, 2.654], [2017.9378, 2.773], [2017.9734, 2.798], [2018.0061, 2.629], [2018.0144, 2.24, 0.141], [2018.0228, 2.188, 0.126], [2018.0932, 1.378], [2018.11066, 1.609, 0.158], [2018.11795, 1.8655, 0.15], [2018.1263, 1.43, 0.087], [2018.1373, 1.643, 0.14], [2018.14695, 2.124, 0.0634], [2018.1524, 2.43, 0.249], [2018.17003, 2.208, 0.128], [2018.1812, 2.163], [2018.18806, 2.284, 0.136], [2018.19763, 1.728, 0.124], [2018.20445, 1.3395, 0.1], [2018.21402, 1.461, 0.089], [2018.22221, 1.641, 0.128], [2018.2304, 1.578], [2018.23817, 2.119, 0.188], [2018.24947, 1.921, 0.189], [2018.2577, 1.8935, 0.208], [2018.285, 2.607], [2018.2877, 2.074], [2018.30133, 2.195, 0.0869], [2018.33714, 2.29, 0.13]]
---

## Plain-language summary
Young stars grow by taking in gas, sometimes in outbursts that last for years. This likely young star was faint in 1999 and bright from at least the end of 2009. It began to fade in the infrared in late 2018, its visible light collapsed early in 2022, and it was still faint in December 2026. This may be the end of a long outburst, or one of several low states. We know of no spectrum taken since the fall.

## Results
| When | Brightness | Source |
|---|---|---|
| 20 Feb 1980 | i 19.3 | sky survey plate |
| 2 Feb 1999 | J 17.0, H 15.4, K 13.7 | 2MASS |
| 30 Dec 2009 | i 15.0 | Pan-STARRS |
| 2010 to March 2019 | 3.4 micron: 7.3 to 8.1 mag, 12 visits | WISE |
| 2018-19 | r 14.07 | ZTF |
| Late 2021 | r 14.77; 3.4 micron: 9.2 mag | ZTF, WISE |
| 12 Feb, 2 Apr 2022 | r 15.6, 17.45 | ZTF |
| Nov 2022 to March 2025 | r 18.99, flat | ZTF |
| March 2023, March 2024 | 3.4 micron: 11.5, 10.8 mag | WISE |

- **Second drop.** From mid-October to mid-November 2025 the 4.0 micron light fell from 13 to 8 mJy. By April 2026 about three quarters of the 2.2 micron light was gone (SPHEREx).
- **Gas.** Gaia's spectra show calcium emission in every year from 2014 to 2020, as expected if the star was taking in gas.
- **No return seen.** ASAS-SN caught a short, partial recovery in May 2022 (g about 17.6). From September 2022 to November 2026 no 30-day median was brighter than g 18.4.

Kulkarni et al. (2026, ApJ 1000, 188) describe similar long outbursts, some with a steep end.

## Ruled out
| Idea | Evidence against it |
|---|---|
| Fault in one survey | ZTF, ASAS-SN and WISE show the fall; comparison stars stay steady in WISE and SPHEREx |
| Neighbour mixed in | nearest Gaia star 12.4 arcsec away, G 19.2 |
| Ordinary dust in front, alone | it would dim 3.4 micron by about 0.4 mag and redden g-r by well over 1 mag; seen after late 2021: 2.3 and 0.2 mag |

Grey or very thick dust may still have added to the visible fall. From March 2016 to June 2017 Gaia saw the star mostly at G 16 to 17.5, against 14.3 in 2018-19, with little change of colour. That time the infrared stayed bright and the visible light came back.

## Limits
- "Young" rests on warm dust, calcium and H-alpha emission, and a place 12 arcmin from a known young star in Lynds 1664 (Magakian et al. 2016). We know of no classification spectrum, so another kind of dusty variable star is not excluded.
- The start is not dated: between February 1999 and December 2009.
- It was not quiet before. Plates of 1984 and 1995 show red light of 17.1 to 17.4, between the bright and the faint level, and it gave 0.2 to 0.4 Jy at 8 to 12 micron in 1983, 1996-97 and 2006-07, against 0.9 Jy in 2010. There may have been earlier bright phases.
- The IRAS position (1983) is 42 arcsec from the star, beyond its quoted error of 29 arcsec, but no other WISE source within 2 arcmin of it reaches 2% of this star's 12 micron light.
- We have no data from early June to early August 2022.
- The distance is unknown (poor Gaia fit), and so is the light now emitted beyond 5 micron.
