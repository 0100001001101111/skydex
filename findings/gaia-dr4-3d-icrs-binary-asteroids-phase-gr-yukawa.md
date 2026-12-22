---
id: gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa
name: "Gaia DR4 Solar System Archive: 128 Split-Epoch Binary Asteroids, Solar-Phase Dark-Comet Catch & GR/Yukawa Bounds"
short_description: "Gaia DR4 3D ICRS search finds 128 split-epoch binary asteroids, fixes phase-angle dark-comet bias, and tests GR/Yukawa"
subtitle: "436,550 SSOs · 60.54M CCD obs · 157 Gold binaries (128 split-epoch beyond DPAC-718) · c_phase dark-comet catch · GR beta_PPN & Yukawa"
claim: "A full-archive analysis of all 436,550 ESA Gaia DR4 Solar System objects (60.54M CCD observations reduced to 8,283,838 transits) identifies 157 Keplerian-vetted Gold binary asteroid candidates (F >= 20.0 vs. 500-null max 17.83) via a 3D inertial ICRS photocentre model—blindly recovering 11 confirmed Johnston's Archive binaries (led by (136199) Eris–Dysnomia at P = 15.78 d, F = 70.7, a_phot = 8,972 km, r_split = +0.89), 8 additional Gaia DR4 DPAC-718 matches, and 138 candidates beyond DPAC-718 of which 128 (92.8%) pass 2014–2017 to 2017–2020 split-epoch phase coherence (r_split >= 0.50, >= 3 apparitions). A 7,302-orbit DE440s + 1PN sweep uncovers a solar phase-angle photocentre systematic that makes 77% (46/60) of large inert MBAs and (433) Eros (+5.6 sigma) mimic +7 sigma outward A1 > 0 dark-comet accelerations; marginalizing c_phase zeroes the bias (0/394 inert controls), yielding zero standalone-DR4 NEA/Mars-crosser dark comets, one MBA outlier ((1104) Syringa, A3 = +5.06e-13 AU/d^2, +5.6 sigma), a 96-NEA GR test beta_PPN - 1 = -0.00315 +/- 0.00561 (-0.56 sigma), and Yukawa 95% CL bounds down to |alpha_Y| < 1.17e-9 at lambda = 0.50 AU."
claim_type: archival survey
status: verified
kind: archival-survey
uat:
  - Asteroids
  - Main belt asteroids
  - Near-Earth objects
  - General relativity
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/fig1_binary_asteroids_keplerian.webp
  figure_caption: "Gaia DR4 3D ICRS binary wobble F-statistics vs. 500 shuffled nulls and Keplerian mass-period corridor across 157 Gold binaries"
  crosshair: false
  cutout_label: "Gaia DR4 3D ICRS binary wobble detections vs. 500 nulls and Keplerian corridor"
  scale_label: "436,550 SSOs · 60.54M CCD obs · 157 Gold binaries (128 split-epoch beyond DPAC-718)"
  cutouts:
    - src: findings/assets/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/fig1_binary_asteroids_keplerian.webp
      label: "3D ICRS binary wobble F-statistics vs. 500 shuffled nulls and Keplerian mass-period consistency (157 Gold binaries)"
    - src: findings/assets/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/fig3_binary_wobble_gallery.webp
      label: "Observed vs. 3D ICRS model along-scan wobble across 2014–2020 for Eris–Dysnomia, Kodai, and six beyond-DPAC binaries"
    - src: findings/assets/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/fig2_phase_calibration_gr_yukawa.webp
      label: "Zero-bias c_phase calibration across 7,302 orbits, 96-NEA GR beta_PPN precession test, and 38-NEA Yukawa bounds"
coords: null
identifiers:
  - "Gaia DR4 SsoObservation / SsoSource"
  - "(15950) Dallago"
  - "(52271) Lecorbusier"
  - "(77865) 2001 RC146"
  - "(12224) Jimcornell"
  - "(19494) Gerbs"
  - "(1151) Ithaka"
  - "(1710) Gothard"
  - "(3514) Hooke"
  - "(1104) Syringa"
  - "(3200) Phaethon"
