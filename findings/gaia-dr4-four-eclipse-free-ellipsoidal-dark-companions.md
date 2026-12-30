---
id: gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions
name: "Gaia DR4 2009208966914852096 (TIC 318522357)"
batch_count: 4
short_description: "Four eclipse-free Gaia DR4 SB1 cool giants, led by a 3.28 Msun northern candidate verified in Gaia, ZTF, and TESS"
claim: "Four Roche-consistent Gaia DR4 SB1 cool giants omitted from vari_compact_companion and bh_two_body_orbit pass RV-conjunction eclipse auditing across Gaia DR4 epoch photometry, TESS raw SAP light curves, and 6.75-7.48 yr IRSA ZTF photometry, showing zero companion eclipse at superior conjunction (phase 0), achromatic gravity-darkened P_orb/2 double waves, and stripped-giant lower limits m2>=1.42-2.39 Msun (Gaia nominal 2.16-3.28 Msun)."
claim_type: new discovery
kind: compact-object-binary-candidate
uat:
  - Compact binary stars
  - Ellipsoidal variable stars
  - Spectroscopic binary stars
moving: false
hunt: ellipsoidal-compact-companions
discoverer: "Bin Yang (@BinYang-tju)"
discovered_date: "2026-12-30"

viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
  blink_surveys:
    - dss2
    - ps1
    - legacy
    - unwise

coords:
  ra_deg: 349.282518
  dec_deg: 56.467514

identifiers:
  - "Gaia DR4 2009208966914852096"
  - "TIC 318522357"
  - "2MASS J23170780+5628031"
  - "Gaia DR4 447047241583012736"
  - "TIC 117035000"
  - "Gaia DR4 5964684210833080064"
  - "TIC 247815949"
  - "Gaia DR4 5337911631850156032"
  - "TIC 466146252"

summary_rows:
  - label: "Lead P_orb (SB1)"
    value: "43.7476 d"
    dim: "Northern sky (+56.5°), f(M)=1.756 M☉"
  - label: "Lead m2,min (0.4 / Gaia)"
    value: "2.39 / 3.28 M☉"
    dim: "Lower mass gap even as 0.4 M☉ stripped giant"
  - label: "6.75-yr ZTF A2 / A1"
    value: "31.4× (g) · 27.5× (r)"
    dim: "drift +0.2° (r), shuffle p<0.002"
  - label: "Phase-0 companion dip"
    value: "Zero (Gaia, ZTF, TESS)"
    dim: "TESS 18,006 SAP: -0.022; ZTF-g: +0.002±0.012"
  - label: "All 4 targets m2,min"
    value: "1.42–2.39 / 2.16–3.28 M☉"
    dim: "0/4 in DR3 NSS, bh_two_body_orbit, OpenAlex"

