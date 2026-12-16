---
id: hip-48714-b-rotation-refutation
name: HIP 48714 b (GJ 373)
short_description: "AI-assisted (unreviewed): CARMENES activity, FF' lag & phase drift refute NEA-confirmed HIP 48714 b"
subtitle: "AI-assisted archival refutation (not yet peer-reviewed) · Stellar rotation proof for HIP 48714 b and long-term RV audit"
claim: >-
  AI-assisted analysis (not yet peer-reviewed) of 71 CARMENES DR1 spectra and 25 Keck/HIRES velocities refutes
  the NASA Exoplanet Archive-confirmed planet HIP 48714 b (P = 17.818 d, 22.9 M_earth) as stellar rotation,
  confirming Lafarga et al. (2021), while showing official CARMENES AVC and 14-yr HIRES baselines are flat.
claim_type: archival refutation
status: refuted
kind: exoplanet-refutation
uat:
  - "Exoplanets"
  - "Radial velocity"
  - "Stellar rotation"
  - "Stellar activity"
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
  scale_label: '20" (~210 AU at 10.5 pc)'
  figure: findings/assets/hip-48714-b-rotation-refutation/figure.webp
  figure_caption: >-
    CARMENES DR1, Keck/HIRES, and Gaia astrometry audit of HIP 48714 (GJ 373): (A) official AVC vs. raw RVC
    nightly zero-point drift, (B) Hα and Ca IRT 17.76 d rotation peaks, BIS anti-correlation, and −89.7° FF' lag,
    (C) 19-year multi-instrument RV baseline, and (D–F) Gaia DR4 astrometry splits, local frame-spin calibration,
    and outer-companion limits.
coords:
  ra_deg: 149.032898
  dec_deg: 62.785626
  epoch_mjd: 57936.375
identifiers:
  - HIP 48714
  - GJ 373
  - BD+63 869
  - Karmn J09561+627
  - Gaia DR4 1051547052218220160
summary_rows:
  - label: review status
    value: "AI-assisted refutation (unreviewed)"
    dim: "Confirms Lafarga et al. (2021) table flag; still pl_controv_flag = 0 in NEA"
  - label: target & claim
    value: "HIP 48714 b (Feng+2020: 17.818 d, 22.9 M_earth)"
    dim: "Active M0.0V star at d = 10.53 pc (G = 8.27, Ks = 5.20)"
  - label: rotation proof
    value: "Hα & Ca IRT peak at 17.75–17.76 d (FAP ~ 10⁻¹³–10⁻¹⁰)"
    dim: "Matches TESS P_rot = 16.9 d; FWHM & AVC share 18.6 d 1-yr alias"
  - label: spot physics
    value: "r(AVC, BIS) = −0.485; FF' lag = −89.7°; 4.2σ phase drift"
    dim: "Exact −90° spot derivative lag; −46.8° drift across 2016–2018; absent in HIRES"
  - label: long-term baseline
    value: "AVC (+1.09 m/s/yr), 14-yr HIRES (+0.58), HGCA (χ²=2.1) flat"
    dim: "Apparent CARMENES RVC trend was −2.11 m/s/yr nightly zero-point drift"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive (HIP 48714 b confirmed, pl_controv_flag = 0)"
    - "Feng et al. (2020, ApJS 246, 11); Lafarga et al. (2021, A&A 652, A28: Planet = No)"
    - "CARMENES DR1 (Ribas et al. 2023); CLS HIRES (Rosenthal et al. 2021); Brandt (2021) HGCA"
  notes: >-
    Lafarga et al. (2021) marked HIP 48714 b as Planet = 'No' in a sample table, but no dedicated refutation
    paper exists and NEA still lists it as uncontroversial. This entry documents the four quantitative
    CARMENES/HIRES proofs and clears an apparent long-term RVC slope as instrumental NZP drift.
reproduce:
  command: python3 findings/code/hip-48714-b-rotation-refutation/verify_offline.py
  files:
    - path: findings/code/hip-48714-b-rotation-refutation/verify_offline.py
      label: Zero-network verifier for Hα/Ca IRT rotation peaks, BIS correlation, FF' lag, phase drift, and NZP drift
    - path: findings/code/hip-48714-b-rotation-refutation/carmenes_dr1_gj373.csv
      label: 71 CARMENES DR1 epochs (AVC, RVC, Hα, Ca IRT 1–3, CCF_BIS, CCF_FWHM)
    - path: findings/code/hip-48714-b-rotation-refutation/hires_cls_gj373.csv
      label: 25 archival Keck/HIRES radial velocities (Rosenthal et al. 2021)
  data_inputs: >-
    CARMENES DR1 (Ribas et al. 2023, Karmn J09561+627); California Legacy Survey Keck/HIRES
    (Rosenthal et al. 2021); Brandt (2021) HGCA; ESA Gaia DR4 (1051547052218220160); TESS (Shan et al. 2024).
