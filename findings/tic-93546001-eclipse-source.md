---
id: tic-93546001-eclipse-source
name: TIC 93546001
short_description: The fainter star in a TESS pair shows a 2.789-day eclipse cycle
claim: "Candidate source attribution and ephemeris. The alternating eclipses in the TIC 93545990 aperture repeat every 2.789069 days and localize to TIC 93546001, 10.60 arcsec away."
claim_type: link
kind: eclipsing-binary
status: candidate
moving: false
discoverer: "Mehul Rao (@mehulrao)"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  figure: findings/assets/tic-93546001-eclipse-source/evidence.webp
  figure_caption: "Top, the projected position of missing TESS light relative to the blend. Positive shifts point toward the fainter source. Bottom, resolved Gaia and NEOWISE measurements around TESS predictions."
  survey: dss2
  fov_arcsec: 74
coords:
  ra_deg: 129.96653586221515
  dec_deg: -51.921452950249325
  epoch_mjd: 57936.375
identifiers:
  - TIC 93546001
  - Gaia DR4 5321626211032534912
  - Gaia DR3 5321626211032534912
  - 2MASS J08395199-5155174
  - WISE J083951.97-515517.2
  - UCAC4 191-019844
summary_rows:
  - {label: "Full cycle", value: "2.789069 days", dim: "Alternating depths in all seven sectors"}
  - {label: "TESS eclipse centers", value: "123", dim: "60 deeper, 63 shallower"}
  - {label: "Eclipse source", value: "TIC 93546001", dim: "Four Gaia fades within 28 minutes"}
  - {label: "Infrared fading", value: "0.119 mag in W1", dim: "30 measurements over 18 seasons"}
reproduce:
  command: uv run findings/code/tic-93546001-eclipse-source/analyze.py
  data_inputs: "TESSCut 9 by 9 pixels in sectors 8, 36, 61–63, 89 and 90, MAST PRFs, Horizons TESS -95, Gaia DR4 epoch photometry and IRSA NEOWISE-R single exposures. Add --rebuild replay to download and refit."
  files:
    - {path: findings/code/tic-93546001-eclipse-source/analyze.py, label: Timing fit and control checks}
    - {path: findings/code/tic-93546001-eclipse-source/pixels.py, label: TESS extraction and eclipse injections}
    - {path: findings/code/tic-93546001-eclipse-source/bary.py, label: Barycentric time correction}
    - {path: findings/code/tic-93546001-eclipse-source/photometry.py, label: Gaia and NEOWISE reductions}
    - {path: findings/code/tic-93546001-eclipse-source/dr4.py, label: Public Gaia archive reader}
    - {path: findings/code/tic-93546001-eclipse-source/register.py, label: Additional detector registration test}
    - {path: findings/code/tic-93546001-eclipse-source/plot.py, label: Evidence plot}
    - {path: findings/code/tic-93546001-eclipse-source/events.csv, label: Eclipse centers and blended depths}
    - {path: findings/code/tic-93546001-eclipse-source/windows.csv, label: All predicted and control windows}
    - {path: findings/code/tic-93546001-eclipse-source/trials.csv, label: Event and injection measurements}
    - {path: findings/code/tic-93546001-eclipse-source/stacks.csv, label: Stacked difference-image fits}
    - {path: findings/code/tic-93546001-eclipse-source/registration.csv, label: Fits to out-of-eclipse images}
    - {path: findings/code/tic-93546001-eclipse-source/registered_trials.csv, label: Injections after aligning the field}
    - {path: findings/code/tic-93546001-eclipse-source/gaia.csv, label: Resolved Gaia photometry and flag counts}
    - {path: findings/code/tic-93546001-eclipse-source/infrared.csv, label: NEOWISE photometry after quality cuts}
    - {path: findings/code/tic-93546001-eclipse-source/catalogs.py, label: Direct checks of six Gaia tables}
    - {path: findings/code/tic-93546001-eclipse-source/catalogs.csv, label: Gaia source matches and file checksums}
    - {path: findings/code/tic-93546001-eclipse-source/known_check.csv, label: Catalog and literature query log}
    - {path: findings/code/tic-93546001-eclipse-source/plan.md, label: Local test plan recorded before injections}
    - {path: findings/code/tic-93546001-eclipse-source/README.md, label: Reproduction and column guide}