viewer_data:
  plot:
    mode: phase
    title: "Gaia DR4 2009208966914852096: RV-Conjunction Folded ZTF g/r & Gaia G (φ=0: Companion Hidden)"
    x_label: "Orbital phase φ from Gaia DR4 RV superior conjunction (φ=0: giant in front, companion hidden)"
    y_label: "Δmag relative to band median (mag)"
    invert_y: true
    series:
      - label: "IRSA ZTF-g (N=183, A2/A1=31.4x, dip0=+0.002)"
        color: "#0072B2"
        points:
          - [0.0122, 0.1781, 0.0132]
          - [0.034, 0.0653, 0.0129]
          - [0.0399, 0.1258, 0.013]
          - [0.0564, 0.0752, 0.0129]
          - [0.0658, 0.051, 0.0129]
          - [0.0863, 0.0872, 0.0129]
          - [0.0934, 0.0289, 0.0128]
          - [0.1032, 0.126, 0.013]
          - [0.1113, -0.0118, 0.0127]
          - [0.1163, -0.0115, 0.0127]
          - [0.1318, 0.0, 0.0127]
          - [0.1414, -0.0192, 0.0127]
          - [0.1491, 0.0526, 0.0129]
          - [0.1707, -0.0011, 0.0127]
          - [0.1815, -0.1059, 0.0125]
          - [0.1944, -0.0431, 0.0126]
          - [0.2028, -0.1402, 0.0124]
          - [0.217, -0.0867, 0.0125]
          - [0.2266, -0.139, 0.0124]
          - [0.2467, -0.1583, 0.0124]
          - [0.2631, -0.0922, 0.0125]
          - [0.2709, -0.1649, 0.0124]
          - [0.2958, -0.1461, 0.0124]
          - [0.3035, -0.0857, 0.0125]
          - [0.3167, -0.1403, 0.0124]
          - [0.3216, -0.032, 0.0127]
          - [0.3314, -0.0617, 0.0126]
          - [0.3445, -0.0025, 0.0127]
          - [0.3448, -0.0864, 0.0125]
          - [0.3542, -0.0801, 0.0126]
          - [0.3674, 0.0264, 0.0128]
          - [0.3769, -0.0169, 0.0127]
          - [0.3867, -0.0181, 0.0127]
          - [0.3904, 0.0615, 0.0129]
          - [0.3989, 0.0018, 0.0127]
          - [0.4005, 0.0088, 0.0128]
          - [0.4091, 0.0038, 0.0127]
          - [0.4234, 0.0416, 0.0128]
          - [0.4449, 0.1535, 0.0131]
          - [0.4576, 0.2027, 0.0132]
          - [0.4734, 0.0845, 0.0129]
          - [0.4805, 0.2191, 0.0133]
          - [0.492, 0.1497, 0.0131]
          - [0.522, 0.1998, 0.0132]
          - [0.5379, 0.1504, 0.0131]
          - [0.5481, 0.2411, 0.0133]
          - [0.5539, 0.2009, 0.0132]
          - [0.5719, 0.1781, 0.0132]
          - [0.5774, 0.1276, 0.013]
          - [0.5881, 0.0576, 0.0129]
          - [0.594, 0.1297, 0.013]
          - [0.5957, 0.1104, 0.013]
          - [0.6066, 0.0136, 0.0128]
          - [0.6183, 0.0866, 0.0129]
          - [0.6327, -0.0646, 0.0126]
          - [0.6523, -0.0581, 0.0126]
          - [0.6648, -0.0276, 0.0127]
          - [0.678, -0.1157, 0.0125]
          - [0.6974, -0.0815, 0.0126]
          - [0.709, -0.0517, 0.0126]
          - [0.7132, -0.1448, 0.0124]
          - [0.7242, -0.1658, 0.0124]
          - [0.7438, -0.1178, 0.0125]
          - [0.7554, -0.1016, 0.0125]
          - [0.7715, -0.1329, 0.0125]
          - [0.7821, -0.1521, 0.0124]
          - [0.794, -0.1051, 0.0125]
          - [0.8043, -0.1242, 0.0125]
          - [0.8162, -0.0748, 0.0126]
          - [0.8474, -0.054, 0.0126]
          - [0.8751, -0.0046, 0.0127]
          - [0.8917, 0.0107, 0.0128]
          - [0.8979, 0.0522, 0.0129]
          - [0.9105, 0.0607, 0.0129]
          - [0.9193, 0.0117, 0.0128]
          - [0.9261, 0.0963, 0.013]
          - [0.9493, 0.1301, 0.013]
          - [0.9758, 0.1493, 0.0131]
          - [0.9878, 0.0944, 0.013]
          - [0.9995, 0.1034, 0.013]
      - label: "IRSA ZTF-r (N=384, A2/A1=27.5x, drift=+0.2°)"
        color: "#D55E00"
        points:
          - [0.0113, 0.1321, 0.0108]
          - [0.0298, 0.0824, 0.0108]
          - [0.0432, 0.0907, 0.0108]
          - [0.057, 0.1349, 0.0108]
          - [0.0752, 0.0498, 0.0108]
          - [0.0758, 0.0546, 0.0108]
          - [0.0905, 0.0513, 0.0108]
          - [0.1123, 0.0046, 0.0107]
          - [0.135, -0.0181, 0.0107]
          - [0.17, 0.015, 0.0107]
          - [0.1951, -0.0653, 0.0107]
          - [0.2111, -0.0942, 0.0107]
          - [0.239, -0.0898, 0.0107]
          - [0.268, -0.1338, 0.0107]
          - [0.2943, -0.1438, 0.0107]
          - [0.3136, -0.1148, 0.0107]
          - [0.3322, -0.066, 0.0107]
          - [0.3643, -0.0471, 0.0107]
          - [0.3782, -0.0261, 0.0107]
          - [0.3901, 0.0386, 0.0107]
          - [0.4081, 0.0285, 0.0107]
          - [0.4314, 0.0749, 0.0108]
          - [0.4548, 0.1359, 0.0108]
          - [0.4695, 0.1362, 0.0108]
          - [0.4923, 0.1348, 0.0108]
          - [0.5306, 0.2338, 0.0108]
          - [0.5677, 0.1637, 0.0108]
          - [0.5908, 0.1186, 0.0108]
          - [0.6008, 0.0677, 0.0108]
          - [0.6172, 0.0553, 0.0108]
          - [0.6285, 0.001, 0.0107]
          - [0.6443, -0.0014, 0.0107]
          - [0.6444, 0.0041, 0.0107]
          - [0.6445, 0.016, 0.0107]
          - [0.6446, -0.0101, 0.0107]
          - [0.6447, 0.0018, 0.0107]
          - [0.6448, -0.0019, 0.0107]
          - [0.6449, 0.0073, 0.0107]
          - [0.645, 0.0183, 0.0107]
          - [0.6451, 0.0123, 0.0107]
          - [0.6451, -0.0025, 0.0107]
          - [0.6452, 0.0013, 0.0107]
          - [0.6453, -0.0032, 0.0107]
          - [0.6454, -0.0087, 0.0107]
          - [0.6455, 0.0028, 0.0107]
          - [0.6461, 0.056, 0.0108]
          - [0.6462, 0.0001, 0.0107]
          - [0.6463, -0.0038, 0.0107]
          - [0.6464, 0.0097, 0.0107]
          - [0.6465, -0.0015, 0.0107]
          - [0.6466, 0.0034, 0.0107]
          - [0.6466, -0.0071, 0.0107]
          - [0.6467, 0.0004, 0.0107]
          - [0.6468, 0.0087, 0.0107]
          - [0.6469, 0.017, 0.0107]
          - [0.647, 0.0191, 0.0107]
          - [0.6471, -0.0233, 0.0107]
          - [0.6472, 0.0059, 0.0107]
          - [0.6473, 0.0036, 0.0107]
          - [0.6474, 0.0022, 0.0107]
          - [0.6475, 0.0024, 0.0107]
          - [0.6475, -0.0052, 0.0107]
          - [0.6476, -0.0008, 0.0107]
          - [0.6691, -0.0891, 0.0107]
          - [0.6803, -0.0393, 0.0107]
          - [0.6982, -0.1226, 0.0107]
          - [0.7315, -0.1226, 0.0107]
          - [0.738, -0.1211, 0.0107]
          - [0.7381, -0.1061, 0.0107]
          - [0.7382, -0.1207, 0.0107]
          - [0.7383, -0.1342, 0.0107]
          - [0.7384, -0.1095, 0.0107]
          - [0.7385, -0.0694, 0.0107]
          - [0.7385, -0.1041, 0.0107]
          - [0.7386, -0.1285, 0.0107]
          - [0.7387, -0.1152, 0.0107]
          - [0.7388, -0.1042, 0.0107]
          - [0.7389, -0.1033, 0.0107]
          - [0.739, -0.1259, 0.0107]
          - [0.7391, -0.1288, 0.0107]
          - [0.7392, -0.1388, 0.0107]
          - [0.7705, -0.1246, 0.0107]
          - [0.7932, -0.0949, 0.0107]
          - [0.8008, -0.1263, 0.0107]
          - [0.8025, -0.0977, 0.0107]
          - [0.834, -0.1059, 0.0107]
          - [0.8466, -0.0695, 0.0107]
          - [0.8482, -0.0543, 0.0107]
          - [0.8628, 0.0001, 0.0107]
          - [0.8858, 0.0341, 0.0107]
          - [0.9074, 0.0819, 0.0108]
          - [0.9253, 0.0591, 0.0108]
          - [0.949, 0.0782, 0.0108]
          - [0.9743, 0.1416, 0.0108]
          - [0.9979, 0.1299, 0.0108]
      - label: "Gaia DR4 G (N=104, d(BP-RP)0=+0.040 vs +0.042)"
        color: "#009E73"
        points:
          - [0.0059, 0.1165, 0.002]
          - [0.0076, 0.1178, 0.002]
          - [0.0254, 0.1123, 0.002]
          - [0.0372, 0.1131, 0.002]
          - [0.0389, 0.1142, 0.002]
          - [0.052, 0.1073, 0.002]
          - [0.0596, 0.1183, 0.002]
          - [0.0605, 0.0937, 0.002]
          - [0.0622, 0.0921, 0.002]
          - [0.0895, 0.0832, 0.002]
          - [0.0912, 0.0811, 0.002]
          - [0.1044, 0.0364, 0.002]
          - [0.1061, 0.0312, 0.002]
          - [0.1287, 0.0013, 0.002]
          - [0.1304, -0.0012, 0.002]
          - [0.1316, -0.007, 0.002]
          - [0.1333, -0.0085, 0.002]
          - [0.1445, -0.0121, 0.002]
          - [0.1485, -0.0162, 0.002]
          - [0.1573, -0.0044, 0.002]
          - [0.162, -0.0395, 0.002]
          - [0.1633, -0.0288, 0.002]
          - [0.1637, -0.0419, 0.002]
          - [0.1673, -0.0303, 0.002]
          - [0.1677, -0.0434, 0.002]
          - [0.1694, -0.0477, 0.002]
          - [0.1884, -0.0531, 0.002]
          - [0.2124, -0.0648, 0.002]
          - [0.2141, -0.0657, 0.002]
          - [0.2441, -0.0918, 0.002]
          - [0.2649, -0.1106, 0.002]
          - [0.2656, -0.1209, 0.002]
          - [0.2666, -0.1116, 0.002]
          - [0.3156, -0.0564, 0.002]
          - [0.3173, -0.0541, 0.002]
          - [0.3213, -0.053, 0.002]
          - [0.3213, -0.0744, 0.002]
          - [0.3463, -0.0633, 0.002]
          - [0.3479, -0.0585, 0.002]
          - [0.352, -0.0524, 0.004]
          - [0.3537, -0.0316, 0.0085]
          - [0.3687, 0.0056, 0.002]
          - [0.3704, 0.0096, 0.002]
          - [0.3935, 0.0245, 0.002]
          - [0.3952, 0.0276, 0.002]
          - [0.4063, 0.0301, 0.002]
          - [0.4163, 0.0419, 0.002]
          - [0.4203, 0.0496, 0.002]
          - [0.4222, 0.0813, 0.002]
          - [0.4235, 0.0676, 0.002]
          - [0.4358, 0.111, 0.002]
          - [0.4415, 0.0898, 0.002]
          - [0.4432, 0.0898, 0.002]
          - [0.4629, 0.1422, 0.002]
          - [0.4643, 0.1305, 0.002]
          - [0.4646, 0.1458, 0.002]
          - [0.466, 0.1314, 0.002]
          - [0.4754, 0.1552, 0.002]
          - [0.4771, 0.1638, 0.002]
          - [0.4941, 0.1612, 0.002]
          - [0.4958, 0.16, 0.002]
          - [0.4999, 0.163, 0.002]
          - [0.5356, 0.1722, 0.002]
          - [0.5427, 0.1413, 0.002]
          - [0.5444, 0.1309, 0.0064]
          - [0.5882, 0.1096, 0.002]
          - [0.6045, 0.1049, 0.002]
          - [0.6155, 0.075, 0.002]
          - [0.6293, 0.0339, 0.002]
          - [0.631, 0.0315, 0.002]
          - [0.6311, 0.0338, 0.002]
          - [0.6328, 0.03, 0.002]
          - [0.6368, 0.0209, 0.002]
          - [0.65, -0.0146, 0.002]
          - [0.6516, -0.0159, 0.002]
          - [0.662, -0.0267, 0.002]
          - [0.6663, -0.0486, 0.002]
          - [0.7154, -0.0678, 0.002]
          - [0.7194, -0.0703, 0.002]
          - [0.7296, -0.0919, 0.002]
          - [0.7443, -0.1099, 0.0027]
          - [0.7443, -0.109, 0.002]
          - [0.746, -0.1062, 0.002]
          - [0.7761, -0.111, 0.002]
          - [0.7844, -0.1039, 0.002]
          - [0.7861, -0.1012, 0.002]
          - [0.8208, -0.0458, 0.002]
          - [0.8225, -0.0471, 0.003]
          - [0.824, -0.0716, 0.002]
          - [0.8256, -0.0678, 0.002]
          - [0.8295, -0.0614, 0.002]
          - [0.8297, -0.0628, 0.002]
          - [0.8498, -0.0242, 0.002]
          - [0.8515, -0.022, 0.002]
          - [0.87, 0.0197, 0.002]
          - [0.8735, -0.0087, 0.002]
          - [0.874, 0.0251, 0.002]
          - [0.8775, -0.0018, 0.002]
          - [0.8779, -0.02, 0.002]
          - [0.8792, 0.0012, 0.002]
          - [0.8795, -0.0175, 0.002]
          - [0.8872, 0.03, 0.002]
          - [0.9226, 0.0716, 0.002]
          - [0.9243, 0.0725, 0.002]

