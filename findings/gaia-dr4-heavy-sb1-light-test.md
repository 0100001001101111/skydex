---
id: gaia-dr4-heavy-sb1-light-test
name: "Gaia measures less motion than a dark companion model predicts in 87 binaries"
short_description: "The center of light moves less than predicted in 87 of 204 selected binaries and 4 of 204 matched controls."
claim: "Of 204 Gaia DR4 AstroSpectroSB1 systems with f(M) ≥ 1 solar mass and selected orbit precision, 87 have a photocentre orbit smaller than the visible star's inferred orbit throughout a box of three quoted errors per parameter. Only 4 of 204 matched lower-mass-function systems fail the same check."
claim_type: audit
kind: binary-orbit-audit
moving: false
uat:
  - Astrometric binary stars
  - Spectroscopic binary stars
  - Black holes
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/gaia-dr4-heavy-sb1-light-test/3179591300281505664.webp
      label: "Gaia 3179591300281505664 · DR10 grz · 8.53′"
      crosshair: [0.500003, 0.500003]
    - src: findings/assets/gaia-dr4-heavy-sb1-light-test/5551991527895001728.webp
      label: "Gaia 5551991527895001728 · DR10 grz · 8.53′"
      crosshair: [0.500000, 0.500000]
  figure: findings/assets/gaia-dr4-heavy-sb1-light-test/orbit-sizes.webp
  figure_caption: "The two models compare orbital sizes at equal fractions of a period. Gold dots on the graph mark these systems among all 408."
identifiers:
  - "gaiadr4.nss_two_body_orbit, AstroSpectroSB1"
summary_rows:
  - label: Joint Gaia orbits screened
    value: "171,714"
    dim: "204 have a mass function of at least one solar mass"
  - label: Centre of light moves too little
    value: "87 / 204"
    dim: "4 / 204 matched controls, 6,509 / 65,091 in the full comparison pool"
  - label: RAVE and GALAH velocity check
    value: "8 / 9"
    dim: "Within a quarter of the orbital semi-amplitude, including 5 / 5 with short photocentre orbits"