credit:
  observed_by: "NASA TESS, ESA Gaia, NASA WISE and NEOWISE"
  measured_by: "AI-assisted archival analysis with OpenAI Codex"
  found_by: "Mehul Rao (@mehulrao), using the MIT Quick-Look Pipeline light curve and public Gaia orbits"
data:
  survey: "TESS, Gaia, NEOWISE"
  release: "Calibrated TESS full-frame images from MAST, Gaia DR4, NEOWISE-R single exposures from IRSA"
  usage_rules: "Public archival data. Derived measurements, an analysis figure and code are included. No bulk images are redistributed."
known_check:
  date: "2026-12-14"
  sources:
    - "Gaia DR4 all_source_flags, vari_classifier_result and vari_eclipsing_binary"
    - "SIMBAD and VizieR within 42 arcsec, including VSX, ASAS-SN and the Kostov et al. tables"
    - "Villanova TESS EB catalog, ExoFOP, Skydex, arXiv, OpenAlex and Zenodo"
    - "Wallner v1.1, doi:10.5281/zenodo.25026675, evidence/v2_plx2_pairs.csv.gz"
  result: "Gaia flags TIC 93546001 as ECL. Earlier lists include both stars and the two long Gaia orbits. No previous report of this full short period and source assignment was located in the material checked. No priority claim."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/tic-93546001-eclipse-source/infrared.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 2.789-day cycle"
    y_label: "W1 magnitude (3.4 microns)"
    invert_y: true
    series:
    - label: "TIC 93546001"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.49044164, 10.479], [-0.49039598, 10.551], [-0.48836632, 10.538], [-0.4878011, 10.462], [-0.48697581, 10.468], [-0.48676571, 10.476], [-0.48444757, 10.456], [-0.48241452, 10.441], [-0.48073342, 10.414], [-0.47821001, 10.425], [-0.4672574, 10.374], [-0.46702094, 10.448], [-0.46535651, 10.393], [-0.46515259, 10.408], [-0.46433288, 10.394], [-0.46337263, 10.4], [-0.46325376, 10.414], [-0.4623433, 10.39], [-0.46133389, 10.411], [-0.46003491, 10.422], [-0.45717387, 10.405], [-0.4547437, 10.449], [-0.45436873, 10.388], [-0.44560918, 10.416], [-0.44360023, 10.432], [-0.44168438, 10.403], [-0.44086465, 10.398], [-0.43978748, 10.412], [-0.43976946, 10.376], [-0.43974181, 10.403], [-0.4390004, 10.401], [-0.43895476, 10.426], [-0.43765186, 10.426], [-0.43556944, 10.432], [-0.4336143, 10.352], [-0.43356865, 10.395], [-0.43183675, 10.429], [-0.42214095, 10.414], [-0.42032469, 10.412], [-0.41839799, 10.422], [-0.41739645, 10.387], [-0.4156235, 10.421], [-0.41545255, 10.401], [-0.41435171, 10.425], [-0.4142312, 10.437], [-0.41310224, 10.418], [-0.41000909, 10.39], [-0.40734086, 10.411], [-0.40716389, 10.416], [-0.39685834, 10.421], [-0.39641821, 10.391], [-0.39637257, 10.452], [-0.39392822, 10.398], [-0.39260872, 10.398], [-0.39085618, 10.414], [-0.38644952, 10.398], [-0.38443605, 10.416], [-0.37342945, 10.433], [-0.37340844, 10.434], [-0.37132458, 10.477], [-0.3692973, 10.398], [-0.36743549, 10.396], [-0.3674152, 10.403], [-0.36726531, 10.419], [-0.36616957, 10.437], [-0.36525616, 10.435], [-0.36288997, 10.376], [-0.3617311, 10.402], [-0.36096973, 10.436], [-0.36031297, 10.433], [-0.35039864, 10.461], [-0.34790201, 10.411], [-0.34785636, 10.443], [-0.34699177, 10.393], [-0.34578535, 10.401], [-0.34553842, 10.432], [-0.34540233, 10.331], [-0.34390128, 10.411], [-0.3393304, 10.407], [-0.33641975, 10.429], [-0.32650494, 10.44], [-0.3223191, 10.38], [-0.32043304, 10.411], [-0.32037829, 10.413], [-0.31859371, 10.383], [-0.31724154, 10.429], [-0.31577083, 10.378], [-0.31466159, 10.399], [-0.31408274, 10.41], [-0.30308426, 10.448], [-0.30303861, 10.416], [-0.30096561, 10.393], [-0.29883026, 10.395], [-0.29880713, 10.407], [-0.29726478, 10.422], [-0.29696476, 10.406], [-0.29691911, 10.457], [-0.29498851, 10.434], [-0.29221126, 10.382], [-0.29216562, 10.391], [-0.29012256, 10.409], [-0.28141491, 10.442], [-0.27961791, 10.422], [-0.2794979, 10.394], [-0.27754304, 10.39], [-0.27749739, 10.419], [-0.27534083, 10.487], [-0.27392176, 10.417], [-0.27384411, 10.418], [-0.27156597, 10.393], [-0.26763776, 10.421], [-0.26719572, 10.429], [-0.25845076, 10.416], [-0.25615155, 10.413], [-0.25407484, 10.408], [-0.25360001, 10.409], [-0.2531189, 10.378], [-0.25207646, 10.44], [-0.25182889, 10.432], [-0.25046908, 10.423], [-0.24998259, 10.41], [-0.24814341, 10.421], [-0.2450465, 10.361], [-0.24377967, 10.448], [-0.24318353, 10.426], [-0.23544097, 10.489], [-0.23268519, 10.38], [-0.23078925, 10.427], [-0.22836261, 10.388], [-0.22704842, 10.422], [-0.22698915, 10.444], [-0.22664996, 10.411], [-0.22646866, 10.425], [-0.2247841, 10.406], [-0.22467522, 10.429], [-0.22063106, 10.439], [-0.22056824, 10.415], [-0.22030874, 10.41], [-0.21243115, 10.421], [-0.20926451, 10.421], [-0.20732103, 10.425], [-0.20666358, 10.368], [-0.2061368, 10.27], [-0.20485065, 10.409], [-0.2036734, 10.421], [-0.20352284, 10.417], [-0.20322929, 10.394], [-0.20300041, 10.392], [-0.20145287, 10.437], [-0.20125267, 10.417], [-0.19792738, 10.367], [-0.19748246, 10.428], [-0.18946702, 10.431], [-0.18579815, 10.396], [-0.18540462, 10.41], [-0.18319536, 10.405], [-0.18138435, 10.404], [-0.1802527, 10.402], [-0.18005652, 10.397], [-0.17980861, 10.391], [-0.17830427, 10.423], [-0.17428819, 10.434], [-0.16645721, 10.43], [-0.16233181, 10.422], [-0.16043029, 10.438], [-0.15972714, 10.425], [-0.1568777, 10.426], [-0.15683203, 10.431], [-0.15654454, 10.403], [-0.15634227, 10.422], [-0.15601826, 10.403], [-0.1540553, 10.352], [-0.15400965, 10.427], [-0.15363056, 10.418], [-0.15113939, 10.433], [-0.14998685, 10.405], [-0.14349308, 10.42], [-0.14344742, 10.452], [-0.13630458, 10.415], [-0.13625893, 10.319], [-0.13440613, 10.42], [-0.13436048, 10.447], [-0.13345702, 10.412], [-0.13307822, 10.409], [-0.13292161, 10.409], [-0.13255003, 10.353], [-0.13200705, 10.457], [-0.13098482, 10.415], [-0.13058899, 10.423], [-0.12799077, 10.418], [-0.12647493, 10.274], [-0.12048327, 10.448], [-0.11349367, 10.413], [-0.11283638, 10.431], [-0.11089418, 10.397], [-0.1096119, 10.413], [-0.10950093, 10.155], [-0.1090361, 10.417], [-0.1088128, 10.422], [-0.10712265, 10.4], [-0.10710875, 10.393], [-0.1029628, 10.376], [-0.10291714, 10.415], [-0.095391249, 10.41], [-0.093489291, 10.424], [-0.091978435, 10.43], [-0.091311333, 10.378], [-0.089368157, 10.405], [-0.089199789, 10.433], [-0.087382242, 10.412], [-0.086145573, 10.499], [-0.086080254, 10.424], [-0.086034592, 10.415], [-0.085664184, 10.437], [-0.084322351, 10.4], [-0.081693556, 10.431], [-0.079405237, 10.393], [-0.068512096, 10.423], [-0.067753789, 10.383], [-0.066602917, 10.412], [-0.065899941, 10.418], [-0.062515584, 10.43], [-0.062099609, 10.445], [-0.06071721, 10.423], [-0.060541281, 10.43], [-0.058544953, 10.449], [-0.055893299, 10.451], [-0.051499559, 10.432], [-0.048500491, 10.432], [-0.046602264, 10.392], [-0.046556602, 10.401], [-0.04509142, 10.428], [-0.044241878, 10.422], [-0.04243174, 10.415], [-0.039865641, 10.409], [-0.03936697, 10.409], [-0.039212962, 10.473], [-0.036769341, 10.424], [-0.035350702, 10.417], [-0.032381382, 10.418], [-0.02853541, 10.443], [-0.028489748, 10.409], [-0.021625078, 10.425], [-0.020729965, 10.428], [-0.019712128, 10.404], [-0.018963521, 10.412], [-0.016937741, 10.433], [-0.016172701, 10.457], [-0.015772594, 10.445], [-0.015700992, 10.451], [-0.015117434, 10.464], [-0.013973816, 10.476], [-0.013872108, 10.495], [-0.013826442, 10.464], [-0.01330302, 10.498], [-0.012202088, 10.477], [-0.0088237993, 10.461], [-0.0055256241, 10.591], [0.0028275971, 10.574], [0.0045046907, 10.555], [0.0048559822, 10.545], [0.0065742026, 10.551], [0.0069300361, 10.523], [0.0076937134, 10.529], [0.0077653267, 10.535], [0.0083508275, 10.524], [0.0083964755, 10.512], [0.0093099234, 10.537], [0.010117657, 10.514], [0.010163302, 10.531], [0.010946532, 10.539], [0.014688139, 10.479], [0.017631244, 10.465], [0.021858443, 10.419], [0.023741723, 10.42], [0.025261967, 10.421], [0.026339511, 10.387], [0.027927258, 10.48], [0.031114386, 10.425], [0.031864748, 10.437], [0.032835995, 10.315], [0.033583964, 10.425], [0.034095128, 10.445], [0.045281003, 10.42], [0.047263301, 10.402], [0.048728286, 10.428], [0.049851421, 10.405], [0.051395459, 10.423], [0.051883859, 10.441], [0.052874066, 10.383], [0.053273066, 10.433], [0.053552423, 10.398], [0.054535063, 10.406], [0.055333002, 10.391], [0.057289397, 10.429], [0.070449872, 10.447], [0.070729634, 10.4], [0.072194644, 10.444], [0.073408997, 10.434], [0.074681062, 10.389], [0.075397797, 10.435], [0.078164241, 10.416], [0.078846905, 10.425], [0.079161095, 10.429], [0.085269525, 10.389], [0.086467893, 10.37], [0.094195989, 10.373], [0.096921114, 10.399], [0.098331897, 10.399], [0.09891175, 10.406], [0.10053066, 10.406], [0.10163056, 10.399], [0.10244482, 10.436], [0.10328626, 10.44], [0.10393728, 10.427], [0.10882709, 10.412], [0.11199832, 10.392], [0.11314762, 10.456], [0.11319327, 10.431], [0.117158, 10.433], [0.11766232, 10.402], [0.11861705, 10.409], [0.1186627, 10.452], [0.11908167, 10.434], [0.12180032, 10.4], [0.12242569, 10.42], [0.12276453, 10.428], [0.1248429, 10.413], [0.12514251, 10.385], [0.12568289, 10.466], [0.12572854, 10.437], [0.12578343, 10.378], [0.12673522, 10.407], [0.132339, 10.409], [0.1356015, 10.436], [0.1390625, 10.445], [0.14112868, 10.404], [0.14526852, 10.466], [0.1458675, 10.434], [0.14591315, 10.408], [0.14593964, 10.387], [0.14664809, 10.411], [0.14750889, 10.176], [0.14826357, 10.414], [0.14860883, 10.424], [0.14896662, 10.436], [0.14992946, 10.434], [0.15013138, 10.403], [0.15086992, 10.409], [0.15465494, 10.433], [0.15585093, 10.404], [0.15915903, 10.399], [0.1601297, 10.412], [0.16253069, 10.415], [0.16391184, 10.42], [0.16459502, 10.436], [0.16578183, 10.403], [0.16601436, 10.415], [0.16750247, 10.401], [0.16906175, 10.438], [0.1694536, 10.4], [0.17172987, 10.417], [0.17207515, 10.375], [0.17276561, 10.429], [0.17761903, 10.417], [0.18276222, 10.405], [0.18595324, 10.464], [0.18724306, 10.425], [0.18801571, 10.404], [0.18806137, 10.42], [0.19101438, 10.408], [0.19220497, 10.409], [0.19221037, 10.414], [0.19296753, 10.35], [0.1935351, 10.377], [0.19358075, 10.399], [0.19515055, 10.414], [0.19554147, 10.411], [0.19571669, 10.408], [0.19576234, 10.435], [0.1962267, 10.411], [0.19775689, 10.404], [0.20292043, 10.399], [0.20536295, 10.417], [0.2054086, 10.443], [0.20636541, 10.402], [0.20706617, 10.419], [0.20942145, 10.423], [0.21061997, 10.437], [0.21148204, 10.423], [0.21290095, 10.414], [0.21452627, 10.396], [0.21457192, 10.374], [0.21562752, 10.394], [0.21648147, 10.391], [0.21857122, 10.42], [0.21900042, 10.435], [0.21900777, 10.4], [0.21974776, 10.441], [0.22643231, 10.375], [0.22992294, 10.416], [0.22996859, 10.388], [0.23053438, 10.414], [0.23284398, 10.412], [0.23399687, 10.442], [0.23494839, 10.396], [0.23909576, 10.42], [0.23999542, 10.402], [0.24046776, 10.411], [0.24228414, 10.414], [0.24247409, 10.413], [0.24468976, 10.361], [0.25352613, 10.4], [0.2540026, 10.415], [0.25732811, 10.444], [0.25841474, 10.437], [0.26006574, 10.441], [0.26164139, 10.387], [0.26170206, 10.425], [0.26350936, 10.413], [0.26388843, 10.397], [0.26545819, 10.412], [0.26556787, 10.451], [0.27350183, 10.417], [0.27712933, 10.399], [0.27747083, 10.402], [0.27973475, 10.407], [0.28070502, 10.427], [0.2815739, 10.418], [0.28188109, 10.41], [0.28362529, 10.401], [0.2851533, 10.41], [0.28584954, 10.405], [0.28702332, 10.391], [0.28735476, 10.428], [0.28885161, 10.442], [0.29900011, 10.426], [0.30030232, 10.391], [0.30073252, 10.421], [0.30320297, 10.445], [0.30403628, 10.445], [0.30408193, 10.423], [0.30534742, 10.425], [0.30718486, 10.397], [0.30799927, 10.425], [0.3086652, 10.409], [0.31053725, 10.4], [0.31077544, 10.396], [0.31213532, 10.479], [0.31291866, 10.389], [0.32052568, 10.419], [0.32057133, 10.405], [0.32440728, 10.406], [0.32881377, 10.419], [0.33074442, 10.407], [0.33296859, 10.433], [0.33405121, 10.39], [0.33424177, 10.398], [0.3353734, 10.426], [0.33541904, 10.429], [0.34579606, 10.395], [0.34719308, 10.395], [0.35009367, 10.418], [0.35079008, 10.431], [0.35415951, 10.424], [0.35430399, 10.422], [0.35573468, 10.414], [0.35756515, 10.36], [0.35766264, 10.373], [0.3586553, 10.422], [0.35918651, 10.408], [0.35985127, 10.4], [0.36759516, 10.394], [0.3691711, 10.424], [0.3713439, 10.415], [0.3714964, 10.393], [0.37351621, 10.402], [0.37412133, 10.433], [0.37516531, 10.414], [0.37786354, 10.397], [0.37985934, 10.234], [0.379905, 10.263], [0.38112899, 10.405], [0.38193903, 10.432], [0.39259183, 10.414], [0.39412953, 10.412], [0.39481212, 10.391], [0.39509957, 10.397], [0.39921275, 10.421], [0.40142311, 10.491], [0.40280417, 10.431], [0.40454737, 10.407], [0.40454967, 10.38], [0.40459302, 10.375], [0.40682952, 10.416], [0.41596687, 10.41], [0.41755206, 10.512], [0.41759773, 10.401], [0.41828035, 10.407], [0.41865712, 10.389], [0.4192778, 10.385], [0.4196401, 10.425], [0.42040697, 10.411], [0.42087513, 10.383], [0.421961, 10.462], [0.42263344, 10.416], [0.42502834, 10.401], [0.42806133, 10.371], [0.42810698, 10.377], [0.42850644, 10.431], [0.43896851, 10.45], [0.43938757, 10.426], [0.44174858, 10.402], [0.44179424, 10.413], [0.44226028, 10.395], [0.44420639, 10.407], [0.44538169, 10.467], [0.44609977, 10.431], [0.4485879, 10.387], [0.44982797, 10.397], [0.45157526, 10.365], [0.46430585, 10.436], [0.46526247, 10.413], [0.46565972, 10.451], [0.46625604, 10.373], [0.4675833, 10.421], [0.46875672, 10.456], [0.47074039, 10.44], [0.4710386, 10.399], [0.47108425, 10.427], [0.47214746, 10.406], [0.47490299, 10.42], [0.47507407, 10.44], [0.47508922, 10.348], [0.48618332, 10.471], [0.48873067, 10.49], [0.489421, 10.498], [0.48946666, 10.507], [0.49091454, 10.528], [0.49096019, 10.553], [0.4921774, 10.539], [0.49303242, 10.539], [0.49570703, 10.517], [0.49836932, 10.574], [0.49860315, 10.54]]