summary_rows:
  - label: Archive swept
    value: "436,550 SSOs · 60.54M CCD obs"
    dim: "8,283,838 transits · 11,150 excess-scatter SSOs × 24,000 freqs in 72.2 s"
  - label: Gold binaries
    value: "157 total · 128 split-epoch beyond DPAC"
    dim: "F >= 20 (500-null max 17.83) · 11 Johnston known + 8 DPAC-718 + 138 beyond (92.8% coherent)"
  - label: Phase-angle catch
    value: "46/60 (77%) large MBAs mimic +7σ A1"
    dim: "c_phase brings 394 inert controls to +0.17 ± 1.12σ (0/394 jackknife FPs)"
  - label: Non-grav / GR
    value: "β_PPN − 1 = −0.00315 ± 0.00561 (−0.56σ)"
    dim: "96 NEAs (χ²/dof = 126.5/95); 0 NEA dark comets; (1104) Syringa A3 = +5.6σ"
  - label: Yukawa 95% CL
    value: "|α_Y| < 1.17 × 10⁻⁹ at λ = 0.50 AU"
    dim: "38 top NEAs marginalized over A2 + c_phase across 0.1–10 AU (χ²_ν = 0.62–0.80)"
credit:
  observed_by: "ESA Gaia Mission (Gaia DR4 Solar System Archive: SsoObservation, SsoSource, SsoReflectanceSpectrum)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan); cross-checked against Johnston's Archive, Gaia Collaboration (Tanga et al. 2026, arXiv:2612.04628), Liberato et al. (2024), and prior Skydex Gaia DR4 asteroid entries by Varun Mathur (@twobitapps)"
data:
  survey: "ESA Gaia DR4 Solar System Archive"
  release: "Gaia DR4 (December 2026; 80 SsoObservation + 20 SsoSource + 20 SsoReflectanceSpectrum Parquet files)"
  usage_rules: "Public non-embargoed ESA Gaia DR4 archive products and JPL DE440s planetary ephemerides."
known_check:
  date: "2026-12-22"
  sources:
    - "Johnston's Archive binary/multiple minor planets (588 known systems)"
    - "Gaia DR4 DPAC satellite tables (gaiadr4.astrometric_satellite_detections + astrometric_satellite_phys_model, 718 unique asteroids; Gaia Collaboration, Tanga et al. 2026, arXiv:2612.04628)"
    - "JPL Small-Body Database (SBDB) and Seligman et al. (2024) dark-comet catalog"
    - "Skydex full archive dedup audit across all 2,903 Markdown findings and follow-ups plus open PRs"
  result: "Among 157 Keplerian-vetted Gold binary asteroids: 11 blindly recover confirmed Johnston's Archive binaries ((136199) Eris–Dysnomia, (25251) 1998 UL25, (4337) Arecibo, (1803) Zwicky, (3221) Changshi, (6244) Okamoto, (6186) Zenon, (9069) Hovland, (1338) Duponta, (10044) Squyres, (6016) Carnelli), 8 match additional Gaia DR4 DPAC-718 entries (led by (6217) Kodai), and 138 lie beyond DPAC-718 (128 pass split-epoch coherence). Zero of the 138 beyond-DPAC candidates (0/128 split-epoch) appear in prior Skydex binary-asteroid entries (existing entries cover (10757) 1990 SF3, (523727) 2014 NW65, and Varun Mathur's @twobitapps DR4 mass/null audits on (87) Sylvia and (88) Thisbe). Direct VizieR lookup for Liberato et al. (2024, Gaia DR3, 358 candidates) was unreachable during packaging, so novelty counts are anchored strictly against Johnston's Archive, Gaia DR4 DPAC-718, and Skydex; bright main-belt targets such as (15950) Dallago have prior DR3 GaiaMoons attention and are now split-epoch verified in 3D ICRS DR4 astrometry."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/reproduce.py
      label: Zero-dependency offline verifier for all 157 Gold binaries, 128 split-epoch recoveries, phase-angle controls, GR beta_PPN ensemble, and Yukawa bounds
    - path: findings/code/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/binary_asteroids_vetted.csv
      label: Complete catalog of 157 Keplerian-vetted Gold binary asteroids with 3D ICRS periods, F-statistics, DPAC-718 flags, and split-epoch r_split
    - path: findings/code/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/gr_beta_neas.csv
      label: Per-object GR beta_PPN - 1 and Yarkovsky A2 measurements across 96 precision near-Earth asteroids
    - path: findings/code/gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa/survey_summary.json
      label: Machine-readable archive counts, 500-null statistics, 7,302-orbit c_phase control summary, (1104) Syringa outlier metrics, and 12-scale Yukawa exclusion curve
  data_inputs: "Public ESA Gaia DR4 SsoObservation (80 files), SsoSource (20 files), SsoReflectanceSpectrum (20 files), gaiadr4.astrometric_satellite_detections / astrometric_satellite_phys_model, and JPL DE440s."
---

## Plain-language summary