reproduce:
  command: "python3 findings/code/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/verify_eclipse_free_ellipsoidal.py"
  files:
    - path: "findings/code/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/catalog.csv"
      label: "Complete 4-target orbital, Roche, Gaia/ZTF/TESS eclipse-audit, and MPS Bayes LLR catalog"
    - path: "findings/code/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/gaia_ep_four_targets.csv"
      label: "Gaia DR4 visit-by-visit G/BP/RP photometry folded on exact RV superior conjunction"
    - path: "findings/code/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/ztf_2009208966914852096_irsa.csv"
      label: "567 clean 6.75-yr IRSA ZTF DR g/r detections of lead mass-gap target 2009208966914852096"
    - path: "findings/code/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/verify_eclipse_free_ellipsoidal.py"
      label: "Standalone script verifying mass bounds, RV-conjunction dip0, A2/A1, drift, and shuffle p-values"
  data_inputs: "ESA Gaia DR4 nss_two_body_orbit, nss_masses, EPOCH_PHOTOMETRY; IRSA ZTF DR; MAST TESS SAP/QLP; 2MASS; AllWISE"

credit:
  observed_by: "ESA Gaia DR4, ZTF, TESS, 2MASS, AllWISE"
  measured_by: "ESA Gaia DPAC, NASA/IPAC IRSA ZTF, MAST TESS"
  found_by: "Bin Yang (@BinYang-tju) (MPS Bayes likelihood-ratio + RV-conjunction eclipse audit)"

