---
id: gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs
name: Gaia DR4 5859908625444588160
batch_count: 2
short_description: "X-ray-bright CV dropping 93% in multi-month low states (+ eRASS1 eclipsing polar)"
claim: "Gaia DR4 66-month epoch-photometry discovery of two deep +2.89 mag (93.0% flux loss) multi-month achromatic low states on the eRASS1/Swift X-ray-bright cataclysmic variable Gaia DR4 5859908625444588160 (1eRASS J123632.5-664601 / 2SXPS J123632.4-664557, d = 405.1 pc), challenging Schwope et al. (Oct 2026)'s tentative 'DN cand' classification in favor of a VY Scl novalike or magnetic polar/intermediate polar — packaged with our independent Phase 2c Gaia DR4 5.1-yr light curve of companion eclipsing polar Gaia DR4 6056338782906799104 (1eRASS J124129.2-605822, d = 423.3 pc, 4 deep +2.04 to +2.50 mag eclipses superposed on 0.8–1.2 mag state transitions; correcting SIMBAD's stale 'DQ:' label)."
claim_type: "new low-state discovery and subtype reclassification (Gaia DR4 follow-up to Schwope et al. 2026 eRASS1 CVs)"
kind: cataclysmic-variable
moving: false
discoverer: "Ryan Haraki (@RyanHaraki)"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/cutout.webp"
  cutout_label: 'DECaPS2 DECam grizY · 36"×36" (N up, E left)'
  fov_arcsec: 36
  survey: auto
  blink_surveys: [dss2, unwise]
  scale_label: '36" (~14,600 AU at 405 pc)'
coords:
  ra_deg: 189.1357649835328
  dec_deg: -66.76712591273954
  epoch_mjd: 57144.9984
identifiers:
  - "Gaia DR4 5859908625444588160"
  - "Gaia DR3 5859908625444588160"
  - "1eRASS J123632.5-664601"
  - "2SXPS J123632.4-664557"
  - "TIC 966305827"
  - "Gaia DR4 6056338782906799104"
  - "1eRASS J124129.2-605822"
summary_rows:
  - label: lead low states
    value: "+2.89 mag (93.0% flux lost)"
    dim: "Jan–May 2015 (117.5 d, 5 epochs G=20.52–20.77) & Mar 2018 (G=20.54–20.63); dBP=+3.00, dRP=+3.16"
  - label: lead X-ray (eRASS1)
    value: "L_X = 2.85e31 erg/s (0.2–2.3 keV)"
    dim: "1eRASS J123632.5-664601 @ 0.60\" (det_like=1849, F_X=1.45e-12 cgs) at d = 405.1 ± 11.0 pc"
  - label: lead X-ray (Swift)
    value: "L_X = 1.65e32 erg/s (0.3–10 keV)"
    dim: "2SXPS J123632.4-664557 @ 3.75\" (hard HR1=+0.577; 2.18e32 unabs; also XMM Slew & ART-XC)"
  - label: subtype revision
    value: "VY Scl / Polar-IP (not DN)"
    dim: "Revises Schwope et al. (Oct 2026) 'DN cand' via 93% multi-month low states & hard X-rays"
  - label: companion polar
    value: "6056338782906799104 (1eRASS @ 2.90\")"
    dim: "L_X=3.14e30 erg/s (d=423.3 pc); 4 +2.04–2.50 mag eclipses + 1.2 mag states; corrects SIMBAD 'DQ:'"
  - label: prior catalogs
    value: "0 VSX; Schwope+2026 A&A"
    dim: "Both discovered spectroscopically in Schwope et al. (Oct 2026); 0 VSX/DR3 vari; Gaia DR4 adds 5.4 yr LCs"