---

## Evidence

TESS records two stars half a pixel apart as a blend. A is the brighter **TIC 93545990** (Gaia DR4 5321626211032534784). B is **TIC 93546001** (5321626211032534912). While screening wide pairs with Gaia orbits, I noticed alternating dips in [MIT QLP](https://archive.stsci.edu/hlsp/qlp) photometry labeled A. I used the TESS images to measure the period, then tested that prediction on two other missions.

**Where did the light disappear?** For each predicted eclipse I fitted a quadratic baseline and a fixed eclipse profile to each pixel. I projected the displacement from the blended baseline centroid to the missing-light centroid onto the line from A to B. All 123 usable events had positive shifts, toward B. The sign held for both eclipse families and all three spatial weights. A separate point-source fit to each sector’s median difference image also landed closer to B in all seven sectors.

**Can the method tell the stars apart?** I repeated the measurement in windows 0.45 day before and after the predictions. I subtracted artificial eclipses from individual calibrated images using [MAST pixel response functions](https://archive.stsci.edu/missions-and-data/tess/data-products). The two positions got the same blended loss in separate copies of each window. The estimator used the image moments, without fitting the injected response.

| Test at the nominal positions | Toward A | Toward B | Below 3% depth |
|---|---:|---:|---:|
| Real predicted eclipses | 0 | 123 | 0 |
| Eclipse injected at A | 235 | 0 | 0 |
| Eclipse injected at B | 0 | 235 | 0 |
| Untouched control images | 0 | 0 | 235 |

**Limits of the simulation.** The observed and simulated B shifts differ in size, particularly in sectors 36, 61 and 90. Widening the Gaussian spatial weight from 1.15 to 1.40 pixels misassigned 17 of 235 nominal B injections, all in sector 90. At the default width, moving B injections 0.10 pixel toward A misassigned 19, increasing to 82 at 0.20 pixel. The reverse 0.20-pixel test misassigned three A injections.

I then estimated a common image offset from out-of-eclipse frames, using the catalog TESS flux ratio. With that correction, the stacked eclipse positions were 0.021–0.093 pixel from B and 0.488–0.578 pixel from A. Repeating the injections gave 470 correct assignments at the default width and 469 at the widest. The figure and table retain the original test. Both versions reuse the same windows.

## Measured

The 60 even minima have a median blended depth of 6.48%, the 63 odd minima 5.52%. The even median is deeper in each sector. For integer dip count n, the fitted centers are

```
BJD_TDB = 2458520.210656 + 1.394534326 n + 0.000347 (n mod 2)
```

The full cycle is **2.78906865 days**. Leaving out one observing season at a time gives 2.78906767–2.78906923 days. This range measures sensitivity to sampling. The timing residual RMS is 1.01 minutes in the fit and 1.21 minutes in held-out seasons.

**Gaia DR4.** B’s four faintest G visits out of 89 land within 28 minutes of predicted eclipses. They are also its faintest BP and RP visits. B fades by 0.125–0.177 mag in G while A stays within 0.009 mag of its median at all four simultaneous visits. Eight or nine CCDs per fade carry [source-mean rejection flags](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html). Excluding all such visits would remove the four fades. Excluding only visits flagged for anomalously high samples leaves the three deeper fades as the faintest three of 50. The three passbands share transits.

**NEOWISE.** Comparing measurements within 50 minutes of predicted minima to those over 150 minutes away, B fades by 0.119 mag in W1 and 0.108 in W2. A changes by 0.0025 and 0.006 mag. In an additional comparison of simultaneous exposures, B faded relative to A in both bands in each of 18 seasons with coverage near minima. The 30 central measurements per band share exposures. Image blending can bias the amplitudes.

## Earlier work

The [Gaia DR4 classifier](https://cdn.gea.esac.esa.int/?prefix=Gaia/gdr4/Variability/VariClassifierResult/) already flags B as eclipsing. Neither source ID appears in the dedicated Gaia eclipse solution table. I checked the bulk files directly during a Gaia query service outage. [Kostov et al. (2025), Table 2](https://vizier.cfa.harvard.edu/viz-bin/VizieR-3?-source=J/ApJS/279/50/table2) lists both in an unvetted sample. [Wallner’s screening table](https://doi.org/10.5281/zenodo.25026675) includes both stars with periods of 151.55 and 235.34 days. I found no earlier report of this short cycle and localization in the sources checked. Text searches can miss supplementary tables and other designations.

## Inferred

The alternating eclipses most likely originate in an eclipsing binary at the position of B. An unresolved contaminant there remains possible. Neither the association of the eclipses with the 235-day orbit nor gravitational binding of the wider pair is established here.

## Confidence

High confidence in the measured recurrence and the identification of B among the two resolved stars. This judgment combines the direction of the missing light with the timing of the resolved fades. The trials test localization for this field at a known period and depth. They cannot establish survey completeness, a population false-alarm rate or discovery priority.

## Left out

Sectors 9 and 35 lacked usable coverage. In sectors 8, 36, 61–63, 89 and 90, the quality and finite-data cuts retained 60,529 of 60,935 frames. Nine of 132 predicted centers and 29 of 264 control windows lacked adequate coverage. The analysis uses Gaia transit photometry. Individual CCD photometry was unavailable in the attempted retrieval.

## Open questions

Can spatially resolved ground-based photometry recover both minima on B with A steady? Do velocities measured separately for the two stars support an additional companion?

## Reproduce

Run `uv run findings/code/tic-93546001-eclipse-source/analyze.py` from the repository root. Add `--rebuild replay` to retrieve the public inputs and repeat the pixel, timing and cross-mission analyses. The attached guide describes all cuts and additional tests.

## Corrections

- 14 December 2026. Added the discoverer’s full name to the credit. The measurements and conclusions are unchanged.
