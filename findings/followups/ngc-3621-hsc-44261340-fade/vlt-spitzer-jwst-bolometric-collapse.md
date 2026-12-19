---
parent: ngc-3621-hsc-44261340-fade
id: vlt-spitzer-jwst-bolometric-collapse
title: "Archival VLT/ISAAC Ks, Spitzer 3.6/4.5 um, and JWST/MIRI core photometry confirm a 4-8x bolometric collapse between 2004 and 2013"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-18"
summary: "Independent archival reduction of ESO VLT/ISAAC Ks (2000, 2004, 2013), 41 Spitzer SINGS+SPIRITS IRAC1/IRAC2 epochs (2004-2019), and JWST/MIRI F770W/F2100W (2024) narrows the disappearance window to 2004.4-2013.0, upgrades the MIRI remnant to 9.1σ/7.3σ compact detections, and establishes a genuine 4-8x drop in bolometric luminosity (from ~3.9-8.5e4 Lsun to 9.9e3 Lsun at ~300 K) — ruling out hot-dust or spherical cold-dust obscuration of an unchanged surviving star."
evidence:
  - label: VLT/ISAAC Ks (2.15 um)
    value: "Bright at r=0.02-0.03\" in 2000.2 (+14.0σ, Ks~18.3, ~31 uJy) and 2004.0 (+14.9σ, Ks~19.7, 9.0±2.9 uJy); completely vanished by 2013.0 (central pixel 2013/2004 = +0.02)"
  - label: Spitzer IRAC 3.6/4.5 um (41 epochs)
    value: "2004 SINGS minus 2014-2019 SPIRITS: +9.45±1.41 uJy (+7.0σ vs field peaks, 0.12\" offset) at 3.6 um and +7.82 uJy (+6.8σ) at 4.5 um; 2014-2019 Warm SPIRITS flat after 2016 (no Mira pulsations) with a faint ~2.9σ 2014-15 decaying tail"
  - label: JWST/MIRI core photometry (2024.45)
    value: "F770W = 8.2±1.5 uJy (9.1σ core peak, r=0.052\"); F2100W = 24.2±3.3 uJy (7.3σ at r=0.25\", r=0.16\"); consistent across r=0.25-0.75\" and centered on the vanished star rather than the 0.285\" N neighbor"
  - label: Bolometric luminosity collapse
    value: "Pre-fade (2003-2004, 5 bands, d=6.64 Mpc): L_pre = 3.9e4 Lsun (BB, T=2446 K, χ²/dof=0.94/3) to 6.3-8.5e4 Lsun (reddened RSG, T=3000-3400 K, A_V=1.8-2.8); Post-fade (2024 MIRI): T_d=296±17 K, L_post = 9,850±1,120 Lsun (log L = 3.99±0.05, invariant to β=0-1.5)"
---

## Summary
An archival multi-observatory audit of **`ngc-3621-hsc-44261340-fade`** (`RA = 169.553735`, `Dec = -32.828286`, NGC 3621, $d = 6.64\text{ Mpc}$, $\mu = 29.11$, MW $E(B-V) = 0.071$) adds **ESO VLT/ISAAC $K_s$ (`2.15 μm`)**, **41 epochs of Spitzer SINGS + SPIRITS `IRAC1`/`IRAC2` (`3.6`/`4.5 μm`)**, **HST 2001 WFPC2 `F658N`**, and **PSF-matched 2024 JWST/MIRI `F770W`/`F2100W` core photometry**. Together with the original 1999 VLT/FORS1 and 2003/2023 HST/ACS measurements, these data show a **4-observatory disappearance across 0.54–4.5 μm** between **2004.4 and 2013.0**, leaving behind a compact `~300 K` dusty mid-IR remnant at **4–8× lower bolometric luminosity** — a close phenomenological analog to `M31-2014-DS1` and `NGC 6946-BH1`, with no prior counterpart in TNS, SPIRITS, or the literature.

## 1. VLT/ISAAC $K_s$ (2.15 μm): Bright in 2000 & 2004, Vanished by 2013.0
Sky-subtracted, dither-stacked ESO VLT/ISAAC $K_s$ cutouts (`2000-03-22`, `2004-01-13`, and `2013-01-01`, 9 frames in 2013) were registered to the 2003 HST/ACS `F814W` frame via 106 matched field stars (median astrometric residual `0.02″`) and photometrically cross-calibrated via 42 field stars plus 2MASS PSC stars in the ISAAC detector (`ZP(r=3.5 px) = 23.52` in 2004.0, seeing `0.37″`):

