---
id: ceers-ddt-106279-wd-t-dwarf
name: 'CEERS DDT 106279: a faint moving point whose Webb spectrum shows a brown dwarf plus smooth light of 5,500 K'
short_description: Webb spectrum of a faint moving point shows the methane peaks of a T5 to T6 dwarf on a smooth 5,500 K continuum
claim: 'The public Webb NIRSpec prism spectrum of CEERS DDT 106279 (programme DD 2750, 24 March 2023; r = 24.6) is a smooth continuum close to a 5,500 K blackbody plus peaks at 1.07, 1.27, 1.58, 2.08 and 4.05 micron that match a T dwarf (best T5 to T6, range T4 to T7). The peaks at 1.27, 1.58, 2.08 and 4.05 micron are present in each of the 9 exposures. In Hubble images of 2004 and 2013 the object is unresolved and moves 7.8 ± 1.2 mas a year against field objects, so it is in our Galaxy. The light of the T dwarf lies within 7 mas (3 sigma) of the smooth light along the slit. The smooth light would fit a cool white dwarf at roughly 1,000 pc, but no line of one is seen. It is not shown that the two are bound.'
claim_type: 'measurement: a T dwarf on a smooth continuum in a public spectrum (no prior report found as of 2026-12-22)'
kind: T dwarf spectrum on a smooth continuum
uat:
- White dwarf stars
- T dwarfs
- Brown dwarfs
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 10
  survey: auto
  figure: findings/assets/ceers-ddt-106279-wd-t-dwarf/figure.webp
  figure_caption: 'Top: the Webb spectrum split into a blackbody and a T6 standard. The labels call the blackbody "white dwarf"; that is the likely reading, not a proven one. Lower left: the excess at three slit positions. Lower right: Hubble shifts of the object and 16 others; a line joins the two filters.'
coords:
  ra_deg: 214.858499
  dec_deg: 52.928593
  epoch_mjd: null
identifiers:
- CEERS DDT 2750_106279 (DAWN JWST Archive)
summary_rows:
- label: Brown dwarf type
  value: T5 to T6 (range T4 to T7)
  dim: SpeX spectra of known dwarfs plus a blackbody, 0.85 to 2.4 micron
- label: Motion
  value: 7.8 ± 1.2 mas a year, towards the south-east
  dim: Hubble ACS, 2004 to 2013; error from 16 comparison objects
- label: Offset of the two lights along the slit
  value: less than 7 mas (3 sigma)
  dim: March 2023
- label: Distance
  value: about 1,000 pc
  dim: 'if the smooth light is a white dwarf, models give 790 to 960 pc for 0.6 solar masses (550 to 1,250 pc for other masses); T5 to T6 dwarf 1,000 to 1,130 pc ± 20%'
reproduce:
  command: 'cd findings/code/ceers-ddt-106279-wd-t-dwarf/ && uv run --with numpy,pandas,scipy python check_pair.py .'
  files:
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/check_pair.py
    label: Spectral fits, exposures, motion and the Webb position test
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/spectrum.csv
    label: Webb prism spectrum (DAWN JWST Archive)
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/dwarf_spectra.csv
    label: Spectra of 15 known dwarfs (SpeX Prism Library)
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/dwarf_list.csv
    label: Names, types and source papers of those dwarfs
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/exposures.csv
    label: Peak strengths in the nine exposures
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/hubble_controls.csv
    label: Hubble shifts of the object and of every comparison object
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/hubble_positions.csv
    label: Hubble positions in all nine images
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/webb_shutters.csv
    label: Place of the light in the Webb shutters, 75 targets
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/webb_plan_frame.csv
    label: Hubble positions against the Webb plan
credit:
  observed_by: JWST programme DD 2750 (PI Arrabal Haro); HST programmes 10134, 12063, 12177
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents, in the DAWN JWST Archive (Brammer; de Graaff et al. 2025; Heintz et al. 2025)
data:
  survey: JWST NIRSpec (DAWN JWST Archive v4 and MAST); HST ACS; CFHTLS
  release: DJA v4 file ceers-ddt-v4_prism-clear_2750_106279; MAST products of 2026-12-22
  usage_rules: 'Public data. DJA spectra CC BY 4.0 (cite de Graaff et al. 2025, Heintz et al. 2025, Valentino et al. 2025, Pollock et al. 2025, msaexp). SpeX Prism Library: Burgasser et al. 2017 and the source paper of each spectrum. Webb T dwarf standards: programme GO 2302 (Beiler et al. 2024). White dwarf models: Koester 2010 (SVO) and the Montreal cooling tables (Bedard et al. 2020). Dwarf distances: Dupuy & Liu 2012.'
