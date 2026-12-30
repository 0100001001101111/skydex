---
id: jwst-venus-remaining6-dja-v46-z14-frontier-null
name: Completing the 43-Cluster Cycle 4 JWST VENUS 10-Band Frontier & DJA NIRSpec v4.6 (+19.1k) z > 14.44 Audit with Source-Plane Lensing Completeness
short_description: Audit of all 6 remaining 10-band VENUS clusters (43/43 complete) + 19,111 new DJA v4.6 spectra yields 0 z>14.44 galaxies
claim: Completing all 43/43 public 10-band Cycle 4 JWST VENUS (GO-6882) lensing clusters by auditing the remaining 6 untouched 10-band observations (5 strictly zero-overlap clusters = 33.53 arcmin² plus multi-PA MS0451-0305 = 40.26 arcmin²; 16,443 +SCI / 29,032 -SCI detections; 3,600 real-pixel photometric + 3,600 end-to-end morphological injections) together with all +19,111 newly released DJA NIRSpec v4.6 delta spectra (+12,667 PRISM; 589 blind 1D SPEC1D fits; 400 real-noise injections) yields 0 novel vetted z > 14.44 galaxies, while delivering the first WCS-projected HLSP source-plane strong-lensing VENUS UVLF limits down to M_UV = -19.0 (Phi_95 < 6.00e-5 to 4.47e-3 Mpc^-3 mag^-1 at z = 14.5-17.5).
claim_type: null-result
status: finding
kind: high-redshift-null-constraint
topic: extragalactic
moving: false
hunt: redshift-frontier-z14
uat:
- High-redshift galaxies
- Lyman-break galaxies
- Strong gravitational lensing
- Luminosity function
- James Webb Space Telescope
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-30'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/jwst-venus-remaining6-dja-v46-z14-frontier-null/figure.webp
  figure_caption: 'Final 6 VENUS clusters + DJA v4.6 delta: (A) blind controls, (B) refuted Stage-3 impostors, (C) E2E completeness, (D) source-plane UVLF.'
summary_rows:
- label: Remaining VENUS 10-band
  value: 6 clusters (40.26 arcmin²; 5 strict core = 33.53 arcmin²; 43/43 complete)
- label: DJA NIRSpec v4.6 delta
  value: +19,111 new spectra (+12,667 PRISM; 589 blind SPEC1D; 0 novel z>14.44)
- label: Blind detections & null
  value: 16,443 +SCI / 29,032 -SCI (0 vetted z>14.44; 0 negative FPs)
- label: Source-plane UVLF (z~16)
  value: Phi_95 < 6.00e-5 (-22.5) to 4.47e-3 (-19.0 Mpc^-3 mag^-1; 24.69 arcmin² src)
reproduce:
  command: python3 -I findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/reproduce.py
  files:
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/reproduce.py
    label: Pure-stdlib offline verifier checking frozen tables, 43-cluster dedup, and Planck 2018 lensing UVLF
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/data/venus_6clusters_audit.csv
    label: Per-cluster 10-band VENUS footprint, empirical RMS, +SCI/-SCI funnel, and end-to-end completeness
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/data/venus_stage2_dither_dq.csv
    label: Native Stage-2 _cal.fits BZERO-decoded uint32 DQ=4194308 and Half-A/Half-B dither-split receipts
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/data/venus_source_plane_uvlf.csv
    label: Planck 2018 unlensed, source-plane lensed, systematic-bracket, and caustic-capped UVLF limits
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/data/dja_v46_delta_summary.json
    label: Complete DJA NIRSpec v4.6 delta audit, 8 SPEC1D benchmarks, 10 raw survivors, and 400 injections
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/data/sed_controls_and_dedup.json
    label: Pre-unblinding SVO controls, NRCBLONG DQ=4097 census, WCS HLSP check, and 43-cluster ledger
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/data/lensing_mu_histograms.json
    label: Compact 60-bin WCS-projected magnification histograms for offline Planck 2018 V_eff recomputation
  - path: findings/code/jwst-venus-remaining6-dja-v46-z14-frontier-null/data/manifest_sha256.json
    label: Frozen file-integrity manifest and byte sizes for all audit tables
  data_inputs: Public STScI AWS S3 JWST GO-6882 Stage-3 _i2d.fits and Stage-2 _cal.fits, MAST HLSP RELICS/CLASH kappa & gamma lens maps, SVO NIRCam filter profiles, and DJA NIRSpec v4.4 & v4.6 catalogs plus SPEC1D FITS.
credit:
  observed_by: JWST Cycle 4 VENUS (GO-6882, PI Fujimoto), DJA NIRSpec v4.6 (msaexp), MAST HLSP RELICS/CLASH
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)'
data:
  survey: JWST NIRCam 10-band (GO-6882 VENUS) & JWST NIRSpec (DJA v4.6)
  release: Public STScI archive GO-6882 (2025-2026 releases), DJA NIRSpec v4.6, MAST HLSP CLASH/RELICS
  usage_rules: Public archival data only; no proprietary observations used