- **2000.2 (`ISAAC Ks`):** Blazing `+14.0σ` point source at `d = (+0.01″, +0.03″)` (`r = 0.03″`) from the 2003 HST position, `K_s ≈ 18.3 Vega` (`~31 μJy`; `+12.3σ` above 2013 at `r = 0.30″`).
- **2004.0 (`ISAAC Ks`):** Blazing `+14.9σ` point source at `d = (-0.01″, +0.02″)` (`r = 0.02″`), `K_s ≈ 19.67 Vega` (`9.0 ± 2.9 μJy`; `+6.1σ` above 2013 at `r = 0.30″`). Note the `~1.3 mag` $K_s$ decline from 2000.2 to 2004.0 (mirroring the `1.40×` $I$-band decline from 1999.3 to 2003.1).
- **2013.0 (`ISAAC Ks`):** Completely vanished at the progenitor's pixel (`central pixel 2013/2004 = +0.02`, `+0.13 ± 0.69 ADU/s`). The only faint `+2.4σ` feature within `0.5″` sits at `d = (-0.06″, +0.21″)`, matching the constant `0.285″` North neighbor (`[-0.064″, +0.277″]` in `checks.json`).
- This narrows the disappearance window from 20 years (`2003–2023`) down to **≤ 8.6 years (`2004.4–2013.0`)**. (A 4000 s `2009-04-25` VLT/FORS2 `FILT_691_55` stack registered to 2003 HST with `r = 0.922` also shows no point source at the target, though very red stars are naturally fainter at 691 nm than 814 nm.)

## 2. Spitzer IRAC 3.6 μm & 4.5 μm (2004–2019): Mid-IR Disappearance & No Mira Pulsations
All 21 `IRAC1` (`3.55 μm`) and 20 `IRAC2` (`4.49 μm`) PBCD `*_maic.fits` mosaics from IRSA SHA (2004 SINGS + 19 epochs of 2014–2019 SPIRITS) were resampled onto a common `0.6″/px` tangent grid, sub-pixel registered and gain-matched to the 2014–2019 median reference, and measured with forced `r = 1.5″` aperture photometry against field peaks and 12–35 empirical control apertures:

- **`IRAC1` (`3.55 μm`, 2004 SINGS minus 2014–2019 SPIRITS):** Symmetric, dipole-free point source centered `0.12″` from the HST target (`+5.04σ` single-pixel peak) with **`ΔF = +9.45 ± 1.41 μJy`** (`+7.03σ` vs. all 5 bright field knots in the `30″ × 30″` stamp, which average `-0.49 ± 1.41 μJy`; a `+36.9 μJy` knot cancels to `-1.7%`). Present in both independent 2004 epochs (`MJD 53152.5`: `+8.53 μJy`; `MJD 53166.1`: `+11.29 μJy`), and survives Gaussian PSF-blurring tests up to `σ = 1.0 px` (`+4.6σ` to `+6.9σ`).
- **`IRAC2` (`4.49 μm`, 2004 SINGS minus 2014–2019 SPIRITS):** Clean point source centered `0.42″` from the target (`+4.12σ` single-pixel peak) with **`ΔF = +7.82 μJy`** (`+6.79σ` vs. control apertures).
- **Warm-only SPIRITS (2014.2–2019.8, zero Cryo-vs-Warm systematics):** Completely flat after 2016 (`RMS ~ 1 μJy`), ruling out periodic Mira/AGB pulsations. Comparing 2014–2015 (7 epochs) against 2016–2019 (12 epochs) shows a faint residual fading tail in both bands (`+1.64 ± 0.64 μJy` at `3.6 μm`, `Z = +2.61σ`; `+1.30 ± 1.04 μJy` at `4.5 μm`, `Z = +1.26σ`; combined `~2.9σ`).