known_check:
  date: '2026-12-22'
  sources:
  - 'Skydex entries and open pull requests, by position and topic; ADS full text, arXiv and Zenodo by id, position and topic'
  - 'Brown dwarf lists of Tu et al. 2025, Holwerda et al. 2024, Hainline et al. 2024 and 2026, Morrissey et al. 2026; CANDELS and 3D-HST catalogues; CFHTLS on VizieR'
  result: 'No earlier report found. The object is in none of the published lists of brown dwarfs from Webb spectra that we could read. Not checked: SIMBAD (down); the unpublished list of dwarfs from the DAWN archive by the UC San Diego group (meeting abstracts only), which may include it.'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/ceers-ddt-106279-wd-t-dwarf/spectrum.csv
  plot:
    mode: "spectrum"
    x_label: "Wavelength (µm)"
    y_label: "Flux (µJy)"
    series:
    - label: "Spectrum"
      color: "#1d4ed8"
      style: "line"
      points: [[0.5491, 0.84541], [0.5523, 0.53854], [0.5555, 0.48412], [0.5587, 0.53158], [0.562, 0.52542], [0.5654, 0.5122], [0.5688, 0.5605], [0.5723, 0.56295], [0.5758, 0.54903], [0.5794, 0.59469], [0.5831, 0.55104], [0.5869, 0.54044], [0.5907, 0.57641], [0.5946, 0.59732], [0.5985, 0.57698], [0.6026, 0.57372], [0.6067, 0.59924], [0.6108, 0.57876], [0.6151, 0.61599], [0.6195, 0.65556], [0.6239, 0.66155], [0.6285, 0.65072], [0.6331, 0.64787], [0.6378, 0.65102], [0.6426, 0.64783], [0.6475, 0.66402], [0.6526, 0.64471], [0.6577, 0.66663], [0.6629, 0.68315], [0.6683, 0.71445], [0.6738, 0.71243], [0.6794, 0.71334], [0.6851, 0.71935], [0.6909, 0.74583], [0.6969, 0.73629], [0.7031, 0.73721], [0.7093, 0.72823], [0.7157, 0.74125], [0.7223, 0.73188], [0.729, 0.74334], [0.7359, 0.7507], [0.743, 0.76053], [0.7502, 0.74911], [0.7576, 0.72731], [0.7652, 0.75629], [0.7729, 0.78185], [0.7809, 0.7873], [0.7891, 0.77836], [0.7974, 0.79515], [0.806, 0.78554], [0.8148, 0.81024], [0.8238, 0.79991], [0.8331, 0.79328], [0.8426, 0.78366], [0.8523, 0.79517], [0.8623, 0.77543], [0.8725, 0.7884], [0.883, 0.79201], [0.8938, 0.81183], [0.9048, 0.8288], [0.9162, 0.84328], [0.9278, 0.86872], [0.9397, 0.86862], [0.9518, 0.87292], [0.9643, 0.88934], [0.9771, 0.87738], [0.9902, 0.88357], [1.0035, 0.8831], [1.0172, 0.90453], [1.0312, 0.8899], [1.0455, 0.87719], [1.0601, 0.89184], [1.075, 0.87719], [1.0902, 0.8513], [1.1057, 0.83146], [1.1214, 0.83661], [1.1375, 0.8645], [1.1538, 0.84342], [1.1704, 0.86145], [1.1872, 0.88409], [1.2043, 0.92657], [1.2216, 0.95226], [1.2392, 0.99655], [1.2569, 1.02153], [1.2749, 0.99753], [1.293, 0.93273], [1.3113, 0.83308], [1.3298, 0.74862], [1.3484, 0.71439], [1.3671, 0.697], [1.386, 0.71063], [1.405, 0.67569], [1.424, 0.67203], [1.4431, 0.71527], [1.4623, 0.71061], [1.4816, 0.71386], [1.5009, 0.72853], [1.5202, 0.77549], [1.5395, 0.81364], [1.5588, 0.84376], [1.5782, 0.81442], [1.5975, 0.72769], [1.6168, 0.67394], [1.6361, 0.66682], [1.6554, 0.64752], [1.6746, 0.64827], [1.6938, 0.64102], [1.7129, 0.6502], [1.7319, 0.64564], [1.7509, 0.6181], [1.7699, 0.61209], [1.7887, 0.58606], [1.8075, 0.61093], [1.8262, 0.57823], [1.8449, 0.55813], [1.8634, 0.55507], [1.8819, 0.56202], [1.9002, 0.56773], [1.9185, 0.54365], [1.9367, 0.55966], [1.9549, 0.53658], [1.9729, 0.55504], [1.9908, 0.55614], [2.0086, 0.563], [2.0264, 0.61133], [2.044, 0.61797], [2.0616, 0.61626], [2.0791, 0.62424], [2.0964, 0.63132], [2.1137, 0.60406], [2.1309, 0.58782], [2.148, 0.55989], [2.165, 0.53386], [2.1819, 0.48772], [2.1987, 0.47993], [2.2154, 0.46257], [2.232, 0.44061], [2.2486, 0.42859], [2.265, 0.40744], [2.2814, 0.41628], [2.2976, 0.41323], [2.3138, 0.40309], [2.3299, 0.3954], [2.3459, 0.37073], [2.3618, 0.37567], [2.3777, 0.37733], [2.3934, 0.38114], [2.4091, 0.37173], [2.4247, 0.37083], [2.4402, 0.38573], [2.4556, 0.36761], [2.4709, 0.36392], [2.4862, 0.38342], [2.5014, 0.37305], [2.5165, 0.35855], [2.5315, 0.33409], [2.5465, 0.35118], [2.5614, 0.34362], [2.5762, 0.31104], [2.5909, 0.32423], [2.6056, 0.33508], [2.6202, 0.31918], [2.6347, 0.33147], [2.6491, 0.3211], [2.6635, 0.30359], [2.6778, 0.31267], [2.6921, 0.31496], [2.7063, 0.31177], [2.7204, 0.31127], [2.7344, 0.29822], [2.7484, 0.3023], [2.7623, 0.29106], [2.7762, 0.28693], [2.79, 0.28433], [2.8037, 0.30778], [2.8173, 0.2866], [2.831, 0.27564], [2.8445, 0.27936], [2.858, 0.29559], [2.8714, 0.29744], [2.8848, 0.30983], [2.8981, 0.2952], [2.9113, 0.31825], [2.9245, 0.288], [2.9377, 0.2931], [2.9508, 0.27211], [2.9638, 0.28543], [2.9768, 0.27428], [2.9897, 0.27668], [3.0026, 0.29246], [3.0154, 0.30177], [3.0282, 0.28446], [3.0409, 0.28368], [3.0536, 0.27542], [3.0662, 0.26043], [3.0787, 0.28265], [3.0913, 0.26015], [3.1037, 0.25422], [3.1161, 0.24742], [3.1285, 0.21585], [3.1408, 0.228], [3.1531, 0.21446], [3.1653, 0.22322], [3.1775, 0.20962], [3.1897, 0.1955], [3.2018, 0.21545], [3.2138, 0.21263], [3.2258, 0.19909], [3.2378, 0.2111], [3.2497, 0.2068], [3.2616, 0.20828], [3.2734, 0.21248], [3.2852, 0.21016], [3.297, 0.21304], [3.3087, 0.20469], [3.3204, 0.19185], [3.332, 0.19937], [3.3436, 0.18853], [3.3551, 0.2057], [3.3666, 0.20585], [3.3781, 0.17076], [3.3895, 0.17967], [3.4009, 0.202], [3.4123, 0.19055], [3.4236, 0.18892], [3.4349, 0.19703], [3.4461, 0.18496], [3.4573, 0.20138], [3.4685, 0.18411], [3.4796, 0.17851], [3.4907, 0.18445], [3.5018, 0.19332], [3.5128, 0.18359], [3.5238, 0.19194], [3.5348, 0.19455], [3.5457, 0.17984], [3.5566, 0.19021], [3.5675, 0.19526], [3.5783, 0.17799], [3.5891, 0.19306], [3.5998, 0.21601], [3.6105, 0.19787], [3.6212, 0.20518], [3.6319, 0.20257], [3.6425, 0.19975], [3.6531, 0.19502], [3.6637, 0.21104], [3.6742, 0.20017], [3.6847, 0.23868], [3.6952, 0.22227], [3.7056, 0.2143], [3.7161, 0.22327], [3.7264, 0.23661], [3.7368, 0.22658], [3.7471, 0.22389], [3.7574, 0.22035], [3.7677, 0.23081], [3.7779, 0.23542], [3.7881, 0.24625], [3.7983, 0.23948], [3.8085, 0.25632], [3.8186, 0.27398], [3.8287, 0.27487], [3.8388, 0.25049], [3.8488, 0.25134], [3.8588, 0.24029], [3.8688, 0.26506], [3.8788, 0.27746], [3.8887, 0.26269], [3.8986, 0.25499], [3.9085, 0.25135], [3.9184, 0.29598], [3.9282, 0.27844], [3.938, 0.27405], [3.9478, 0.24626], [3.9575, 0.31796], [3.9673, 0.30649], [3.977, 0.26859], [3.9866, 0.28988], [3.9963, 0.29278], [4.0059, 0.29469], [4.0155, 0.30016], [4.0251, 0.31153], [4.0347, 0.32093], [4.0442, 0.30478], [4.0537, 0.32862], [4.0632, 0.31915], [4.0727, 0.31976], [4.0821, 0.33064], [4.0915, 0.28019], [4.1009, 0.30064], [4.1103, 0.32491], [4.1197, 0.33014], [4.129, 0.30198], [4.1383, 0.31402], [4.1476, 0.33234], [4.1569, 0.31843], [4.1661, 0.30491], [4.1753, 0.2618], [4.1845, 0.2174], [4.1937, 0.16571], [4.2029, 0.19314], [4.212, 0.16379], [4.2211, 0.13607], [4.2302, 0.15934], [4.2393, 0.14784], [4.2483, 0.166], [4.2574, 0.15962], [4.2664, 0.1209], [4.2754, 0.13641], [4.2843, 0.13213], [4.2933, 0.14735], [4.3022, 0.13002], [4.3111, 0.16334], [4.32, 0.16938], [4.3289, 0.17613], [4.3378, 0.14603], [4.3466, 0.11893], [4.3554, 0.16808], [4.3642, 0.15743], [4.373, 0.15723], [4.3817, 0.1616], [4.3905, 0.18503], [4.3992, 0.14722], [4.4079, 0.18029], [4.4166, 0.15818], [4.4253, 0.15555], [4.4339, 0.16836], [4.4425, 0.19141], [4.4511, 0.1512], [4.4597, 0.15678], [4.4683, 0.17448], [4.4769, 0.16327], [4.4854, 0.17056], [4.4939, 0.14435], [4.5024, 0.16217], [4.5109, 0.13387], [4.5194, 0.14152], [4.5279, 0.12834], [4.5363, 0.14001], [4.5447, 0.11846], [4.5531, 0.14281], [4.5615, 0.12332], [4.5699, 0.12112], [4.5782, 0.12909], [4.5866, 0.11811], [4.5949, 0.1322], [4.6032, 0.16601], [4.6115, 0.13625], [4.6198, 0.1167], [4.628, 0.0795], [4.6363, 0.13296], [4.6445, 0.14472], [4.6527, 0.14247], [4.6609, 0.13935], [4.6691, 0.15833], [4.6772, 0.14063], [4.6854, 0.15358], [4.6935, 0.14365], [4.7016, 0.13903], [4.7097, 0.11306], [4.7178, 0.14998], [4.7259, 0.13168], [4.7339, 0.11534], [4.742, 0.09834], [4.75, 0.14004], [4.758, 0.10449], [4.766, 0.10726], [4.774, 0.0908], [4.782, 0.14004], [4.7899, 0.13562], [4.7979, 0.17854], [4.8058, 0.10764], [4.8137, 0.13623], [4.8216, 0.11902], [4.8295, 0.09349], [4.8373, 0.14918], [4.8452, 0.12927], [4.853, 0.12808], [4.8609, 0.08447], [4.8687, 0.14333], [4.8765, 0.18522], [4.8843, 0.12549], [4.892, 0.11154], [4.8998, 0.07574], [4.9075, 0.1064], [4.9153, 0.12793], [4.923, 0.12412], [4.9307, 0.12284], [4.9384, 0.20193], [4.9461, 0.18902], [4.9537, 0.14353], [4.9614, 0.1456], [4.969, 0.14249], [4.9766, 0.13583], [4.9842, 0.17762], [4.9918, 0.14721], [4.9994, 0.13252], [5.007, 0.1077], [5.0146, 0.15964], [5.0221, 0.1139], [5.0297, 0.12031], [5.0372, 0.18512], [5.0447, 0.16448], [5.0522, 0.12733], [5.0597, 0.1941], [5.0672, 0.29835], [5.0746, 0.12382], [5.0821, 0.12853], [5.0895, 0.20157], [5.0969, 0.12174], [5.1043, 0.17902], [5.1117, 0.12346], [5.1191, 0.18817], [5.1265, 0.22129], [5.1339, 0.16605], [5.1412, 0.12654], [5.1486, 0.17694], [5.1559, 0.18114], [5.1632, 0.13015], [5.1705, 0.23535], [5.1778, 0.15107], [5.1851, 0.16804], [5.1924, 0.16304], [5.1997, 0.19156], [5.2069, 0.1118], [5.2142, 0.16779], [5.2214, 0.1261], [5.2286, 0.12191], [5.2358, 0.17375], [5.243, 0.16639], [5.2502, 0.29132], [5.2574, 0.14176], [5.2645, 0.17094], [5.2717, 0.14665], [5.2788, 0.08195], [5.2859, 0.13141], [5.2931, 0.20466], [5.3002, 0.19406], [5.3073, 0.08057], [5.3144, 0.10809], [5.3214, 0.2057], [5.3285, 0.19281], [5.3356, 0.21947], [5.3426, 0.19542], [5.3496, 0.06886], [5.3567, 0.15954], [5.3637, 0.11823], [5.3707, 0.11701], [5.3777, 0.15669], [5.3847, 0.1048], [5.3916, 0.14731], [5.3986, 0.09607], [5.4055, 0.13626], [5.4125, 0.09959], [5.4194, 0.13026], [5.4263, 0.05504], [5.4332, 0.26304], [5.4402, 0.21821], [5.447, 0.13383], [5.4539, 0.24412], [5.4608, 0.21833], [5.4677, 0.19544], [5.4745, 0.09897], [5.4814, 0.23474], [5.4882, 0.2432], [5.495, 0.11318], [5.5018, -0.18795]]
