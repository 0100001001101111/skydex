---
id: gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries
name: Gaia DR4 5371240367570089728
batch_count: 4
short_description: "2.56-hr period-gap eclipsing white dwarf binary (+ 3 Southern WD+M-dwarf binaries)"
claim: "Lead solved period-gap eclipsing white-dwarf + M5V binary candidate (Gaia DR4 5371240367570089728 / VHS J115508.92-482034.2, d = 240.5 pc) with a unique orbital period P_orb = 0.1065087 ± 0.0000002 d (2.55621 hr) across 400,000 trial frequencies aligning all 11 primary eclipses (up to +2.158 mag, 86.3% flux lost) within ±2.85 min with 0 conflicting out-of-eclipse epochs — packaged with three companion Southern eclipsing WD+M-dwarf binaries from our frozen blind Gaia DR4 Phase 2c sweep (5805937374854691968 at 2.11227 hr, 5356923454870284544 at 3.78830 hr refuting an unperioded VSX CV label, and 5923092404690189696 refuting a spurious 50.80 min VSX VAR alias)."
claim_type: "new orbital periods and physical classifications (2 net-new period-gap binaries + 2 VSX misclassifications/aliases refuted)"
kind: eclipsing-binary
moving: false
discoverer: "Ryan Haraki (@RyanHaraki)"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/cutout.webp"
  cutout_label: 'SkyMapper DR4 optical color · 90"×90" (N up, E left)'
  fov_arcsec: 90
  survey: auto
  blink_surveys: [dss2, unwise]
  scale_label: '90" (~21,600 AU at 240 pc)'
coords:
  ra_deg: 178.78703471539492
  dec_deg: -48.34279626669654
  epoch_mjd: 56973.738016
identifiers:
  - "Gaia DR4 5371240367570089728"
  - "Gaia DR3 5371240367570089728"
  - "VHS J115508.92-482034.2"
  - "TIC 273055550"
  - "Gaia DR4 5805937374854691968"
  - "Gaia DR4 5356923454870284544"
  - "Gaia DR4 5923092404690189696"
summary_rows:
  - label: lead period (gap)
    value: "2.55621 hr (0.1065087 d)"
    dim: "± 0.0000002 d · unique 11-eclipse lock (R = 0.9975, ±2.85 min, 0 OOE conflicts)"
  - label: lead eclipse depth
    value: "+2.16 mag (86.3% flux lost)"
    dim: "7 total (+1.84 to +2.16 mag) + 4 ingress wall (+0.52 to +1.47); T0 = MJD_TCB 56973.73802"
  - label: lead SED & ground
    value: "14.1 kK DA + 3.00 kK M5V"
    dim: "11-band GALEX–SkyMapper–VHS–AllWISE at 240.5 pc; SMSS r_mmvar=0.244, i_mmvar=0.206"
  - label: companion 2.11 hr
    value: "5805937374854691968 (0 VSX)"
    dim: "P = 0.0880111 d (2.11227 hr, 90.2% eclipse + OOE LS FAP = 1.80e-21, 0.05 s lock)"
  - label: VSX refutations
    value: "5356923454870284544 & 5923092404690189696"
    dim: "3.78830 hr PCEB (FAP=4.60e-38) refutes VSX 'CV'; 59230924 refutes 50.80 min DR3 alias"
  - label: X-ray & catalogs
    value: "0 X-ray; 0 OpenAlex papers"
    dim: "0 eRASS1/2RXS/Swift hits (<72\") & 0 gaiadr4.vari_eclipsing_binary rows across all 4"