known_check:
  date: '2026-12-30'
  sources: Live skydex.org/llms.txt (all 9 prior redshift-frontier-z14 entries), live arXiv API, live OpenAlex API, MAST CAOM, and STScI public archive
  result: 100% disjoint from all 37 prior 10-band VENUS clusters (min sep 190.3 arcmin) and all 80,367 DJA v4.4 spectra; 5 core clusters have 0 prior Skydex/DJA coverage, while GO-6882 o022 provides the first 10-band multi-PA (PA_V3=266.06 deg) VENUS audit of MS0451-0305 (completing 43/43 public 10-band GO-6882 clusters).
---

## Evidence

We close two untouched `redshift-frontier-z14` frontiers with blind-calibrated competing-model pipelines:

1. **Remaining 6/43 Public 10-Band Cycle 4 JWST VENUS (`GO-6882`) Clusters:** Diffing 59 public `GO-6882` observations (43 10-band) against 37 prior clusters leaves **6 untouched 10-band clusters** (`min sep = 190.3'`): 5 strictly zero-overlap (`o015 MACSJ0308+2645`, `o017 MACSJ0329-0211`, `o039 SMACSJ2031-4036`, `o042 MS2137-2353`, `o044 MACSJ2214-1359`; `33.53 arcmin²`) plus multi-PA `o022 MS0451-0305` (`PA_V3=266.06°` vs. `68.91°` `PID 5058`; `40.26 arcmin²` inside `2.0"`-eroded 5-band masks using SW `1/ERR^2` proxy `~6.7` vs. `~8.60 arcmin²` F277W `relWHT>=0.50`). SVO controls passed `6/6` (`MoM-z14` `+4.79`, `JADES-GS-z14-0` `+41.65` vs. `CEERS-93316` `−7.29`, VENUS impostors `−11.73` to `−17.49`). Using `1,000` blank apertures/band/cluster (`F356W 5σ=27.73–27.86 AB` EE-corrected; `f_corr=1.36–1.55`), symmetric `+SCI`/`−SCI` detection, dual-lane dropout cuts (`z=14.44–15.5`, `15.5–22.0`), outer-sky checks, and Stage-2 `_cal.fits` `uint32` DQ + Half-A/B splits, **`0` vetted `z > 14.44` galaxies survive (`0 / 16,443` `+SCI`; `0 / 29,032` `−SCI`)**.
2. **`DJA NIRSpec v4.6` Delta (`+19,111` Beyond `v4.4`):** Diffing `v4.6` (`99,478`; `47,616` PRISM) against `v4.4` (`80,367`; `34,949` PRISM) gives **`+19,111` new files (`+12,667` PRISM)**. Because `z_best` misclassifies `JADES-GS-z14-0` (`jades-gds13-v4_prism-clear_1287_183348`) at `z_best=3.47` via its `0.36"` neighbor, our 4-lane screen admits all ungraded or `z_best<12` red breaks regardless of `grade` or SW flux, fitting **`589` unique PRISM `SPEC1D` FITS** with 5 competing models. This genuinely recovers `JADES-GS-z14-0` (`GTO-1287`, `z=14.35`, `ΔBIC=+88.10`) blind inside the shortlist alongside `MoM-z14` (`GO-5224`, `z=14.50`, `+64.74`) and `JADES-GS-z14-1` (`GO-5997`, `z=14.05`, `+21.35`), rejecting `CEERS-93316` (`−2,433.1`) and `COSMOS_35731` (`capers-cos10-v4_prism-clear_6368_39810`, `−1,557.2`); the neighbor-blended `GO-5997` slit of `JADES-GS-z14-0` yields `−77.02` (`+12.1σ` blue leak). All `10` raw `ΔBIC>=+6` survivors resolve: `4` known `z~14` controls (`JADES-GS-z14-0`, `MoM-z14`, `JADES-GS-z14-1` × 2), `3` Orion/NGC 2024 YSO/BDs (`|b|=16.3°–19.4°`), `2` `z=11.72–12.92` galaxies, and `1` truncated-blue `z=1.23` spectrum (`0` novel `z>14.44`). Zero of `22` untestable published `z>14.5` candidates gained target-centered `v4.6` spectra (`cos-barrufet-obs1-v4` `0.50"` from `COSMOS_107923` confirms the `z=5.235` neighbor, `−664.8`).