viewer_data:
  # graph drawn from findings/code/gaia-dr4-heavy-sb1-light-test/orbits.csv
  plot:
    mode: "scatter"
    x_label: "Mass function (solar masses)"
    y_label: "Light-centre orbit / star's orbit"
    x_log: true
    y_ref: 1
    series:
    - label: "Selected binaries"
      color: "#1d4ed8"
      style: "points"
      points: [[1.0033326, 1.02569], [1.0038694, 1.34433], [1.0072214, 0.286586], [1.0082314, 0.655417], [1.0109106, 0.754788], [1.0118439, 0.937507], [1.0120938, 0.920882], [1.0126559, 0.692797], [1.0128975, 0.584234], [1.013241, 1.00095], [1.0150402, 1.01081], [1.0155254, 0.819981], [1.0172253, 1.18931], [1.0173643, 0.673243], [1.0190837, 0.79125], [1.0194718, 0.959315], [1.0257374, 0.741176], [1.0302798, 0.446156], [1.0336554, 0.593244], [1.0346178, 0.748489], [1.0358667, 1.02416], [1.0365964, 0.723291], [1.0369865, 0.96214], [1.0381988, 0.902423], [1.038225, 1.03552], [1.0389637, 0.392816], [1.0390273, 0.868052], [1.0395849, 0.983693], [1.0404127, 0.750077], [1.0413557, 0.567471], [1.0418378, 0.221471], [1.0419172, 0.509584], [1.0429058, 0.839223], [1.0429292, 0.610042], [1.0470341, 0.816106], [1.0470789, 0.43673], [1.0487329, 0.802445], [1.05588, 1.15861], [1.0574303, 0.787942], [1.0581777, 0.535992], [1.0583475, 0.720783], [1.0586722, 0.247018], [1.0587836, 0.425215], [1.0588703, 0.0927079], [1.0592409, 1.12564], [1.0605436, 0.881648], [1.0666146, 0.892036], [1.0672736, 0.604766], [1.0708874, 0.854491], [1.0716281, 0.320796], [1.0721417, 1.07657], [1.0779803, 0.736681], [1.083518, 0.976211], [1.0856088, 1.23632], [1.0876685, 0.898711], [1.0914244, 0.52758], [1.0914531, 1.05372], [1.0937377, 1.0226], [1.0948738, 1.21295], [1.1006984, 0.889921], [1.1023948, 0.661774], [1.1046956, 0.936918], [1.1072741, 0.952499], [1.1075791, 1.01831], [1.1117175, 0.911852], [1.1119649, 1.0314], [1.1135616, 0.41766], [1.1166733, 0.902528], [1.120962, 0.521858], [1.1221569, 0.771613], [1.1229772, 0.705255], [1.123122, 1.20084], [1.1261396, 0.744935], [1.1326298, 0.551123], [1.137521, 0.516395], [1.1415137, 0.82414], [1.1432444, 0.800524], [1.1450922, 1.11277], [1.1457952, 0.877009], [1.1474964, 0.492554], [1.1647849, 1.05861], [1.1760758, 0.761216], [1.1774569, 0.574108], [1.1849198, 0.909868], [1.1913712, 0.641519], [1.1920468, 0.506794], [1.1964224, 0.726986], [1.2016005, 0.796599], [1.2028903, 0.728136], [1.2038523, 0.560189], [1.203891, 0.690968], [1.2080703, 0.751868], [1.2108785, 0.580847], [1.222202, 1.14225], [1.2222952, 0.41706], [1.2223572, 0.749294], [1.2280801, 1.0297], [1.2290782, 0.728837], [1.2309958, 0.754423], [1.2430116, 0.700083], [1.2548676, 0.443979], [1.263686, 0.836849], [1.2683624, 0.417163], [1.2702632, 0.686866], [1.2730385, 0.303336], [1.273127, 0.520167], [1.2732306, 0.612825], [1.2740127, 0.203854], [1.2760415, 0.745208], [1.2950306, 0.75254], [1.2966499, 0.505354], [1.3005023, 0.684172], [1.3055033, 0.765851], [1.3093941, 0.462878], [1.3096381, 0.550156], [1.3100277, 0.512746], [1.3168468, 0.419183], [1.3175605, 0.980468], [1.3175816, 0.347497], [1.3205811, 1.07533], [1.3288638, 0.470022], [1.3296079, 0.644595], [1.3350064, 0.747458], [1.3364404, 0.442469], [1.3431648, 0.469796], [1.3563286, 0.995475], [1.3621791, 0.488133], [1.3637007, 0.918587], [1.364047, 0.826562], [1.3641951, 0.326585], [1.3667473, 1.05047], [1.377773, 0.995919], [1.3784449, 0.523447], [1.3806879, 0.161202], [1.3968203, 0.555036], [1.4004148, 1.05072], [1.4073207, 0.633569], [1.4318713, 0.765027], [1.4381879, 0.7373], [1.4413075, 1.0234], [1.4432955, 0.459742], [1.4477767, 0.738516], [1.4544499, 0.461616], [1.4619337, 0.51382], [1.5045077, 0.23712], [1.5071707, 0.75683], [1.5090837, 0.925368], [1.5249256, 0.555533], [1.5272164, 0.532926], [1.5306349, 0.730089], [1.551183, 0.781281], [1.556149, 1.06876], [1.5723235, 0.508496], [1.5745837, 0.498692], [1.5761213, 0.669235], [1.5768342, 1.26685], [1.5830697, 0.578191], [1.590212, 0.151453], [1.6263883, 1.19358], [1.632995, 0.867602], [1.6387785, 0.812749], [1.6515398, 0.563582], [1.7078865, 0.446177], [1.7204433, 0.746219], [1.7416623, 1.05023], [1.7594215, 0.731443], [1.7607229, 0.767977], [1.7786716, 0.38692], [1.8277961, 0.886808], [1.8506138, 1.19901], [1.8579856, 0.565445], [1.8618496, 0.720468], [1.9111069, 0.840049], [1.9138484, 0.79042], [1.926808, 0.348477], [1.9381444, 0.360796], [1.942605, 0.349994], [1.9544646, 0.992588], [1.9560272, 0.940185], [1.9640357, 1.06189], [1.9749422, 0.634071], [1.994674, 0.69794], [2.0103928, 0.80596], [2.0372016, 0.802727], [2.0770609, 1.21767], [2.13818, 0.754454], [2.2500834, 0.712521], [2.2748527, 0.801176], [2.2950822, 1.1449], [2.3931631, 0.41973], [2.4390264, 0.485908], [2.4969866, 0.817878], [2.5696584, 0.818093], [2.6114904, 0.595094], [2.7913243, 1.34584], [2.9802011, 0.958884], [3.3128039, 0.327284], [3.3324858, 0.535564], [3.4248512, 1.04002], [3.4309085, 0.739023], [3.8042302, 1.18299], [5.3580593, 0.634546], [7.438899, 1.06558], [7.5041976, 0.741165]]
    - label: "Matched controls"
      color: "#c83232"
      style: "points"
      points: [[0.050146432, 1.14142], [0.050519126, 1.12726], [0.050628302, 1.17839], [0.050981437, 1.22796], [0.051828217, 1.10779], [0.052047362, 1.08763], [0.05283826, 1.18385], [0.054389116, 1.1992], [0.054483176, 1.17867], [0.054692666, 0.968741], [0.054981209, 1.15705], [0.055813102, 1.26905], [0.055898953, 1.06453], [0.056193919, 1.21083], [0.057475892, 1.29028], [0.057554311, 1.10012], [0.057750301, 1.49451], [0.060464636, 0.413734], [0.061039953, 1.02998], [0.06141327, 1.07267], [0.06217906, 1.57108], [0.062561151, 1.06267], [0.062684413, 0.940996], [0.067808507, 1.03562], [0.069003247, 1.17763], [0.069737872, 1.15012], [0.070605447, 1.00457], [0.073498873, 1.1203], [0.073950371, 1.27227], [0.075942055, 1.34108], [0.076190885, 1.05815], [0.077166932, 1.14994], [0.077421138, 1.18601], [0.079337065, 1.01961], [0.081098053, 1.16074], [0.081772422, 1.28056], [0.08180211, 0.947556], [0.082519742, 0.293385], [0.082841354, 0.875901], [0.083621238, 1.2094], [0.084930375, 1.02125], [0.085486706, 1.59719], [0.086326092, 1.09518], [0.08796475, 1.07114], [0.088482629, 1.20124], [0.093514734, 1.20518], [0.094228108, 1.22163], [0.099814036, 1.30284], [0.10283993, 0.933243], [0.10357841, 0.989989], [0.10405899, 1.14813], [0.104622, 0.998295], [0.10491027, 1.05846], [0.10563462, 1.056], [0.10707028, 1.01979], [0.11053973, 1.25552], [0.11075144, 1.08731], [0.11086539, 0.991105], [0.11127139, 1.22482], [0.11169852, 1.1744], [0.11178774, 1.27781], [0.11224743, 1.06582], [0.11455564, 1.02453], [0.11541573, 1.18128], [0.11696033, 1.08915], [0.11796013, 1.13335], [0.11933097, 0.973702], [0.11970486, 1.39496], [0.11995772, 1.21594], [0.12078184, 1.07361], [0.12178757, 1.03998], [0.12187054, 0.971472], [0.12263803, 1.31378], [0.12296128, 1.08618], [0.12314803, 0.910136], [0.12542536, 1.49827], [0.12557386, 1.46458], [0.12583204, 1.70049], [0.12767782, 1.24991], [0.12780139, 1.01461], [0.12820098, 1.01613], [0.12915837, 1.16204], [0.12969528, 1.05943], [0.12980341, 1.15964], [0.13054854, 2.3434], [0.1337215, 0.878347], [0.13487652, 1.01957], [0.13620047, 1.14007], [0.13750819, 1.11836], [0.13968968, 1.04432], [0.14030586, 1.21963], [0.14042748, 1.38668], [0.14119715, 1.01978], [0.14239636, 1.18964], [0.14282533, 0.875945], [0.14573898, 0.929121], [0.14580831, 1.15495], [0.14586822, 0.711196], [0.14685565, 1.16875], [0.14725529, 1.08856], [0.14850535, 1.32182], [0.14902991, 1.2625], [0.15014713, 0.992041], [0.15029863, 0.966339], [0.15055228, 1.09878], [0.15167576, 1.09477], [0.1516838, 1.01643], [0.15283849, 1.23108], [0.15515675, 1.24979], [0.15559696, 0.944855], [0.1556857, 0.851243], [0.15719213, 0.938381], [0.15721441, 0.994603], [0.15807, 1.13145], [0.15910969, 1.42358], [0.16004398, 1.12188], [0.16198869, 1.11248], [0.16340158, 1.13137], [0.16366668, 1.02429], [0.1641583, 1.03968], [0.16739137, 1.15575], [0.1680861, 1.0942], [0.16986138, 1.02711], [0.16999868, 1.51768], [0.17117602, 0.953161], [0.17279277, 1.08345], [0.17301702, 1.10791], [0.17412443, 1.24654], [0.17685186, 1.24182], [0.17714671, 1.08829], [0.17803134, 1.0057], [0.17951176, 1.03898], [0.18056542, 1.24799], [0.18071448, 1.15493], [0.18073123, 1.1865], [0.18185177, 1.11904], [0.1836278, 0.755532], [0.18412592, 1.3524], [0.18554938, 0.985764], [0.18724623, 0.811904], [0.18935351, 1.08574], [0.19111358, 1.36791], [0.1927828, 1.03984], [0.19888326, 1.04092], [0.19994915, 1.43375], [0.20015982, 0.982148], [0.20236462, 0.789958], [0.2025501, 1.28092], [0.2027917, 1.04799], [0.20377363, 1.1145], [0.20406074, 1.17991], [0.2047824, 1.21146], [0.20540569, 0.988903], [0.20778425, 1.06751], [0.21050329, 1.20792], [0.21489679, 0.941736], [0.21576019, 1.28782], [0.22095299, 1.24462], [0.22165667, 1.02748], [0.22180472, 1.02056], [0.22295374, 1.1829], [0.22446792, 1.04357], [0.22657577, 0.922086], [0.22943732, 0.927534], [0.23248239, 0.932198], [0.23279027, 0.99877], [0.23357101, 1.19085], [0.23930759, 0.889155], [0.23954122, 1.2188], [0.241247, 1.1549], [0.24211796, 1.33372], [0.24500555, 0.69136], [0.24674474, 1.03806], [0.24682172, 1.00708], [0.24807989, 0.995403], [0.24818224, 1.23051], [0.25084874, 1.16352], [0.25147422, 1.01419], [0.25294983, 0.886131], [0.25443238, 1.04658], [0.25451967, 1.12856], [0.25627194, 0.961221], [0.25678433, 0.879665], [0.25689431, 1.50553], [0.25705374, 1.10449], [0.2601832, 0.945273], [0.26142607, 1.44192], [0.26212279, 1.15032], [0.26311948, 1.13834], [0.26600658, 0.680494], [0.26853754, 1.34361], [0.26999344, 1.12632], [0.2761302, 0.890223], [0.27723427, 1.21619], [0.27772541, 1.03747], [0.2780618, 1.18534], [0.27979357, 1.15358], [0.28101296, 1.21296], [0.28167761, 0.933467], [0.28401808, 1.36184], [0.29485323, 0.97062], [0.29633405, 1.10384], [0.29841861, 0.900085], [0.29855161, 1.20952]]
