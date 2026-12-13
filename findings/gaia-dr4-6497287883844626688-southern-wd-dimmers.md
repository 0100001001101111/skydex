---
id: gaia-dr4-6497287883844626688-southern-wd-dimmers
name: Gaia DR4 6497287883844626688
batch_count: 3
short_description: "White dwarf that lost 45% of its light in May 2018 (plus 2 Southern dimmers)"
claim: "Lead dual-observatory confirmed episodic achromatic white-dwarf dimmer candidate (Gaia DR4 6497287883844626688 / SMSS J235203.23-545900.3, d = 175.0 pc), which remained rock-flat for 3.6 yr before dimming by +0.44 mag in Gaia DR4 and +0.652 ± 0.022 mag (g, 29σ) / +0.655 ± 0.039 mag (r, 17σ; 45.2% flux loss, Δ(g-r) = -0.003) in SkyMapper DR4 during May 2018 — packaged with two additional vetted Southern-Hemisphere white-dwarf dimmer candidates (Gaia DR4 6570318580033117312 and 6447828827171364224) from a frozen blind Gaia DR4 search of 6,210 non-CV white dwarfs across 4,939.7 sq deg at Dec < -28°."
claim_type: "new discovery"
kind: white-dwarf-dimmer-candidate
moving: false
discoverer: "Ryan Haraki (@RyanHaraki)"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-6497287883844626688-southern-wd-dimmers/cutout.webp"
  cutout_label: 'Legacy Survey DR10 DECam grz · 36"×36" (N up, E left)'
  fov_arcsec: 36
  survey: legacy
  blink_surveys: [legacy, dss2, unwise]
  scale_label: '36" (~6,300 AU at 175 pc)'
coords:
  ra_deg: 358.0135260277558
  dec_deg: -54.98346937394618
  epoch_mjd: 58251.781829
identifiers:
  - "Gaia DR4 6497287883844626688"
  - "Gaia DR3 6497287883844626688"
  - "SMSS J235203.23-545900.3"
  - "GALEX J235203.2-545859"
  - "TIC 2055264865"
  - "Gaia DR4 6570318580033117312"
  - "Gaia DR4 6447828827171364224"
summary_rows:
  - label: May 2018 dip (lead)
    value: "Δg = +0.652 / Δr = +0.655 mag"
    dim: "SkyMapper 29σ/17σ (45.2% flux loss, Δ(g-r) = -0.003); Gaia DR4 +0.442 mag (15.6σ)"
  - label: control stars
    value: "+0.001 to +0.021 mag"
    dim: "8 same-frame SkyMapper ref stars (scatter 0.005–0.016); Gaia FoV1=8, FoV2=6 across PA 21°–168°"
  - label: lead bare WD SED
    value: "T_eff = 12,013 ± 149 K"
    dim: "14-band GALEX–DES–VHS–LS DR10; R = 1.05 R_Earth (0.0054 mag optical RMS); 0 NIR excess"
  - label: X-ray & catalogs
    value: "L_X < 1.8e29 erg/s; 0 VSX"
    dim: "0 eRASS1/2RXS/Swift hits (<72\"); 0 VSX/DR3 vari across all 3 Southern WDs"
  - label: blind sample
    value: "3 vetted / 6,210 non-CV WDs"
    dim: "4,939.7 sq deg (Dec < -28°); 0/4,000 noise null FPs; 1/5,023 blue-WD inv-LC FP; 3/5 dippers recovered"
  - label: batch companions
    value: "6570318580033117312 & 6447828827171364224"
    dim: "Cand C confirmed in SkyMapper (+0.268 mag, 9.6σ; P=4.019 d spot alt); Cand B scan-angle vetted"