data:
  survey: "ESA Gaia DR4 + IRSA ZTF DR + TESS"
  release: "Gaia DR4 (Dec 2026), IRSA ZTF DR (2018–2025), TESS SAP/QLP"
  usage_rules: "Public archival photometry and orbital parameters; no proprietary data"

known_check:
  date: "2026-12-30"
  sources:
    - "Gaia DR4 bh_two_body_orbit & vari_compact_companion"
    - "Gaia DR3 nss_two_body_orbit (all 4 are brand-new DR4 orbits)"
    - "OpenAlex & arXiv (multi-alias: Gaia DR4 ID, TIC, 2MASS)"
    - "Skydex llms.txt (all 4 have 0 hits)"
  result: "0/4 in Gaia DR3 NSS, Gaia DR4 bh_two_body_orbit, vari_compact_companion, OpenAlex, arXiv, or Skydex. Two other clean survivors from our audit (2003450618367484672 and 5405789050140488320) were explicitly excluded after literature cross-checks found prior 2026/Rowan notes."

reported_to: "not yet"
---

## Plain-language summary
Four cool giant stars in ESA Gaia DR4 orbit unseen companions heavy enough to be neutron stars or lower-mass-gap black holes, yet all four were missed by Gaia's official compact-companion and black-hole tables. Unlike stripped-giant Algol mimics that drop sharply in brightness when a luminous companion passes behind the giant, folding visit-by-visit Gaia DR4, multi-year ZTF, and continuous TESS light curves directly onto each star's radial-velocity conjunction phase shows zero companion eclipse at superior conjunction, achromatic gravity-darkened double waves, and a northern mass-gap lead candidate exceeding $2.39\,M_\odot$ even under an extreme $0.4\,M_\odot$ stripped-giant assumption.