viewer_data:
  export_pill: "Gaia DR4 5859908625444588160 (+1) · eRASS1/Swift Southern low-state CVs · Gaia DR4"
  plot:
    mode: timeseries
    x_label: "Year (UTC)"
    y_label: "Gaia G (mag)"
    invert_y: true
    y_ref: 17.88
    legend_pos: bottom-right
    annotations:
      - x: 2015.20
        y: 20.92
        text: "Low State 1: Jan–May 2015 (+2.89 mag, 117.5 d)"
        align: left
      - x: 2018.19
        y: 20.88
        text: "Low State 2: Mar 2018 (+2.76 mag)"
        align: center
    series:
      - label: "Gaia DR4 G high / intermediate state (N=81)"
        color: "#2563eb"
        style: points
        points: [[2014.6528, 17.9138, 0.016], [2014.8679, 17.9167, 0.0078], [2014.8681, 18.0692, 0.0162], [2014.9021, 17.6743, 0.0101], [2015.5459, 17.77, 0.0095], [2015.6301, 17.6105, 0.0142], [2015.6303, 17.6418, 0.0227], [2015.7361, 17.7906, 0.036], [2015.7808, 17.4119, 0.0109], [2015.8974, 17.6544, 0.0716], [2015.8976, 17.6751, 0.0068], [2015.9346, 17.3825, 0.0222], [2016.0406, 17.5415, 0.0117], [2016.1109, 17.3904, 0.019], [2016.1937, 17.628, 0.0151], [2016.1939, 17.6957, 0.0221], [2016.3738, 17.73, 0.0075], [2016.3743, 17.6115, 0.0066], [2016.3745, 17.5803, 0.0206], [2016.4995, 17.4698, 0.015], [2016.4997, 17.5649, 0.0232], [2016.5858, 17.606, 0.0195], [2016.586, 17.7244, 0.0071], [2016.7711, 17.914, 0.0144], [2016.7713, 17.6882, 0.0181], [2016.8101, 17.4857, 0.0188], [2016.8103, 17.6296, 0.0188], [2016.9263, 17.7966, 0.0162], [2016.9687, 18.0499, 0.0152], [2017.0701, 17.9077, 0.0163], [2017.1483, 18.1585, 0.0189], [2017.2263, 17.7905, 0.0101], [2017.3548, 18.0177, 0.0256], [2017.355, 17.9462, 0.0256], [2017.3554, 17.8572, 0.0173], [2017.3556, 17.6028, 0.0162], [2017.4177, 19.547, 0.0242], [2017.5334, 18.8237, 0.0227], [2017.6246, 18.5288, 0.0161], [2017.625, 18.2591, 0.0102], [2017.6921, 18.1842, 0.0076], [2017.6923, 18.4195, 0.0111], [2017.8049, 18.0461, 0.0112], [2017.8051, 18.0334, 0.0072], [2017.8398, 18.1215, 0.0091], [2017.84, 18.1105, 0.0095], [2017.9546, 18.6939, 0.0081], [2017.9548, 18.6807, 0.024], [2018.0032, 18.5297, 0.02], [2018.26, 18.2049, 0.0194], [2018.3941, 18.1709, 0.019], [2018.5664, 17.6905, 0.0067], [2018.6628, 17.9829, 0.0128], [2018.663, 17.9718, 0.1024], [2018.7223, 18.0916, 0.0381], [2018.8372, 18.018, 0.0113], [2018.8374, 18.0067, 0.0134], [2018.87, 17.9074, 0.009], [2018.8702, 17.868, 0.0121], [2018.983, 18.3003, 0.0135], [2019.0383, 18.048, 0.022], [2019.0385, 18.3742, 0.0132], [2019.2279, 18.5042, 0.0168], [2019.2284, 18.2781, 0.0087], [2019.295, 18.37, 0.0158], [2019.2955, 18.2801, 0.0119], [2019.2957, 18.3613, 0.0157], [2019.4303, 18.2701, 0.0149], [2019.4305, 18.0297, 0.012], [2019.5044, 17.801, 0.0156], [2019.5049, 18.1363, 0.0292], [2019.5429, 18.0793, 0.0126], [2019.6408, 17.6594, 0.0086], [2019.7416, 17.8449, 0.0179], [2019.7418, 17.7051, 0.0237], [2019.8081, 17.8816, 0.0102], [2019.8083, 17.896, 0.0075], [2019.9376, 17.7262, 0.0187], [2019.9378, 17.7794, 0.0139], [2020.0075, 18.005, 0.0106], [2020.0077, 17.9735, 0.0119]]
      - label: "Gaia DR4 G deep low states (N=7, >91% drop)"
        color: "#dc2626"
        style: points
        points: [[2015.0117, 20.6768, 0.0441], [2015.2701, 20.5222, 0.064], [2015.2708, 20.638, 0.0472], [2015.3326, 20.6652, 0.0601], [2015.3333, 20.7675, 0.0809], [2018.1872, 20.5352, 0.038], [2018.1874, 20.6346, 0.0532]]