Analyzing all 436,550 asteroids and Solar System bodies in ESA's Gaia Data Release 4 (60.54 million CCD measurements), we modeled binary-asteroid photocentre wobble directly in 3D inertial space rather than on the rotating sky plane, uncovering 128 phase-coherent binary asteroid candidates missed by the mission's single-apparition satellite catalog. We also discovered that unmodeled sunlight-crescent photocentre shifts make 77% of large ordinary asteroids mimic outward "dark-comet" thrusts, and after removing that systematic we verified Einstein's general relativity and constrained Yukawa fifth forces across 96 near-Earth asteroids.

## Introduction

Gaia DR4's 5.5-year baseline (2014–2020) achieves sub-milliarcsecond along-scan (AL) astrometry across hundreds of thousands of minor planets, enabling blind searches for asteroid moons, non-gravitational outgassing, and relativistic precession. Because main-belt asteroids traverse 360° in Right Ascension over 5.5 years, 2D sky-plane wobble models suffer geometric frequency splitting and single-apparition searches (such as DPAC's 718-object satellite table; Gaia Collaboration, Tanga et al. 2026, arXiv:2612.04628) miss wider multi-day to multi-week companions, while non-gravitational orbit fits can be biased by solar phase-angle photocentre shifts.

## Methods

We reduced 100% of Gaia DR4 `SsoObservation` (`60,542,356` CCD rows across `436,550` unique Solar System objects) into `8,283,838` inverse-variance-weighted transit epochs (`0.000000 mas` AL scan-angle parity; empirical normalized residual MAD `1.088`; noting that `phase_angle` is stored in radians despite TAP degree metadata). Formulating the light-time-corrected photocentre orbit in 3D inertial ICRS coordinates (`A, B in R^3`) keeps the AL projection strictly linear in six constant parameters across all apparitions. We executed batched `6x6` Gram-matrix solves for all `11,150` excess-scatter objects (`chi2_red >= 1.45`, `N_tr >= 28` out of `114,489` objects) across `24,000` frequencies (`f in [0.01, 3.65] d^-1`, `P in [6.58 h, 100 d]`, excluding Gaia's `6.00 h` spin alias) in `72.2 s` on GPU, followed by FP64 QR nuisance polishing. False-alarm calibration used `500` transit-time-shuffled excess-scatter nulls (`F_med = 5.69`, `p99 = 14.41`, `F_max = 17.83`) plus out-of-sample split-epoch validation (training on 2014–2017 to predict 2017–2020).

For non-gravitational accelerations (`A1, A2, A3`), general relativity (`beta_PPN`), and Yukawa fifth forces (`alpha_Y`, `lambda`), we propagated DE440s (Earth–Moon separated) + 1PN + Klioner (2003) finite-distance light-deflection variational Jacobians with IAU 2006 TCB-to-TDB conversion (`0.029 mas` parity on `(1566) Icarus`) across `7,302` orbits (`413` NEAs, `1,990` Mars-crossers, `4,505` high-`e` MBAs, and `394` inert controls), marginalizing a solar-crescent photocentre term `c_phase * sin(alpha) * (u_sun . u_AL) / Delta`. Synthetic `A1`, `A2`, and `Delta beta_PPN = +0.05` injections recovered exact `ratio = 1.0000`.

## Results

**1. 3D ICRS Binary Asteroids (`157` Gold, `128` Split-Epoch Coherent Beyond DPAC-718).** Requiring `F >= 20.0`, `P < 95 d`, non-1-day alias, single-transit dominance `< 35%`, shape-wobble floor `a_phot / R_est >= 0.35`, and Keplerian upper bound `a_phot / R_est <= 2.6 * (P_h/10)^(2/3)` yields `157` Gold binaries (`binary_asteroids_vetted.csv`). Eleven blindly recover Johnston's Archive knowns—led by `(136199) Eris–Dysnomia` (`P = 15.78 d` vs. published `15.7859 d`, `F = 70.7`, `dchi2 = 2,211.6`, `a_phot = 8,972 km`, `r_split = +0.89`), `(25251) 1998 UL25` (`F = 55.7`, `r_split = +0.92`), `(4337) Arecibo`, `(1803) Zwicky`, `(3221) Changshi`, `(6244) Okamoto`, `(6186) Zenon`, `(9069) Hovland`, `(1338) Duponta`, `(10044) Squyres`, and `(6016) Carnelli`—and `8` match additional DPAC-718 entries (led by top-ranked `(6217) Kodai`, `F = 76.8`, and `(13558) 1992 PR6`, `F = 65.0`). Of the `138` candidates beyond DPAC-718, `128` (`92.8%`) pass split-epoch coherence (`r_split >= 0.50`, `>= 3` apparitions; `P = 0.55–81.7 d`, median `10.8 d`):

| Asteroid | N_tr (App.) | P_orb [d] | F_3D | a_phot [km] (a/R) | r_split | RMS [mas] |
|---|---:|---:|---:|---:|---:|---:|
| (15950) Dallago | 62 (7) | 33.79 | 75.7 | 15.24 (6.65) | +0.898 | 3.22 -> 1.26 |
| (77865) 2001 RC146 | 75 (9) | 6.72 | 61.5 | 8.42 (3.37) | +0.812 | 2.23 -> 0.94 |
| (52271) Lecorbusier | 60 (8) | 30.82 | 58.7 | 9.43 (4.63) | +0.898 | 1.74 -> 0.54 |
| (12742) Delisle | 50 (8) | 7.20 | 51.4 | 12.51 (2.88) | +0.703 | 1.59 -> 0.61 |
| (3514) Hooke | 96 (7) | 3.99 | 46.5 | 8.08 (1.46) | +0.781 | 1.22 -> 0.59 |
| (12224) Jimcornell | 54 (8) | 2.64 | 44.9 | 14.07 (6.89) | +0.902 | 2.24 -> 1.06 |
| (19494) Gerbs | 37 (9) | 35.31 | 42.1 | 64.64 (19.48) | +0.901 | 6.83 -> 1.62 |
| (1151) Ithaka | 32 (8) | 20.33 | 41.8 | 6.28 (2.38) | +0.858 | 1.57 -> 0.57 |
| (1710) Gothard | 60 (7) | 15.26 | 37.6 | 9.51 (3.13) | +0.842 | 2.31 -> 1.04 |

**2. Solar-Phase Dark-Comet Mimicry & Non-Gravitational Bounds.** Omitting `c_phase` makes `46/60` (`77%`) of large inert MBAs (`D > 50 km`) and `(433) Eros` (`+5.6 sigma`) mimic `+7 sigma` (`median +6.95 sigma`) outward radial `A1 > 0` dark-comet thrusts, whereas small inert MBAs show `0/60` (`+0.22 sigma`). Marginalizing `c_phase` restores zero bias across all `394` inert controls (`198` large: `A1_z = +0.17 +/- 1.12`, `A2_z = -0.06 +/- 1.12`; `196` small: `A1_z = +0.03 +/- 1.13`, `0/394` jackknife false positives). Across `413` NEAs and `1,990` Mars-crossers, standalone DR4 yields `0` jackknife-verified `|z(A1)| > 5` dark comets (`|A1| <~ 2e-11 AU/d^2`). On `(3200) Phaethon`, non-linear fitting recovers `A2 = (-2.90 +/- 0.94)e-14 AU/d^2` (`-3.1 sigma`), while the sole jackknife-verified MBA outlier is `(1104) Syringa` (`A3 = +5.06e-13 AU/d^2`, `+5.6 sigma`, `JK_min = 3.6 sigma`, `RMS 0.70 -> 0.56 mas`).

**3. General Relativity & Yukawa Bounds.** Across `96` precision NEAs (`gr_beta_neas.csv`), inverse-variance weighting gives `beta_PPN - 1 = -0.00315 +/- 0.00561` (`-0.56 sigma`, `chi2/dof = 126.5/95`), or `+0.01202 +/- 0.01077` (`+1.12 sigma`) excluding `(3200) Phaethon`. Across `38` top NEAs over `12` scales (`0.1–10 AU`, `chi2_nu = 0.62–0.80`), 95% CL Yukawa limits reach `|alpha_Y| < 1.17e-9` at `lambda = 0.50 AU` (`< 1.33e-9` at `0.30 AU`, `< 1.64e-9` at `1.00 AU`, `< 3.08e-9` at `2.00 AU`).

## Discussion

Zero of the `138` beyond-DPAC binaries (`0/128` split-epoch) appear in prior Skydex entries, complementing Varun Mathur's (`@twobitapps`) DR4 mass-model audits and single-apparition binary null by recovering coherent multi-apparition `P = 0.55–81.7 d` orbits. Key caveats: circular 3D harmonics approximate eccentric moons, `80` raw `F >= 20` hits outside the Keplerian corridor and `10` beyond-DPAC systems failing split-epoch coherence were excluded from the `128` sample, and standalone DR4 arcs cannot recover faint short-arc dark comets (`(139359)` and `(152667)` have only `14` and `8` DR4 transits) without ground astrometry. Decisive next tests are stellar occultations and light-curve campaigns on the lead beyond-DPAC binaries (`(15950) Dallago`, `(52271) Lecorbusier`, `(12224) Jimcornell`, `(19494) Gerbs`, `(77865) 2001 RC146`) plus long-period companion or perturbation follow-up of `(1104) Syringa`.
