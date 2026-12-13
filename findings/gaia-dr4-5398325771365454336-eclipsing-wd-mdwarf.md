---
id: gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf
name: Gaia DR4 5398325771365454336
short_description: "Hot white dwarf eclipsed 85% every 4.43 hours by a scorched red dwarf"
claim: "Solved detached eclipsing post-common-envelope white-dwarf + M4.5V binary candidate (Gaia DR4 5398325771365454336 / SMSS J113515.21-354140.0, d = 362.1 pc) with orbital period P_orb = 0.1844975 ± 0.0000005 d (4.42794 hr, integer-cycle eclipse lock agreeing within 0.045 s with the blind out-of-eclipse Lomb-Scargle reflection wave at power = 0.8298, Baluev FAP = 1.5e-37), showing +2.07 mag total primary eclipses and a chromatic day-side irradiation wave 1.9x stronger in Gaia RP than G peaking at phase 0.508 — superseding the spurious 0.017782 d Gaia DR3 short-timescale / VSX VAR alias."
claim_type: "new orbital period and physical classification (superseding spurious 0.017782 d Gaia DR3/VSX VAR alias; Gaia DR4 classifier labels ECL with no period)"
kind: eclipsing-binary
moving: false
discoverer: "Ryan Haraki (@RyanHaraki)"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf/cutout.webp"
  cutout_label: 'Legacy Survey DR10 DECam grz · 36"×36" (N up, E left)'
  fov_arcsec: 36
  survey: legacy
  blink_surveys: [legacy, dss2, unwise]
  scale_label: '36" (~13,000 AU at 362 pc)'
coords:
  ra_deg: 173.8133271856385
  dec_deg: -35.69444049100653
  epoch_mjd: 57144.520892
identifiers:
  - "Gaia DR4 5398325771365454336"
  - "Gaia DR3 5398325771365454336"
  - "SMSS J113515.21-354140.0"
  - "TIC 57649982"
summary_rows:
  - label: orbital period
    value: "4.42794 hr (0.1844975 d)"
    dim: "± 0.0000005 d · eclipse lock & OOE LS (FAP = 1.5e-37) agree to 0.045 s"
  - label: primary eclipse
    value: "+2.07 mag (85% flux lost)"
    dim: "3 total (+1.87, +2.07, +2.02 mag) + 1 ingress (+0.77 mag); T0 = MJD_TCB 57144.52089"
  - label: reflection wave
    value: "0.073 mag (G) / 0.139 mag (RP)"
    dim: "1.91x stronger in red RP; peaks at φ = 0.508 (opposite eclipse)"
  - label: components (SED)
    value: "33.8 kK WD + 3.13 kK M4.5V"
    dim: "12-band GALEX–SkyMapper–LS DR10–VHS fit at d = 362.1 ± 11.9 pc (a ≈ 1.27 R_sun)"
  - label: ground & X-ray
    value: "NSC + SMSS var; 0 X-ray"
    dim: "DECam NSC i_rms = 0.307, SMSS i_mmvar = 0.534; 0 eRASS1/2RXS/Swift hits"
  - label: prior catalogs
    value: "Refutes VSX 0.017782 d alias"
    dim: "VSX OID 4751656 (Gaia DR3 short-timescale VAR import) gives LS power 0.024 & unaligned eclipses"