reproduce:
  command: "python3 findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/analyze.py"
  files:
    - path: findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/analyze.py
      label: Self-contained verification script (low-state durations, achromatic BP/RP drops, eRASS1 & Swift X-ray L_X, dereddened M_G)
    - path: findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/catalog.csv
      label: Exact unrounded Gaia DR4 astrometry, eRASS1/Swift X-ray measurements, and literature audit for both CVs
    - path: findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/gaia_dr4_epochs.csv
      label: Exact unrounded Gaia DR4 G/BP/RP epoch photometry for both CVs (N = 197 total epochs)
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource and 66-month EpochPhotometry (Phase 2c blind Southern sweep); HEASARC eRASS1 erass1main and Swift 2SXPS swift2sxps; NOIRLab CTIO/DECam DECaPS2 imaging; ANU SkyMapper DR4 SFD extinction."
credit:
  observed_by: "ESA Gaia mission; MPE SRG/eROSITA; NASA Neil Gehrels Swift Observatory (XRT); NOIRLab CTIO Blanco/DECam (DECaPS2); ANU SkyMapper"
  measured_by: "ESA Gaia DPAC; eROSITA/eRASS1 and Swift 2SXPS teams; prior spectroscopic CV identifications by Schwope et al. (2026); Gaia DR4 low-state discovery and X-ray/optical analysis by Ryan Haraki (@RyanHaraki)"
  found_by: "Ryan Haraki (@RyanHaraki) — Gaia DR4 low-state characterization & subtype revision building on Schwope et al. (2026)"
data:
  survey: "ESA Gaia; SRG/eROSITA; Swift XRT; DECaPS2; SkyMapper"
  release: "Gaia DR4 (Dec 2026); eRASS1; Swift 2SXPS; DECaPS2; SkyMapper DR4"
  usage_rules: "Public archive data; acknowledge ESA/Gaia/DPAC, MPE/eROSITA, NASA/Swift, NOIRLab/DECam/DECaPS2, and SkyMapper/ANU."
