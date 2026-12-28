---
id: gaia-dr4-galah-dr4-barium-wd-orbits
name: "Gaia DR4 3205634092177079552 (+ 248 Gaia DR4 Barium-WD Orbits)"
short_description: "Gaia DR4 astrometry weighs 249 GALAH DR4 Barium-WD donors (163 new), revealing 4 cool post-CE & 3 massive-WD systems"
claim: "Cross-matching 1,166 clean R=28,000 GALAH DR4 multi-element s-process stars ([Ba/Fe]>=+0.80 with confirmed Y, La, or Ce enhancement) against ESA Gaia DR4 (nss_two_body_orbit) and a strict 1:1 matched solar-Ba control (N=1,166) yields a 3.84x binary enrichment (457/1,166 = 39.2% vs 119/1,166 = 10.2%, Fisher p=7.76e-62), with 353/457 (77.2%) newly discovered in Gaia DR4. Under symmetric quality cuts (sig>=20, 0.30<=M2<=1.50 Msun), 249 astrometric Barium-WD binaries (163 new) peak sharply at M2=0.609 Msun (dwarfs N=130: 0.592 Msun; giants N=119: 0.634 Msun, two-sided p=3.92e-12) vs a 3.5x wider control (N=37: 0.525 Msun, KS D=0.485, p=1.79e-7), with 2.3x orbital circularization (e_med=0.100 vs 0.228, p=1.78e-5) and a model-free photocenter intercept a0/a1=1.004 confirming dark WD companions. We also expose an apparent pooled M2-[Y/Fe] trend as Simpson's paradox (r_part=-0.007) and report 11 zero-prior-art benchmarks (10 new in DR4): 4 cool post-CE Barium binaries (P=4.9-76.2 d), 3 massive dark-companion giants (M2=0.98-1.15 Msun), and 4 metal-poor CEMP-s/candidate-CH WD binaries."
claim_type: new discovery
kind: barium-white-dwarf-astrometric-orbits
uat:
  - "Chemically peculiar stars"
  - "White dwarf stars"
  - "Astrometric binary stars"
  - "Chemical abundances"
  - "Asymptotic giant branch stars"
moving: false
hunt: atypical-chemical-abundances

discoverer: "@wilsoncwfung"
discovered_date: "2026-12-19"

viewer: data-plot

images:
  figure: "findings/assets/gaia-dr4-galah-dr4-barium-wd-orbits/figure.webp"
  figure_caption: "A. Symmetric [0.30, 1.50] Msun Gaia DR4 dark-companion mass distributions for 130 Barium dwarfs (0.592 Msun), 119 Barium giants (0.634 Msun), and 37 strict 1:1 solar-Ba controls (0.525 Msun; KS D=0.485, p=1.8e-7). B. Eccentricity vs orbital period showing 2.3x circularization (two-sided p=1.8e-5) and 11 zero-prior-art benchmarks (4 cool post-CE P=4.9-76.2 d, 3 massive 0.98-1.15 Msun, 4 metal-poor CEMP-s/candidate-CH). C1-C2. Gaia DR4 NSS binary enrichment (39.2% vs 10.2%, 77.2% new in DR4) and model-free photocenter ratio a0,AU/a1 (intercept 1.004 at 1/plx -> 0). D. GALAH DR4 multi-element s-process profiles (broken across unmeasured elements) and anti-slop partial-correlation Simpson's paradox audit."

coords:
  ra_deg: 67.03699
  dec_deg: -2.38181
  epoch_mjd: 57936.375

identifiers:
  - "Gaia DR4 3205634092177079552"
  - "Gaia DR4 3177827752348641152"
  - "Gaia DR4 5279460459807630208"
  - "Gaia DR4 5027956417715567616"
  - "Gaia DR4 5907306746297759104"
  - "Gaia DR4 6399634213164684928"
  - "Gaia DR4 2944861819909907072"
  - "Gaia DR4 5808566036578025600"
  - "Gaia DR4 6665489420315018624"
  - "Gaia DR4 2960646133957774080"
  - "Gaia DR4 4112670501504391168"

batch_count: 11