viewer_data:
  export_pill: "Gaia DR4 5398325771365454336 · 4.42794 hr eclipsing hot WD + M4.5V binary · Gaia DR4"
  plot:
    mode: phase
    x_label: "Orbital Phase φ (P = 4.42794 hr, T0 = MJD_TCB 57144.52089)"
    y_label: "Gaia G (mag)"
    invert_y: true
    x_min: -0.25
    x_max: 0.75
    legend_pos: bottom-right
    annotations:
      - x: 0.0
        y: 20.28
        text: "Total WD eclipse (+2.07 mag)"
        align: left
      - x: 0.508
        y: 18.02
        text: "Irradiated M4.5V day-side (φ = 0.508)"
        align: center
    series:
      - label: "Gaia DR4 G out-of-eclipse (N=114)"
        color: "#2563eb"
        style: points
        points: [[-0.2373, 18.1622, 0.0062], [-0.2238, 18.1516, 0.0109], [-0.2152, 18.1268, 0.0037], [-0.2096, 18.1818, 0.044], [-0.1928, 18.1464, 0.0127], [-0.17, 18.1783, 0.007], [-0.167, 18.1535, 0.0065], [-0.1644, 18.1492, 0.0076], [-0.1418, 18.1735, 0.0103], [-0.1414, 18.1681, 0.0109], [-0.1385, 18.1395, 0.0087], [-0.1171, 18.1623, 0.0091], [-0.1111, 18.1481, 0.0061], [-0.1108, 18.159, 0.0107], [-0.0965, 18.1601, 0.0109], [-0.0934, 18.1814, 0.0054], [-0.0801, 18.1697, 0.0147], [-0.0737, 18.1701, 0.0069], [-0.0656, 18.1837, 0.0103], [-0.0567, 18.1607, 0.0063], [-0.0503, 18.1704, 0.0086], [-0.046, 18.1896, 0.0272], [-0.0433, 18.1688, 0.0053], [-0.0364, 18.1604, 0.0134], [-0.0337, 18.1866, 0.0134], [-0.0307, 18.1849, 0.0067], [-0.0284, 18.1547, 0.0102], [-0.0213, 18.1694, 0.0083], [-0.0196, 18.2279, 0.0326], [0.0255, 18.2429, 0.0286], [0.0395, 18.1587, 0.0056], [0.0497, 18.1726, 0.0138], [0.0732, 18.1775, 0.0084], [0.0755, 18.1576, 0.0105], [0.0812, 18.1701, 0.0093], [0.0949, 18.1463, 0.0081], [0.0997, 18.151, 0.0084], [0.109, 18.1672, 0.0084], [0.1093, 18.156, 0.013], [0.1185, 18.1978, 0.0109], [0.1227, 18.1612, 0.0081], [0.1236, 18.1489, 0.0086], [0.1257, 18.1643, 0.0082], [0.1298, 18.1614, 0.0071], [0.135, 18.1694, 0.0073], [0.1408, 18.17, 0.0076], [0.1448, 18.1603, 0.0057], [0.1463, 18.1525, 0.0105], [0.1464, 18.1504, 0.0122], [0.1743, 18.0295, 0.2094], [0.1861, 18.1682, 0.0091], [0.1917, 18.1451, 0.0085], [0.1992, 18.1466, 0.0091], [0.2067, 18.1378, 0.0083], [0.2142, 18.1323, 0.0069], [0.2283, 18.1551, 0.0079], [0.2328, 18.1324, 0.0083], [0.2436, 18.1486, 0.0026], [0.245, 18.1374, 0.0108], [0.2595, 18.1438, 0.0126], [0.2597, 18.1248, 0.0109], [0.2823, 18.1344, 0.005], [0.2902, 18.158, 0.0114], [0.307, 18.1269, 0.0074], [0.3253, 18.1213, 0.0053], [0.3273, 18.1082, 0.0116], [0.3377, 18.0189, 0.0444], [0.3578, 18.1352, 0.0114], [0.3647, 18.1034, 0.0081], [0.3704, 18.1072, 0.0079], [0.3719, 18.1319, 0.0109], [0.4061, 18.1056, 0.0121], [0.4245, 18.0908, 0.0075], [0.4291, 18.102, 0.0077], [0.4318, 18.1097, 0.0057], [0.4344, 18.1044, 0.0023], [0.4743, 18.1168, 0.0105], [0.4796, 18.0799, 0.0052], [0.4817, 18.0938, 0.0049], [0.4824, 18.0904, 0.0043], [0.488, 18.086, 0.0083], [0.4967, 18.1056, 0.0226], [0.5022, 18.1063, 0.0067], [0.5105, 18.0837, 0.0063], [0.5156, 18.1092, 0.0066], [0.5189, 18.0923, 0.0156], [0.5239, 18.1065, 0.0077], [0.5271, 18.0855, 0.0103], [0.531, 18.0982, 0.0074], [0.5332, 18.1284, 0.0095], [0.5362, 18.0899, 0.0145], [0.5419, 18.1111, 0.0148], [0.5467, 18.0895, 0.0119], [0.5476, 18.0912, 0.0095], [0.5486, 18.1018, 0.0094], [0.5702, 18.1092, 0.0067], [0.5756, 18.0895, 0.0089], [0.5875, 18.1018, 0.0053], [0.592, 18.1057, 0.009], [0.6009, 18.1294, 0.0048], [0.6155, 18.0992, 0.0113], [0.6294, 18.1129, 0.004], [0.646, 18.1378, 0.0067], [0.6602, 18.1347, 0.0104], [0.6835, 18.1112, 0.0073], [0.6862, 18.1157, 0.0062], [0.6938, 18.1148, 0.0118], [0.7078, 18.1546, 0.0118], [0.7081, 18.1271, 0.0088], [0.7137, 18.1316, 0.0085], [0.7264, 18.0997, 0.0078], [0.7277, 18.1364, 0.0114], [0.7315, 18.1254, 0.0078], [0.7387, 18.1274, 0.0122]]
      - label: "Gaia DR4 G primary eclipse (N=4)"
        color: "#dc2626"
        style: points
        points: [[-0.0153, 18.9043, 0.137], [-0.0114, 20.204, 0.0428], [0.002, 20.0037, 0.0464], [0.0114, 20.1484, 0.0281]]