known_check:
  date: "2026-12-13"
  sources:
    - "OpenAlex / arXiv literature search: BOTH objects were spectroscopically published two months earlier in Schwope et al. (Oct 2026, A&A, doi:10.1051/0004-6361/202661644, arXiv:2607.28066, 'Cataclysmic variables from SRG/eROSITA: New systems from eRASS1'): Table 5 #89 lists 1eRASS J123632.5-664601 (Gaia 5859908625444588160) as 'DN cand' with no orbital period and no long-term low-state light curve; Table 5 #91 lists 1eRASS J124129.2-605822 (Gaia 6056338782906799104) as an eclipsing 'Polar' (P_orb = 2.22 hr, single cyclotron harmonic at 5415 A). 2SXPS J123632.4-664557 also appears in the SRG/ART-XC Year-1 X-ray catalog (2022)."
    - "SIMBAD CfA TAP (15 arcsec cones, positive control LBQS 1145+0145 / WD 1145+017 returned WD* DB nbref=223 at 0.02 arcsec): 5859908625444588160 is still listed only as a plain star '*' (Gaia DR2 5859908625444588160, nbref=3 cluster-search papers); 6056338782906799104 is still misclassified as 'WD* DQ:' (nbref=1, 2024A&A...682A...5V)"
    - "AAVSO VSX via VizieR CfA B/vsx/vsx (30 arcsec cones, positive control WD 1145+017 returned OID 410358 Type=E P=0.1875 d at 0.07 arcsec): 0 matches for 5859908625444588160; 0 matches for 6056338782906799104 (unrelated G=15.27 ROT star Gaia DR3 6056338851626278784 lies 20.8 arcsec away)"
    - "Gaia DR3 & DR4 TAP variability/NSS tables: 0 rows for both in gaiadr3.vari_classifier_result, gaiadr3.vari_short_timescale, gaiadr4.vari_eclipsing_binary, and gaiadr4.nss_two_body_orbit; gaiadr4.gaia_source flags both as generic best_class='S' (short-timescale) without CV or low-state classification"
    - "HEASARC X-ray archives (eRASS1 erass1main, ROSAT rass2rxs, Swift swift2sxps): 5859908625444588160 matches 1eRASS J123632.5-664601 (0.60 arcsec) and 2SXPS J123632.4-664557 (3.75 arcsec); 6056338782906799104 matches 1eRASS J124129.2-605822 (2.90 arcsec); 0 2RXS hits"
    - "Skydex internal dedup across all 893 existing findings: 0 ID or 60 arcsec spatial matches for both objects"
  result: "Both CVs were spectroscopically identified in Schwope et al. (Oct 2026, A&A) prior to Gaia DR4's Dec 2026 release (neither has yet been ingested into SIMBAD or AAVSO VSX). What is new here from Gaia DR4's 66-month epoch photometry is (1) the discovery of two +2.89 mag (93% drop) multi-month achromatic low states on 5859908625444588160 that challenge its 'DN cand' label in favor of a VY Scl / magnetic polar-IP low-state CV, and (2) a 5.1-yr Gaia DR4 eclipse + accretion-state light curve on eclipsing polar 6056338782906799104."
reported_to: "not yet"
---

## Evidence

- **Blind Phase 2c Gaia DR4 Recovery & Prior-Literature Attribution:**
  - Both systems were recovered blindly in our frozen `Protocol v2.0.0` (`SHA-256: 2e5d183c94ae72772d4a0eb80f197b6a5606a13d81c2fc5a375541946fcaaa78`) Phase 2c Southern-Hemisphere Gaia DR4 sweep (`6,112` clean non-CV WDs across `687` HEALPix regions at `Dec < -28°`, where `gaiadr4.gaia_source` classified both generically as `"S"` rather than `"CV"`).
  - Pre-submission OpenAlex/arXiv auditing revealed that **Schwope et al. (Oct 2026, A&A, `10.1051/0004-6361/202661644`, `arXiv:2607.28066`)** had already spectroscopically identified both `eRASS1` counterparts as cataclysmic variables two months prior to Gaia DR4's Dec 2026 release (not yet reflected in SIMBAD or AAVSO VSX). We explicitly credit Schwope et al. (2026) for the initial spectroscopic CV discoveries and report here the **new 66-month Gaia DR4 multi-state photometric discoveries** that were unavailable at the time of their paper.