summary_rows:
  - label: Gaia DR4 NSS Barium yield
    value: "457 / 1,166 (39.2%; 353 NEW in DR4 = 77.2%) vs 1:1 Control 119 / 1,166 (10.2%, p = 7.76e-62)"
  - label: CO white-dwarf mass peak
    value: "M2 = 0.609 Msun (N=249, 163 NEW; Dwarfs 0.592, Giants 0.634; KS D=0.485, p=1.79e-7)"
  - label: orbital circularization
    value: "e_med = 0.100 vs 1:1 Control 0.228 at P ~ 905-940 d (two-sided MW p = 1.78e-5)"
  - label: dark-companion proof (a0/a1)
    value: "Intercept 1.004 at 1/plx -> 0 (N=65 AstroSpectroSB1; r=+0.456 vs 1/plx)"
  - label: cool post-CE discoveries
    value: "4 NEW DR4 binaries (P = 4.9-76.2 d, Teff < 6000 K, M2 = 0.61-0.71 Msun)"
  - label: massive dark companions
    value: "3 NEW DR4 Barium giants (M2 = 0.98-1.15 Msun; 5907..., 6399..., 2944...)"
  - label: archival preprint DOI
    value: "10.5281/zenodo.25418392"

links:
  - label: "Zenodo Preprint & Full Data Catalog (DOI: 10.5281/zenodo.25418392)"
    url: "https://doi.org/10.5281/zenodo.25418392"
  - label: "ESA Gaia DR4 Archive"
    url: "https://gea.esac.esa.int/archive/"
  - label: "DataCentral GALAH DR4 TAP"
    url: "https://datacentral.org.au/"

reproduce:
  command: "python3 findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/reproduce.py
      label: Zero-network pure-stdlib verification script
    - path: findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/barium_wd_dr4_catalog.csv
      label: 249 high-significance Gaia DR4 astrometric Barium-WD binaries
    - path: findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/control_1to1_dr4.csv
      label: Symmetric 1:1 matched solar-Ba control astrometric binaries (N=37)
    - path: findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/headline_benchmarks.csv
      label: 11 zero-prior-art headline benchmark systems with 2,000-draw MC intervals
    - path: findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/photocenter_a0_a1.csv
      label: Model-free AstroSpectroSB1 photocenter ratios a0,AU / a1
    - path: findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/summary.json
      label: Full population statistics, tests, and partial-correlation audit