viewer_data:
  export_pill: "Gaia DR4 5371240367570089728 (+3) · 2.56-hr period-gap eclipsing WD+M-dwarf binaries · Gaia DR4"
  plot:
    mode: phase
    x_label: "Orbital Phase φ (P = 2.55621 hr, T0 = MJD_TCB 56973.73802)"
    y_label: "Gaia G (mag)"
    invert_y: true
    x_min: -0.25
    x_max: 0.75
    legend_pos: bottom-right
    annotations:
      - x: 0.0
        y: 20.42
        text: "11 primary eclipses (+2.16 mag, 86% drop)"
        align: left
      - x: 0.46
        y: 18.02
        text: "Out-of-eclipse baseline (G ≈ 18.14)"
        align: center
    series:
      - label: "Gaia DR4 G out-of-eclipse (N=128)"
        color: "#2563eb"
        style: points
        points: [[-0.238, 18.1388, 0.0101], [-0.2183, 18.1551, 0.0193], [-0.2156, 18.151, 0.0073], [-0.1721, 18.1393, 0.0062], [-0.1648, 18.1542, 0.004], [-0.1636, 18.1682, 0.0217], [-0.1456, 18.165, 0.011], [-0.13, 18.1341, 0.0126], [-0.1295, 18.1499, 0.0059], [-0.1243, 18.1612, 0.0088], [-0.0966, 18.1309, 0.0107], [-0.0938, 18.1507, 0.0067], [-0.0778, 18.1588, 0.006], [-0.0749, 18.1574, 0.0106], [-0.065, 18.1456, 0.009], [-0.0623, 18.1747, 0.0089], [-0.0602, 18.1999, 0.0104], [-0.0577, 18.174, 0.0062], [-0.0575, 18.17, 0.0065], [-0.0463, 18.1462, 0.0085], [-0.0437, 18.1858, 0.008], [-0.0342, 18.1791, 0.0065], [-0.0319, 18.144, 0.0071], [-0.0313, 18.1537, 0.0094], [0.0321, 18.2094, 0.0179], [0.0342, 18.1465, 0.0061], [0.0383, 18.1667, 0.0169], [0.0405, 18.1551, 0.0053], [0.0409, 18.1503, 0.0131], [0.0843, 18.1616, 0.012], [0.0871, 18.1653, 0.0091], [0.0875, 18.1455, 0.0058], [0.0902, 18.1565, 0.0078], [0.0923, 18.1556, 0.0076], [0.1, 18.1398, 0.0096], [0.1304, 18.1608, 0.0174], [0.1331, 18.1403, 0.0077], [0.1415, 18.1338, 0.0086], [0.1753, 18.1395, 0.0122], [0.1756, 18.1436, 0.0087], [0.1767, 18.1527, 0.006], [0.1811, 18.1372, 0.0083], [0.1868, 18.1491, 0.0085], [0.2056, 18.1312, 0.0102], [0.2188, 18.1305, 0.0105], [0.2219, 18.1217, 0.0067], [0.2394, 18.1842, 0.0096], [0.2449, 18.159, 0.0083], [0.2526, 18.121, 0.0095], [0.2547, 18.1272, 0.0105], [0.2589, 18.1329, 0.0166], [0.271, 18.1298, 0.0074], [0.2711, 18.1241, 0.0121], [0.2734, 18.1613, 0.0087], [0.2838, 18.1397, 0.0103], [0.2857, 18.1504, 0.0097], [0.2863, 18.1468, 0.0092], [0.2877, 18.1077, 0.0065], [0.2885, 18.1738, 0.0088], [0.291, 18.1371, 0.0105], [0.2913, 18.1319, 0.0182], [0.2978, 18.1362, 0.0109], [0.3022, 18.1442, 0.0047], [0.3172, 18.1422, 0.0046], [0.3253, 18.1553, 0.0097], [0.3346, 18.1755, 0.0082], [0.3372, 18.1488, 0.0109], [0.338, 18.1218, 0.0052], [0.3393, 18.1399, 0.0105], [0.3406, 18.1476, 0.0089], [0.3433, 18.1304, 0.0072], [0.3457, 18.1437, 0.0063], [0.3646, 18.1412, 0.0076], [0.3802, 18.1398, 0.0086], [0.3868, 18.1034, 0.0111], [0.3895, 18.1234, 0.0043], [0.3928, 18.15, 0.0136], [0.3972, 18.1225, 0.0055], [0.4354, 18.1363, 0.0087], [0.4462, 18.1451, 0.0078], [0.4571, 18.1343, 0.0093], [0.4789, 18.1488, 0.0923], [0.4924, 18.165, 0.0069], [0.5104, 18.1419, 0.0066], [0.524, 18.137, 0.0132], [0.5313, 18.1367, 0.013], [0.5444, 18.1933, 0.0143], [0.5493, 18.1568, 0.0146], [0.5574, 18.1429, 0.0073], [0.5604, 18.1558, 0.0078], [0.5705, 18.1212, 0.0071], [0.5734, 18.1381, 0.0113], [0.5763, 18.1456, 0.0258], [0.5889, 18.1349, 0.0043], [0.5936, 18.153, 0.0104], [0.5961, 18.1619, 0.0096], [0.6032, 18.1233, 0.0095], [0.6036, 18.1425, 0.0077], [0.6074, 18.1346, 0.0098], [0.6171, 18.146, 0.0094], [0.6194, 18.138, 0.0122], [0.6195, 18.1375, 0.0175], [0.6199, 18.1432, 0.0081], [0.6214, 18.1359, 0.0126], [0.6304, 18.1374, 0.0106], [0.6323, 18.14, 0.0068], [0.6344, 18.1345, 0.0085], [0.6354, 18.1144, 0.0162], [0.6372, 18.1821, 0.0066], [0.6395, 18.1364, 0.0077], [0.6416, 18.1529, 0.0081], [0.6511, 18.1387, 0.0078], [0.6589, 18.1408, 0.0111], [0.663, 18.1601, 0.0102], [0.6766, 18.1495, 0.0096], [0.6833, 18.1622, 0.0106], [0.6851, 18.1261, 0.0085], [0.686, 18.1527, 0.0088], [0.6888, 18.1473, 0.0098], [0.6894, 18.144, 0.0071], [0.6917, 18.1311, 0.0104], [0.7033, 18.1466, 0.0062], [0.7185, 18.1355, 0.0158], [0.7263, 18.144, 0.0091], [0.7356, 18.1631, 0.0344], [0.7382, 18.1423, 0.0106], [0.7388, 18.1553, 0.0067], [0.745, 18.1227, 0.0031]]
      - label: "Gaia DR4 G primary eclipse (N=11)"
        color: "#dc2626"
        style: points
        points: [[-0.0186, 18.9974, 0.1116], [-0.0144, 18.6647, 0.0676], [-0.0113, 19.2982, 0.1168], [-0.0095, 20.2308, 0.0307], [-0.008, 19.6115, 0.1634], [-0.0055, 20.1897, 0.041], [0.0008, 20.2999, 0.0473], [0.0049, 20.2177, 0.0245], [0.0085, 20.25, 0.0246], [0.0118, 20.0918, 0.0186], [0.0186, 19.9802, 0.1252]]