reproduce:
  command: "python3 findings/code/gaia-dr4-heavy-sb1-light-test/standalone.py"
  files:
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/mass-function-plot.json
      label: "Original scatter plot with all 408 points and three series"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/presentation.py
      label: "Compare two orbital models and plot all 408 systems"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/orbits.py
      label: "Draw the 408 orbit shapes and animate the RAVE example"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/standalone.py
      label: "Offline orbit-size and external velocity checks"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/orbits.csv
      label: "204 high mass functions and 204 paired controls"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/external.csv
      label: "Ten RAVE and GALAH spectra of nine stars"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/lamost11.csv
      label: "Eleven LAMOST DR11 spectra of eight additional stars"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/lamost_check.py
      label: "Crossmatch LAMOST and test velocity predictions"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/joint.adql
      label: "Full parent selection from the ESA Gaia Archive"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/choose.py
      label: "Recreate the control matches and verify the parent sample"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/ground.py
      label: "Crossmatch RAVE and GALAH measurements"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/methods.md
      label: "Survey links, formulas, selection and test limitations"
  data_inputs: "ESA Gaia DR4 NSS and source tables, RAVE DR6 III/283, GALAH DR4 allspec 240705, LAMOST DR11 LRS stellar v1.0"
credit:
  observed_by: "ESA Gaia mission and DPAC, RAVE Collaboration, GALAH Collaboration, LAMOST Collaboration and DESI Legacy Imaging Surveys"
  measured_by: "Catalog positions, orbital solutions and spectroscopy by the survey teams. Analysis by Wentao Li with AI assistance from GPT-6.3 Astra (OpenAI)."
  found_by: "Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)."