viewer_data:
  export_pill: "Gaia DR4 6497287883844626688 (+2) · Dual-observatory Southern WD dimmers · Gaia DR4 + SkyMapper"
  plot:
    mode: timeseries
    x_label: "Year (UTC)"
    y_label: "Dimming Depth Δmag (fainter ↓)"
    invert_y: true
    y_ref: 0.0
    legend_pos: bottom-left
    annotations:
      - x: 2018.3635
        y: 0.69
        text: "May 2018 simultaneous dip (45% flux lost)"
        align: right
      - x: 2019.312
        y: 0.30
        text: "Apr–May 2019 Episode 2 (+0.26 mag)"
        align: right
    series:
      - label: "Gaia DR4 G (space, N=121)"
        color: "#2563eb"
        style: points
        points: [[2014.6781, -0.0061, 0.0108], [2014.6783, -0.0425, 0.021], [2014.6788, -0.0234, 0.0132], [2014.679, -0.0195, 0.0104], [2014.7868, 0.0007, 0.0154], [2015.046, 0.0193, 0.0091], [2015.0465, -0.0126, 0.0092], [2015.1985, 0.0069, 0.0174], [2015.2318, -0.0145, 0.0096], [2015.232, 0.0025, 0.0123], [2015.3419, -0.0036, 0.0141], [2015.5014, -0.0175, 0.0065], [2015.5016, -0.0099, 0.011], [2015.6499, 0.0007, 0.0107], [2015.6505, 0.0056, 0.0065], [2015.6508, -0.0152, 0.023], [2015.6512, -0.0568, 0.0534], [2015.6514, 0.0055, 0.0134], [2015.6918, 0.0034, 0.0087], [2015.6923, -0.0052, 0.0123], [2015.6925, -0.0028, 0.0074], [2015.693, 0.0241, 0.0141], [2015.6932, -0.0202, 0.011], [2015.8184, -0.0064, 0.0102], [2015.9032, 0.0012, 0.0138], [2015.9667, 0.0062, 0.0096], [2015.9669, -0.008, 0.0188], [2016.0801, 0.0054, 0.0084], [2016.0803, 0.0028, 0.0107], [2016.0808, -0.0056, 0.0136], [2016.1027, -0.007, 0.0093], [2016.1029, 0.0125, 0.0173], [2016.2258, 0.0, 0.0123], [2016.226, 0.0103, 0.0082], [2016.2682, -0.0122, 0.0166], [2016.2684, 0.0153, 0.013], [2016.3728, -0.0036, 0.0153], [2016.4638, 0.0115, 0.0095], [2016.464, -0.0119, 0.0072], [2016.5346, 0.0019, 0.008], [2016.535, -0.0063, 0.0089], [2016.6876, -0.0028, 0.0098], [2016.6878, 0.0014, 0.0128], [2016.6883, -0.0124, 0.0103], [2016.6885, -0.0129, 0.0157], [2016.7411, -0.0059, 0.0129], [2016.7413, -0.0196, 0.01], [2016.7417, 0.0058, 0.0074], [2016.8491, 0.0035, 0.0087], [2016.8493, -0.0126, 0.0131], [2016.9401, 0.0019, 0.0086], [2016.9949, 0.0036, 0.0078], [2016.9951, -0.0086, 0.0057], [2017.1128, -0.0107, 0.0107], [2017.1133, -0.0064, 0.0095], [2017.1135, -0.0206, 0.009], [2017.1313, 0.0134, 0.0582], [2017.1317, -0.0165, 0.007], [2017.1319, -0.0159, 0.0133], [2017.2536, 0.0064, 0.0074], [2017.2541, -0.0252, 0.0143], [2017.3054, -0.0073, 0.0102], [2017.3056, -0.0096, 0.0105], [2017.4041, -0.0157, 0.0098], [2017.5074, -0.022, 0.02], [2017.5079, 0.0004, 0.0129], [2017.5081, 0.0014, 0.0156], [2017.5689, 0.0017, 0.0088], [2017.5691, -0.0168, 0.0122], [2017.7222, -0.0072, 0.0135], [2017.7224, -0.0076, 0.011], [2017.7853, -0.0004, 0.0061], [2017.7858, 0.0083, 0.0136], [2017.8795, 0.0131, 0.0114], [2017.8797, -0.0096, 0.0129], [2018.022, 0.0223, 0.0127], [2018.2825, -0.0823, 0.0613], [2018.3434, 0.4417, 0.0196], [2018.4362, 0.1611, 0.0167], [2018.5546, 0.1151, 0.0091], [2018.5548, 0.0838, 0.011], [2018.5553, 0.1918, 0.0093], [2018.5555, 0.1647, 0.0102], [2018.6039, 0.107, 0.0117], [2018.6041, 0.0872, 0.0081], [2018.6046, 0.1048, 0.0132], [2018.6048, 0.0919, 0.0098], [2018.6053, 0.1053, 0.0123], [2018.7551, 0.0419, 0.0091], [2018.7554, 0.0159, 0.0088], [2018.8265, 0.0562, 0.0064], [2018.9091, 0.0151, 0.0121], [2018.9093, 0.0045, 0.0134], [2019.0112, -0.0047, 0.0093], [2019.0117, -0.0315, 0.0105], [2019.0493, 0.0255, 0.0122], [2019.0495, 0.0201, 0.0053], [2019.171, 0.0711, 0.0063], [2019.1712, 0.057, 0.0099], [2019.1716, 0.0385, 0.0177], [2019.1963, 0.0511, 0.012], [2019.1965, 0.0661, 0.0218], [2019.197, 0.0643, 0.0043], [2019.1972, 0.0619, 0.0062], [2019.3118, 0.2547, 0.0142], [2019.312, 0.2626, 0.0182], [2019.3823, 0.1769, 0.0122], [2019.3825, 0.0492, 0.0062], [2019.4685, 0.0396, 0.012], [2019.4687, 0.0094, 0.0075], [2019.5538, 0.0237, 0.0082], [2019.5543, 0.0212, 0.011], [2019.6826, 0.0152, 0.0094], [2019.6828, 0.0282, 0.0119], [2019.7089, 0.0248, 0.0099], [2019.7093, 0.0316, 0.0126], [2019.7095, 0.0363, 0.0186], [2019.8239, 0.0263, 0.0117], [2019.8925, 0.0768, 0.0347], [2019.9734, -0.0055, 0.0113], [2019.9736, 0.0123, 0.0081]]
      - label: "SkyMapper DR4 g (Australia, N=17)"
        color: "#16a34a"
        style: points
        points: [[2016.7613, -0.0027, 0.0173], [2016.8514, -0.0187, 0.0146], [2016.8514, 0.0083, 0.0179], [2016.8596, -0.0387, 0.0305], [2016.8596, 0.0519, 0.0263], [2016.9011, -0.0474, 0.0164], [2016.9064, 0.0, 0.0161], [2017.5718, 0.0058, 0.0101], [2017.602, 0.0175, 0.0703], [2017.6645, -0.014, 0.0247], [2017.6921, 0.0436, 0.0236], [2017.7084, -0.024, 0.025], [2017.711, 0.0049, 0.0104], [2018.3389, 0.3362, 0.0304], [2018.3389, 0.4315, 0.0496], [2018.3635, 0.6521, 0.0223], [2018.3798, 0.6182, 0.0361]]
      - label: "SkyMapper DR4 r (Australia, N=16)"
        color: "#dc2626"
        style: points
        points: [[2016.8514, 0.0082, 0.0172], [2016.8596, 0.0, 0.0296], [2016.8596, 0.0355, 0.0199], [2016.9011, 0.0221, 0.0155], [2016.9064, -0.0207, 0.0162], [2017.5718, -0.0162, 0.0273], [2017.6453, -0.0338, 0.0222], [2017.6454, 0.029, 0.0101], [2017.6645, 0.0393, 0.0281], [2017.692, -0.0168, 0.0146], [2017.711, -0.0211, 0.018], [2018.3389, 0.4388, 0.0472], [2018.3635, 0.6555, 0.0386], [2018.3689, 0.624, 0.0507], [2018.3798, 0.5411, 0.0407], [2019.8247, 0.0306, 0.024]]