reproduce:
  command: "python3 findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/analyze.py"
  files:
    - path: findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/analyze.py
      label: Self-contained solver (400k-frequency blind eclipse lock, OOE Lomb-Scargle + Baluev FAP, VSX alias refutations, 11-band SED fit)
    - path: findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/catalog.csv
      label: Exact unrounded Gaia DR4 astrometry, VHS DR6 NIR photometry, orbital solutions, and VSX/X-ray checks for all 4 binaries
    - path: findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/gaia_dr4_epochs.csv
      label: Exact unrounded Gaia DR4 G/BP/RP epoch photometry for all 4 binaries (N = 423 total epochs)
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource and 66-month EpochPhotometry (Phase 2c blind sweep of 6,112 remaining clean non-CV Southern white dwarfs at Dec < -28 deg); ESO VISTA VHS DR6 (safcat.VHS_CAT_V3); ANU SkyMapper DR4; NASA GALEX GUVcat; AllWISE / 2MASS; HEASARC eRASS1/2RXS/Swift 2SXPS."
credit:
  observed_by: "ESA Gaia mission; ANU SkyMapper (1.35m); ESO VISTA (VHS); NASA GALEX; NASA WISE / 2MASS; MPE eROSITA"
  measured_by: "ESA Gaia DPAC; VHS DR6, SkyMapper DR4, GALEX, and AllWISE teams; blind sweep, orbital solutions, and SED analysis by Ryan Haraki (@RyanHaraki)"
  found_by: "Ryan Haraki (@RyanHaraki)"
