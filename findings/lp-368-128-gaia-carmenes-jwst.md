---
id: lp-368-128-gaia-carmenes-jwst
name: LP 368-128 b (LHS 2090 / Gaia-ASOI-06577)
short_description: "AI-assisted (unreviewed): Gaia DR4 + CARMENES + JWST GO 8826 evidence for a 0.14 M_Jup, ~6 yr planet at 6.36 pc"
subtitle: "AI-assisted archival analysis (not yet peer-reviewed) · Joint Gaia DR4 epoch astrometry, CARMENES DR1 RVs, and public JWST GO 8826 coronagraphy"
claim: >-
  AI-assisted archival analysis (not yet independently peer-reviewed) combines 55 Gaia DR4 epoch-astrometry
  transits (2014.9–2020.0), 23 overlapping CARMENES DR1 VIS radial velocities (2016.1–2020.9), and public
  JWST Cycle 4 GO 8826 NIRCam coronagraphy (F444W + F200W, Dec 10, 2025) for the 6.36 pc M6.5Ve dwarf
  LP 368-128 (LHS 2090 / Gaia DR4 685103912857072640 / Gaia-ASOI-06577). Independent Gaia sky acceleration
  (a_dec = +0.153 +/- 0.019 mas/yr^2, 9.8 sigma; FoV1/FoV2 consistent at 1.2 sigma) and CARMENES RV drift
  (dv/dt = -13.9 +/- 4.1 m/s/yr, 3.4 sigma; uncorrelated with H-alpha, FWHM, or BIS) jointly favor a compact
  sub-Saturn orbit (ln B = +20.45 +/- 0.22 over linear null; ln B = +4.28 over constant 3D acceleration)
  with P = 6.02 (+1.39/-1.06) yr, M_p = 0.139 (+0.019/-0.018) M_Jup (44.0 +/- 5.9 M_earth), a = 1.53 AU,
  i = 98.6 (+9.9/-8.6) deg, and Omega = 183.6 +/- 7.7 deg (breaking Gaia's 180-deg node degeneracy).
  Public JWST GO 8826 RDI (F444W 5-sigma = 20.32–23.71 mag from 0.55"–2.75") tightens the unconstrained
  95% upper mass bound to <0.24 M_Jup (<76 M_earth), shows the predicted 2025.9 separation (0.21", 95% <0.53")
  sat inside the 0.63" MASK335R IWA, and vets a nearby SE F444W source (0.84"–1.70") as an extended background galaxy.
claim_type: archival corroboration & joint orbit characterization
status: candidate
kind: exoplanet-candidate
moving: false
known_host: true
discoverer: "Joel Kronander (@JoelKronander)"
discovered_date: "2026-12-16"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
    - dss2
    - legacy
    - unwise
  scale_label: '20" (~127 AU at 6.36 pc)'
  figure: findings/assets/lp-368-128-gaia-carmenes-jwst/figure.webp
  figure_caption: >-
    Joint Gaia DR4 + CARMENES DR1 + JWST GO 8826 analysis of LP 368-128 b (AI-assisted, not yet peer-reviewed).
    (A) Sky-plane primary reflex orbit and line of nodes (Omega = 184.6 deg).
    (B) Gaia DR4 along-scan reflex separated by FoV1 (N=26) and FoV2 (N=29) versus the maximum 100%-dark hemisphere
    starspot ceiling (+/-0.039 mas).
    (C) Overlapping 23-epoch CARMENES DR1 VIS radial velocities showing the -13.9 m/s/yr drift and 2026–2028 turnaround window.
    (D) Joint mass-period posterior overlaid with the aligned JWST GO 8826 F444W 5-sigma exclusion curves (3 and 5 Gyr).
    (E) Breaking of Gaia's 180-deg ascending-node degeneracy by CARMENES RVs.
    (F) Aligned JWST GO 8826 F444W PCA-KLIP (k=6) residual map with predicted Dec 10, 2025 companion cloud (inside MASK335R IWA)
    and the vetted SE extended background galaxy.
coords:
  ra_deg: 135.095412
  dec_deg: 21.831816
  epoch_mjd: 57936.375
identifiers:
  - LP 368-128
  - LHS 2090
  - Gaia DR4 685103912857072640
  - Gaia-ASOI-06577
  - 2MASS J09002359+2150054
  - Karmn J09003+218
summary_rows:
  - label: review status
    value: "AI-assisted archival analysis (unreviewed)"
    dim: "Independent corroboration & joint orbit fit of Gaia-ASOI-06577; not yet peer-reviewed"
  - label: host star
    value: "M6.5Ve, d = 6.356 pc (20.73 ly)"
    dim: "M_* = 0.0977 +/- 0.0025 M_sun, R_* = 0.126 R_sun, G = 13.43, Ks = 8.437"
  - label: joint orbit
    value: "0.139 (+0.019/-0.018) M_Jup, P = 6.02 (+1.39/-1.06) yr"
    dim: "44.0 +/- 5.9 M_earth, a = 1.53 AU, i = 98.6 deg, Omega = 183.6 +/- 7.7 deg (180-deg flip broken)"
  - label: Bayesian evidence
    value: "ln B = +20.45 +/- 0.22 vs linear null"
    dim: "ln B = +4.28 over constant 3D acceleration; ln B = +2.66 over wide (>9 yr) mode"
  - label: JWST GO 8826
    value: "95% M_p < 0.24 M_Jup (<76 M_earth)"
    dim: "F444W 5-sigma = 20.3–23.7 mag (0.55\"–2.75\"); predicted 2025.9 sep 0.21\" inside 0.63\" MASK335R IWA"
  - label: null controls
    value: "FoV1/FoV2 (1.2 sigma), 55-pt & 23-RV jackknives"
    dim: "Spot ceiling 14.9x smaller; 0 RV-activity correlation (p = 0.15–0.49); SE F444W source vetted as background galaxy"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive (0 confirmed planets)"
    - "ESA Gaia DR4 NSS / Gaia-ASOI-06577 (astrometric-only candidate)"
    - "CARMENES DR1 (Ribas et al. 2023)"
    - "JWST Cycle 4 GO 8826 (public Dec 10, 2026; no published orbit)"
    - "SIMBAD, HST/FGS 11944, HST/NICMOS 9485 (Dieterich et al. 2012), TESS (14 sectors)"
  notes: >-
    LP 368-128 was flagged as an astrometric-only exoplanet candidate (Gaia-ASOI-06577; P = 5.44 yr, 0.15 M_Jup)
    in Gaia DR4, with no confirmed planet in the NASA Exoplanet Archive. This entry adds the overlapping
    23-epoch CARMENES DR1 VIS RV corroboration, breaks the 180-deg astrometric node degeneracy, and incorporates
    aligned RDI limits from public JWST Cycle 4 GO 8826 data.
reproduce:
  command: python3 findings/code/lp-368-128-gaia-carmenes-jwst/verify_offline.py
  files:
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/verify_offline.py
      label: Zero-network verification script (sky acceleration, FoV split, jackknives, RV slope/activity, MAP & 180-deg node veto)
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/gaia_dr4_epochs.csv
      label: 55 Gaia DR4 transit-level along-scan astrometry epochs with FoV tags (2014.9–2020.0)
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/carmenes_dr1_vis_rv.csv
      label: 23 CARMENES DR1 VIS radial velocities and H-alpha, FWHM, and BIS indicators (2016.1–2020.9)
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/jwst_go8826_contrast.json
      label: Aligned JWST Cycle 4 GO 8826 NIRCam MASKA335R (F444W and F200W) 5-sigma contrast curves and SE source vetting
  data_inputs: >-
    ESA Gaia DR4 TAP & DataLink EPOCH_ASTROMETRY (source_id 685103912857072640), CARMENES DR1 VIS
    (Ribas et al. 2023, Karmn J09003+218), JWST Cycle 4 GO 8826 NIRCam Stage-2 calints via MAST
    (LP 368-128 and PSF references LP-731-58, G-227-22, G-258-33), 2MASS, AllWISE, HST/FGS 11944,
    HST/NICMOS 9485, and TESS (14 sectors).
credit:
  observed_by: "ESA Gaia mission (DR4); CARMENES Consortium (DR1); NASA/ESA/CSA JWST NIRCam (GO 8826, PI C. Beichman); 2MASS; WISE; HST; TESS"
  measured_by: "ESA DPAC (Gaia DR4); CARMENES DR1 (Ribas et al. 2023); AI-assisted archival joint analysis by Joel Kronander (unreviewed)"
---

> **Disclosure:** This is an **AI-assisted archival analysis** and has **not yet undergone independent peer review**. It builds on ESA Gaia DR4 astrometric candidate `Gaia-ASOI-06577` by combining raw Gaia DR4 epoch astrometry, overlapping CARMENES DR1 radial velocities, and newly public JWST Cycle 4 GO 8826 coronagraphy. One additional season of radial velocities (~2026–2028) is still needed to observe a full post-turnaround orbital cycle.

## 1. Host Star Properties

`LP 368-128` (`LHS 2090` / `Karmn J09003+218` / `Gaia DR4 685103912857072640`) is a single mid-to-late M6.5Ve dwarf at `d = 6.3562 ± 0.0008 pc` (`20.73 ly`, `plx = 157.327 ± 0.019 mas`, `pm = (-514.80, -591.98) mas/yr`).

| Property | Value | Source |
| :--- | :--- | :--- |
| Spectral type / Magnitudes | `M6.5Ve`, `G = 13.43`, `K_s = 8.437 ± 0.015` (`M_K = 9.421`) | Gaia DR4, 2MASS |
| Mid-IR colors | `W1 = 8.215`, `W2 = 8.023`, `W3 = 7.795` (`W1 - W2 = +0.192`) | AllWISE (normal photosphere) |
| Mass & Radius | `M_* = 0.0977 ± 0.0025 M_sun`, `R_* = 0.126 ± 0.004 R_sun` | Mann et al. (2015, 2019) |
| Single-star CMD check | `ΔM_G = -0.11 mag` (no unresolved luminous binary excess) | Gaia DR4 |
| Angular radius / max spot shift | `θ_* = 0.092 mas` → max 100%-dark hemisphere shift = `0.039 mas` | First-principles upper bound |

## 2. Independent Astrometric & Radial-Velocity Evidence

1. **Gaia DR4 epoch astrometry (`N = 55` clean transits, `2014.9–2020.0`, `5.04 yr`):**
   After subtracting exact 3D perspective acceleration `(+0.00126, +0.00145) mas/yr²` (for `v_r = +7.63 km/s`) and marginalizing the 6-parameter baseline (`dRA0, dDec0, dpmRA, dpmDec, dplx, dnu_eff`), the star exhibits a clear North-South curvature:
   - `a_ra = +0.005 ± 0.028 mas/yr²`, **`a_dec = +0.153 ± 0.019 mas/yr²`** (`a_perp = 4.67 ± 0.58 m/s/yr`, `9.8σ` in WLS).
   - Cross-release DR3 (`2016.0`) → DR4 (`2017.5`) proper-motion difference independently yields `Δpm_dec / 1.5 yr = +0.181 ± 0.031 mas/yr²`.
2. **CARMENES DR1 VIS radial velocities (`N = 23` epochs, `2016.1–2020.9`, `4.82 yr`):**
   Overlapping the Gaia DR4 window, CARMENES detects a monotonic downward velocity drift of **`dv/dt = -13.88 ± 4.08 m/s/yr`** (`-13.76 ± 4.28 m/s/yr` in WLS at `σ_jit = 15 m/s`, `3.4σ`). The combined 3D acceleration is `a_3D = 14.7 ± 3.9 m/s/yr`.

## 3. Joint Nested-Sampling Orbit Fit & Model Comparison

Using `dynesty` nested sampling on the 55 Gaia DR4 transits and 23 CARMENES DR1 RVs (analytic marginalization of linear baseline parameters, free astrometric and RV jitter):

| Model | `ln Z` | `ln B` vs Null | Key Result |
| :--- | :---: | :---: | :--- |
| `M0_null` (linear sky + constant RV) | `-180.17 ± 0.13` | `0.00` | `σ_jit,sky = 0.164 mas`, `σ_jit,rv = 25.2 m/s` |
| `M1_accel3D` (constant 3D accel) | `-164.00 ± 0.17` | `+16.17 ± 0.22` | `a_dec = +0.153 mas/yr²`, `dv/dt = -13.9 m/s/yr` |
| **`M2_compact` (`P ∈ [3, 9] yr`)** | **`-159.72 ± 0.17`** | **`+20.45 ± 0.22`** | **`P = 6.02 yr`, `M_p = 0.139 M_Jup`, `ln B = +4.28` vs `M1`** |
| `M2_wide` (`P ∈ [9, 45] yr`) | `-162.38 ± 0.18` | `+17.79 ± 0.22` | Disfavored vs `M2_compact` by `ln B = -2.66` (`14:1`) |
| `M2_full` (`P ∈ [1, 45] yr`) | `-162.12 ± 0.18` | `+18.05 ± 0.22` | `100.0%` `< 13 M_Jup`, `97.2%` `< 1 M_Jup` |

| Orbital Parameter | `M2_compact` (`3–9 yr`, favored) | `M2_full` (`1–45 yr`) | `M2_full` + JWST `F444W` Veto (`3–5 Gyr`) |
| :--- | :---: | :---: | :---: |
| Period `P` (yr) | `6.02 (+1.39 / -1.06)` (`2,200 d`) | `7.43 (+7.06 / -2.14)` | `7.36` (`95% < 21.2 yr`) |
| True Mass `M_p` (`M_Jup`) | **`0.139 (+0.019 / -0.018)`** (`44.0 ± 5.9 M_earth`) | `0.143 (+0.036 / -0.021)` | **`0.143` (`95% < 0.24 M_Jup` / `<76 M_earth`)** |
| Semi-major axis `a` (AU) | `1.525 (+0.226 / -0.185)` | `1.755 (+0.985 / -0.355)` | `~1.74` |
| Eccentricity `e` | `0.52 (+0.17 / -0.19)` | `0.63 (+0.15 / -0.21)` | `~0.62` |
| Inclination `i` (deg) | `98.6 (+9.9 / -8.6)` | `98.9 (+12.1 / -10.7)` | `~99` |
| Ascending node `Ω` (deg) | **`183.6 ± 7.7`** | `184.6 (+10.9 / -9.5)` | `~185` (180° flip ruled out by RVs) |
| RV semi-amplitude `K_1` (m/s) | `11.7 (+3.0 / -2.0)` | `12.3 (+4.1 / -2.6)` | `~12` |
| Predicted Dec 10, 2025 sep | `0.209"` (`95% < 0.336"`) | `0.212"` (`95% < 0.532"`) | Inside `0.63"` `MASK335R` IWA |

Adding CARMENES RVs breaks the `180°` `(Ω, ω)` symmetry of astrometry alone: inverting `Ω → Ω + 180°, ω → ω + 180°` leaves the sky orbit unchanged while flipping the RV sign and degrading the RV log-likelihood (`verify_offline.py`).

## 4. Public JWST Cycle 4 GO 8826 Coronagraphy (Dec 10, 2025)

Aligned PCA-KLIP (`k = 6`) reference-star differential imaging of the public JWST NIRCam `MASKA335R` observations (`2,976.2 s` each in `F444W` and `F200W`; 3 simultaneous M-dwarf PSF references `LP-731-58`, `G-227-22`, `G-258-33`, 24 reference integrations) yields throughput-calibrated 5σ contrast limits (ATMO2020 CEQ):

| Separation | `F444W` 5σ (mag) | `F444W` Mass (`3 / 5 Gyr`) | `F200W` 5σ (mag) |
| :---: | :---: | :---: | :---: |
| `0.40"` (`2.54 AU`) | `18.88` | `0.71 / 1.01 M_Jup` | `20.51` |
| `0.55"` (`3.50 AU`) | `20.32` | `0.46 / 0.67 M_Jup` | `22.21` |
| `0.70"` (`4.45 AU`) | `21.36` | `0.35 / 0.49 M_Jup` | `23.60` |
| `1.15"` (`7.31 AU`) | `22.01` | `0.30 / 0.42 M_Jup` | `24.91` |
| `2.00"–2.75"` (`12.7–17.5 AU`) | `23.41–23.71` | `0.30 / 0.30 M_Jup` | `25.65–25.67` |

- **Non-detection consistency & mass cap:** `98.0%–98.4%` of the unconstrained `M2_full` posterior survives the `3–5 Gyr` `F444W` non-detection, cutting the long-period massive tail and capping the 95% upper mass at **`< 0.24 M_Jup` (`< 76 M_earth`)**. On Dec 10, 2025 the compact orbit predicts `ρ = 0.21"` (inside `MASK335R`'s `0.63"` IWA), explaining the non-detection.
- **SE `F444W` source vetting:** Multi-component emission SE of the mask (`0.84"–1.70"`, `PA ≈ 144°–174°`, `F444W = 20.15–22.23 mag`) is spatially resolved (`FWHM = 0.24"–0.46"` vs `0.186"` empirical `MASKRND` PSF) and lies `>4σ` outside the North-South `Ω = 184.6° ± 10°` orbital plane, identifying it as an extended background galaxy.

## 5. Null Controls & False-Positive Checks

- **Gaia FoV split:** `FoV1` (`N = 26`, `a_dec = +0.126 ± 0.023 mas/yr²`) and `FoV2` (`N = 29`, `a_dec = +0.165 ± 0.021 mas/yr²`) agree within `1.2σ`.
- **Leave-one-out jackknives:** Dropping any single Gaia transit keeps `a_dec ∈ [+0.144, +0.162] mas/yr²` (`min 9.3σ`). Dropping any single CARMENES RV keeps `dv/dt ∈ [-15.92, -10.93] m/s/yr`.
- **Chromospheric activity:** CARMENES RVs show no significant correlation with `Hα` (`r = -0.15, p = 0.49`), `FWHM` (`r = +0.29, p = 0.18`), or `BIS` (`r = -0.31, p = 0.15`).
- **Starspot ceiling:** Even a 100%-dark hemisphere shifts the photocenter by at most `0.039 mas`, `14.9×` smaller than the observed `0.58 mas` astrometric excursion.
- **Crowding & archival imaging:** Nearest Gaia DR4 neighbor remained `≥ 13.35"` away across `2014–2021`; HST/FGS (`11944`), HST/NICMOS (`9485`, Dieterich et al. 2012), and TESS (14 sectors; `P_rot = 0.439 d`, 0 transits) show no stellar companion.

## 6. Follow-Up Needed

- **Radial velocities (`2026–2028`):** ~5–10 near-IR/red-optical RV epochs (CARMENES, MAROON-X, HPF, or SPIRou) to confirm the post-2024 RV turnaround and lock `P` and `e` past one full cycle.
- **Gaia DR5 (`~10.5 yr` baseline):** Spans `~1.7` full orbital cycles and will directly separate the `~6 yr` mode from any wider tail.