reproduce:
  command: "python3 findings/code/gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf/analyze.py"
  files:
    - path: findings/code/gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf/analyze.py
      label: Self-contained orbital period solver (eclipse alignment + OOE Lomb-Scargle + VSX alias test + 12-band SED)
    - path: findings/code/gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf/gaia_dr4_epochs.csv
      label: Exact Gaia DR4 G/BP/RP epoch photometry table (N = 118 epochs)
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource and 66-month EpochPhotometry (source_id = 5398325771365454336); public archival photometry from GALEX GUVcat, SkyMapper DR4 (object_id = 86747095), Legacy Survey DR10 / DECam NSC DR2, VISTA VHS DR6, and HEASARC eRASS1/2RXS/Swift 2SXPS."
credit:
  observed_by: "ESA Gaia mission; ANU SkyMapper (1.35m); NOIRLab CTIO Blanco/DECam (Legacy Surveys & NSC); ESO VISTA (VHS); NASA GALEX; MPE eROSITA"
  measured_by: "ESA Gaia DPAC; SkyMapper DR4, Legacy Surveys DR10, VHS DR6, and GALEX teams; orbital & SED analysis by Ryan Haraki (@RyanHaraki)"
  found_by: "Ryan Haraki (@RyanHaraki)"
data:
  survey: "ESA Gaia; SkyMapper; DECam Legacy Surveys / NSC; VISTA VHS; GALEX; eROSITA"
  release: "Gaia DR4 (Dec 2026); SkyMapper DR4; Legacy Survey DR10; NSC DR2; VHS DR6; GALEX GUVcat; eRASS1"
  usage_rules: "Public archive data; acknowledge ESA/Gaia/DPAC, SkyMapper/ANU, NOIRLab/DECam/Legacy Surveys, ESO/VISTA, NASA/GALEX, and MPE/eROSITA."
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD CfA TAP (15 arcsec cone, positive control LBQS 1145+0145 / WD 1145+017 returned WD* nbref=223 at 0.02 arcsec): 1 row Gaia DR3 5398325771365454336 (otype=WD*, nbref=3: 2019MNRAS.482.4570G, 2022yCat.1358....0G Gaia DR3 Part 4 Variability, 2024A&A...682A...5V; zero binary/eclipsing papers)"
    - "AAVSO VSX via VizieR CfA B/vsx/vsx (v2026-10-18) & live vsx.aavso.org API (30 arcsec cone, positive control WD 1145+017 returned E P=0.1875 d at 0.06 arcsec): 1 row Gaia DR3 5398325771365454336 (OID 4751656, Type=VAR, Max=18.00 G, Min=20.01 G, Period=0.017782 d, Discoverer=Gaia collaboration) — automated import from gaiadr3.vari_short_timescale (frequency=56.23674 d^-1)"
    - "Gaia DR3 & DR4 TAP variability/NSS tables: 0 rows in gaiadr3.vari_classifier_result, gaiadr3.vari_eclipsing_binary, gaiadr4.vari_eclipsing_binary, and gaiadr4.nss_two_body_orbit; 1 row in gaiadr3.vari_short_timescale (f=56.23674 d^-1); gaiadr4.vari_classifier_result assigns best_class=ECL (score=0.989, used_in_training=False) with no period"
    - "HEASARC X-ray archives (eRASS1, 2RXS, Swift 2SXPS): 0 matches within 72 arcsec"
    - "Skydex internal dedup across all 786 existing findings: 0 ID or 60 arcsec spatial matches"
  result: "Catalogued as a white dwarf (WD*) in SIMBAD and as an unclassified VAR with a spurious 0.017782 d (25.6 min) period in VSX imported from Gaia DR3 vari_short_timescale, and flagged ECL without a period by Gaia DR4's automated classifier. The true 4.42794 hr (0.1844975 d) eclipsing orbital period, mid-eclipse ephemeris, chromatic reflection wave, and detached hot-WD + M4.5V PCEB physical solution are new and refute the 0.017782 d VSX alias."