data:
  survey: "ESA Gaia; ESO VISTA VHS; ANU SkyMapper; GALEX; AllWISE; eROSITA"
  release: "Gaia DR4 (Dec 2026); VHS DR6; SkyMapper DR4; GALEX GUVcat; AllWISE; eRASS1"
  usage_rules: "Public archive data; acknowledge ESA/Gaia/DPAC, ESO/VISTA, SkyMapper/ANU, NASA/GALEX, NASA/WISE, and MPE/eROSITA."
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD CfA TAP (15 arcsec cones, positive control LBQS 1145+0145 / WD 1145+017 returned WD* DB nbref=223 at 0.02 arcsec): 5371240367570089728 returns WD* DA nbref=2 (2019MNRAS.482.4570G, 2024A&A...682A...5V); 5805937374854691968 returns WD* DA nbref=4 (2019MNRAS.482.4570G, 2019MNRAS.488.2892P, 2021MNRAS.508.3877G, 2024A&A...682A...5V); 5356923454870284544 returns 0 SIMBAD hits; 5923092404690189696 returns WD* DA nbref=3 (2019MNRAS.482.4570G, 2022yCat.1358....0G, 2024A&A...682A...5V); zero binary/eclipsing papers across all 4"
    - "AAVSO VSX via VizieR CfA B/vsx/vsx (30 arcsec cones, positive control WD 1145+017 returned OID 410358 Type=E P=0.1875 d at 0.07 arcsec): 0 matches for 5371240367570089728 and 5805937374854691968; 5356923454870284544 has OID 10846879 Type=CV (unperioded, automated import from low-score 0.365 gaiadr3.vari_classifier_result); 5923092404690189696 has OID 6355481 Type=VAR P=0.0352802 d (50.80 min, automated import from gaiadr3.vari_short_timescale f=28.34454 d^-1)"
    - "OpenAlex / arXiv exact-ID literature search: 0 indexed papers for all 4 Gaia IDs"
    - "Gaia DR3 & DR4 TAP variability/NSS tables: 0 rows for all 4 in gaiadr3.vari_eclipsing_binary, gaiadr4.vari_eclipsing_binary, and gaiadr4.nss_two_body_orbit; gaiadr4.gaia_source labels all 4 best_class=ECL without periods"
    - "HEASARC X-ray archives (eRASS1 erass1main, ROSAT rass2rxs, Swift swift2sxps): 0 matches within 72 arcsec for all 4 objects"
    - "Skydex internal dedup across all 893 existing findings: 0 ID or 60 arcsec spatial matches for all 4 objects"
  result: "Gaia DR4 5371240367570089728 (2.55621 hr) and 5805937374854691968 (2.11227 hr) are net-new eclipsing period-gap WD+M-dwarf binaries absent from VSX, Gaia EB/NSS tables, and literature. Gaia DR4 5356923454870284544 (3.78830 hr) refutes an automated unperioded VSX 'CV' classification, and Gaia DR4 5923092404690189696 refutes an automated 50.80 min VSX/Gaia DR3 VAR period alias."
reported_to: "not yet"
---

## Evidence

- **Blind Phase 2c Southern-Hemisphere Gaia DR4 Sweep (`Protocol v2.0.0`, `SHA-256: 2e5d183c94ae72772d4a0eb80f197b6a5606a13d81c2fc5a375541946fcaaa78`):**
  - Extending our Phase 2b Southern blind search (`6,210` clean non-CV WDs) to the remaining `687` HEALPix regions at `Dec < -28°` (`17.0 < G <= 18.8`) swept **`+6,112` additional clean non-CV Southern white dwarfs** (**`12,322` total blind Southern WDs combined**).
  - Pre-registered inverted-light-curve control across the crowded low-Galactic-latitude Phase 2c footprint gave `58/6,112 = 0.95%` (`95% CI [0.72%, 1.23%]`), and `3/4,485 = 0.067%` in the `BP - RP < 0.50` pure-WD subspace. Of `7` automated Phase 2c survivors, `1` crowded Galactic-plane blend (`Gaia DR4 5946214618835603200`, `ipd_frac_multi_peak = 17%`) was rejected, `2` eRASS1 X-ray CVs are packaged separately, and **`4` clean (`RUWE = 1.004–1.073`, `ipd_frac_multi_peak = 0`) eclipsing WD+M-dwarf binaries** are reported here.