data:
  survey: "Gaia, RAVE, GALAH, LAMOST, DESI Legacy Imaging Surveys"
  release: "Gaia DR4, RAVE DR6, GALAH DR4, LAMOST DR11, Legacy Surveys DR10"
  usage_rules: "Public stellar catalogs. See the cited survey releases for acknowledgments and conditions."
known_check:
  date: "2026-12-24"
  sources: ["Skydex llms.txt and public findings", "arXiv", "OpenAlex", "Zenodo", "Crossref"]
  result: "The orbit-size comparison is established. Other Skydex audits overlap individual targets and use similar tests. See methods.md. No identical population test surfaced in successful searches. Some queries were rate-limited. Priority remains uncertain."
reported_to: "not yet"
---

## Plain-language summary

A star orbiting a dark companion should move as far across the sky as its measured speed and orbital tilt predict. In 87 of 204 selected binaries the centre of light moves too little, even after allowing generous errors.

The fields show two unresolved binaries. In the diagrams, the gold path traces the centre of light. The blue-green path shows the orbit inferred for the visible star. We give each system one full turn per loop to compare the shapes. Their actual periods differ.

The graph below the orbits plots the ratio of those sizes against the spectroscopic mass function. The dashed line marks equal sizes. Blue points represent the controls and purple points the high mass function sample. Gold highlights the examples.

