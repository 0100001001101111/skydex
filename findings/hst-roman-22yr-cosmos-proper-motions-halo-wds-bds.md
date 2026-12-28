---
id: hst-roman-22yr-cosmos-proper-motions-halo-wds-bds
name: "22.5-Year HST-ACS (2004) to Roman Commissioning (2026) COSMOS Proper-Motion Catalog: 658 Three-Epoch Confirmed Movers"
batch_count: 658
short_description: "22.5-yr HST-to-Roman COSMOS PMs (0.67/0.56 mas/yr vs Gaia DR4): 658 3-epoch movers (49 WDs, 66 BDs, 203 subdwarfs)"
claim: "Cross-matching 1,002,020 HST COSMOS ACS F814W sources (2004.35) against 885,197 NASA Roman Commissioning Program 1049 Level-4 sources (F062/F158, 2026.84; 22.49-year baseline) with a local 2D linear warp anchored to 10,552 stationary compact galaxies yields zero-point residuals of (+0.041, +0.004) mas/yr and MAD-RMS of (1.084, 0.786) mas/yr on 5,276 held-out galaxies, and matches 315 blind Gaia DR4 COSMOS control stars with r = (0.9941, 0.9942) and MAD-RMS = (0.666, 0.561) mas/yr—3-5x sharper than ground-based HST-Subaru COSMOS proper motions and ~5.5 mag deeper than Gaia (9,046 of 9,832 Mode-1 point sources strictly below Gaia's limit). Requiring linear intermediate-epoch COSMOS2020 HSC (~2016) trajectories yields 658 three-epoch confirmed movers (609 wide movers vs 1.00 mean shifted-sky null across four shifts [0, 1, 1, 2], 99.84% empirical purity), including 529 strictly below Gaia DR4: 49 Halo White Dwarfs (50 total), 66 Cold Brown Dwarfs, 203 Halo Subdwarfs (204 total), and 211 Disk Stars (338 total). Cross-matching against prior Skydex COSMOS proper-motion entries by @pmcao, Anna Cao, and Alex Cao (2026-12-11) independently confirms 32 prior Skydex listings (including Roman J100000.94+023101.1 = HWD-1 and Roman J100010.66+020636.9 = CBD-3) while adding 267 strictly new below-Gaia three-epoch movers absent from all prior Skydex candidate and bulk tables (29 Halo WDs, 36 Cold BDs, 100 Halo Subdwarfs, 102 Disk Stars) plus 230 newly three-epoch-confirmed and classified movers from prior unvetted bulk rows. Direct 2004 HST vs 2026 Roman cutout inspection verifies 15/16 showcase targets executing crisp 0.77\"-2.42\" single-source jumps, with HWD-5 honestly flagged as falling on a Roman L3 mosaic chip gap (4 Epoch-3 L2 detections only)."
claim_type: archival survey
status: candidate
kind: proper-motion-catalog
uat:
  - "Proper motions"
  - "White dwarf stars"
  - "Brown dwarfs"
  - "Halo stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  figure: "findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/astrometric-validation.webp"
  figure_caption: "Astrometric validation over the 22.49-year HST-ACS (2004.35) to Roman Program 1049 (2026.84) baseline: blind Gaia DR4 positive controls (N=315, r=0.9941/0.9942, MAD-RMS 0.666/0.561 mas/yr), magnitude-binned precision vs published HST-Subaru (2-3 mas/yr), 5,276 held-out stationary compact galaxy null residuals (+0.041, +0.004 mas/yr), and ~5.5 mag depth extension beyond Gaia DR4."
  crosshair: false
  scale_label: "22.49-yr HST-ACS F814W (2004.35) -> COSMOS2020 HSC (~2016) -> Roman WFI Program 1049 (2026.84)"