- **Lead Object — `Gaia DR4 5371240367570089728` (Unique `2.55621 hr` Period-Gap Lock):**
  1. *Blind 400,000-Frequency Eclipse Alignment (`f = 1.0–25.0 d⁻¹`, `N = 11` eclipses over `1,553.54 d` / `14,586` cycles):* Yields a single unique period **`P_orb = 0.1065087 ± 0.0000002 d` (`2.55621 hr`)** right inside the `2–3 hr` cataclysmic-variable period gap, with Rayleigh coherence `R = 0.99750`, maximum eclipse timing offset **`±2.85 min`**, nearest flat out-of-eclipse epoch **`4.81 min`**, and **`0` conflicting out-of-eclipse epochs**. Even its `P/2` harmonic (`1.27810 hr`) is ruled out by `2` conflicting flat epochs inside `±2.79 min`, and the next highest non-harmonic peak fails with `±20.6 min` scatter and `39` conflicting epochs.
  2. *Resolved Ingress Wall & Flat-Bottomed Totality:* The `4` shallower eclipse epochs (`ΔG = +0.52` to `+1.47 mag`) fall sequentially along the ingress wall (`-2.85` to `-1.23 min`), while all `7` deep total eclipses (`ΔG = +1.84` to `+2.16 mag`, `86.3%` flux lost, `77.8σ`) form a flat bottom (`G = 19.98–20.30`) with strongly redward eclipse colors (`ΔBP = +2.624`, `ΔRP = +1.086`, `Δ(BP-RP) = +1.538`).
  3. *Independent Ground Variability & M-Dwarf Counterpart:* `SkyMapper DR4` (`object_id = 409668085`) independently confirms optical variability (`g_mmvar = 0.105`, `r_mmvar = 0.244`, `i_mmvar = 0.206`), `ESO VISTA VHS DR6` (`VHS J115508.92-482034.2`) detects the bright M-dwarf companion at **`J = 16.293 ± 0.017`, `Ks = 15.580 ± 0.032` (`J - Ks = +0.712`)**, and `HEASARC eRASS1/2RXS/Swift 2SXPS` show **`0` X-ray detections within `72"`**.
- **Companion 1 — `Gaia DR4 5805937374854691968` (Net-New `2.11227 hr` Period-Gap Binary, `0` VSX):**
  - Independent dual-method period lock: blind out-of-eclipse Lomb-Scargle (`N = 99` epochs) peaks at **`P_ooe = 0.0880117 d` (`2.11228 hr`)** with power `= 0.7193` and Baluev **`FAP = 1.80 × 10⁻²¹`**, while integer-cycle alignment of its `4` eclipses (up to **`+2.523 mag`**, **`90.2%` flux lost**, spanning `1,327.3 d` / `15,081` cycles) gives **`P_orb = 0.0880111 ± 0.0000001 d` (`2.11227 hr`)** — agreeing with the blind OOE period to **`0.05 s`** (`max_resid = ±1.10 min`, nearest flat epoch `1.74 min`). Shows a red-dominated reflection wave (`G p2p = 0.049 mag`, `RP p2p = 0.053 mag`, peaking at `φ = 0.490` opposite eclipse), `VHS DR6` `J = 16.818 ± 0.019, Ks = 16.069 ± 0.042 (J-Ks = +0.750)`, `GALEX FUV = 18.846, NUV = 18.821`, and `0` X-ray hits.
- **Companion 2 — `Gaia DR4 5356923454870284544` (`3.78830 hr` PCEB — Refutes Unperioded VSX `"CV"` Label):**
  - Independent dual-method lock to **`< 0.01 s`**: blind OOE Lomb-Scargle (`N = 86`) yields **`P_ooe = 0.1578458 d` (`3.78830 hr`)** with overwhelming power **`= 0.9099`** and Baluev **`FAP = 4.60 × 10⁻³⁸`**, matching the `8`-eclipse lock (`1,974.3 d` / `12,508` cycles, peak `+1.456 mag`, `max_resid = ±7.80 min`, nearest OOE `8.92 min`) at **`P_orb = 0.1578458 ± 0.0000006 d`**. The coherent **`0.226 mag` (`G`) / `0.202 mag` (`RP`)** sinusoidal reflection wave peaking opposite eclipse (`φ = 0.466–0.481`), `8` repeating primary eclipses, and **`0` eRASS1/2RXS/Swift X-ray detections** refute AAVSO VSX's unperioded `"CV"` classification (`OID 10846879`, imported from a low-confidence `0.365` Gaia DR3 classifier score).
