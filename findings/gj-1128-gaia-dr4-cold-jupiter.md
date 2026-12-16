---
id: gj-1128-gaia-dr4-cold-jupiter
name: GJ 1128 (L 100-115 / LHS 271)
short_description: "AI-assisted (unreviewed): Gaia DR4 astrometry on 6.50 pc M4V GJ 1128 favors a ~1 M_Jup cold-giant candidate"
subtitle: "AI-assisted archival analysis (not yet peer-reviewed) · Gaia DR4 epoch astrometry, starspot-ceiling veto, and cold-Jupiter follow-up characterization"
claim: >-
  AI-assisted archival analysis (not yet independently peer-reviewed) of 78 Gaia DR4 epoch-astrometry transits
  (2014.86–2020.01) and 27 Gaia DR4 RVS epochs for the 6.50 pc M4.0V dwarf GJ 1128 (L 100-115 / LHS 271 /
  Gaia DR4 5243594081269535872) isolates a clean perspective-corrected sky acceleration of
  a_ra = +0.036 +/- 0.012 mas/yr^2, a_dec = +0.073 +/- 0.011 mas/yr^2 (a_tan = 0.082 +/- 0.012 mas/yr^2 =
  2.53 +/- 0.36 m/s/yr at PA = 26.1 +/- 8.0 deg; ln B = +12.45 +/- 0.20 over linear motion), consistent with
  the Gaia DR4 NearestStarsDynamics acceleration (0.0742 +/- 0.0068 mas/yr^2). The signal passes FoV1/FoV2
  splitting (1.1–1.5 sigma), a 78-transit jackknife, low 2*psi/3*psi scan harmonics (0.007/0.014 mas),
  background-star clearance (>=3.08" through 2020.01), and a first-principles starspot-ceiling veto
  (0.273 mas 5.2-yr sag is 4.37x larger than the 0.062 mas maximum shift of a 100%-dark stellar hemisphere).
  Combining Gaia DR4 astrometry with 27 flat Gaia RVS epochs (wRMS = 1.09 km/s, chi2/dof = 1.05) and archival
  HST/NICMOS imaging (Dieterich et al. 2012) yields a planetary-mass companion posterior of
  M_p = 0.97 (+1.49/-0.65) M_Jup (99.5% < 13 M_Jup; 95.8% < 5 M_Jup) at a = 6.91 (+3.37/-3.01) AU
  (sep ~ 1.06", K_1 ~ 23 m/s). No archival ESO high-resolution spectra exist; this is an unconfirmed
  astrometric follow-up candidate awaiting precision RVs or JWST/NIRCam imaging.
claim_type: archival characterization & follow-up candidate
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
  scale_label: '20" (~130 AU at 6.50 pc)'
  figure: findings/assets/gj-1128-gaia-dr4-cold-jupiter/figure.webp
  figure_caption: >-
    Gaia DR4 astrometric acceleration and companion characterization of GJ 1128 (AI-assisted, not yet peer-reviewed).
    (A) Along-scan position projected onto the PA = 26.1 deg acceleration axis separated by FoV1 (N=40) and FoV2 (N=38),
    compared against the maximum 100%-dark hemisphere starspot ceiling (+/-0.062 mas, 4.4x smaller than the observed 5.2-yr sag).
    (B) 2D sky acceleration posterior comparing all 78 transits, FoV1-only, FoV2-only, and Gaia DR4 NearestStarsDynamics,
    with perspective acceleration already subtracted.
    (C) Companion mass-separation posterior constrained by Gaia DR4 astrometry, 27 Gaia RVS epochs, and HST/NICMOS
    (Dieterich et al. 2012), overlaid with the minimum-mass curve M_min = a_perp r^2 / G and a 1-hr JWST F444W 5-sigma sensitivity curve.
    (D) 27 Gaia DR4 RVS single-epoch radial velocities ruling out a close stellar binary (slope = -0.21 +/- 0.15 km/s/yr).
coords:
  ra_deg: 145.692073
  dec_deg: -68.879515
  epoch_mjd: 57936.375
identifiers:
  - GJ 1128
  - L 100-115
  - LHS 271
  - Gaia DR4 5243594081269535872
  - 2MASS J09424635-6853060
summary_rows:
  - label: review status
    value: "AI-assisted follow-up candidate (unreviewed)"
    dim: "Astrometric acceleration only (no closed orbit or high-res RVs yet); not yet peer-reviewed"
  - label: host star
    value: "M4.0V, d = 6.503 pc (21.21 ly)"
    dim: "M_* = 0.1753 +/- 0.0045 M_sun, R_* = 0.2054 R_sun, G = 11.16, Ks = 7.037, Dec = -68.9 deg"
  - label: sky acceleration
    value: "0.082 +/- 0.012 mas/yr^2 (2.53 m/s/yr)"
    dim: "PA = 26.1 +/- 8.0 deg; ln B = +12.45 vs linear motion; matches DR4 NSD (0.0742 mas/yr^2, 10.9 sigma)"
  - label: companion posterior
    value: "0.97 (+1.49/-0.65) M_Jup at 6.9 AU (1.06\")"
    dim: "99.5% planetary (<13 M_Jup), 95.8% <5 M_Jup (HST/NICMOS + 27 Gaia RVS epochs constrained)"
  - label: null controls
    value: "5/5 passed (spot veto = 4.37x above limit)"
    dim: "FoV1/FoV2 (1.1–1.5 sigma), 78-pt jackknife, 2psi/3psi <=0.014 mas, neighbor >=3.08\" through 2020.0"
  - label: follow-up gap
    value: "0 archival ESO high-res spectra"
    dim: "Predicted K_1 ~ 23 m/s (16–84%: 8–56 m/s) & sep ~ 1.06\" — ideal for NIRPS/HARPS/ESPRESSO or 1-hr JWST"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive (0 confirmed planets)"
    - "ESA Gaia DR4 NearestStarsDynamics (acceleration flagged; no published orbit)"
    - "ESO Archive (0 HARPS, NIRPS, ESPRESSO, UVES, or CRIRES+ spectra)"
    - "HST/NICMOS Programs 7894 & 9485 (Dieterich et al. 2012 — no stellar/BD companion)"
    - "SIMBAD, Gaia DR3/DR4 NSS, RECONS"
  notes: >-
    GJ 1128 has no confirmed planets in the NASA Exoplanet Archive and no archival ESO high-resolution
    spectroscopy. Gaia DR4 NearestStarsDynamics reports a 10.85-sigma sky acceleration; this entry audits
    the underlying 78 epoch-astrometry transits, rules out starspot cycles and scan/crowding artifacts,
    and derives the HST+RVS-constrained cold-giant posterior.
reproduce:
  command: python3 findings/code/gj-1128-gaia-dr4-cold-jupiter/verify_offline.py
  files:
    - path: findings/code/gj-1128-gaia-dr4-cold-jupiter/verify_offline.py
      label: Zero-network verification script (sky acceleration, FoV split, jackknife, starspot veto, Gaia RVS bound, M_min)
    - path: findings/code/gj-1128-gaia-dr4-cold-jupiter/gaia_dr4_epochs.csv
      label: 78 Gaia DR4 transit-level along-scan astrometry epochs with FoV tags (2014.86–2020.01)
    - path: findings/code/gj-1128-gaia-dr4-cold-jupiter/gaia_dr4_rvs_epochs.csv
      label: 27 valid Gaia DR4 RVS single-epoch radial velocities
  data_inputs: >-
    ESA Gaia DR4 TAP & DataLink EPOCH_ASTROMETRY and RVS single-epoch velocities (source_id 5243594081269535872),
    Gaia DR4 NearestStarsDynamics, 2MASS, AllWISE, and HST/NICMOS Programs 7894 & 9485 (Dieterich et al. 2012).
credit:
  observed_by: "ESA Gaia mission (DR4); 2MASS; WISE; HST/NICMOS (Programs 7894 & 9485)"
  measured_by: "ESA DPAC (Gaia DR4 astrometry & RVS); Dieterich et al. (2012); AI-assisted archival analysis by Joel Kronander (unreviewed)"
---

> **Disclosure:** This is an **AI-assisted archival analysis** and has **not yet undergone independent peer review**. Only a constant 2D sky acceleration is measured across the 5.15-yr Gaia DR4 baseline (no measurable jerk or closed orbit yet, and zero archival ESO high-resolution spectra exist). GJ 1128 is submitted strictly as a vetted **astrometric cold-giant follow-up candidate**.

## 1. Host Star Properties

`GJ 1128` (`L 100-115` / `LHS 271` / `Gaia DR4 5243594081269535872`) is a bright, quiet southern M4.0V dwarf at `d = 6.5029 ± 0.0004 pc` (`21.21 ly`, `plx = 153.7785 ± 0.0086 mas`, `pm = (-75.65, +1128.65) mas/yr`, `v_r = +29.91 ± 0.27 km/s`).

| Property | Value | Source |
| :--- | :--- | :--- |
| Spectral type / Magnitudes | `M4.0V`, `G = 11.16`, `K_s = 7.037 ± 0.009` (`M_K = 7.971`) | Gaia DR4, 2MASS |
| Mid-IR colors | `W1 = 6.815`, `W2 = 6.627`, `W3 = 6.518` (`W1 - W2 = +0.188`) | AllWISE (normal photosphere) |
| Mass & Radius | `M_* = 0.1753 ± 0.0045 M_sun`, `R_* = 0.2054 ± 0.006 R_sun` | Mann et al. (2015, 2019) |
| Single-star CMD check | `ΔM_G = -0.14 mag` (no unresolved luminous binary excess) | Gaia DR4 |
| Angular radius / max spot shift | `θ_* = 0.1469 mas` → max 100%-dark hemisphere shift = `0.0623 mas` | First-principles upper bound |

## 2. Gaia DR4 Epoch Astrometry & Nested-Sampling Model Comparison

Using `78` clean Gaia DR4 along-scan transits (`2014.86–2020.01`, `5.15 yr`, `FoV1 = 40`, `FoV2 = 38`), exact 3D perspective acceleration `(+0.00071, -0.01062) mas/yr²` is subtracted before marginalizing the 6-parameter astrometric baseline (`dRA0, dDec0, dpmRA, dpmDec, dplx, dnu_eff`) with free astrometric jitter via `dynesty` nested sampling:

| Model | `ln Z` | `ln B` vs Null | Key Result |
| :--- | :---: | :---: | :--- |
| `M0_null` (linear 6-param + jitter) | `-5.93 ± 0.12` | `0.00` | Residual curvature unmodeled |
| **`M1_accel` (constant 2D acceleration)** | **`+6.52 ± 0.16`** | **`+12.45 ± 0.20`** | **`a_tan = 0.082 ± 0.012 mas/yr²` (`2.53 ± 0.36 m/s/yr`), `σ_jit = 0.064 mas`** |
| `M2_accel_jerk` (accel + jerk) | `+2.71 ± 0.18` | `+8.64 ± 0.22` | Disfavored vs `M1` (`ln B = -3.80`); zero measurable jerk |
| `M3_kepler` (`P ∈ [2, 100] yr` + RVS) | `+7.13 ± 0.13` | `+13.06 ± 0.17` | Consistent with wide cold giant (`a ~ 6.9 AU`) |

- **2D acceleration vector (`M1_accel`):** `a_ra = +0.0359 ± 0.0121 mas/yr²`, `a_dec = +0.0731 ± 0.0112 mas/yr²`, magnitude **`a_tan = 0.0821 ± 0.0116 mas/yr²`** (`2.53 ± 0.36 m/s/yr`) at `PA = 26.1 ± 8.0°`. This agrees with the Gaia DR4 `NearestStarsDynamics` catalog acceleration (`0.0742 ± 0.0068 mas/yr²`, `10.85σ`).

## 3. Companion Mass–Separation Constraints

Combining Gaia DR4 astrometry with 27 Gaia DR4 RVS single-epoch velocities (`mean = +30.42 km/s`, `wRMS = 1.09 km/s`, `χ²/ν = 1.05`, linear slope `-0.21 ± 0.15 km/s/yr`, ruling out short-period stellar binaries) and archival HST/NICMOS high-contrast imaging (`Programs 7894 & 9485`, Dieterich et al. 2012, excluding stellar companions down to `0.25"` and `>45 M_Jup` brown dwarfs beyond `0.45"`):

| Parameter (`M3_kepler` + RVS + HST/NICMOS) | Median (`16–84%`) | `5–95%` Interval |
| :--- | :---: | :---: |
| Companion mass `M_p` (`M_Jup`) | **`0.97 (+1.49 / -0.65)`** | `0.13 – 4.76` |
| Planetary mass probability (`< 13 M_Jup`) | **`99.5%`** (`95.8% < 5 M_Jup`) | — |
| Semi-major axis `a` (AU) | `6.91 (+3.37 / -3.01)` | `2.59 – 11.53` |
| Projected separation `ρ` (arcsec at `6.50 pc`) | **`1.06" (+0.52" / -0.46")`** | `0.40" – 1.77"` |
| Orbital period `P` (yr) | `43.3 (+35.1 / -24.9)` | `10.0 – 92.6` |
| Predicted RV semi-amplitude `K_1` (m/s) | `22.8 (+33.7 / -15.2)` | `4.1 – 106.6` |

Model-independently, `M_min(r) = a_perp r² / G` gives `0.13 M_Jup` at `3 AU` (`0.46"`), `0.35 M_Jup` at `5 AU` (`0.77"`), `0.69 M_Jup` at `7 AU` (`1.08"`), and `1.41 M_Jup` at `10 AU` (`1.54"`).

## 4. Null Controls & False-Positive Checks

1. **First-principles starspot-cycle veto:** Although GJ 1128 exhibits low-level optical variability on ~5-yr timescales in RECONS monitoring, its physical angular radius is only `θ_* = 0.1469 mas`. Even an unphysical 100%-black hemisphere shifts the photocenter by at most `(4 / 3π) θ_* = 0.0623 mas` — **`4.37×` smaller** than the observed `0.273 ± 0.038 mas` astrometric sag across the 5.15-yr baseline.
2. **Gaia FoV split:** `FoV1` (`N = 40`: `a_ra = +0.019 ± 0.017`, `a_dec = +0.055 ± 0.018 mas/yr²`) and `FoV2` (`N = 38`: `a_ra = +0.054 ± 0.018`, `a_dec = +0.081 ± 0.016 mas/yr²`) agree within `1.1–1.5σ` on both axes.
3. **78-transit leave-one-out jackknife:** Dropping any single transit keeps `|a_tan| ∈ [0.0748, 0.0913] mas/yr²` (no single-epoch outlier drives the signal).
4. **Scan-angle harmonics:** `2ψ` and `3ψ` harmonic amplitudes on acceleration residuals are `0.0071 mas` and `0.0140 mas` (`<20%` of the `0.064 mas` jitter floor), ruling out bright-star LSF or unresolved-blend scan systematics.
5. **Background-star trajectory:** The nearest Gaia DR4 source (`5243594081263121792`, `G = 17.82`, `ΔG = 6.66 mag`) remained `≥ 3.08"` away throughout the entire DR4 epoch window (`2014.86–2020.01`). *(Note: GJ 1128's `+1.13"/yr` northward proper motion carries it past this faint star in `2022–2023`, which must be masked in future Gaia DR5 reductions.)*

## 5. Follow-Up Needed

- **Precision radial velocities (zero archival ESO spectra exist):** At `Dec = -68.9°`, `G = 11.16`, `K_s = 7.04`, GJ 1128 is directly accessible to **NIRPS**, **HARPS**, or **ESPRESSO**. Expected RV drift is `~1–8 m/s/yr` (`K_1 ~ 23 m/s`), detectable over a 2–3 yr baseline to confirm a planetary mass and break orbital degeneracies.
- **Direct imaging:** The median predicted separation (`~1.06"`) sits outside JWST NIRCam `MASK335R` (`IWA = 0.63"`), where a ~1-hr `F444W` observation reaches `~0.3–0.4 M_Jup` (3–5 Gyr), covering the majority of the `M_p ~ 1 M_Jup` posterior.