## Introduction
Following an insightful community audit of our earlier ellipsoidal batch (which showed that three bright southern high-amplitude systems were stripped-giant eclipsing binaries whose luminous companions get eclipsed at RV superior conjunction $\phi=0$), we upgraded our candidate-selection pipeline in two ways: (1) replacing single-class anomaly ranking with a class-targeted Matrix Product State (MPS) Bayes log-likelihood ratio $\ln p_{\mathrm{CC}}(\mathbf{x}_{\mathcal{O}}) - \ln[\tfrac{1}{2}p_{\mathrm{ECL}}(\mathbf{x}_{\mathcal{O}})+\tfrac{1}{2}p_{\mathrm{LPV}}(\mathbf{x}_{\mathcal{O}})]$, which improves held-out clean-vs-eclipsed AUROC from 0.418 to 0.856–0.882 on summary features alone, and (2) running an automated RV-conjunction eclipse kill-switch across Gaia DR4 visit-by-visit photometry, per-sector raw TESS `SAP_FLUX`, and 7-year IRSA ZTF light curves for all 67 Roche-consistent missed SB1 variables.

## Methods
From 67 Roche-consistent `vari_compact_companion`-missed Gaia DR4 SB1 variables ($m_2(M_1{=}0.4\,M_\odot)\ge 1.4\,M_\odot$, $\Delta G\ge 0.03$\,mag), we eliminated 26 eclipsed luminous companions ($\phi=0$ excess drop), 15 non-tidal/spot variables, and all hot $T_{\mathrm{eff}}>5{,}200$\,K stars, then audited all surviving cool giants with per-sector raw TESS `SAP_FLUX` (fitting independent per-sector zero points to avoid detrending bias), 6.75–7.48 yr IRSA ZTF DR $g,r$ photometry (`catflags == 0`), Gaia 10-phase-bin $G$ and $(G_{\mathrm{BP}}-G_{\mathrm{RP}})$ profiles, and multi-alias OpenAlex/arXiv/Skydex deduplication. For each system, phase $\phi=0$ corresponds to exact Gaia DR4 RV superior conjunction (giant in front, companion hidden), where a dark companion cannot produce an eclipse dip and pure Roche L1 gravity darkening predicts $\Delta G(\phi{=}0.5) \gtrsim \Delta G(\phi{=}0)$ by $0.01\text{--}0.05$\,mag with nearly identical $(G_{\mathrm{BP}}-G_{\mathrm{RP}})$ reddening at both conjunctions.