- **Lead Object — `Gaia DR4 5859908625444588160` (`1eRASS J123632.5-664601` / `2SXPS J123632.4-664557`) — Reclassification from `"DN cand"` to VY Scl / Magnetic Low-State CV:**
  1. *Discovery of Two Deep `+2.89 mag` (`93.0%` Flux Loss) Multi-Month Low States:* Across `N = 88` clean Gaia DR4 epochs spanning `1,955.9 d` (`2014–2020`), the source spends most of its time in a bright high state (`q40 = 17.879 mag`, `min G = 17.383`) before plummeting twice to `G = 20.52–20.77`:
     - **Low State 1 (`Jan – May 2015`, `MJD_TCB 57027.53 – 57145.00`, `117.5 d`):** `5` consecutive epochs locked at `G = 20.522 – 20.768` (`ΔG = +2.643` to **`+2.889 mag`**, `93.0%` flux drop).
     - **Intermediate Fading (`Jun 2017 – Jan 2018`, `MJD_TCB 57906.33 – 58120.18`):** `7` epochs fluctuating between `G = 18.420` and `19.547`, followed by **Low State 2 (`Mar 2018`, `MJD_TCB 58187.39 – 58187.46`):** `2` consecutive epochs at `G = 20.535, 20.635` (`ΔG = +2.656, +2.756 mag`, `92.1%` drop) before recovering back to `G ≈ 17.7–18.2`.
  2. *Achromatic Deep State Drops:* Comparing deep low states to the high state gives median **`ΔBP = +2.997 mag`**, **`ΔRP = +3.160 mag`**, **`Δ(BP - RP) = -0.163 mag`** — consistent with accretion-stream/disk turn-off rather than a cool-star eclipse.
  3. *Luminous Hard X-Ray Counterpart (`eRASS1` + `Swift 2SXPS` + `XMM Slew` + `ART-XC`):* `1eRASS J123632.5-664601` sits **`0.60"`** away (`error_radius = 1.04"`, `det_like_0 = 1848.8`, `F_X (0.2–2.3 keV) = 1.449 × 10⁻¹² erg cm⁻² s⁻¹`, **`L_X = 2.845 × 10³¹ erg/s`** at `405.1 pc`). Independently, **Swift XRT `2SXPS J123632.4-664557`** (`sep = 3.75"`, `951 s` exp, `0.1671 ± 0.0150 cts/s`) measures a **hard X-ray spectrum (`HR1 = +0.577 ± 0.100`, `HR2 = +0.010`)** and `0.3–10 keV` flux `8.424 × 10⁻¹² erg cm⁻² s⁻¹` (**`L_X = 1.654 × 10³² erg/s` observed**, **`2.182 × 10³² erg/s` unabsorbed**), alongside `XMM-Newton Slew 2` and `SRG/ART-XC` detections.
  4. *Why This Refutes Schwope et al.'s `"DN cand"` Label:* Ordinary dwarf novae reside in faint quiescence and brighten briefly in outbursts, whereas `5859908625444588160` spends `>80%` of its 5.4-yr Gaia DR4 baseline in a luminous high state (`M_G,high,0 ≈ +8.4`) interrupted by `~3 mag` multi-month low states — the hallmark signature of a **VY Scl novalike CV** or a **magnetic polar / intermediate polar (IP)** (strongly supported by its hard `~2 × 10³² erg/s` `0.3–10 keV` X-ray emission).
  5. *Clean Optical Isolation:* `DECaPS2` DECam `grizY` imaging confirms a crisp, isolated blue point source (`RUWE = 1.004`, `ipd_frac_multi_peak = 0`).