reproduce:
  command: "python3 findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/analyze.py"
  files:
    - path: findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/analyze.py
      label: Self-contained verification script (catalog summary, Gaia+SkyMapper dip confirmation, scan-angle/FoV audit, hour-scale jumps, SED fit)
    - path: findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/catalog.csv
      label: Complete 3-object vetted Southern WD dimmer catalog with exact Gaia DR4 astrometry, SkyMapper stats, X-ray limits, and grades
    - path: findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/lead_lightcurve.csv
      label: Combined Gaia DR4 G/BP/RP (N=121) and SkyMapper DR4 g/r (N=33) light curve + scan angles for lead object 6497287883844626688
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource, 66-month EpochPhotometry, and commanded_scan_law (6,210 strictly blind clean non-CV WDs across 96 disjoint HEALPix regions at Dec < -28°); SkyMapper DR4 master & individual-epoch tables; DES DR2; Legacy Survey DR10; DECam NSC DR2; VISTA VHS DR6; GALEX GUVcat; HEASARC eRASS1/2RXS/Swift 2SXPS."
credit:
  observed_by: "ESA Gaia mission; ANU SkyMapper (1.35m); NOIRLab CTIO Blanco/DECam (DES, Legacy Surveys, NSC); ESO VISTA (VHS); NASA GALEX; MPE eROSITA"
  measured_by: "ESA Gaia DPAC; SkyMapper DR4, DES DR2, Legacy Surveys DR10, VHS DR6, and GALEX teams; blind search & multi-observatory verification by Ryan Haraki (@RyanHaraki)"
  found_by: "Ryan Haraki (@RyanHaraki)"