- **Companion 3 — `Gaia DR4 5923092404690189696` (Total Eclipsing DA WD+dM — Refutes Spurious `50.80 min` VSX Alias):**
  - Exhibits `3` crisp total eclipses (`ΔG = +2.036, +1.933, +2.004 mag`, `56σ`, `ΔBP = +2.617, ΔRP = +0.887`) on a `229.6 pc` SIMBAD `DA` white dwarf with a bright `VHS DR6` M-dwarf counterpart (`VHS J172037.68-544310.6`, `J = 16.385 ± 0.009, Ks = 15.578 ± 0.020, J-Ks = +0.807`) and `0` X-ray detections. Explicitly testing AAVSO VSX `OID 6355481` (`Type = VAR, P = 0.0352802 d = 50.80 min`, imported from `gaiadr3.vari_short_timescale` `f = 28.34454 d⁻¹`) gives near-zero OOE Lomb-Scargle power (`0.0071`) and scatters the `3` total eclipses across unrelated phases (`0.000, 0.980, 0.214`), refuting that period alias. Because only `3` eclipses occur across `1,020.7 d` with no strong OOE reflection wave (`LS FAP = 0.234`), its true orbital period remains discretely aliased pending `1–2` additional eclipse timings.

## Measured

Complete catalog (`findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/catalog.csv`):

| Role | Gaia DR4 `source_id` | ICRS RA, Dec (deg) | G | BP−RP | ϖ (mas) | d (pc) | N_ep / N_ecl | Peak ΔG | Solved `P_orb` (hr) | NIR (`VHS DR6`) & Prior Catalog Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Lead** | `5371240367570089728` | `178.787035, -48.342796` | 18.146 | +0.628 | `4.159 ± 0.090` | 240.5 | `139 / 11` | `+2.158` (`77.8σ`) | **`2.55621`** | `J=16.293, Ks=15.580`; SIMBAD `DA`; **`0` VSX, `0` X-ray** |
| **Comp 1** | `5805937374854691968` | `251.333061, -72.389687` | 18.277 | +0.414 | `2.958 ± 0.088` | 338.0 | `103 / 4` | `+2.523` (`36.1σ`) | **`2.11227`** | `J=16.818, Ks=16.069`; SIMBAD `DA`; **`0` VSX, `0` X-ray** |
| **Comp 2** | `5356923454870284544` | `152.613209, -52.211175` | 18.643 | +0.887 | `1.926 ± 0.105` | 519.1 | `94 / 8` | `+1.456` (`15.4σ`) | **`3.78830`** | `2MASS J=16.284`; `0` SIMBAD; **refutes VSX unperioded `CV`** |
| **Comp 3** | `5923092404690189696` | `260.156998, -54.719657` | 18.375 | +0.617 | `4.356 ± 0.133` | 229.6 | `87 / 3` | `+2.036` (`56.0σ`) | *aliased* | `J=16.385, Ks=15.578`; SIMBAD `DA`; **refutes VSX `50.8m` alias** |

- **Lead Object (`5371240367570089728`) Exact Ephemeris & 11-Band Archival SED (`MJD_TCB = g_time + 55197.0`):**
  - `P_orb = 0.1065087 ± 0.0000002 d` (`2.55621 hr`), `T_0 = MJD_TCB 56973.738016` (`BJD_TCB 2456974.238016`), `pmRA = -33.274 ± 0.035 mas/yr`, `pmDec = +20.450 ± 0.039 mas/yr`, `RUWE = 1.018`, `ipd_frac_multi_peak = 0`.
  - Archival photometry (AB unless noted): `GALEX FUV = 20.201 ± 0.172`, `NUV = 19.130 ± 0.082`; `SkyMapper DR4 v = 18.848 ± 0.068`, `g = 18.222 ± 0.010`, `r = 18.284 ± 0.014`, `i = 18.058 ± 0.015`, `z = 17.731 ± 0.018` (`E(B-V)_SFD = 0.0921`); `VHS DR6 J = 16.293 ± 0.017 (Vega)`, `Ks = 15.580 ± 0.032 (Vega)`; `AllWISE W1 = 15.136 ± 0.034 (Vega)`, `W2 = 14.855 ± 0.056 (Vega)`.

## Inferred

- **Lead Object (`5371240367570089728`) Two-Blackbody Composite Binary Fit (`d = 240.5 pc`, `E(B-V) = 0.0921`, blackbody approximation without full NLTE atmosphere grids):**
  - **DA White Dwarf Primary:** `T_eff = 14,111 ± 1,602 K`, `R_WD = 0.0121 ± 0.0020 R_sun` (`1.32 R_Earth`), consistent with a standard `~0.55–0.60 M_sun` DA white dwarf (and its weak `0.020 mag` OOE modulation reflects its cooler `14 kK` WD compared to hotter `>25 kK` PCEBs).
  - **M5V Secondary:** `T_eff = 2,998 ± 173 K`, `R_M = 0.175 ± 0.017 R_sun`, matching the in-eclipse pure M-dwarf brightness (`G ≈ 20.25`, `RP ≈ 18.8`) and `VHS J - Ks = +0.712`. Assuming `M_tot ≈ 0.80 M_sun`, Kepler's third law gives orbital separation `a ≈ 0.878 R_sun`.