coords: null
identifiers: []
summary_rows:
  - label: baseline & frame
    value: "22.49 yr · 10,552 anchor galaxies"
    dim: "HST ACS F814W (2004.35; 1,002,020 src) vs Roman Prog. 1049 L4 (2026.84; 885,197 src); holdout bias (+0.041, +0.004) mas/yr"
  - label: Gaia DR4 controls
    value: "N = 315 · 0.666 / 0.561 mas/yr"
    dim: "Blind Pearson r = 0.9941 / 0.9942; 3-5x sharper than HST-Subaru (2-3 mas/yr) and ~5.5 mag deeper than Gaia"
  - label: 3-epoch movers
    value: "658 total · 529 below Gaia DR4"
    dim: "609 wide movers vs 1.00 shifted-sky null [0,1,1,2] (99.84% purity); 49 Halo WDs, 66 Cold BDs, 203 Halo Subdwarfs, 211 Disk"
  - label: Skydex provenance
    value: "267 strictly new · 230 bulk-only · 32 prior"
    dim: "Below-Gaia vs all 2,111 Skydex entries & prior 2026-12-11 COSMOS tables: 29 new Halo WDs, 36 new Cold BDs, 100 new Subdwarfs"
  - label: cutout audit
    value: "15 / 16 crisp jumps (0.77\"–2.42\")"
    dim: "7/8 Halo WDs (HWD-5 on L3 chip gap; 4 Epoch-3 L2 dets only) + 4/4 Cold BDs + 2/2 Subdwarfs + 2/2 Gaia controls"
reproduce:
  command: "python3 findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/reproduce.py"
  files:
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/reproduce.py
      label: "Pure-stdlib verification of Gaia DR4 controls, held-out galaxy calibration, shifted-sky purity, population cuts, Skydex provenance, and cutout audit"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/summary.json
      label: "Complete astrometric calibration, magnitude-binned RMS, shifted-sky null counts, population tallies, and cutout audit metadata"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cosmos_3epoch_confirmed_movers.csv
      label: "Full catalog of 658 three-epoch confirmed COSMOS movers (HST, COSMOS2020, Roman positions/photometry, PMs, H_I, class, and Skydex provenance)"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cosmos_crown_jewels_verified.csv
      label: "16 visually inspected showcase targets (8 Halo WDs, 4 Cold BDs, 2 Halo Subdwarfs, 2 Gaia controls) with cutout status and prior-catalog provenance"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/gaia_dr4_blind_controls.csv
      label: "All 315 blind Gaia DR4 COSMOS positive control stars comparing 22.49-yr HST-Roman proper motions against Gaia DR4"
  repo: null
  data_inputs: "Public HST COSMOS ACS F814W catalog (cosmos_acs_iphot_200709.tbl, Leauthaud et al. 2007) and 030mas ACS tiles via IRSA; NASA Roman Space Telescope Commissioning Program 1049 L4 Parquet catalogs and L3 coadds (F062, F158) via STScI MAST public S3 (s3://stpubdata/roman/public/1049/); COSMOS2020 (Weaver et al. 2022) via IRSA; ESA Gaia DR4."
credit:
  observed_by: "NASA/ESA Hubble Space Telescope (COSMOS ACS Programs 9822 & 10092, PI N. Scoville); NASA Nancy Grace Roman Space Telescope (WFI Commissioning Program 1049, PI J. Jencson, STScI/MAST); Subaru/HSC & UltraVISTA COSMOS2020; ESA Gaia DR4"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan), independently confirming 32 prior Skydex listings (including 27 candidates from @pmcao, Anna Cao & Alex Cao, 2026-12-11) and adding 267 strictly new below-Gaia three-epoch movers"