data:
  survey: "ESA Gaia; SkyMapper; DES / DECam Legacy Surveys / NSC; VISTA VHS; GALEX; eROSITA"
  release: "Gaia DR4 (Dec 2026); SkyMapper DR4; DES DR2; Legacy Survey DR10; NSC DR2; VHS DR6; GALEX GUVcat; eRASS1"
  usage_rules: "Public archive data; acknowledge ESA/Gaia/DPAC, SkyMapper/ANU, NOIRLab/DECam/DES/Legacy Surveys, ESO/VISTA, NASA/GALEX, and MPE/eROSITA."
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD CfA TAP (15 arcsec cones, positive control LBQS 1145+0145 / WD 1145+017 returned WD* nbref=223 at 0.02 arcsec): all 3 objects return plain WD* entries only (GALEX J235203.2-545859, GALEX J221737.8-403231, GALEX J195812.5-572700; each nbref=5 strictly in Gaia/GALEX WD catalog papers 2018MNRAS.480.4505J, 2019MNRAS.482.4570G, 2021MNRAS.508.3877G, 2023A&A...677A.159T, 2024A&A...682A...5V; zero variability or binary papers)"
    - "AAVSO VSX via VizieR CfA B/vsx/vsx (v2026-10-18, 30 arcsec cones, positive control WD 1145+017 returned E P=0.1875 d at 0.06 arcsec): 0 matches for all 3 objects (6497287883844626688, 6570318580033117312, 6447828827171364224)"
    - "Gaia DR3 & DR4 TAP variability/NSS tables: 0 rows for all 3 in gaiadr3.vari_classifier_result, gaiadr3.vari_eclipsing_binary, gaiadr3.vari_short_timescale, gaiadr4.vari_eclipsing_binary, and gaiadr4.nss_two_body_orbit; gaiadr4.vari_classifier_result assigns WD (score=0.632) to 6497287883844626688, WD (0.800) to 6570318580033117312, and ECL (0.987) + vari_short_timescale (12.004 d^-1 scan alias) to 6447828827171364224 (all used_in_training=False)"
    - "HEASARC X-ray archives (eRASS1, 2RXS, Swift 2SXPS): 0 matches within 72 arcsec for all 3 objects"
    - "Skydex internal dedup across all 786 existing findings: 0 ID or 60 arcsec spatial matches for all 3 objects"
  result: "None of the three white dwarfs is catalogued in AAVSO VSX, Gaia DR3 variability tables, or variability literature. All three are net-new Southern-Hemisphere variable/dimming white-dwarf discoveries from Gaia DR4, with two (6497287883844626688 and 6570318580033117312) independently confirmed by SkyMapper DR4."
reported_to: "not yet"
---

## Evidence