- **Companion Object — `Gaia DR4 6056338782906799104` (`1eRASS J124129.2-605822`) — 5.1-Yr Gaia DR4 Eclipse & State-Change Light Curve:**
  - Spectroscopically confirmed by Schwope et al. (Oct 2026, Table 5 #91) as an **eclipsing magnetic polar (`P_orb = 2.22 hr`, cyclotron harmonic at `5415 Å`)**, while SIMBAD still lists it as a single `"DQ:"` white dwarf (`2024A&A...682A...5V`, `nbref = 1`).
  - Matches `1eRASS J124129.2-605822` at **`2.90"`** (`error_radius = 2.09"`, `det_like_0 = 91.3`, `F_X (0.2–2.3 keV) = 1.466 × 10⁻¹³ erg cm⁻² s⁻¹`, **`L_X = 3.142 × 10³⁰ erg/s`** at `d = 423.3 ± 16.4 pc`).
  - Our Gaia DR4 66-month light curve (`N = 109`, `1,868.1 d` span) reveals **`4` deep `+2.04` to `+2.50 mag` (`90.0%` flux loss) eclipses** (`G = 20.345, 20.351, 20.685, 20.811` at `MJD_TCB 57143.001, 57506.719, 57524.478, 58670.000`, with rapid `~6 hr` high/eclipse transitions on `MJD 57506` and `57524`) superposed on **`21` intermediate/low-state epochs (`G = 18.81–19.57`)** vs. high-state `G = 17.66–18.50`.

## Measured

Complete catalog (`findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/catalog.csv`):

| Role | Gaia DR4 `source_id` | eRASS1 Counterpart (`sep`) | ICRS RA, Dec (deg) | G | BP−RP | ϖ (mas) | d (pc) | `L_X` (0.2–2.3 keV) | Peak ΔG (Gaia DR4) | Prior Status & Gaia DR4 Discovery |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Lead** | `5859908625444588160` | `1eRASS J123632.5-664601` (`0.60"`) | `189.135765, -66.767126` | 18.218 | +1.027 | `2.468 ± 0.067` | 405.1 | `2.85 × 10³¹ erg/s` | `+2.889` (`93.0%`) | Schwope+2026 `"DN cand"` → **VY Scl / Polar-IP** via 2 multi-month low states + hard Swift `2SXPS` (`1.65e32 erg/s`) |
| **Comp 1** | `6056338782906799104` | `1eRASS J124129.2-605822` (`2.90"`) | `190.371670, -60.972246` | 18.535 | +0.707 | `2.362 ± 0.092` | 423.3 | `3.14 × 10³⁰ erg/s` | `+2.502` (`90.0%`) | Schwope+2026 `2.22 hr` Polar (SIMBAD `"DQ:"`) → **4 Gaia eclipses + 1.2 mag state shifts over 5.1 yr** |

- **Lead Object (`5859908625444588160`) Exact Gaia DR4, SkyMapper DR4 & X-Ray Measurements:**
  - `pmRA = -14.622 ± 0.038 mas/yr`, `pmDec = -3.561 ± 0.034 mas/yr`, `l = 301.460°, b = -3.938°`, `RUWE = 1.004`, `ipd_frac_multi_peak = 0`.
  - `SkyMapper DR4` (`object_id = 392364671`): `u = 18.646 ± 0.067`, `v = 18.800 ± 0.128`, `g = 18.575`, `r = 17.828 ± 0.160`, `i = 17.403 ± 0.039`, `z = 17.218 ± 0.129`, `E(B-V)_SFD = 0.5456`.
  - `eRASS1`: `b0_detect_likelihood = 1848.77`, `b1_count_rate = 1.556 ± 0.075 cts/s`, `b1_flux = 1.4488 × 10⁻¹² ± 6.95 × 10⁻¹⁴ erg cm⁻² s⁻¹`.
  - `Swift 2SXPS`: `2SXPS J123632.4-664557`, `exposure = 951 s`, `count_rate_fb = 0.1671 ± 0.0150 cts/s`, `HR1 = +0.577 ± 0.100`, `HR2 = +0.010 ± 0.102`, `pow_flux_a = 8.424 × 10⁻¹² ± 7.55 × 10⁻¹³ erg cm⁻² s⁻¹` (`pow_flux_b = 1.111 × 10⁻¹¹` unabsorbed).

## Inferred

- **Extinction-Corrected Luminosity & Subtype (`5859908625444588160`):** Applying `A_G ≈ 2.7 E(B-V)_SFD = 1.47 mag` (upper bound on foreground dust at `b = -3.94°, d = 405 pc`) yields dereddened high-state `M_G,high,0 ≈ +8.37` (mean `M_G,0 ≈ +8.71`; uncorrected `M_G = +10.18`). Combined with `L_X (0.3–10 keV) ≈ 1.7–2.2 × 10³² erg/s` (`HR1 = +0.577`) and `~3 mag` multi-month low states, `5859908625444588160` is strongly favored to be an **intermediate polar (IP) or magnetic polar / VY Scl novalike CV** rather than a non-magnetic dwarf nova.
- **Companion Extinction Caveat (`6056338782906799104`):** Because `6056338782906799104` lies close to the Galactic plane (`b = +1.88°`), the integrated SFD value `E(B-V)_SFD = 1.2864` is an upper bound on the true foreground reddening at `423.3 pc`, bounding its dereddened absolute magnitude to `+6.93 <= M_G,0 <= +10.40`.

## Confidence

- **Low States & X-Ray Associations (Computed):** Very high. The `5` consecutive `+2.64` to `+2.89 mag` (`117.5 d`) low-state epochs in 2015 and `2` in Mar 2018 on `5859908625444588160` are `>40σ` individual detections with consistent achromatic `BP/RP` drops, and its `0.60"` eRASS1 (`det_like = 1849`) + `3.75"` Swift `2SXPS` (`159` counts) X-ray counterpart is unambiguous.
- **VY Scl vs. Magnetic Polar/IP Subtype on `5859908625444588160` (Judgment Call):** High confidence against an ordinary dwarf nova, while distinguishing a VY Scl novalike from a polar or intermediate polar requires time-resolved optical photometry / circular polarimetry and high-S/N spectroscopy (to measure `P_orb`, `P_spin`, and `He II 4686 Å` / cyclotron features).

## Left out

- **Cutout & Plot Matching:** The left-hand `DECaPS2` cutout and right-hand Gaia DR4 timeseries both display lead object `5859908625444588160` (`N = 88` epochs; zero epochs dropped), while both CVs are tabulated in `## Measured`, `catalog.csv`, and `gaia_dr4_epochs.csv` (`N = 197` total epochs).
- **Period Aliasing on Companion `6056338782906799104`:** Because only `4` Gaia DR4 epochs catch primary eclipse across `1,527 d` (with `~1.2 mag` state variations), we do not claim a unique Gaia-only period refinement of Schwope et al.'s `2.22 hr` orbital period here (multiple discrete cycle-count aliases exist around `2.20–2.22 hr`).

## Open questions

1. **Time-Resolved Photometry & Polarimetry of `5859908625444588160`:** Search for an orbital period (`~2–5 hr`), coherent white-dwarf spin modulation (`P_spin << P_orb`, smoking gun for an intermediate polar given `L_X ~ 2 × 10³² erg/s` and `HR1 = +0.577`), or circular polarization (polar).
2. **Low-State Spectroscopy of `5859908625444588160`:** Catching a future `G ≈ 20.6` low state will expose the underlying white dwarf and M-dwarf donor free of accretion-disk glare (testing for Zeeman splitting or cyclotron humps).
3. **Database Updates (`SIMBAD` & `AAVSO VSX`):** Ingest both Schwope et al. (2026) CVs into AAVSO VSX and correct SIMBAD's stale `"DQ:"` white-dwarf classification on `6056338782906799104`.

## Reproduce

Run from the root of `macrogrants/skydex` (requires Python 3 with `numpy`):

```bash
python3 findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/analyze.py
```

Bundled files:
- `findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/catalog.csv` — exact unrounded Gaia DR4 astrometry, eRASS1/Swift X-ray measurements, and literature audit for both CVs.
- `findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/gaia_dr4_epochs.csv` — exact unrounded Gaia DR4 `G/BP/RP` epoch photometry (`N = 197` epochs across both CVs).
- `findings/code/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs/analyze.py` — reproduces all quoted low-state durations, achromatic color drops, X-ray luminosities, and dereddened absolute magnitudes.

## Corrections

- `2026-12-13`: Initial publication.
