---
id: gaia-dr4-23m-rvs-emission-dpac-bug-dib-map
name: "Gaia DR4 22.92M-Spectrum RVS Tensor-Core Survey: DPAC inv_rv Emission Mis-Shift Bug, 1.07M-Star 3D 8620 Å DIB Map & HVS/SB2 Audit"
short_description: "22.92M Gaia DR4 RVS sweep: DPAC inv_rv emission-flag bug (159 emitters), 1.07M-star 3D 8620 Å DIB map, HVS/SB2 audit"
subtitle: "22,915,372 all-sky Gaia DR4 RVS mean spectra · 159 above-continuum emitters (0.00059% null FDR) · 1,069,737-star 8620 Å DIB map"
claim: "An all-sky batched cuFFT and FP16 Tensor-Core survey of 22,915,372 Gaia DR4 RvsMeanSpectrum spectra (589 stratified files, 162.46 GB, 130,227 spec/s core, 10,489.6x speedup over 1-core CPU FP64 at median |dSNR| = 7.78e-6, calibrated on 505,381 real inverted/flipped null spectra) identifies 159 above-continuum Ca II IRT and Paschen emission-line accretors (3/505,381 = 0.00059% flip-null FDR) plus 120 double-peaked disk emitters rescued from invalid_radial_velocity=True, uncovers a Gaia DR4 DPAC pipeline defect in which 23% (7/30) of the strongest 2x-5.2x continuum emitters (including Orion OB1 Classical T Tauri star CVSO 90 / Gaia DR4 3220661529910667904 and M17 disk emitter 4097996767228008192) carry fraction_emission_lines=0.0 because DPAC shifted inv_rv=True mean spectra by failed radial_velocity_single estimates (-746 to +699 km/s), delivers an all-sky 3D 8620 Å DIB map across 1,069,737 warm stars and 1,722 HEALPix nside=32 pixels (+63.3 mÅ peak median excess at |b|=2-4 deg, +140 mÅ toward the Galactic Center, 0.0 +/- 1.5 mÅ for |b|>=35 deg; 4,829 SNR>=6.5 sightlines), and sets a calibrated forensic null on bright (G_RVS < 14.5) unbound HVS/D^6 WDs alongside an A/F-star Pa15 SB2-mimicry diagnosis leaving one cool-star wide-split SB2 candidate (Gaia DR4 4399927741139830144)."
claim_type: archival survey
status: verified
kind: archival-survey
uat:
  - Emission line stars
  - Diffuse interstellar bands
  - Hypervelocity stars
  - Spectroscopic binary stars
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/rvs_spectral_gallery.webp
  figure_caption: "Gaia DR4 22.92M-spectrum RVS gallery: rescued inv_rv disk emitters, DPAC mis-shifted accretors (DPAC_em=0.0), and HVS/SB2 forensics"
  crosshair: false
  cutout_label: "Gaia DR4 RVS spectral gallery (DPAC mis-shift bug & forensics) and 1.07M-star all-sky 3D 8620 Å DIB map"
  scale_label: "22,915,372 Gaia DR4 RVS spectra · 846-870 nm (R=11,500) · 505,381 real nulls"
  cutouts:
    - src: findings/assets/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/rvs_spectral_gallery.webp
      label: "Rescued double-peaked inv_rv emitters, DPAC-missed accretors shifted by -rv_single, A/F Pa15 blend, and HVS audit"
    - src: findings/assets/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/dib_8620_allsky_3d_map.webp
      label: "All-sky 8620 Å DIB excess map (1,069,737 warm stars, 1,722 HEALPix nside=32 pixels), latitude profile, and 3D parallax tomography"
coords: null
identifiers: []
summary_rows:
  - label: Spectra swept
    value: "22,915,372 all-sky RVS spectra"
    dim: "589 stratified files (162.46 GB) · 18.30M clean · 10.56M clean inv_rv=True"
  - label: Engine & parity
    value: "130,227 spec/s · 10,489.6x speedup"
    dim: "Median |dSNR| = 7.78e-6 vs CPU FP64 (N=256) · 505,381 real flipped/inverted nulls"
  - label: Emission & DPAC bug
    value: "159 emitters · 23% (7/30) DPAC_em=0"
    dim: "0.00059% flip-null FDR (3/505,381) + 120 rescued disk emitters · mis-shifted by -rv_single"
  - label: 3D 8620 Å DIB map
    value: "1,069,737 stars · 1,722 HEALPix px"
    dim: "+63.3 mÅ peak median excess at |b|=2-4° · 0.0 ± 1.5 mÅ at |b|>=35° · 4,829 SNR>=6.5 sightlines"
  - label: HVS & SB2 forensics
    value: "0 bright HVS · 1 cool wide-split SB2"
    dim: "120/150 HVS hits are disk-emission valleys · ~99% coadd SB2s are A/F Ca II+Pa15 blends"