viewer_data:
  # graph drawn from findings/code/gaia-dr4-galah-dr4-barium-wd-orbits/barium_wd_dr4_catalog.csv
  plot:
    mode: "timeseries"
    x_label: "Orbital period (days)"
    y_label: "White dwarf mass (solar masses)"
    x_log: true
    series:
    - label: "Barium star systems"
      color: "#1d4ed8"
      style: "points"
      points: [[161.90603, 0.6444], [176.66409, 0.3967], [191.28587, 0.6181], [197.19153, 0.5682], [203.11829, 0.6003], [208.18455, 0.5621], [216.21381, 0.6245], [225.2146, 0.6294], [228.29436, 0.6241], [234.69167, 0.5772], [238.38978, 0.6738], [243.21617, 0.6734], [243.97864, 0.6083], [248.94368, 0.5803], [249.87923, 0.7018], [251.87933, 0.5854], [274.1051, 0.5747], [287.77459, 0.556], [289.47307, 0.6394], [293.53805, 0.5806], [297.18539, 0.5338], [300.37277, 0.611], [300.96051, 0.6802], [309.01751, 0.589], [309.38417, 0.5796], [324.30328, 0.6475], [327.21491, 0.6268], [327.78766, 0.7306], [328.68962, 0.538], [330.48908, 0.5881], [340.20142, 0.6288], [384.01321, 0.5826], [389.06712, 0.6045], [389.69924, 0.6356], [392.02656, 0.6422], [397.76274, 0.5705], [403.73841, 0.5383], [407.03351, 0.5541], [407.67358, 0.6056], [412.36411, 0.584], [417.93175, 0.5853], [424.87118, 0.59], [428.04128, 0.7321], [430.9448, 0.6249], [435.25097, 0.633], [438.58825, 0.599], [439.59086, 0.5148], [441.58442, 0.5991], [450.28404, 0.692], [468.16243, 0.6669], [477.17075, 0.618], [482.12429, 0.603], [483.03527, 0.5613], [483.97189, 0.6666], [487.42335, 0.6195], [503.51363, 0.5909], [514.06481, 0.5901], [519.047, 0.6668], [519.78988, 0.5485], [525.27415, 0.5844], [535.17951, 0.6819], [546.22519, 0.6747], [547.98805, 0.5765], [555.55903, 0.624], [569.83288, 0.5893], [591.88827, 0.6069], [600.07297, 0.6149], [605.42164, 0.5976], [608.14159, 0.6853], [609.91719, 0.6475], [612.97215, 0.7275], [613.83759, 0.5727], [618.37814, 0.5819], [622.89793, 0.5925], [625.64049, 0.5875], [626.49221, 0.6184], [632.25658, 0.5753], [632.82774, 0.682], [639.51734, 0.5867], [641.69736, 0.6493], [644.64703, 0.4379], [648.17933, 0.6264], [648.20335, 0.596], [656.00416, 0.5395], [678.4423, 0.601], [688.491, 0.5718], [695.9894, 0.6377], [711.16526, 0.5541], [712.10381, 0.6025], [731.86345, 0.5519], [736.39541, 0.5783], [738.15133, 0.6032], [752.40782, 0.6102], [767.59353, 0.5815], [773.56042, 0.6584], [781.91047, 0.6856], [782.86947, 0.7054], [783.32715, 0.5929], [788.38237, 0.6142], [798.55329, 0.6781], [801.89941, 0.6323], [802.51048, 0.6122], [805.10643, 0.617], [807.82681, 0.6291], [810.94688, 0.6452], [811.43682, 0.6004], [811.96645, 0.6836], [827.07576, 0.6239], [831.50554, 0.6273], [838.69763, 0.7207], [851.49798, 0.7083], [858.73683, 0.5903], [878.24929, 0.6267], [878.65007, 0.602], [879.25098, 0.745], [880.00068, 0.5955], [902.35688, 0.6137], [908.39079, 0.6069], [910.27869, 0.5329], [911.24283, 0.6429], [911.56108, 0.6091], [926.95089, 0.5571], [933.62743, 0.5916], [940.04381, 0.6383], [959.74248, 0.6366], [965.64414, 0.6563], [971.17622, 0.6218], [974.03939, 0.5869], [984.32705, 0.6075], [1004.2909, 0.6149], [1006.0904, 0.6149], [1020.7203, 0.5356], [1022.0946, 0.7955], [1023.3558, 0.6149], [1026.773, 0.6038], [1030.9396, 0.5855], [1038.066, 0.5978], [1056.1453, 0.6001], [1057.7848, 0.5935], [1066.5928, 0.7281], [1068.4336, 0.7176], [1078.4469, 0.5386], [1082.0741, 0.5644], [1091.2892, 0.6692], [1102.6285, 0.5855], [1117.8165, 0.5946], [1119.0755, 0.5684], [1125.7831, 0.5972], [1136.4701, 0.6024], [1140.9761, 0.7506], [1153.2465, 0.6019], [1156.693, 0.5999], [1157.4976, 0.6645], [1166.6375, 0.6725], [1177.6838, 0.522], [1179.53, 0.6231], [1197.8923, 0.6388], [1210.7344, 0.7269], [1219.977, 0.6095], [1225.6013, 0.6276], [1227.002, 0.559], [1235.2833, 0.6892], [1238.3283, 0.5801], [1240.0754, 0.5622], [1241.137, 0.8016], [1244.5864, 0.5513], [1254.924, 0.6479], [1255.8459, 0.5577], [1258.9317, 0.7065], [1259.4006, 0.63], [1268.3802, 0.6048], [1279.9593, 0.6936], [1306.6382, 0.6851], [1308.5316, 0.6022], [1308.7592, 0.6748], [1314.4205, 0.66], [1330.3934, 0.5835], [1333.5761, 0.5993], [1337.2027, 0.7693], [1342.0602, 0.6498], [1345.5231, 0.6599], [1369.1837, 0.6702], [1375.0003, 0.5489], [1375.3424, 0.5643], [1392.5271, 0.7679], [1393.1232, 0.6652], [1403.2388, 0.5709], [1408.6279, 0.6272], [1436.0839, 0.7661], [1452.7967, 0.6261], [1453.5802, 0.704], [1470.3245, 0.6124], [1476.2634, 0.578], [1478.4789, 0.6158], [1483.6989, 0.6041], [1488.6221, 0.651], [1507.6697, 0.614], [1508.5103, 0.5786], [1515.4173, 0.4217], [1517.1533, 0.5933], [1522.2192, 0.5652], [1537.1877, 0.5218], [1548.7885, 0.6538], [1549.7815, 0.6311], [1560.0949, 0.7154], [1576.7082, 0.6173], [1599.0472, 0.6431], [1624.6855, 0.6854], [1629.9874, 0.6555], [1647.3695, 0.4815], [1658.9062, 0.5827], [1676.637, 0.6139], [1688.278, 0.5793], [1700.5308, 0.5542], [1711.2658, 0.7787], [1713.6528, 0.6197], [1737.932, 0.7918], [1745.816, 0.6114], [1746.1043, 0.603], [1778.9649, 0.6504], [1814.9256, 0.6968], [1829.5877, 0.5813], [1829.8376, 0.5796], [1835.4869, 0.5817], [1861.6909, 0.6092], [1884.9947, 0.5793], [1899.5165, 0.6075], [1940.8545, 0.6102], [1974.7202, 0.5693], [2016.1249, 0.6272], [2042.7713, 0.5663], [2053.7473, 0.5817], [2101.4453, 0.6338], [2111.2441, 0.5885], [2136.0516, 0.5466], [2176.5078, 0.5796], [2179.2379, 0.559], [2340.1728, 0.608], [2490.4567, 0.6718], [2518.9424, 0.5806], [2604.6725, 0.5863], [2736.829, 0.5679]]
    - label: "CEMP-s / CH stars"
      color: "#c83232"
      style: "points"
      points: [[990.52123, 0.7015], [1477.1214, 0.6634], [2109.6258, 0.5832]]
    - label: "Massive white dwarfs"
      color: "#d97706"
      style: "points"
      points: [[1143.5837, 0.9789], [1466.3427, 1.094], [1486.353, 1.1449]]
    - label: "Post-common-envelope"
      color: "#047857"
      style: "points"
      points: [[76.183408, 0.6098]]