- **Period-Gap Significance:** Both `5371240367570089728` (`2.556 hr`) and `5805937374854691968` (`2.112 hr`) sit squarely inside the `2–3 hr` cataclysmic-variable orbital period gap, making them valuable detached post-common-envelope binary (PCEB) benchmarks for magnetic-braking disruption and angular-momentum loss models.

## Confidence

- **Orbital Periods & Eclipsing Binary Nature (Computed):** Very high for the three solved systems — `5371240367570089728` (unique 11-eclipse lock across `400,000` frequencies with `0` OOE conflicts), `5805937374854691968` (Baluev `FAP = 1.80 × 10⁻²¹` + `0.05 s` independent eclipse lock), and `5356923454870284544` (Baluev `FAP = 4.60 × 10⁻³⁸` + `< 0.01 s` independent 8-eclipse lock). High for `5923092404690189696`'s eclipsing WD+dM nature (`3` total `+2.04 mag` eclipses + `DA` + `VHS` M-dwarf), with its exact period explicitly left open.
- **Detached PCEB vs. Quiescent Eclipsing CV (Judgment Call):** Detached PCEBs are strongly favored for all four systems by their `0` eRASS1/2RXS/Swift X-ray detections, clean flat/sinusoidal out-of-eclipse light curves, and WD+dM colors, pending confirmatory optical spectroscopy.

## Left out

- **Cutout & Plot Matching:** The left-hand `SkyMapper DR4` optical cutout (chosen because `5371240367570089728` lies outside the DECam Legacy Survey DR10 / DECaPS2 footprints) and the right-hand phase-folded Gaia DR4 light curve both show the lead binary `5371240367570089728` (`N = 139` epochs; zero epochs dropped), while all four binaries are tabulated in `## Measured`, `catalog.csv`, and `gaia_dr4_epochs.csv`.
- **Other Phase 2c Survivors Excluded Here:** Of `7` automated Phase 2c survivors across `6,112` non-CV Southern WDs, `1` crowded Galactic-plane blend (`Gaia DR4 5946214618835603200`, `ipd_frac_multi_peak = 17%`) was rejected, and `2` eRASS1 X-ray-confirmed CVs (`5859908625444588160` and `6056338782906799104`) are packaged separately.

## Open questions

1. **Optical Spectroscopy (e.g., SOAR/Goodman, Magellan/IMACS, VLT/X-shooter):** Confirm `DA + dM` composite spectra, measure dynamical component masses (`K_1, K_2`), and verify detached PCEB status (narrow irradiation `Hα` emission vs. broad accretion-disk lines) — especially for `5356923454870284544` where we refute VSX's `"CV"` label.
2. **High-Cadence Eclipse Timing:** `~1–5 s` cadence photometry across `1–2` primary eclipses of `5371240367570089728`, `5805937374854691968`, and `5356923454870284544` to measure exact contact times (`t_1..t_4`), radii `(R_WD/a, R_M/a)`, and inclinations `i`.
3. **Resolving `5923092404690189696`'s Period Aliases:** Continuous `4–6 hr` Southern optical monitoring to catch `1–2` new eclipses and collapse the discrete multi-cycle alias comb left by its `3` Gaia DR4 eclipses.

## Reproduce

Run from the root of `macrogrants/skydex` (requires Python 3 with `numpy` and `scipy`):

```bash
python3 findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/analyze.py
```

Bundled files:
- `findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/catalog.csv` — exact unrounded Gaia DR4 astrometry, VHS DR6 photometry, solved periods, and catalog audit for all `4` binaries.
- `findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/gaia_dr4_epochs.csv` — exact unrounded Gaia DR4 `G/BP/RP` epoch photometry (`N = 423` total epochs across all `4` binaries).
- `findings/code/gaia-dr4-5371240367570089728-southern-eclipsing-wd-binaries/analyze.py` — reproduces the 400,000-frequency blind eclipse lock, OOE Lomb-Scargle periods & Baluev FAPs, VSX alias refutations, and the 11-band two-blackbody SED fit.

## Corrections

- `2026-12-13`: Initial publication.