credit:
  observed_by: "CARMENES Consortium (DR1); W. M. Keck Observatory (HIRES/CLS); ESA Gaia (DR4) & Hipparcos"
  measured_by: "Ribas et al. (2023); Rosenthal et al. (2021); AI-assisted archival analysis by Joel Kronander (unreviewed)"
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Activity, line-shape, and phase-coherence diagnostics across 71 CARMENES DR1 spectra and 25 Keck/HIRES velocities refute the NASA Exoplanet Archive-confirmed planet HIP 48714 b (Feng et al. 2020; P = 17.818 d, 22.9 M_earth, still unflagged) as stellar rotational modulation, confirming its `Planet = "No"` table flag in Lafarga et al. (2021). Both official CARMENES `AVC` velocities (+1.09 ± 0.89 m/s/yr) and 14-year post-2004 Keck/HIRES velocities (+0.58 ± 0.43 m/s/yr) are also flat, with an apparent CARMENES trend traced to uncorrected nightly zero-point drift.

## Plain language

Dark starspots rotating across the face of an active red dwarf star can warp its spectral lines and mimic the steady gravitational tug of an orbiting planet. Four independent tests in public CARMENES spectra—strong magnetic-activity peaks at the exact 17.8-day period, line-shape distortions, a textbook quarter-cycle spot lag, and a drifting signal phase across three years—prove that the cataloged planet HIP 48714 b is actually the star's own rotation.

## Introduction

Although Lafarga et al. (2021) flagged the Feng et al. (2020) super-Neptune HIP 48714 b (GJ 373; P = 17.818 d, e = 0.50, 22.9 M_earth) as `Planet = "No"` in a sample table, no dedicated refutation has been published and the planet remains confirmed (`pl_controv_flag = 0`) in the NASA Exoplanet Archive.

## Methods

We analyzed all 71 public CARMENES DR1 spectra (2016.0–2018.3) alongside 25 archival Keck/HIRES velocities from the California Legacy Survey (2000–2019) and Brandt (2021) Hipparcos–Gaia astrometry. We computed Lomb–Scargle periodograms of nightly-zero-point-corrected `AVC` velocities and activity/line-shape indicators (`Hα`, `Ca IRT 1–3`, `CCF_BIS`, `CCF_FWHM`), measured the `AVC`–`Hα` phase lag at the rotation period, and tested season-to-season phase coherence at 17.818 d across 2016–2018. We also compared official `AVC` against uncorrected `RVC` velocities and post-2004 HIRES slopes to audit long-term radial-velocity trends.

## Results

Chromospheric `Hα` (**17.76 d**, FAP = 1.3 × 10⁻¹³) and all three `Ca IRT` lines (**17.75–17.76 d**, FAP ~ 10⁻¹⁰) peak directly at the claimed planet period (matching TESS rotation at 16.9 d), while `CCF_FWHM` and `AVC` share the 1-year alias near 18.6 d. Official `AVC` velocities anti-correlate strongly with line bisector span (**r = −0.485**, p = 1.8 × 10⁻⁵), lag `Hα` by **−89.7°** (matching the theoretical −90° `FF'` spot-derivative signature), drift in phase by **−46.8° ± 11.1° (4.2σ)** across 2016–2018, and show no 17.8 d signal in Keck/HIRES. Over longer baselines, official CARMENES `AVC` (+1.09 ± 0.89 m/s/yr after removing a −2.11 m/s/yr `RVC` zero-point drift), 14-year post-2004 HIRES (+0.58 ± 0.43 m/s/yr), and Hipparcos–Gaia proper-motion anomalies (χ² = 2.14) are all consistent with flat motion.

## Discussion & Conclusion

Together, these four spectroscopic diagnostics establish HIP 48714 b as a textbook stellar-rotation false positive that merits a controversial or retracted flag in the NASA Exoplanet Archive. Any future planet search around this active M0V star must simultaneously model ~17.8 d spot modulation and use nightly-zero-point-corrected velocities.