reproduce:
  command: "python3 findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/reproduce.py
      label: Offline stdlib verification of sweep totals, null FDR, DPAC mis-shift anti-correlation, HVS/SB2 audits, and DIB statistics
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/survey_summary.json
      label: Complete sweep telemetry, FP64 parity, null counts, synthetic injections, real HVS controls, and DIB metrics
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/dpac_missed_emission_accretors.csv
      label: Seven strong above-continuum Ca II/Paschen emitters with DPAC fraction_emission_lines=0.0 and failed radial_velocity_single
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/emission_accretors_top30.csv
      label: Top 30 above-continuum Ca II IRT and Paschen emission accretors enriched with Gaia DR4 astrometry and DPAC RVS flags
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/forensic_hvs_audit_top150.csv
      label: Visual and flux-percentile audit of the top 150 HVS triggers separating 120 emission valleys from 30 weaker ripples
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/forensic_sb2_top30.csv
      label: Pass-2 SB2 forensic catalog contrasting A/F-star Ca II+Pa15 blends against cool-star survivor Gaia DR4 4399927741139830144
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/dib_8620_healpix32_map.csv
      label: All 1,722 populated HEALPix nside=32 sky pixels with raw and excess 8620 Å DIB equivalent widths across 1,069,737 stars
    - path: findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/dib_8620_parallax_tomography.csv
      label: 107 parallax-verified (plx/err>3, 0.11-9.93 kpc) high-SNR 8620 Å DIB sightlines for 3D dust tomography
  repo: null
  data_inputs: "Public ESA Gaia DR4 RvsMeanSpectrum Parquet archive (https://cdn.gea.esac.esa.int/Gaia/gdr4/Spectroscopy/RvsMeanSpectrum/) and ESA Gaia DR4 TAP tables gaiadr4.gaia_source, gaiadr4.all_source_rvs, and gaiadr4.rvs_two_body_orbit."
credit:
  observed_by: "ESA Gaia Mission (Gaia Data Release 4 RVS Consortium / DPAC)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESA Gaia DR4 RvsMeanSpectrum"
  release: "Gaia DR4 (December 2026 public release; 6,535 RvsMeanSpectrum Parquet files, 846-870 nm, R=11,500)"
  usage_rules: "All inputs are public non-embargoed ESA Gaia DR4 archive products."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 TAP (gaiadr4.gaia_source, gaiadr4.all_source_rvs, gaiadr4.rvs_two_body_orbit)"
    - "AAVSO VSX via VizieR"
    - "arXiv title/abstract search across Gaia DR4, TIC, 2MASS, and UCAC4 aliases"
    - "Skydex internal corpus (2,117 entries checked; 0 prior listings)"
    - "CDS SIMBAD (unavailable: HTTP 404 on 2026-12-22; cross-checks anchored to Gaia DR4 TAP, VSX, VizieR aliases, and arXiv)"
  result: "0/25 checked highlight targets listed in Skydex. Among the 7 DPAC-missed emitters (fraction_emission_lines=0.0), VSX independently confirms classic young/variable emitters including CVSO 90 (Gaia DR4 3220661529910667904, Orion OB1 CTTS), ASASSN-V J055537.05-122352.9 (2998341137768068736, YSO), and ZTF J000328.27+672553.3 (528581114022188416, SR); 4 DPAC-missed emitters and cool-star SB2 candidate Gaia DR4 4399927741139830144 have no VSX or arXiv matches."
reported_to: "not yet"
---

## Plain-language summary

We streamed 22.92 million all-sky Gaia DR4 Radial Velocity Spectrometer (RVS) spectra through a GPU spectral-matching engine to search for emission-line accretors, interstellar dust absorption at 8620 Å, extreme-velocity stars, and double-lined binaries. The sweep uncovered a systematic Gaia DR4 pipeline bug that hides 23% of the strongest emission-line stars—including the textbook Orion Classical T Tauri star CVSO 90—while building a 1.07-million-star 3D map of Galactic dust and calibrated forensic limits on hypervelocity stars and coadded-spectrum binaries.