---

## Plain-language summary
Webb's spectrum of a faint point in a well-studied deep field shows the methane-marked glow of a brown dwarf on top of smooth light from something at about 5,500 K. The point drifts slowly across the sky, so it is in our Galaxy. The smooth light is best explained by a white dwarf, the cooling core of a dead star, about 3,000 light years away. But no line of a white dwarf is seen.

## Methods
We fitted the public spectrum with a blackbody plus each of 98 SpeX spectra of known dwarfs (M, L, T and subdwarfs), and extracted the nine exposures ourselves. We compared Hubble positions from 2004 and 2013, filter by filter, for this object and for every compact object nearby that is measured in both filters, with none removed.

## Results
| Test | Result |
| --- | --- |
| Blackbody alone, 0.85 to 2.4 micron | chi-squared 1,460 for 93 pixels |
| Blackbody + T4.5, T5.5, T6, T6.5, T8 dwarf | 194, 164, 147, 149, 252 |
| Blackbody + M or L dwarf, or subdwarf | 1,080 or more |
| Peaks over neighbouring light, mean of 9 exposures | 1.27, 1.27, 1.25 and 1.69 at 1.27, 1.58, 2.08 and 4.05 micron; lowest single value 1.19 |
| Motion | (+5.7 ± 1.2, -5.3 ± 1.3) mas a year east and north |