reported_to: "not yet"
---

## Evidence

- **Blind Southern-Hemisphere Gaia DR4 Discovery:** Discovered blindly under frozen Protocol `v2.0.0` (`SHA-256: 2e5d183c94ae72772d4a0eb80f197b6a5606a13d81c2fc5a375541946fcaaa78`) in a strictly blind search of `6,210` clean non-CV faint Southern white dwarfs (`17.0 < G <= 18.8`, `Dec < -28°`, outside ZTF's footprint, across `4,939.7 sq deg` of strictly prefix-disjoint HEALPix regions). The same frozen pipeline achieved `3/5` known WD-dipper recovery, blindly recovered the known `4.02 hr` eclipsing WD+dM binary `GFCAT J223049.4-331941.0` in its disjoint `1,302`-star calibration tier, and had `0/4,000` synthetic flux-noise false positives (`95% CI [0.000%, 0.092%]`) and `1/5,023` (`0.020%`) inverted-light-curve false positives in the `BP-RP < 0.50` white-dwarf subspace.
- **Independent Dual-Method Period Lock (Agreement to `0.045 s`):**
  1. *Blind out-of-eclipse Lomb-Scargle (`N = 114` epochs, eclipses excluded):* Yields a single overwhelming peak at **`P_ooe = 0.1844980 d` (`4.42795 hr`)** with weighted floating-mean **Lomb-Scargle power `= 0.8298`** and analytic **Baluev `FAP = 1.52 × 10⁻³⁷`** over `[0.5, 20.0] d⁻¹` (`1.2 × 10⁻³⁹` over `[1.5, 12.0] d⁻¹`).
  2. *Independent integer-cycle eclipse alignment (`N = 4` primary eclipses spanning `950.72 d` / `5,153` cycles):* Locking the `3` total primary eclipses (`+1.873, +2.073, +2.017 mag`) and `1` partial ingress wall (`+0.773 mag`) independently gives **`P_orb = 0.1844975 ± 0.0000005 d` (`4.42794 hr`)** and **`T_0 = BJD_TCB 2457145.020892` (`MJD_TCB 57144.520892`)**, agreeing with the blind out-of-eclipse period to **`0.045 seconds`**. The `3` total eclipses land at `+0.53, −3.04, +3.04 min` from `T_0`, the `+0.773 mag` partial ingress sits on the eclipse wall at `−4.05 min`, and the nearest flat out-of-eclipse epoch lies at `±5.22 min` (implying an `~8–11 min` total eclipse duration).
- **Direct Refutation of the Spurious `0.017782 d` VSX / Gaia DR3 Alias:** Evaluating the automated `gaiadr3.vari_short_timescale` frequency (`56.23674 d⁻¹`, imported into AAVSO VSX as `P = 0.017782 d`) on the `114` out-of-eclipse Gaia DR4 epochs yields near-zero Lomb-Scargle power (`0.0237`) and scatters the `4` primary eclipses across unrelated phases (`0.000, 0.089, 0.500, 0.155`).
- **Chromatic Irradiation / Reflection Wave:** The out-of-eclipse sinusoidal modulation peaks dead opposite primary eclipse (**`φ = 0.5081`** in `G`, **`φ = 0.5136`** in `RP`) with weighted peak-to-peak amplitude **`0.0730 mag` in `G`**, **`0.0347 mag` in `BP`**, and **`0.1392 mag` in `RP`** (**`1.91×` stronger in red `RP` than `G`**; `1.82×` unweighted), confirming a heated day-side hemisphere on a tidally locked cool M-dwarf companion irradiated by a hot white dwarf.
- **Independent Multi-Observatory & Isolation Verification:** `DECam NSC DR2` (`61` exposures) independently confirms large-amplitude red variability (`i_rms = 0.307 mag`); `SkyMapper DR4` (`object_id = 86747095`) independently confirms `i_mmvar = 0.534 mag` and `g_mmvar = 0.449 mag`; `Legacy Survey DR10` DECam imaging confirms a clean, unblended point source (`RUWE = 0.985`, `ipd_frac_multi_peak = 0`, `blended = 0`); and **HEASARC `eRASS1`, `2RXS`, and `Swift 2SXPS` show `0` X-ray detections within `72"`**, strongly disfavoring an actively accreting cataclysmic variable or magnetic polar.

## Measured

- **Gaia DR4 Astrometry & Mean Photometry (`source_id = 5398325771365454336`, `ref_epoch = 2017.5`):**
  - `RA = 173.8133271856385°`, `Dec = -35.69444049100653°` (ICRS)
  - Parallax `ϖ = 2.7615 ± 0.0907 mas` (`30.5σ`), proper motion `pmRA = -28.680 ± 0.044 mas/yr`, `pmDec = +0.833 ± 0.031 mas/yr`, `RUWE = 0.9846`
  - Mean magnitudes: `G = 18.1384`, `BP = 18.2039`, `RP = 17.8765`, `BP - RP = +0.3273`
  - Clean Gaia DR4 epochs: `N = 118` (`114` out-of-eclipse with `q40 = 18.1311 mag`, `OOE MAD = 0.0395 mag` vs. median formal error `0.0086 mag`; `4` primary eclipses)
- **Measured Primary Eclipse Epochs (`MJD_TCB = g_time + 55197.0`, `BJD_TCB = g_time + 2455197.5`):**
  - `MJD_TCB 57144.52126` (cycle `0`, total): `G = 20.0037 ± 0.0464` (`ΔG = +1.873`), `BP = 19.870`, `RP = 18.651` (`+0.53 min` from `T_0`)
  - `MJD_TCB 57195.25489` (cycle `275`, partial ingress): `G = 18.9043 ± 0.1370` (`ΔG = +0.773`), `BP = 21.786`, `RP = 18.693` (`-4.05 min`)
  - `MJD_TCB 57991.36233` (cycle `4,590`, total): `G = 20.2040 ± 0.0428` (`ΔG = +2.073`), `RP = 18.648` (`-3.04 min`)
  - `MJD_TCB 58095.23865` (cycle `5,153`, total): `G = 20.1484 ± 0.0281` (`ΔG = +2.017`), `BP = 22.685`, `RP = 18.781` (`+3.04 min`)
  - Median eclipse color shift: `ΔBP = +3.585 mag`, `ΔRP = +0.834 mag`, `Δ(BP - RP) = +2.751 mag` (strongly redward during totality as the hot blue WD disappears behind the M dwarf).
- **Archival 12-Band Photometry (AB unless noted):** `GALEX FUV = 17.641 ± 0.070`, `NUV = 17.894 ± 0.045`; `SkyMapper u = 18.099 ± 0.030`, `v = 18.240 ± 0.030`; `LS DR10 g = 18.100`, `r = 18.390`, `i = 18.340`, `z = 17.870`; `VISTA VHS J = 16.606 ± 0.025 (Vega)`, `Ks = 15.815 ± 0.035 (Vega)`; `LS DR10 W1 = 18.280`, `W2 = 18.810` (`CatWISE W1 = 15.472 ± 0.026`, `W2 = 15.376 ± 0.042 Vega`).

## Inferred

- **Distance & Extinction:** Direct parallax inversion gives `d = 362.1 ± 11.9 pc` (`M_G = 10.34`, `E(B-V) = 0.0958` from SFD/SkyMapper).
- **Two-Blackbody Composite Binary Decomposition (assuming `d = 362.1 pc`, `E(B-V) = 0.0958`, blackbody emissivities without full NLTE WD/M-dwarf atmosphere grids):**
  - **Hot White Dwarf Primary:** `T_eff = 33,800 ± 6,600 K`, `R_WD = 0.0083 ± 0.0015 R_sun` (`0.91 R_Earth`).
  - **Cool M4.5V Secondary:** `T_eff = 3,128 ± 179 K`, `R_M = 0.216 ± 0.023 R_sun` (consistent with the in-eclipse `G ≈ 20.15`, `RP ≈ 18.69` pure M-dwarf magnitudes at `362 pc`).
- **Binary Geometry:** Assuming a typical post-common-envelope total mass `M_tot ≈ 0.80 M_sun` (`M_WD ≈ 0.55 M_sun`, `M_M ≈ 0.25 M_sun`), Kepler's third law yields orbital separation `a ≈ 1.27 R_sun` and high orbital inclination (`i ~ 83°–88°`, consistent with the `~8–11 min` eclipse duration).

## Confidence

- **Period & Eclipsing Binary Nature (Computed):** Very high (`Grade A+`). The out-of-eclipse reflection-wave detection alone has Baluev `FAP = 1.5 × 10⁻³⁷`, and its independently derived period agrees to `0.045 s` with the 5,153-cycle integer eclipse alignment across `950.7 d`, with eclipse phase `0.000` locked directly opposite the reflection maximum at `φ = 0.508`.
- **Detached PCEB vs. Quiescent Eclipsing CV (Judgment Call):** Strongly favored to be a detached post-common-envelope binary by the clean sinusoidal reflection wave, `0` eRASS1 X-ray detections, and pure WD+M4.5V SED, though optical spectroscopy is required to formally exclude weak quiescent accretion emission.

## Left out

- No Gaia DR4 `G`-band epochs were dropped from the `118` clean epochs in `gaia_dr4_epochs.csv` (all `118` are plotted and analyzed).
- For the `BP` and `RP` out-of-eclipse reflection-wave fits only, epochs with `NaN` prism photometry or `|mag - median| >= 0.45 mag` prism outliers were excluded (`N = 98` clean `BP` and `N = 99` clean `RP` retained out of `114` out-of-eclipse epochs).

## Open questions

1. **Optical Spectroscopy (e.g., SOAR/Goodman, Magellan/IMACS, VLT/X-shooter):** Confirm the composite `DA + M4.5V` spectrum, measure radial-velocity semi-amplitudes (`K_1, K_2`) for dynamical component masses, and verify narrow irradiation-induced `Hα` emission from the M-dwarf day-side versus any broad accretion-disk emission lines.
2. **High-Cadence Multi-Band Eclipse Timing (`g, r, i`):** Obtain `~1–5 s` cadence photometry across a single `~10 min` primary eclipse to resolve ingress/egress contact points (`t_1..t_4`), pin down exact `R_WD/a`, `R_M/a`, and inclination `i`, and refine `P_orb` to `< 10⁻⁸ d` for future orbital-decay (`dP/dt`) monitoring.

## Reproduce

Run from the root of `macrogrants/skydex` (requires Python 3 with `numpy` and `scipy`):

```bash
python3 findings/code/gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf/analyze.py
```

Bundled files:
- `findings/code/gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf/gaia_dr4_epochs.csv` — exact unrounded Gaia DR4 epoch photometry (`N = 118`).
- `findings/code/gaia-dr4-5398325771365454336-eclipsing-wd-mdwarf/analyze.py` — reproduces the blind out-of-eclipse Lomb-Scargle period & Baluev FAP, the `0.017782 d` VSX alias test, the integer-cycle eclipse alignment, the `G/BP/RP` reflection-wave fits, and the 12-band two-blackbody SED fit.

## Corrections

- `2026-12-13`: Initial publication.