## 3. JWST/MIRI `F770W` & `F2100W` (2024.45): Compact `~300 K` Remnant
Re-measuring the calibrated `jw03707` MIRI `i2d` mosaics with PSF-matched encircled-energy aperture curves (`r = 0.25″–0.75″`) upgrades both mid-IR detections from tentative to firm point sources centered directly on the vanished star (the parent entry's `checks.json` already established native WCS offsets of `0.010″` in `F770W` and `0.061″` in `F2100W`, excluding the `0.285″` North neighbor):

- **`F770W` (`7.7 μm`):** Compact **`9.1σ` core peak** at `r = 0.052″` from the target; encircled-energy-corrected flux is **`8.2 ± 1.5 μJy`** (`r = 0.25″, 0.35″, 0.50″, 0.75″` give `8.2, 8.2, 8.1, 8.2 μJy`, confirming an unresolved point source rather than diffuse PAH emission).
- **`F2100W` (`21 μm`):** Compact **`7.3σ` core detection** at `r = 0.25″` (`+5.80 ± 0.80 μJy` raw, peak at `r = 0.16″`); encircled-energy-corrected flux is **`24.2 ± 3.3 μJy`** (`r = 0.25″, 0.35″, 0.50″, 0.75″` give `24.2, 23.7, 24.5, 24.3 μJy`).

## 4. Pre-Fade vs. Post-Fade Bolometric Luminosity & Physical Interpretation
At $d = 6.64\text{ Mpc}$ (MW $E(B-V) = 0.071$ dereddened):

| Epoch / State | Wavelengths (μm) | Observed $F_\nu$ (μJy) | Model Fit | $L_{\text{bol}}$ ($L_\odot$) | $\log(L/L_\odot)$ |
|---|---|---|---|---|---|
| **Pre-fade (2003–2004)** | `0.54, 0.81, 2.15, 3.55, 4.49` | `0.20, 2.22, 9.22, 9.56, 7.89` | Single BB ($T = 2446\text{ K}$, $\chi^2/\text{dof} = 0.94/3$) | $3.9 \times 10^4$ | `4.59` |
| **Pre-fade (2003–2004)** | same 5 bands | same | Reddened RSG ($T_{\text{eff}} = 3000\text{–}3400\text{ K}$, $A_{V,\text{loc}} = 1.8\text{–}2.8$) | $6.3\text{–}8.5 \times 10^4$ | `4.80–4.93` |
| **Pre-fade (2003–2004)** | `0.54–4.49` only | same | Model-independent trapezoidal lower bound | $\ge 3.1 \times 10^4$ | $\ge 4.49$ |
| **Post-fade (2024 MIRI)** | `7.7, 21.0` (+ 3.6/4.5 limits) | `8.2 ± 1.5, 24.2 ± 3.3` | Dust BB ($T_d = 296 \pm 17\text{ K}$, $R_{\text{BB}} \approx 175\text{ AU}$) | $9,850 \pm 1,120$ | `3.99 ± 0.05` |

- The post-fade luminosity $L_{\text{post}} = 9,850 \pm 1,120\,L_\odot$ is **completely invariant** across modified blackbody emissivity indices $\beta = 0, 1.0, 1.5$ ($9,855, 9,802, 9,903\,L_\odot$ for $T_d = 297, 235, 213\text{ K}$) and predicts `F(3.6 μm) = 0.05 μJy`, `F(4.5 μm) = 0.46 μJy`, naturally explaining the Spitzer disappearance.
- **Ruling out simple dust obscuration:** Because both hot dust (`3.6–4.5 μm`) and cold dust (`21 μm`) are constrained, the system underwent a **genuine 4–8× bolometric luminosity collapse** (and an even larger drop relative to 1999–2000), ruling out an unchanged surviving star behind a spherical dust shell.
- **Additional archival check:** 2001 Apr HST/WFPC2 `F658N` (`hst_8591_33_wfpc2_pc_f658n_u67133_drz.fits`) shows no pre-fade Hα emission (`SNR = 1.1`).
- **Remaining competing hypotheses:** (1) A **failed supernova / direct collapse** of a lower-mass RSG / super-AGB star ($\sim 8\text{–}12\,M_\odot$, closely analogous to `M31-2014-DS1`, $\log L \approx 4.9\text{–}5.0$), or (2) an **unobserved luminous red nova (stellar merger)** during the `2004.4–2013.0` gap (or an edge-on dusty torus beaming emission out of the line of sight), the same alternative debated for `NGC 6946-BH1`. Multi-epoch JWST NIRCam + MIRI photometry/spectroscopy (testing whether the `~300 K` remnant continues fading monotonically as expected for fallback/cooling ejecta) will cleanly separate the two.