- **Not a galaxy or a single star.** None of 11,457 other prism spectra in the archive fits it alone, and 5,160 galaxies tried at any redshift do not fit, alone or with a blackbody. The peaks are 3.5 to 31 pixels wide, against about 2 for an emission line.
- **Motion.** From 2004 to 2013 the object shifted by 70 mas, and the two filters agree to 2 mas. Three of 16 comparison objects shift as much. For two of them the filters disagree by more than 100 mas, so one image is spoiled; the third is a bright star that probably does move.
- **Webb agrees with the motion.** The shutter was aimed with an older position. In 2023 the light fell 0.9 ± 0.4 pixel from the planned place along the slit, and the features of the brown dwarf 0.75 ± 0.35 pixel to the blue. The Hubble motion predicts 0.8 and 0.5.
- **A normal star is very unlikely.** It would be beyond 38 kpc and moving at about 1,400 km/s.

## Discussion
A T dwarf falling by chance within the same 0.2 arcsecond shutter is expected about once in a million targets. This object was picked out of 47,616 public prism spectra, so over the whole archive the chance is about 5%, and lower if the match along the slit is counted.

Limits:
- No spectral line of a white dwarf is seen; it is inferred from colour, faintness and motion.
- The early Hubble position rests on a single visit in 2004.
- Beyond 4 micron the brown dwarf is fainter than T5 and T6 standards scaled to the shorter wavelengths, by 1.3 to 1.9 times at 4.05 micron and about 3 times further out. We have no explanation.
- No infrared image from another year exists to show the two moving together.

Deeper Webb imaging in a few years would test whether they do.

## Corrections
- 2026-12-27: Title, short description and claim had named a cool white dwarf as the source of the smooth light. They now state what was measured: a T dwarf on a smooth 5,500 K continuum. A white dwarf is still the best explanation, but no line of one is seen. The measurements are unchanged.