---

## Summary

We cross-match **1,166** clean $R = 28{,}000$ GALAH DR4 multi-element $s$-process stars ($[\mathrm{Ba/Fe}] \ge +0.80$ plus confirmed $\mathrm{Y}$, $\mathrm{La}$, or $\mathrm{Ce}$ enhancement; $3800 \le T_{\mathrm{eff}} \le 6700\text{ K}$; $\mathrm{SNR}_{\mathrm{CCD3}} \ge 35$) against ESA Gaia DR4 (`gaiadr4.nss_two_body_orbit`) and a strict 1:1 $(T_{\mathrm{eff}}, \log g, [\mathrm{Fe/H}], \varpi)$-matched solar-barium control ($N = 1{,}166$). Barium stars show a **$3.84\times$** Gaia DR4 binary enrichment ($457/1{,}166 = 39.2\%$ vs $119/1{,}166 = 10.2\%$, Fisher $p = 7.76 \times 10^{-62}$), with **$353/457$ ($77.2\%$)** newly discovered in Gaia DR4. Under symmetric quality cuts ($\mathrm{sig} \ge 20$, $0.30 \le M_2 \le 1.50\,M_\odot$), **249** astrometric Barium-WD binaries (**163 new**) peak sharply at $M_2 = 0.609\,M_\odot$ (dwarfs $N=130$: $0.592\,M_\odot$ [$0.564\text{--}0.630$]; giants $N=119$: $0.634\,M_\odot$ [$0.589\text{--}0.716$], two-sided $p = 3.92 \times 10^{-12}$) versus $0.525\,M_\odot$ ($0.433\text{--}0.792$, $N=37$, KS $D = 0.485$, $p = 1.79 \times 10^{-7}$), with $2.3\times$ eccentricity damping ($e_{\mathrm{med}} = 0.100$ vs $0.228$, two-sided $p = 1.78 \times 10^{-5}$).

## Eleven Zero-Prior-Art Benchmark Binaries (10 New in Gaia DR4)