## Results
Four previously unreported Gaia DR4 SB1 cool giants ($T_{\mathrm{eff}}=4{,}356\text{--}4{,}555$\,K, $\log g=1.80\text{--}2.11$, AllWISE $W1-W2=-0.05$ to $-0.11$\,mag) survive every photometric, tidal, and literature check. Lead target **`Gaia DR4 2009208966914852096`** ($\text{Dec}=+56.47^\circ$, $G=13.85$, $P=43.7476$\,d, $f(M)=1.756\,M_\odot$) retains $m_{2,\min}=2.39\,M_\odot$ even for a $0.4\,M_\odot$ stripped giant ($3.28\,M_\odot$ for Gaia's nominal $M_1=1.44\,M_\odot$, $R_1/R_L=0.87$). Across 567 clean IRSA ZTF epochs spanning 6.75 yr, its second tidal harmonic dominates by $A_2/A_1=31.4\times$ ($g$) and $27.5\times$ ($r$) with $\cos 2\phi=+0.99$, half-split phase drift $+0.2^\circ$ ($r$) / $+1.1^\circ$ ($g$), shuffle $p<0.002$, and zero superior-conjunction companion eclipse ($\mathrm{dip}_0=+0.002\pm 0.012$\,mag in $g$, $-0.050$\,mag in $r$). Per-sector raw TESS `SAP_FLUX` ($18{,}006$ points across 3 sectors; $2{,}101$ points within $|\Delta\phi_0|<0.04$) confirms $\mathrm{dip}_0=-0.022$\,mag, and Gaia DR4's 104 visits show $\Delta G(\phi{=}0)=+0.210$\,mag vs $\Delta G(\phi{=}0.5)=+0.239$\,mag with nearly identical conjunction color shifts ($\Delta(BP{-}RP)_0=+0.040$ vs $+0.042$\,mag).

| Gaia DR4 ID | TIC | Dec | $G$ | $P_{\mathrm{orb}}$ (d) | $f(M)$ ($M_\odot$) | $m_2(0.4/\mathrm{Gaia})$ ($M_\odot$) | $R_1/R_L$ | Gaia $\Delta G_{0 / 0.5}$ | Eclipse-Free Verification |
|---|---|---|---|---|---|---|---|---|---|
| `2009208966914852096` | `318522357` | $+56.5^\circ$ | 13.85 | 43.748 | 1.756 | **2.39 / 3.28** | 0.87 | `+0.210 / +0.239` | ZTF 567 ep ($A_2/A_1{=}31.4\times$, drift $+0.2^\circ$) + TESS 18k (`dip0=-0.022`) |
| `447047241583012736` | `117035000` | $+53.8^\circ$ | 14.40 | 59.529 | 0.863 | 1.42 / 2.28 | 1.00 | `+0.156 / +0.206` | ZTF 1,940 ep ($A_2/A_1{=}21.2\times$, `dip0=+0.0005g`) + TESS 17.9k (`dip0=-0.008`) |
| `5964684210833080064` | `247815949` | $-43.5^\circ$ | 13.31 | 28.061 | 1.022 | 1.60 / 2.16 | 0.85 | `+0.178 / +0.213` | TESS 18.5k (`dip0=-0.029`) + Gaia 71 ep ($A_2/A_1{=}22.8\times$, drift $-0.4^\circ$) |
| `5337911631850156032` | `466146252` | $-61.6^\circ$ | 14.01 | 102.414 | 0.939 | 1.50 / 2.58 | 0.87 | `+0.053 / +0.062` | Gaia 92 ep ($A_2/A_1{=}27.9\times$, `dip0=-0.002`, $\Delta(BP{-}RP)_{0/0.5}{=}+0.012/+0.018$) |

## Discussion
While zero superior-conjunction eclipse across Gaia, ZTF, and TESS decisively rules out luminous companions exceeding a few percent of the giant's optical flux in edge-on configurations, photometry alone cannot exclude a lower-inclination non-eclipsing luminous companion (especially a faint inner main-sequence binary) or a low-mass stripped giant with a faint accretor in the moderate-inclination regime. Notably, `2009208966914852096` and `447047241583012736` are bright northern-sky targets ($G=13.85\text{--}14.40$, $P=44\text{--}60$\,d): 2–3 high-resolution optical spectra near quadrature on a 2–4 m telescope to measure $v\sin i$, check for SB2 absorption lines, and constrain $\log g$ (ruling out a stripped giant) can decisively confirm or refute compact-object nature within two months.