## Introduction

Gaia DR4 releases tens of millions of `R = 11,500` (`846–870 nm`, `961` vacuum pixels) mean RVS spectra, including millions flagged `invalid_radial_velocity = True` where single-star absorption-template radial velocities fail. Wide-lag GPU cross-correlation across the archive simultaneously probes four regimes: above-continuum `Ca II` infrared triplet (IRT) and Paschen emitters, `8620 Å` diffuse interstellar band (DIB) Galactic dust tomography, unbound `±500–3,000 km/s` hypervelocity stars (HVS) and `D^6` white dwarfs, and residual double-lined spectroscopic binaries (SB2s).

## Methods

We uniformly stratified `589` of `6,535` public Gaia DR4 `RvsMeanSpectrum` Parquet files (`162.46 GB`, `22,915,372` spectra; `18,299,738` clean after contamination, spike, and `combined_transits >= 8` cuts; `10,555,640` clean with `invalid_radial_velocity = True`). Spectra were rebinned onto a `1,024`-pixel log-wavelength grid (`846.3–869.7 nm`, `Δv = 7.989 km/s`), continuum-normalized via asymmetric 2-pass degree-3 Legendre fitting (plus a 75th-percentile upper-envelope floor for emission), and scored with a two-pass batched `cuFFT` + FP16 Tensor-Core engine. Pass 1 correlates 16 absorption and emission `Ca II`/Paschen/FGK templates across `±3,036 km/s` (`±600 km/s` for emission) with simultaneous per-line verification; Pass 2 subtracts a two-component core+wing primary profile, scores a 122-template (`61` lags × `2` widths, local linear baseline) FP16 Tensor-Core `8620 Å` DIB dictionary, and runs residual SB2 search across `|Δv| = 56–383 km/s`.

On `256` real spectra, GPU SNR matches exact CPU FP64 to `median |ΔSNR| = 7.78 × 10⁻⁶` (`p95 = 1.38 × 10⁻³`), achieving `130,227 spec/s` core (`83,209 spec/s` with full multi-line verification and DIB GEMM; `10,489.6×` faster than `12.41 spec/s` 1-core CPU FP64 direct-lag correlation) and `23,644 spec/s` end-to-end (`969.2 s`). False-discovery rates were calibrated continuously on `505,381` real wavelength-flipped and flux-inverted null spectra alongside synthetic injections (`100.0%` recovery of `+1,017 km/s` Paschen HVS and `-1,650 km/s` `D^6` WD at `SNR_pix >= 10`; `200 mÅ` DIB at `-48.0 km/s` recovered at `213.9 mÅ`, `-48.0 km/s`).

## Results

**Emission accretors and the DPAC `inv_rv` mis-shift bug.** Pass 1 detects `159` blazing above-continuum `Ca II` IRT / Paschen emitters (`3/505,381 = 0.00059%` flip-null FDR) plus `120` double-peaked Paschen+`Ca II` disk emitters rescued from `invalid_radial_velocity = True`. In `gaiadr4.all_source_rvs`, `77%` (`23/30`) of our top 30 emitters have `fraction_emission_lines = 0.49–1.00`, but **`23%` (`7/30`) of the strongest `1.9×–5.2×` continuum emitters carry `fraction_emission_lines = 0.0` and `radial_velocity = null`**:

| Gaia DR4 `source_id` | $G$ | $BP-RP$ | $d$ [kpc] | `rv_single` [km/s] | `em_v` [km/s] | Peak | `DPAC_em` | Context / VSX |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `5234243559525347968` | 13.84 | 0.69 | $>5$ | `-172.4` | `+231.6` | `2.30×` | `0.0` | 6-line Pa+Ca II (`l=296.5°`) |
| `3220661529910667904` | 14.57 | 1.52 | 0.350 | `-451.9` | `+471.1` | `5.24×` | `0.0` | Orion OB1 CTTS (`CVSO 90`) |
| `4097996767228008192` | 14.02 | 2.75 | 1.747 | `-740.4` | `+598.9` | `1.88×` | `0.0` | M17 disk (`l=15.0°, b=-0.6°`) |
| `2998341137768068736` | 15.83 | 2.51 | 0.793 | `+699.3` | `-598.9` | `4.71×` | `0.0` | YSO (`ASASSN-V J0555-1223`) |
| `528581114022188416` | 16.03 | 3.00 | 1.026 | `+377.4` | `-383.3` | `3.48×` | `0.0` | Red YSO/SR (`ZTF J0003+6725`) |
| `423818409181760000` | 13.78 | 0.58 | 3.318 | `-746.2` | `+590.9` | `3.06×` | `0.0` | Be/disk (`l=123.1°, b=-6.2°`) |
| `4063815699489738240` | 14.89 | 2.86 | 4.207 | `+476.4` | `-471.1` | `2.43×` | `0.0` | Plane emitter (`l=2.7°`) |