Two instrumental findings sharpen JWST high-`z` vetting:
- **Airy spike-tip trap (`MACSJ0308+2645_POS_49_370`, pre-erosion edge diagnostic `POS_SPIKETIP_DEMO`, `relWHT=0.501`):** A one-sided spider spike (`2.2"` from a bright star) grows with wavelength (`θ∝λ`), faking a `z=15.75` (`ΔBIC=+21.63`) break that passes `3/3` Stage-2 Half-A/B splits (`F356W +10.07σ/+9.32σ`, `94.2 px` shift, `DQ=0`).
- **`DQ=4194308` closure in 2026 VENUS `NRCBLONG`:** Decoding all `4,194,304` `uint32` DQ pixels of `jw06882022001_06101_00001_nrcblong_cal.fits` (`MS0451-0305`) with FITS `BZERO=2147483648` yields **`0` `DQ=4194308` pixels**; both `PID 5058` pixels `(31,1554)` and `(79,715)` carry exact **`DQ=4097` (`DO_NOT_USE=1`+`WARM=4096`)**.

## Measured

| Metric | Value | Notes |
|---|---|---|
| VENUS 10-band area | `40.26 arcmin²` (`33.53` core-5) | `43/43` public 10-band `GO-6882` complete |
| Blind funnel | `16,443` `+SCI` → `25` phys → `0` | `−SCI`: `0/29,032` (`1` halo trough, `c444=4.03`) |
| E2E completeness | `C_full=63.0–41.4%` (`25.5–27.0`) | `SEP`+PSF+SED; `−21.2 pp` vs. `C_clean=84.3%` |
| DJA `v4.6` delta | `+19,111` (`+12,667` PRISM) → `0` | `589` `SPEC1D`; `200+200` (`93.8/86.4/49.4%`) |
| Source-plane area | `24.69 arcmin²` (`1.41` `3<=μ<=20`) | WCS→HLSP `glafic`/`zitrin` (`−9.4%`) + 50/50 SIE |

## Inferred

For `0` survivors (`−ln(0.05)=2.9957`), calibrated image-plane 95% CL bounds using end-to-end `C_full` (`60.7%` at `26.5`, `41.4%` at `27.0`) are **`Σ_95 < 0.1225`** (`m_UV<=26.5`) and **`< 0.1796 arcmin⁻²`** (`<=27.0`; core-5 `<0.2145`). Projecting searched footprints onto HLSP `κ, γ` WCS grids (`o015` `53.8%` `glafic` vs. `49.3%` `zitrin`; `o017` `59.6%` `CLASH`) plus symmetric `50%/50%` Module-A/B SIE for the 4 non-HLSP clusters (`μ>20` caustics excluded) under Planck 2018 (`H0=67.4, Ω_m=0.315`, `z=14.5–17.5`) gives WCS-projected VENUS UVLF limits: bright-end contraction (`40.26->24.69 arcmin²`) shifts `M_UV=−22.5` from `3.67e-5` to **`6.00e-5 Mpc⁻³ mag⁻¹`** (`[5.42, 6.36]e-5` sys), while strong lensing tightens `−20.5` by `2.9×` (`6.33->2.16e-4`) and opens `1.5 mag` faint reach: **`6.13e-4`** (`[5.51, 7.52]e-4`) at `−20.0`, **`1.62e-3`** (`[1.38, 2.50]e-3`) at `−19.5`, and **`4.47e-3 Mpc⁻³ mag⁻¹`** (`[3.68, 7.36]e-3`; `μ<=10` cap `6.24e-3`) at `−19.0`.

## Confidence

High confidence in the null, anchored by `6/6` SVO controls, blind shortlist recovery of `JADES-GS-z14-0`, `MoM-z14`, and `JADES-GS-z14-1`, rejection of `CEERS-93316` and `COSMOS_35731`, `0/29,032` negative FPs, end-to-end VENUS completeness, and `200+200` PRISM trials (`10.0%` raw 1D impostor FPR). Source-plane bounds carry `±25%` `κ, γ` brackets anchored to the `o015` WCS `glafic` vs. `zitrin` spread (`−9.4%` at `3<=μ<=20`) plus `μ<=10` caustic sensitivity.

## Left out

Partial-band (`4–6` filter) VENUS exposures overlapping Cycle 1–3 fields, non-HLSP shear details for 4 clusters (symmetric 2-module SIE inside the bracket), and proprietary post-2026 NIRSpec (`GO-7729`, `GO-9016`).

## Open questions

- Joint WCS-projected HLSP UVLF across all `43/43` public 10-band VENUS clusters (`~7×` tighter at `−19.0`).
- Public 2027 NIRSpec (`GO-7729`, `GO-9016`) on the `22` untestable published `z>14.5` candidates.

## Reproduce

Run `python3 -I reproduce.py` offline to verify all 6 frozen tables, 43-cluster dedup, VENUS + DJA `v4.6` totals, Stage-2 `DQ=4097` receipts, and pure-stdlib Planck 2018 source-plane UVLF integration (`<=0.19%` parity).

## Corrections

- 2026-12-30: Initial submission.