data:
  survey: "HST-ACS F814W (2004) + COSMOS2020 HSC (~2016) + NASA Roman WFI Program 1049 (2026)"
  release: "HST COSMOS ACS v2.0; COSMOS2020 Classic; Roman Program 1049 Public Commissioning Release (Dec 2026); ESA Gaia DR4"
  usage_rules: "All HST COSMOS, COSMOS2020, Roman Program 1049, and Gaia DR4 products are public, non-embargoed astronomical archives."
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex full local index (2,111 findings as of 2026-12-22) plus full CSV cross-match (<3\") against roman-hst-cosmos-faint-proper-motion-candidates (76-row candidate/known/unverified table & 3,812-row PM catalog) and roman-j100000-023101-fast-white-dwarf-candidate (@pmcao, Anna Cao, Alex Cao, 2026-12-11)"
    - "ESA Gaia DR4 (blind positive-control validation and below-Gaia membership flagging)"
    - "OpenAlex, arXiv, and AAVSO VSX via pre-claim audit across all 16 visually verified showcase targets"
    - "SIMBAD (CDS simbad.cds.unistra.fr returned HTTP 404 and Harvard simbad.cfa.harvard.edu TAP timed out on 2026-12-22; SIMBAD novelty is therefore marked incomplete and recorded honestly rather than assumed clear)"
  result: "Of 529 below-Gaia three-epoch confirmed movers, 32 match prior Skydex listings (27 published candidates, 2 unverified, and 1 known object from @pmcao et al. 2026-12-11—including HWD-1 = Roman J100000.94+023101.1 and CBD-3 = Roman J100010.66+020636.9—plus 2 entries from other Skydex surveys), 230 appear only as unvetted rows in @pmcao's 3,812-star PM catalog, and 267 (29 Halo WDs, 36 Cold BDs, 100 Halo Subdwarfs, 102 Disk Stars) are strictly new to Skydex—including visually verified HWD-3, HWD-4, HWD-8, and CBD-2."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/gaia_dr4_blind_controls.csv
  plot:
    mode: "scatter"
    x_label: "Gaia DR4 proper motion in RA (mas/yr)"
    y_label: "Hubble to Roman proper motion in RA (mas/yr)"
    equal_aspect: true
    series:
    - label: "Gaia control stars"
      color: "#1d4ed8"
      style: "points"
      points: [[-29.613438, -28.9102], [-29.6123, -28.5888], [-28.794081, -29.2663], [-25.518992, -26.3816], [-24.306543, -26.1543], [-24.027429, -25.4602], [-23.845456, -24.7215], [-23.341407, -23.5495], [-22.489038, -22.4104], [-22.059964, -22.9418], [-22.057719, -22.532], [-21.396414, -19.979], [-21.104607, -21.7947], [-20.493179, -19.8409], [-20.212496, -20.5531], [-18.567309, -19.0429], [-18.096195, -18.5048], [-18.034993, -19.0757], [-17.871337, -18.7561], [-17.799437, -18.2951], [-17.57403, -18.3309], [-17.544687, -16.6159], [-16.741081, -17.2888], [-16.560311, -16.3416], [-16.320897, -14.1373], [-15.671896, -15.2553], [-15.527214, -17.6199], [-15.17149, -15.846], [-15.04175, -15.4475], [-15.023069, -14.6383], [-14.980969, -15.7275], [-14.724377, -14.5096], [-14.643178, -15.2019], [-13.480462, -12.8645], [-13.40054, -12.8464], [-13.329918, -13.4749], [-13.09253, -13.7066], [-13.023506, -14.0031], [-12.873319, -12.1696], [-12.708364, -13.411], [-12.601322, -12.9563], [-12.407592, -13.6363], [-12.226448, -11.9071], [-11.897053, -10.549], [-11.499695, -11.6207], [-11.472386, -12.5654], [-11.397193, -12.4135], [-10.918996, -11.2995], [-10.536359, -10.1945], [-10.369861, -10.4774], [-10.135437, -10.5547], [-10.129195, -11.0046], [-10.0617, -10.1631], [-9.7695373, -10.9346], [-9.6141216, -9.55927], [-9.4099878, -8.9752], [-9.3330849, -9.81263], [-9.0996577, -9.86193], [-9.0919056, -8.76181], [-9.054366, -9.33617], [-8.8509367, -10.1277], [-8.8439766, -9.79789], [-8.8432412, -7.83077], [-8.5748058, -9.55616], [-8.5558831, -7.92726], [-8.4449582, -7.88936], [-8.3248168, -8.06948], [-8.2137131, -8.48247], [-8.1814236, -6.30477], [-8.1173523, -7.9634], [-8.0016356, -7.21589], [-7.913349, -8.98291], [-7.7833563, -7.74341], [-7.6500999, -8.47883], [-7.5827513, -7.53095], [-7.359043, -7.58724], [-7.3380663, -6.68346], [-7.0966525, -6.44123], [-7.0164503, -6.53778], [-6.7145412, -7.38101], [-6.6612449, -6.91077], [-6.6496868, -6.92228], [-6.6273854, -7.21503], [-6.5336556, -7.41903], [-6.4072932, -6.27146], [-6.373162, -6.81632], [-6.3304422, -5.82219], [-6.2079784, -7.58421], [-5.7345187, -4.61215], [-5.5676614, -6.85115], [-5.5287584, -5.89737], [-5.4723266, -5.21808], [-5.4420844, -5.80455], [-5.3780589, -6.05951], [-5.3575477, -6.04545], [-5.3017303, -6.04378], [-5.2491387, -6.04537], [-5.0997499, -5.23691], [-5.0187823, -5.91175], [-4.9999125, -5.71445], [-4.9991074, -6.73746], [-4.928488, -2.8974], [-4.7937598, -5.25742], [-4.7937453, -5.13798], [-4.7492085, -5.86488], [-4.7105381, -5.13419], [-4.6161777, -5.28036], [-4.58439, -4.06232], [-4.5351401, -4.36318], [-4.4457677, -5.29219], [-4.3480042, -4.52958], [-4.3289173, -3.43628], [-4.285949, -5.59024], [-4.258627, -4.81432], [-4.1757949, -4.54916], [-4.1218118, -4.99112], [-4.0784167, -4.69951], [-4.0337572, -4.91566], [-4.0092643, -5.31416], [-4.003149, -4.70929], [-3.9637102, -4.4366], [-3.9589967, -5.24095], [-3.954042, -4.45059], [-3.9403142, -3.38915], [-3.8987299, -4.00015], [-3.8690125, -5.16953], [-3.8524333, -3.85119], [-3.8058387, -4.07497], [-3.7959283, -3.82799], [-3.7828777, -4.75371], [-3.6868345, -4.1552], [-3.6723516, -4.26363], [-3.6131691, -6.79373], [-3.5448064, -4.09546], [-3.5331313, -4.64839], [-3.5226101, -3.09795], [-3.4718414, -3.62267], [-3.4215934, -3.55593], [-3.2825914, -4.43098], [-3.2719315, -4.33007], [-3.1890563, -3.87301], [-3.1694595, -3.21968], [-3.1306966, -4.75565], [-3.1254347, -3.08777], [-3.0848397, -3.11997], [-2.9908183, -3.41938], [-2.990347, -2.5077], [-2.8989453, -4.05938], [-2.8328215, -3.91405], [-2.8213797, -3.04865], [-2.7577271, -2.70185], [-2.7111013, -2.57513], [-2.6777756, -2.46054], [-2.672461, -2.97374], [-2.6515388, -3.11489], [-2.5697352, -3.34722], [-2.5692053, -3.38046], [-2.5513832, -3.01558], [-2.5042097, -2.8656], [-2.4298671, -2.8034], [-2.4291544, -3.79705], [-2.408489, -3.07817], [-2.363178, -3.22814], [-2.2665066, -2.62218], [-2.2425081, -1.91475], [-2.2411436, -3.02956], [-2.2220955, -1.5002], [-2.1267555, -2.81666], [-2.0719548, -2.44972], [-2.0568651, -3.22821], [-2.0098431, -1.72883], [-1.9829082, -1.95382], [-1.9402264, -2.6898], [-1.939159, -1.57447], [-1.9375112, -1.43652], [-1.8924661, -0.666843], [-1.8687172, -2.36028], [-1.847732, -0.833674], [-1.8287817, -3.73774], [-1.8259968, -2.20232], [-1.8209139, -1.45676], [-1.6786593, -1.15741], [-1.6509158, -1.45743], [-1.6397162, -2.62506], [-1.6062626, -2.19661], [-1.5850376, -2.65031], [-1.5134318, -0.33406], [-1.5000663, -2.11539], [-1.4513149, -2.89754], [-1.3953062, -0.939388], [-1.3878091, -1.59716], [-1.3824422, -0.288425], [-1.3734181, -2.11784], [-1.3479169, -2.46311], [-1.324195, -2.75316], [-1.2954929, -1.74583], [-1.2460611, -2.63016], [-1.2288359, -1.68486], [-1.2274721, -0.93537], [-1.1931537, -1.51353], [-1.165115, -1.42038], [-1.1281589, -1.13349], [-1.1211545, -1.82803], [-1.1039322, -0.310127], [-1.0747896, 1.31125], [-1.0683633, -2.43994], [-1.0224415, -1.3277], [-0.97642004, -1.4519], [-0.94974477, 0.558447], [-0.94970416, -0.655498], [-0.93707477, -1.76778], [-0.92582743, -1.48134], [-0.92132615, -0.605252], [-0.91407893, -1.27017], [-0.82404823, -0.439545], [-0.78652592, -0.939454], [-0.72438635, 0.581853], [-0.69009855, -1.73733], [-0.66025974, -0.759087], [-0.64406361, -0.576169], [-0.63933929, -0.931829], [-0.5939619, 0.199125], [-0.57552274, -1.24246], [-0.55399431, -0.8751], [-0.47530795, -1.08392], [-0.40316265, -1.74849], [-0.39234442, -0.622171], [-0.33636326, -1.59202], [-0.32698447, 0.674004], [-0.31245667, -0.745337], [-0.30173647, -0.837723], [-0.29472082, -1.00393], [-0.27086659, -1.45682], [-0.24463583, -1.07694], [-0.20250781, -1.23109], [-0.19699933, 0.808837], [-0.17935074, -1.20063], [-0.14542724, -1.70432], [-0.13742103, -0.0663245], [-0.060153012, -0.619085], [0.033994142, -0.43633], [0.047208258, -1.55234], [0.061455091, -0.639066], [0.08897554, -0.0992147], [0.097766377, -1.54413], [0.15263913, -1.01234], [0.15413639, 0.0695724], [0.23529437, -0.0831853], [0.25562388, -0.0935133], [0.28024338, 0.864335], [0.31764843, -0.81984], [0.3330741, -0.348528], [0.33739577, -0.428015], [0.34058529, -0.423001], [0.34950959, 0.723039], [0.35558258, -0.570408], [0.38403284, 0.68822], [0.42876095, 0.0795621], [0.4549382, -0.114054], [0.49773171, -0.0623245], [0.59465913, 0.0329507], [0.63077192, -0.779734], [0.7102625, 0.644114], [0.76379315, 1.34168], [0.77157042, -0.00499671], [0.80832015, 0.421261], [0.9625375, 1.98463], [0.97576822, 0.277846], [1.0464478, 0.592256], [1.0838775, 1.52213], [1.0919739, 1.76625], [1.1441289, 0.241931], [1.168195, 0.976594], [1.1972238, -0.33178], [1.3762025, 0.975868], [1.451387, 1.93566], [1.4828551, 1.17576], [1.4897858, 1.8003], [1.5103439, 1.20138], [1.5617298, 1.33475], [1.6046349, 1.59899], [1.8344834, 1.63688], [1.8595328, 0.739916], [2.0044397, 1.56813], [2.1861426, 1.92081], [2.3057225, 1.81979], [2.3530668, 2.94383], [2.4945133, 2.34064], [2.6612128, 1.97652], [3.281489, 4.47358], [3.3470354, 3.0709], [3.6155086, 3.06588], [3.9698141, -0.729802], [4.1705628, 3.06848], [4.3788774, 4.03992], [4.4351533, 3.38418], [4.7222941, 4.06909], [5.0068389, 5.4943], [5.4478252, 6.66328], [5.7272743, 6.10243], [6.2884438, 6.10513], [7.4379572, 7.62289], [7.8206395, 5.49904], [8.0540225, 7.48309], [8.9096259, 9.38872], [9.1867538, 9.16197], [9.1897754, 8.29793], [9.218421, 8.47579], [9.3924571, 9.45772], [10.794446, 10.8809], [13.524573, 12.9108], [13.632856, 13.4243], [13.950016, 14.0189], [14.847097, 14.3261], [16.317293, 16.1626]]
---

## Plain-language summary

Combining archival 2004 Hubble Space Telescope COSMOS images with late-2026 NASA Roman Space Telescope commissioning data creates a 22.5-year space-based astrometric baseline reaching ~5.5 magnitudes deeper than Gaia. Anchored to 10,552 stationary background galaxies and verified across intermediate-epoch 2016 Subaru/HSC COSMOS2020 imaging, our catalog confirms 658 three-epoch moving stars—including 49 faint halo white dwarfs, 66 cold brown dwarfs, and 203 halo subdwarfs below Gaia's limit—while crediting prior Skydex listings and adding 267 strictly new below-Gaia movers.

## Introduction

Sub-milliarcsecond-per-year proper motions below Gaia's faint limit (`G ~ 21`) isolate ancient Milky Way halo white dwarfs, metal-poor subdwarfs, and cold brown dwarfs in deep extragalactic fields. Ground-based HST–Subaru COSMOS proper motions reached `~2–3 mas/yr`, whereas HST ACS (`0.03"/px`) to Roman WFI (`0.055"/px` coadds) over two decades achieves sub-`mas/yr` precision to `I814 ~ 26`. Building on the pioneering 48-exposure HST–Roman COSMOS proper-motion candidates of `@pmcao, Anna Cao, and Alex Cao` (`2026-12-11`, `roman-hst-cosmos-faint-proper-motion-candidates` and `roman-j100000-023101-fast-white-dwarf-candidate`), we process all `2,674` public Roman Program `1049` Level-4 catalogs, calibrate blindly against Gaia DR4, and deliver a full-provenance 658-mover catalog.

## Methods

We matched `1,002,020` HST COSMOS ACS `F814W` sources (`2004.35`) against `885,197` unique Roman Commissioning Program `1049` Level-4 sources (`246,557` multi-detection across `F062` and `F158`, `2026.84`; `Δt = 22.49 yr`). Raw HST coordinates carry a `(-77.41, +1.00) mas` frame offset and `(51.8, 45.4) mas` MAD distortion relative to Roman's ICRF frame, removed via a local 2D linear warp (`k = 60`, Gaussian `σ = 40"`, `2.8σ` MAD clipping) fitted to `10,552` isolated stationary compact galaxies and validated on `5,276` held-out galaxies plus `315` blind Gaia DR4 control stars (`G = 18.0–21.2`, `RUWE < 1.4`).

Point sources were matched in Mode 1 (`dtheta <= 0.80"`, `9,832` stars, `9,046` below Gaia) and Mode 2 wide hunting (`0.28" < dtheta <= 3.50"`), requiring a linear intermediate-epoch **COSMOS2020** (HSC `~2016`) detection (`c20_frac_along ~ 0.28–0.80`, `c20_perp < 65 mas`) tested against four `±15"` shifted-sky nulls. Populations were separated using reduced proper motion `H_I = I814 + 5 log10(μ["/yr]) + 5` and HST + Roman + COSMOS2020 colors: **Halo WDs** (`H_I >= 19.0`, `I814 >= 20.0`, `I814 - F158 <= 0.85`, `i - Ks <= 0.60`, `g - i <= 2.0`), **Cold BDs** (`I814 >= 21.0`, `I814 - F158 >= 1.65` or `F062 - F158 >= 3.2` with `i - Ks >= 1.2` or `g - i >= 4.0` with `i - Ks >= 1.4`), **Halo Subdwarfs** (`H_I >= 18.0`, `I814 >= 20.0`), and **Disk Stars**.

## Results

On `5,276` held-out galaxies, the warp yields zero-point bias `(+0.041, +0.004) mas/yr` and MAD-RMS `(1.084, 0.786) mas/yr` across `I814 = 19–23.8`. On `315` blind Gaia DR4 controls, we obtain Pearson `r = (0.9941, 0.9942)`, offset `(-0.381, -0.081) mas/yr`, and `MAD-RMS = (0.666, 0.561) mas/yr`—**`3–5×` sharper** than HST–Subaru (`2–3 mas/yr`) and **`~5.5 mag` deeper** than Gaia. In the wide three-epoch channel, **`609` real movers** compare against **`1.00` mean shifted-sky null** (`[0, 1, 1, 2]`, **`99.84%` empirical purity**), yielding **`658` confirmed three-epoch movers** (`529` strictly below Gaia DR4). Cross-matching within `3"` against all `2,111` Skydex findings and both 2026-12-11 `@pmcao` COSMOS tables separates independent confirmations from net-new discoveries:

| Population | 3-Epoch Total | Below Gaia | Strictly New to Skydex | Prior Bulk Only | Prior Listed Confirmed |
|---|---:|---:|---:|---:|---:|
| **Halo White Dwarfs** | `50` | **`49`** | **`29`** | `2` | `18` (`16` `@pmcao`) |
| **Cold Brown Dwarfs** | `66` | **`66`** | **`36`** | `24` | `6` (`6` `@pmcao`) |
| **Halo Subdwarfs** | `204` | **`203`** | **`100`** | `96` | `7` (`5` `@pmcao`) |
| **Disk Stars** | `338` | **`211`** | **`102`** | `108` | `1` |
| **TOTAL** | **`658`** | **`529`** | **`267`** | **`230`** | **`32`** |

Visual inspection of 2004 HST `F814W` and 2026 Roman `F062`/`F158` cutouts (`5.1"×5.1"`) confirms **`15/16` crisp single-source jumps (`0.77"–2.42"`)**, while **`HWD-5` falls on a Roman L3 mosaic chip gap** (4 Epoch-3 L2 detections only). Eight showcase targets independently confirm `@pmcao` (2026-12-11) candidates—led by **`HWD-1`** (`Roman J100000.94+023101.1`, `μ = 107.67 mas/yr`, `Δθ = 2.421"`, `H_I = 23.17`) and F062-dropout **`CBD-3`** (`Roman J100010.66+020636.9`, `I814 = 25.48`, `F158 = 21.51`, `I814 - F158 = +3.97`, `μ = 42.35 mas/yr`, `c20_perp = 6.58 mas`)—while **`HWD-3`**, **`HWD-4`**, **`HWD-8`**, and **`CBD-2`** are visually verified, strictly new below-Gaia discoveries (plus **`CBD-4`** from a prior unvetted bulk row):

| Tag | Class | RA, Dec (2026.84) | `I814 / F062 / F158 / Ks` | `μ` (mas/yr) | `Δθ` (`"`) | `H_I` | Status & Provenance |
|---|---|---|---|---:|---:|---:|---|
| **`HWD-3`** | `HALO_WD` | `149.86963, +2.27059` | `22.25 / 22.33 / 22.98 / 23.37` | **44.12** | **0.992** | 20.47 | PASS · Strictly new |
| **`HWD-4`** | `HALO_WD` | `149.96360, +2.15113` | `22.59 / 22.94 / 22.79 / 23.15` | **38.91** | **0.875** | 20.54 | PASS · Strictly new |
| `HWD-5` | `HALO_WD` | `150.39945, +2.77847` | `22.36 / 22.61 / 22.66 / 23.08` | 35.91 | 0.808 | 20.13 | L3 chip gap (L2 only) · New |
| **`HWD-8`** | `HALO_WD` | `150.08137, +2.11863` | `23.78 / 24.26 / 24.03 / 24.56` | **34.16** | **0.768** | 21.44 | PASS · Strictly new |
| **`CBD-2`** | `COLD_BD` | `149.84461, +2.03536` | `23.18 / 25.51 / 21.22 / 21.22` | **46.43** | **1.044** | 21.52 | PASS · Strictly new |
| **`CBD-4`** | `COLD_BD` | `149.89749, +2.12601` | `21.38 / 23.91 / 19.30 / 19.29` | **39.13** | **0.880** | 19.34 | PASS · Prior bulk only |
| **`HWD-1`** | `HALO_WD` | `150.00393, +2.51696` | `23.01 / 23.42 / 23.26 / 23.70` | **107.67** | **2.421** | 23.17 | PASS · Confirms `@pmcao` |
| **`CBD-3`** | `COLD_BD` | `150.04441, +2.11024` | `25.48 / drop / 21.51 / 20.97` | **42.35** | **0.952** | 23.62 | PASS · Confirms `@pmcao` |

## Discussion

Classes are photometric and reduced-proper-motion designations without parallaxes or spectra: cool white dwarfs near `I814 - F158 ~ 0.4–0.8` can overlap extreme subdwarfs, and optical dropouts absent from 2004 HST `F814W` are excluded by first-epoch selection. Key caveats are: (1) `HWD-5` requires Epoch-3 L2 pixel inspection to resolve its L3 chip gap; (2) CDS SIMBAD returned HTTP 404 and the Harvard SIMBAD mirror timed out on `2026-12-22`, leaving SIMBAD completeness unverified beyond Gaia DR4, OpenAlex, arXiv, VSX, and all `2,111` Skydex entries; and (3) individual HST `DATE-OBS` varies by `±0.9 yr` around `2004.35` (`~4%` individual scale scatter). Fourth-epoch JWST COSMOS-Web positions (`2023–2024`) and NIR spectroscopy of our newly identified below-Gaia targets (`HWD-3`, `HWD-4`, `HWD-8`, `CBD-2`, `CBD-4`) provide the decisive confirmation test.

![COSMOS 22.5-yr Reduced Proper Motion diagram, 3-epoch linear trajectory residuals (609 wide movers vs 1.00 null), and COSMOS2020 g-i vs i-Ks SEDs](findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/rpm-3epoch-sed.webp)

![Top 8 below-Gaia Halo White Dwarfs (5.1"x5.1" HST F814W, Roman F062 & F158): 7/8 crisp jumps (0.77"-2.42"); HWD-5 sits on a Roman L3 mosaic chip gap](findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cutouts-halo-wds.webp)

![Top 4 below-Gaia Cold Brown Dwarfs (including F062-dropout CBD-3 and new CBD-2), 2 Halo Subdwarfs, and 2 blind Gaia DR4 controls (8/8 crisp jumps)](findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cutouts-bds-controls.webp)