## Introduction

A large spectroscopic mass function can suggest a massive companion. If both stars shine, the centre of light can follow a much smaller orbit than the star whose absorption lines dominate the spectrum. This audit applies that familiar geometric check to a broad [Gaia DR4](https://arxiv.org/abs/2612.04623) sample, complementing [earlier candidate checks](https://doi.org/10.5281/zenodo.25422450) and [LAMOST follow-up](https://arxiv.org/abs/2612.09854).

The first [Legacy Surveys DR10](https://www.legacysurvey.org/dr10/) field shows Gaia 3179591300281505664. The star saturates the detector. Its orbit is far too small to resolve here. The diagram compares two fitted sizes in the orbital plane over one 862-day cycle. The centre of light traces just **29%** of the semimajor axis inferred for the visible star. For this system RAVE measured 67.13 ± 1.56 km/s at an epoch when the Gaia orbit predicts 68.60 km/s.

![A fixed optical field and an animated orbital model for Gaia 3179591300281505664. The two semimajor axes are 0.344 and 1.201 milliarcseconds.](findings/assets/gaia-dr4-heavy-sb1-light-test/orbit.webp)

## Methods

We selected 171,714 joint orbits with periods between 5 and 4,000 days, eccentricities below 0.95, velocity amplitudes exceeding ten quoted errors and periods exceeding thirty. We compared the measured photocentre size to the stellar orbit inferred from the velocity amplitude, period, eccentricity and inclination. We maximized their ratio over three quoted errors in each input, including parallax and angular orbit size. The error box has no assigned confidence level.

For each of 204 systems with a mass function of at least one solar mass, we matched one system between 0.05 and 0.30 solar masses on period, eccentricity and three precision measures. The mass-function cut preceded inspection. Geometry and control analyses were exploratory.

## Results

![Fitted orbits aligned by centre and major axis. Gold marks systems whose light travels too little throughout the three-error box.](findings/assets/gaia-dr4-heavy-sb1-light-test/ellipses.webp)

The ellipses share a scale. In each system the white bar spans the major axis inferred from the velocity and inclination. Centring and rotating the fitted ellipses lets us compare their sizes across different stars.

The median size ratio was 0.746 against 1.104 for controls. Even the maximum ratio fell below one for 87 systems versus four controls. Widening the box to five errors left 49 versus two. Gaia BH12 and BH26 passed, as did a [known eclipsing contaminant](https://skydex.org/gaia-dr4-spectro-bh-null-and-refutations). Removing Gaia-labelled eclipsing systems left 61 of 166 flagged.

RAVE and GALAH supplied usable spectra for nine high-mass-function systems. Eight agreed with the predicted velocity to a quarter of the orbital semi-amplitude, including all five flagged systems. Randomizing orbital phase predicts 2.09 agreements. Stricter spectral flags leave six agreements in seven. In a separate LAMOST check, six of eight additional systems agreed versus 1.40 expected, including one of two flagged systems.

## Discussion

The short orbits challenge a simple dark binary interpretation. Light from a second star, a third body, blended velocities or biased astrometry can all contribute. The size ratio and mass function share inputs, and matching does not control stellar type. These counts cannot measure the fraction of black holes. Repeated spectra resolving both stars would test the luminous-companion explanation.

## Corrections

2026-12-24 — Added a second star field and two orbital models. Retained the 408 plotted values and updated the AI acknowledgment. The measurements and conclusions are unchanged.

2026-12-24 — Moved the three scatter series to mass-function-plot.json so the orbital animation can occupy the right panel. All 408 data points and the original chart settings are available in the download. The analysis is unchanged.

2026-12-26 — Identified the measured orbit as that of the center of light and added the control count.