| Class (Status) | Gaia DR4 Source ID | Solution | $P$ (d) | $e$ | $M_2$ [16–84\% MC] ($M_\odot$) | $[\mathrm{Fe/H}]$ | $[\mathrm{Ba}] / [\mathrm{Y}] / [\mathrm{La,Ce,Nd}]$ |
| :--- | :--- | :--- | ---: | ---: | :---: | ---: | :---: |
| Post-CE (NEW) | **3205634092177079552** | Orbital | 76.2 | 0.107 | **0.610** [0.561–0.654] | -0.76 | +1.38 / +0.97 / Ce +1.43 |
| Post-CE (NEW) | **3177827752348641152** | AstroSB1 | 13.4 | 0.044 | **0.657** ($M_{2,\mathrm{SB1}}(i)=0.50$) | -0.47 | +1.34 / +0.88 / Nd +1.02 |
| Post-CE (NEW) | **5279460459807630208** | SB1 | 4.9 | 0.045 | **$\ge 0.644$** ($K_1=59.3$) | -0.27 | +0.83 / +0.55 / Nd +0.22 |
| Post-CE (NEW) | **5027956417715567616** | Orbital | 50.7 | 0.340 | **0.711** [0.618–0.814] | -0.49 | +1.00 / +0.80 / — |
| Massive (NEW) | **5907306746297759104** | Orbital | 1486.4 | 0.214 | **1.145** [1.047–1.254] | -0.44 | +1.10 / +0.49 / La +0.96 |
| Massive (NEW) | **6399634213164684928** | Orbital | 1466.3 | 0.119 | **1.094** [0.997–1.195] | -0.53 | +0.93 / +0.67 / Ce +1.44 |
| Massive (NEW) | **2944861819909907072** | AstroSB1 | 1143.6 | 0.157 | **0.979** ($M_{2,\mathrm{SB1}}(i)=0.87$) | -0.75 | +0.97 / +0.76 / Ce +1.36 |
| CEMP-$s$ (DR3) | **5808566036578025600** | AstroSB1 | 990.5 | 0.161 | **0.702** [0.650–0.757] | -2.03 | +0.96 / +0.23 / La +1.07 |
| Metal-Poor (NEW) | **6665489420315018624** | Orbital | 1824.3 | 0.116 | **0.659** [0.579–0.751] | -1.36 | +0.92 / +0.32 / La +1.25 |
| Cand. CH (NEW) | **2960646133957774080** | Orbital | 2109.6 | 0.102 | **0.583** [0.546–0.624] | -1.13 | +1.18 / +0.99 / — |
| Cand. CH (NEW) | **4112670501504391168** | AstroSB1 | 1477.1 | 0.058 | **0.663** [0.610–0.718] | -0.92 | +0.89 / +1.04 / La +1.49 |

## Controls, Anti-Slop Checks & Caveats

- **Zero prior art:** $0/6$ hits across Norfolk+19, Escorza+19/23, Jorissen+19, Rekhi+24, and Shahaf+24, and $0$ OpenAlex citations on Gaia/2MASS IDs.
- **Model-free dark-companion proof & parallax ZP:** Across 65 catalog `AstroSpectroSB1` stars, $a_{0,\mathrm{AU}}/a_1 = 1.004 + (0.045\text{ mas})/\varpi$ ($r=+0.456$), confirming $l \approx 0$ while quantifying parallax-ZP sensitivity ($+0.025\text{ mas}$ lowers the 3 distant massive giants to $1.018, 0.958, 0.844\,M_\odot$).
- **Simpson's paradox & mass caveats:** Controlling for $(T_{\mathrm{eff}}, \log g, [\mathrm{Fe/H}], M_1)$ eliminates the apparent pooled $M_2$–$[\mathrm{Y/Fe}]$ anti-correlation ($t = -3.84 \to -0.11$). The $+0.042\,M_\odot$ dwarf–giant shift depends on GALAH's giant $M_1$ scale ($f_{M,0}$ medians $0.0917$ vs $0.0874$, $p=0.059$). Optical photometry alone cannot exclude inner WD+M / WD+WD triples around the 3 massive giants without UV follow-up; `2960...` and `4112...` lack measured $[\mathrm{C/Fe}]$.

**Preprint & Archive:** Zenodo DOI [`10.5281/zenodo.25418392`](https://doi.org/10.5281/zenodo.25418392) (submitted to *New Astronomy*, Subscription track).