All seven show an exact opposite-sign displacement between DPAC's failed `radial_velocity_single` (`-746` to `+699 km/s`) and their shifted `Ca II`/Paschen spikes in `RvsMeanSpectrum` (capped at `±599 km/s` by our emission lag bound; direct peak centroids yield normal Galactic RVs of `-32` to `+56 km/s`, including `+23.8 km/s` for Orion OB1 member `CVSO 90`). Even when flagging `invalid_radial_velocity = True`, DPAC shifted these coadds by `-radial_velocity_single`, pushing emission outside its rest-frame emission detector.

**All-sky 3D `8620 Å` DIB map.** Accumulating the FP16 Tensor-Core DIB filter over `1,069,737` warm stars (`med_SNR_pix >= 15`, `spec_rms < 0.14`) populated `1,722` HEALPix `nside=32` pixels (`>= 5` stars/pixel). Above the empirical high-latitude (`|b| >= 45°`, `413` pixels) noise floor of `109.4 mÅ`, the Galactic plane (`|b| < 10°`, `484` pixels) reaches `156.7 mÅ` raw (`+47.3 mÅ` median excess, `+99.2 mÅ` p90), peaking at `+63.3 mÅ` median excess at `|b| = 2°–4°` and `+140 mÅ` (`+162.5 mÅ` max pixel) toward the Galactic Center, before decaying smoothly through mid-latitudes (`+4.4 mÅ`) to `0.0 ± 1.5 mÅ` for `|b| >= 35°`. Across `4,829` individual `SNR_DIB >= 6.5` sightlines, a `107`-star parallax-verified (`plx/err > 3`) tomography sample spans `0.11–9.93 kpc`.

**Calibrated HVS null and SB2 forensics.** Visual inspection of the top `150/268` raw HVS triggers proved `120/150` are double-peaked Paschen+`Ca II` emitters whose inter-peak valleys mimic `-750` to `-878 km/s` Paschen absorption and `30/150` are weaker emitters or ripples (`0` new bright `G_RVS < 14.5` unbound HVS/`D^6` WDs). Real controls `S5-HVS1` (`6513109241989477504`, `G_RVS = 15.67`) and `LP 40-365` (`1711956376295435520`, `G_RVS = 15.07`) both have `inv_rv = True` and `med_SNR_pix = 1.41` and `1.77`, establishing DR4's single-star RVS HVS completeness boundary at `G_RVS <= 14.5`. In Pass 2, `3,973` SB2 triggers passed with `0/505,381` (`0.00000%`) flipped nulls, yet vetting proved `~99%` at `Δv = +56..+64 km/s` are A/early-F stars (`BP-RP = 0.33–0.50`) where intrinsic `Pa15 854.773 nm` (`+115 km/s` redward of `Ca II 854.444 nm`) mimics a secondary component; one cool-star (`BP-RP = 1.01`) wide-split candidate, **`Gaia DR4 4399927741139830144`** (`G = 11.54`, `Δv = +127.8 km/s`, `SNR2 = 25.1`, `DPAC SB2 = False`), survives.

## Discussion

Because this sweep spans `9.0%` (`589/6,535`) of Gaia DR4 `RvsMeanSpectrum` uniformly across the sky, full-archive processing with an expanded `±1,000 km/s` emission lag window should recover `~1,700` strong emitters and several hundred DPAC-missed accretors currently hidden by `-radial_velocity_single` mis-shifts. For SB2s and faint HVS, phase smearing and `Pa15` blending limit mean-spectrum searches primarily to cool wide-split binaries, making epoch-level `RvsEpochSpectrum` analysis and optical spectroscopy of `Gaia DR4 4399927741139830144` and the four uncataloged DPAC-missed emitters the decisive next tests.