- **Preregistered Zero-Leakage Blind Search (`Protocol v2.0.0`, `SHA-256: 2e5d183c94ae72772d4a0eb80f197b6a5606a13d81c2fc5a375541946fcaaa78`):**
  - Frozen before accessing any `G > 17.0` source, extending our calibrated `v1.2.1` bright-shell null search (`0/682` non-CV WDs at `G <= 17.0`, `0/682` inverted-LC FPs `[0.00%, 0.54%]`) to `17.0 < G <= 18.8`, `Dec < -28°` (outside ZTF's footprint) across `102` strictly prefix-disjoint HEALPix regions (`6,079.3 sq deg`):
    - *Calibration Tier (`6` regions, `1,139.5 sq deg`, `1,302` clean non-CV WDs):* Blindly recovered the known `4.02 hr` eclipsing WD+dM binary `GFCAT J223049.4-331941.0` and supplied `N_cal = 200` disjoint hosts for depth-scaled injection-recovery (`70.5%–93.0%` completeness for `Δm >= 0.35 mag`, duty cycle `f >= 0.10`).
    - *Strictly Blind Discovery Tier (`96` regions, `4,939.7 sq deg`, `7,140` synced → `6,240` clean → `6,210` clean non-CV WDs):* Yielded `12` raw triggers → `8` automated multi-band survivors (`1` known DR4 training-set ECL benchmark, `1` known CV, `1` likely magnetic CV/polar, `1` visually rejected `BP/RP` blend escape, `1` solved eclipsing WD+M4.5V binary published separately as `gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf`, and the **`3` vetted Southern WD dimmer candidates** catalogued here).
  - **Benchmarks & False-Positive Controls:** Recovered **`3/5`** known Northern/equatorial WD debris dippers (`WD 1145+017`, `ZTF J0139+5245`, `SBSS 1232+563`; honestly missing shallow `~5%` `WD 1054-226` and sparsely sampled `ZTF J0328-1219`). Empirical Gaia DR4 error renormalisation across `4,815` blind `NON_VARIABLE` WDs gives median `MAD / σ_formal = 1.141` (`p95 <= 1.365` even at `G = 18.5–18.8`), validating frozen `error_renorm_factor = 1.35`. Synthetic `20×` symmetric flux-noise null control on `200` faint-shell hosts yielded **`0/4,000`** FPs (`95% CI [0.000%, 0.092%]`). Pre-registered inverted-light-curve control on all `6,210` blind non-CV WDs gave `26/6,210` (`0.42%`, `75%` concentrated at the red crowded edge `BP-RP in [0.86, 1.20]`), and **`1/5,023` (`0.020%`, `95% CI [0.00%, 0.11%]`)** in the `BP-RP < 0.50` pure-WD subspace where all three dimmers lie (note: inverted-LC and symmetric-noise controls bound symmetric/upward noise, not downward-only systematics, which are audited individually per object below).
- **Lead Object (`Gaia DR4 6497287883844626688`, Grade A−) — Independent Dual-Observatory Confirmation:**
  1. *Simultaneous Ground-Based Detection (SkyMapper DR4, 1.35m, Australia; `object_id = 489698094`):* Rock-flat across `77` Gaia epochs (`2014–Apr 2018`, `max ΔG = +0.0241 mag`, `MAD = 0.0119 mag`), `24` clean pre-2018 SkyMapper `g/r` epochs (`g = 18.466, r = 18.552`), and `134` DECam NSC DR2 exposures (`g_rms = 0.015`). Then in **May 2018**, SkyMapper caught the star dimming on `2018-05-04` (`Δg = +0.336/+0.432`, `Δr = +0.439`) — **1.64 days before Gaia DR4's `+0.4417 ± 0.0196 mag` (`15.6σ`) dip on `2018-05-06`** — peaking on **`2018-05-13` (`MJD 58251.78`) at `Δg = +0.652 ± 0.022 mag` (`29.2σ`) and `Δr = +0.655 ± 0.039 mag` (`17.0σ`)** (`45.2%` flux drop, perfectly **achromatic `Δ(g-r) = -0.003 mag`**), remaining dimmed on `2018-05-15` and `2018-05-19` (`Δg = +0.618, Δr = +0.541`), and returning to baseline in `2019–2021` after a second Gaia episode in `Apr–May 2019` (`+0.263 mag`).
  2. *Same-Frame SkyMapper Control Stars:* On the exact 8 May 2018 SkyMapper CCD frames where Candidate A dropped by `0.34–0.66 mag`, `8` field reference stars (`g = 16.7–18.3` within `5'`) stayed steady at **`+0.001` to `+0.021 mag`** (`scatter = 0.005–0.016 mag`), ruling out clouds, zero-point shifts, or detector systematics.
  3. *Exact Gaia Scan-Angle & Dual-FoV Audit (`gaiadr4.commanded_scan_law`):* The `14` dimmed epochs (`ΔG > 0.08 mag`) span all scan angles (`PA mod 180° = 21.3°–167.5°`), appear identically in both Gaia telescopes (**`FoV 1 = 8`, `FoV 2 = 6`**), and have `bp_n_contaminated_transits = 0`, `rp_n_contaminated_transits = 0`. A `4,000,000`-frequency BLS search over `P = 0.02–30.0 d` finds zero coherent eclipsing periods.
  4. *Hour-Scale Sub-Structure & Clustering:* Episode 1 exhibits a `+0.108 mag` (`7.5σ`) deepening in `4.23 hr` (`MJD 58321.64 → 58321.82`), and Episode 2 exhibits a `-0.128 mag` (`9.3σ`) recovery jump in **`1.78 hr`** (`MJD 58623.89 → 58623.97`). Temporal clustering of the `7` deep Gaia dips within `379.5 d` gives exact epoch scan `p = 7.17 × 10⁻⁴` (conservative visit-clustered `k = 5` visits: `p ≈ 0.0088`).
  5. *Optical Isolation & Solved CatWISE Blend:* DECam `Legacy Survey DR10` imaging confirms an isolated blue point source (`RUWE = 0.967`, `ipd_frac_multi_peak = 0`). The `2.63"` CatWISE offset is resolved by Tractor DR10.1 as a faint red background galaxy `5.06"` NNW (`g = 24.56, W1_AB = 20.03`), while Candidate A's deblended `W1_AB = 20.97, W2_AB = 22.30` matches the bare WD photosphere.
- **Batch Companion 2 — `Gaia DR4 6570318580033117312` (`SMSS J221737.84-403231.5`, Grade B):** Independently confirmed by SkyMapper DR4 on `2018-10-15` with a clean **`Δi = +0.268 ± 0.028 mag` (`9.6σ`, `flags = 0`)** dip while `5` same-frame control stars stayed flat at `-0.005 ± 0.022 mag`, plus elevated scatter in DECam `NSC DR2` (`25` exposures, `r_rms = 0.059`). Gaia's `8` dips (`+0.18` to `+0.28 mag`, `1,503 d` span) split cleanly across `FoV 1 = 5, FoV 2 = 7` and multiple scan angles (`15°, 103°, 132°`). Because Lomb-Scargle reveals periodicity at **`P = 4.019 d` (`FAP = 6.8 × 10⁻⁵`)**, a **rotating dark-spotted magnetic white dwarf** is an explicit leading alternative to persistent shallow debris.
- **Batch Companion 3 — `Gaia DR4 6447828827171364224` (`TIC 1922993033`, Grade B−):** Flat for `46` Gaia epochs (`3.8 yr`) before `6` aperiodic (`LS FAP = 0.41–0.81`) chromatic dips (`+0.154` to `+0.519 mag`, `z = 32.6`) over `103.8 d` (`Aug–Nov 2018`, exact scan `p = 1.62 × 10⁻⁴`, visit-clustered `p ≈ 0.0053`), followed by `30` flat epochs. Passed our scan-angle kill test against its `5.20"` `G = 14.90` neighbor (`PA_mod180 = 21.6°`): all `6` dips occur `42°–86°` away (`PA = 115°–160°`, `FoV 1 = 3, FoV 2 = 3`), with `7–10` flat pre-2018 epochs at matching annual DOYs. Remains Gaia-only (`Grade B−`) because the `5.20"` neighbor blends in SkyMapper PSF photometry.

## Measured

Complete catalog (`findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/catalog.csv`):

| Candidate | Gaia DR4 `source_id` | ICRS RA, Dec (deg) | G | BP−RP | ϖ (mas) | d (pc) | N_ep / N_dip | Peak ΔG (Gaia) | Ground Confirmation & X-Ray Limit | Grade |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| **A (Lead)** | `6497287883844626688` | `358.013526, -54.983469` | 18.516 | +0.110 | `5.713 ± 0.088` | 175.0 | `121 / 7` | `+0.442` (`15.6σ`) | **SkyMapper DR4** simultaneous May 2018 `Δg=+0.652` (`29σ`), `Δr=+0.655` (`17σ`); `eRASS1=0` (`L_X < 1.8e29 erg/s`) | **A−** |
| **C** | `6570318580033117312` | `334.407704, -40.542174` | 18.695 | +0.109 | `5.096 ± 0.134` | 196.2 | `84 / 8` | `+0.278` (`6.8σ`) | **SkyMapper DR4** `2018-10-15` `Δi=+0.268` (`9.6σ`) + NSC `r_rms=0.059`; `eRASS1=0` | **B** |
| **B** | `6447828827171364224` | `299.552531, -57.450057` | 17.727 | +0.180 | `8.429 ± 0.070` | 118.6 | `90 / 6` | `+0.519` (`32.6σ`) | Scan-angle vetted (`42°–86°` from `5.20"` neighbor; `FoV1=3, FoV2=3`); Gaia-only LC; `eRASS1=0` | **B−** |

- **Lead Object (`6497287883844626688`) Multi-Band SED (AB unless noted, `E(B-V) = 0.0091`):** `GALEX FUV = 21.050 ± 0.213`, `NUV = 20.138 ± 0.071`; `SkyMapper u = 18.574 ± 0.027`, `v = 18.617 ± 0.049`; `DES DR2 g = 18.447`, `r = 18.607`, `i = 18.811`, `z = 19.002`, `Y = 19.131`; `VISTA VHS J = 18.587 ± 0.059 (Vega)`, `H = 18.672 ± 0.122`, `Ks = 18.423 ± 0.188`; deblended `LS DR10 W1 = 20.970`, `W2 = 22.303`.

## Inferred

- **Lead Object Physical Parameters (blackbody fit to dereddened DES `grizY` + VHS `JHKs` at `d = 175.03 pc`, `E(B-V) = 0.0091`):** `T_eff = 12,013 ± 149 K`, `R_WD = 0.00962 ± 0.00013 R_sun` (`1.05 R_Earth`, implying `M_WD ≈ 0.80 M_sun` from standard carbon-oxygen WD mass-radius relations), optical `grizY` RMS `= 0.0054 mag`, zero NIR excess (excluding an M-dwarf or early-L companion), and strong UV turn-down (`NUV - g = +1.69`, disfavoring a hot bright CV accretion disk).
- **Leading Astrophysical Interpretations (Unconfirmed Pending Spectroscopy):**
  - **Candidate A (`6497287883844626688`):** Newly triggered episodic achromatic (`45%` peak) transiting planetary-debris / large-grain dust obscuration around a `~12,000 K` bare white dwarf (analogous to `ZTF J0139+5245` / `WD 1145+017` / `SBSS 1232+563`), with hour-scale clumpy sub-structure.
  - **Candidate C (`6570318580033117312`):** High-amplitude (`0.28 mag`) rotating dark-spotted magnetic white dwarf (`P ≈ 4.019 d`) or persistent shallow debris dimmer.
  - **Candidate B (`6447828827171364224`):** Episodic `104 d` chromatic (`Δ(BP-RP) = +0.131`, deepest dips `+0.34` to `+0.45`) WD dimmer candidate (`118.6 pc`, mapped to the same Gaia XP spectral neuron `2025071700050020` as `ZTF J0139+5245` and `ZTF J0328-1219`).

## Confidence

- **Astrophysical Reality of Variability:** Confirmed independently by two observatories (ESA Gaia + ANU SkyMapper, plus DECam NSC DR2 for Cand C) for **Candidate A (`Grade A−`)** and **Candidate C (`Grade B`)**; vetted against scan-angle/FoV systematics but still single-instrument (Gaia-only) for **Candidate B (`Grade B−`)**.
- **Physical Origin (Disrupted Planetesimals vs. Alternatives — Judgment Call):** **Not yet confirmed** as transiting planetary debris on any of the three stars; requires ground-based optical spectroscopy.

## Left out

- **Cutout & Graph Matching:** Only the lead object (`Gaia DR4 6497287883844626688`) is shown in the left-hand DECam cutout and the right-hand multi-observatory light curve, while all 3 vetted Southern WD dimmers are tabulated in `## Measured` and `catalog.csv`.
- **SkyMapper DR4 Quality Filtering (Lead Object):** Out of `55` raw SkyMapper DR4 epochs across `u, v, g, r, i, z`, the plot displays the `33` clean (`flags = 0`, `imaflags = 0`) `g` (`N = 17`) and `r` (`N = 16`) epochs (dropping `2` flagged `g/r` frames from 2014/2017 with `flags = 16, 24, 512`, `2` `imaflags = 32/64` frames, and `u, v, i, z` bands that lack May 2018 dip coverage).
- **Other Blind Survivors Excluded from This Batch:** From the `8` automated blind survivors of `6,210` non-CV WDs, `5` are excluded here: `5398325771365454336` (published separately as a solved `4.43 hr` eclipsing WD+M4.5V binary), `6579868495651776000` (known DR4 training-set ECL benchmark), `5463274408550748160` (known Gaia CV), `4975912164391041280` (`4.5 mag` magnetic CV/polar candidate), and `5450516946933119232` (rejected `BP/RP` blend escape).

## Open questions

1. **Optical Spectroscopy (`3700–7000 Å`, e.g., VLT/FORS2, Magellan/IMACS, Gemini-S/GMOS, SOAR/Goodman):** Mandatory to confirm atmospheric type (`DA/DB`), detect **Ca II H&K / Mg II / Fe II metal pollution** (smoking gun for active planetary debris accretion), test for **Zeeman-split magnetic lines** (critical for Candidate C's `4.019 d` period), and strictly rule out an ultra-faint X-ray-quiet low-accretion-rate polar (LARP) or rare VY Scl low state (via `Hα` emission or cyclotron humps).
2. **Current-Epoch Photometric Snapshot & High-Resolution Follow-Up:** A 5-minute Southern `g/r` snapshot will reveal whether Candidate A is currently quiescent (`g ≈ 18.45`) or active again; high-angular-resolution imaging (`< 1"` seeing) is needed for Candidate B to fully separate it from its `5.20"` `G = 14.90` neighbor and verify the origin of `ipd_frac_high_gof = 5`.
3. **Gaia DPAC Per-CCD Telemetry Audit:** Per-CCD `AF1–AF9` transit inspection and explanation of `5–6` unflagged bright `BP/RP` prism spikes (`16.3–17.3 mag`) on Candidate A (plausibly from the `G = 13.43` star `21.0"` away or other-FoV crossings).

## Reproduce

Run from the root of `macrogrants/skydex` (requires Python 3 with `numpy` and `scipy`):

```bash
python3 findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/analyze.py
```

Bundled files:
- `findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/catalog.csv` — all 3 vetted Southern WD dimmers with exact unrounded Gaia DR4 astrometry, dip stats, SkyMapper confirmation, X-ray limits, and grades.
- `findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/lead_lightcurve.csv` — exact Gaia DR4 (`N = 121`, including scan PA & FoV) and SkyMapper DR4 (`N = 33`, `g` & `r`) epochs for lead object `6497287883844626688`.
- `findings/code/gaia-dr4-6497287883844626688-southern-wd-dimmers/analyze.py` — reproduces all quoted lead-object dip depths, scan-angle/FoV counts, hour-scale sub-structure jumps, and bare-WD blackbody SED parameters.

## Corrections

- `2026-12-13`: Initial publication.
