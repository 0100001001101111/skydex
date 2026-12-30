---
id: gaia-dr4-lensed-qso-kinematics-kappa-ext-mst
name: Archival Deflector Velocity Dispersions, QSO Fiber-Blending & External Convergence Across 30 Newly Timed Gaia DR4 Quasar Lenses
short_description: TDCOSMO-calibrated kappa_ext for 30 Gaia DR4 lenses (rho=0.991), 2 new + 1 checked sigma_*, and 90% readiness audit
claim: Across the deduplicated union of 30 newly timed Gaia DR4 strongly lensed quasars (plus 4 active Skydex benchmarks and 7 TDCOSMO controls; 41 systems, min sep 5,834.8"), Legacy Surveys DR10/DR9 5"-120" weighted galaxy overdensities calibrated against 120 random sightlines recover TDCOSMO-7 kappa_ext with Spearman rho = +0.9910 (LOOCV RMS 0.0288) and reveal significant overdensity across clean high-|b| primary lenses (MW p = 0.0126; 35.7% in strong groups). Blind VLT/MUSE 3D IFU pPXF+XSL extraction recovers 4/4 positive-continuum TDCOSMO-7 controls (+0.72% mean offset, chi2/dof = 2.39/4), delivers first stellar kinematics for GraL J1651-0417 (388.4 +/- 15.4 km/s, f_QSO = 0, lambda_int = 0.735, snapping H0 from 98.7 to 70.7) and first spectroscopic z_d = 0.42119 + deblended sigma_* = 263.7 +/- 20.6 km/s for J0907+6224, cross-checks J0941+0518 (346.0 +/- 17.0 km/s BOSS vs DESI 358.1 +/- 15.1 and Guo+2026 prior 311.1 +/- 12) with new compact-group kappa_ext = +0.061 +/- 0.038, and establishes
  that 27/30 (90%) newly timed Gaia DR4 lenses lack clean archival kinematics. Combined D_d-invariant H_0 = 70.3 (+17.4/-14.0) [Gold-2, 1/H0 prior] / 66.5 (+13.5/-11.2) [Primary-3] km/s/Mpc does not resolve the Hubble tension.
claim_type: reanalysis
status: confirmed
kind: gravitational-lens
moving: false
hunt: resolve-hubble-tension
uat:
- Strong gravitational lensing
- Hubble constant
- Quasars
- Galaxy kinematics
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-30'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/figure.webp
  figure_caption: TDCOSMO-7 kappa_ext calibration, VLT/MUSE & BOSS deflector fits (4/4 controls), QSO-blending trap, and MST-broken H0.
summary_rows:
- label: Audited roster
  value: 41 lenses (30 new Gaia DR4 + 4 bench + 7 TDCOSMO)
  dim: min sep 5,834.8 arcsec; 120 random Legacy Surveys sightlines
- label: TDCOSMO-7 controls
  value: kappa_ext rho = +0.991 · 4/4 MUSE sigma_* (+0.72%)
  dim: LOOCV RMS 0.0288; MUSE chi2/dof = 2.39/4
- label: Deflector sigma_* & MST
  value: J1651 388.4±15.4 · J0941 346.0±17.0 · J0907 263.7±20.6
  dim: J1651 lambda_int=0.735; J0907 first spec z_d=0.42119; Guo+26 credited
- label: Readiness & H0 (1/H0)
  value: 27/30 (90%) lack clean sigma_* · H0 = 66.5 (+13.5/-11.2)
  dim: Gold-2 70.3 (+17.4/-14.0) km/s/Mpc; ~18% bounds do not resolve H0 tension
reproduce:
  command: python3 -I findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/reproduce.py
  files:
  - path: findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/reproduce.py
    label: Pure-stdlib offline verifier checking all frozen tables, TDCOSMO-7 controls, QSO blending, and D_d-invariant H0 bounds
  - path: findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/master_41_lens_audit.csv
    label: 41-lens deduplicated roster with Legacy Surveys DR10/DR9 weighted overdensities, kappa_ext, and spectral readiness flags
  - path: findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/random_120_sightlines.csv
    label: 120 high-|b| random Legacy Surveys control sightlines calibrating kappa_ext zero-point and overdensity significance
  - path: findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/kinematics_and_blending.json
    label: VLT/MUSE and BOSS/DESI pPXF+XSL velocity dispersions, 4/4 TDCOSMO controls, and QSO fiber-blending injection curve
  - path: findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/mst_h0_summary.json
    label: MST-broken individual and combined H0 posteriors under 1/H0, flat, and Guo+2026 sensitivity priors
  - path: findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/manifest_sha256.json
    label: Frozen file-integrity manifest for all audit payloads
  data_inputs: Public archival SDSS DR18, DESI DR1 Iron/FastSpecFit, ESO Phase 3 VLT/MUSE cubes, DESI Legacy Surveys DR10/DR9, and TDCOSMO-IV (Birrer et al. 2020) / Guo et al. (2026) tables.
credit:
  observed_by: ESO VLT/MUSE, SDSS/BOSS DR18, DESI DR1, DESI Legacy Surveys DR10/DR9, ESA Gaia DR4
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: SDSS DR18, DESI DR1, ESO VLT/MUSE, DESI Legacy Surveys DR10/DR9
  release: Public archival releases (SDSS DR18, DESI DR1 Iron, ESO Phase 3 MUSE, Legacy Surveys DR10/DR9, TDCOSMO-IV)
  usage_rules: Public archival astronomical survey data only.
known_check:
  date: '2026-12-30'
  sources: All 17 resolve-hubble-tension Skydex submissions, live SIMBAD/NED 30-arcsec cones, TDCOSMO-IV (Birrer+2020), Guo et al. (2026, MNRAS 549, stag1029 / arXiv:2602.13578v2), Stern+2021, Lemon+2018/2023, live arXiv & OpenAlex
  result: Guo et al. (2026) Table 1 publishes BOSS sigma_obs = 311.1 +/- 12 km/s for J0941+0518 (explicitly credited and propagated as a sensitivity bound); neither GraL J1651-0417 (SIMBAD [SDK2021] GraL J165105.3-041725; unmeasured in Guo+26 Appendix A1) nor J0907+6224 (NED deflector SDSS J090751.87+622441.2, no prior spec-z in SIMBAD/NED) has published sigma_*. Live 30-arcsec SIMBAD/NED cones also identify J0941+0518 ([LAM2018] J0941+0518, group SDSSCGB 37278 / SAGA DR3 903611650000003842 at z=0.343). None of the 30 primary Gaia DR4 lenses has prior TDCOSMO-calibrated kappa_ext.
---

## Summary Ledger

| Field | Value |
| :--- | :--- |
| Audited roster | 41 lenses: 30 newly timed Gaia DR4 + 4 Skydex benchmarks + 7 TDCOSMO controls |
| TDCOSMO-7 $\kappa_{\mathrm{ext}}$ | Spearman $\rho = +0.9910$ ($p = 1.46 \times 10^{-5}$), $r = 0.9404$, LOOCV RMS $0.0288$ ($120$ randoms) |
| TDCOSMO-7 MUSE $\sigma_*$ | 4/4 positive-continuum blind recoveries (mean $+0.72\%$ XSL, $\chi^2/\mathrm{dof} = 2.39/4$) |
| Deflector $\sigma_*$ & MST | GraL J1651 ($388.4 \pm 15.4$, $\lambda_{\mathrm{int}} = 0.735$), J0941 ($346.0 \pm 17.0$; Guo+26 $311.1$), J0907 ($z_d = 0.4212$, $263.7 \pm 20.6$) |
| Readiness & $H_0$ ($1/H_0$) | 27/30 (90%) lack clean archival $\sigma_*$; $D_d$-invariant $H_0 = 70.3^{+17.4}_{-14.0}$ ($N=2$) / $66.5^{+13.5}_{-11.2}$ ($N=3$) |

## Evidence

Six prior `resolve-hubble-tension` submissions (`j1931-1653`, `lensed-qso-chromatic-microlensing-h0-audit`, `gaia-dr4-grav-lens-nine-new-quasar-time-delays`, `gaia-dr4-southern-quasar-time-delays-h0`, `gaia-dr4-eleven-lensed-quasar-time-delays-h0`, `sheu26-dual-galaxy-lensed-quasar-time-delays`) timed **30 unique Gaia DR4 lensed quasars**, all degenerate under internal mass-sheet transformations ($\lambda_{\mathrm{int}}$) and external convergence ($\kappa_{\mathrm{ext}}$). We compiled those 30 lenses, 4 Skydex benchmarks, and 7 TDCOSMO controls ($41$ systems, min sep $5,834.8''$), swept **SDSS DR18**, **DESI DR1**, **ESO VLT/MUSE**, and **Legacy Surveys DR10/DR9** plus $120$ random sightlines, and ran spherical Osipkov–Merritt Jeans + MST inference.

## Measured

- **Positive Controls (`7/7` $\kappa_{\mathrm{ext}}$ & `4/4` MUSE $\sigma_*$):** Across TDCOSMO-7, $5''$–$120''$ $1/r$-weighted Legacy Surveys overdensities ($\zeta_{1/r}$, normalized to $120$ randoms; DR10 $r$-vs-$i$ $r = 0.9637$) recover published $\kappa_{\mathrm{ext}}$ with **$\rho = +0.9910$ ($p = 1.46 \times 10^{-5}$)**, $r = 0.9404$, WLS $\kappa_{\mathrm{ext}} = (-0.0059 \pm 0.0137) + (+0.0842 \pm 0.0273)(\zeta_{1/r}-1)$, RMS $0.0170$, $\chi^2/\mathrm{dof} = 1.69/5$, LOOCV RMS $0.0288$ (random-120 null mean $-0.0029$, $\sigma = 0.0239$). QSO-subtracted VLT/MUSE `pPXF+XSL` blindly recovers 4/4 positive-continuum ($\mathrm{SNR} = 15$–$202$, $>90\%$ positive pixels) TDCOSMO controls: `RXJ1131` ($324.3 \pm 6.5$ vs $323 \pm 20$), `PG1115` ($264.1 \pm 24.7$ vs $281 \pm 25$; IFU cuts $f_{\mathrm{QSO}}$ from $0.70$ to $0.20$), `WFI2033` ($231.3 \pm 20.4$ [E-MILES $236.2 \pm 23.7$] vs $250 \pm 19$), and `DES0408` ($263.3 \pm 6.4$ vs $227 \pm 27\,\mathrm{km\,s^{-1}}$; mean offset $+0.72\%$, $\chi^2/\mathrm{dof} = 2.39/4$).
- **30-Lens Readiness & QSO-Blending Trap:** Only **2/30 ($6.7\%$)** newly timed lenses have zero-blending ($f_{\mathrm{QSO}} = 0$) deflector spectra, **1/30 ($3.3\%$)** has moderate-blend DESI kinematics, **10/30 ($33.3\%$)** have QSO-dominated fibers ($\theta = 1.2''$–$2.5''$), and **17/30 ($56.7\%$)** are unobserved. Injecting `J0941+0518` QSO A into its clean BOSS deflector ($D_n4000 = 1.868$) shows unsubtracted $f_{\mathrm{QSO}} = 0.20$ drops $D_n4000$ to $1.557$ and inflates $\sigma_*$ by $+42.4\%$ without additive continuum subtraction vs $+5.9\%$ with `pPXF(deg=4)`; $f_{\mathrm{QSO}} \ge 0.50$ causes catastrophic $+65\%$–$189\%$ inflation (confirmed on `DES J0407-5006`, $f_{\mathrm{pre}} = 0.79$, rejected).
- **Deflector Kinematics & 30-Lens $\kappa_{\mathrm{ext}}$:**
  1. **`GraL J1651-0417`** ($10.08''$, Stern+2021; $\Delta t = +189.8 \pm 8.0\,\mathrm{d}$, first $\sigma_*$): Two MUSE cubes (`5,069 s`, $f_{\mathrm{pre}} = f_{\mathrm{post}} = 0$, $\mathrm{SNR} = 33.4, 30.7$) yield **$\sigma_* = 388.4 \pm 15.4\,\mathrm{km\,s^{-1}}$** ($12.17$ stat/poly $\oplus$ $9.50$ split-half sys; $z_d = 0.58938$, E-MILES $394.0$, split-half $397.7$ vs $370.6$). Its $0.6''$–$1.2''$ profile ($396.0 \to 380.6$, slope $-0.057$) matches Jeans predictions at $\lambda_{\mathrm{int}} = 0.713 \pm 0.012$ (fixed $\gamma'=2$) and **$0.735^{+0.304}_{-0.219}$** marginalized. Calibrated $\kappa_{\mathrm{ext}} = +0.019 \pm 0.034$ rules out $\kappa_{\mathrm{ext}} \ge 0.17$ at $>4\sigma$, snapping $H_0^{\mathrm{PL}} = 98.7$ to **$H_0^{\mathrm{MST}} = 70.7^{+30.4}_{-21.8}\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$**.
  2. **`J0941+0518` (D01)** ($5.38''$, Williams+2017; $\Delta t = +268 \pm 12\,\mathrm{d}$): Crediting **Guo et al. (2026, MNRAS 549, stag1029)** for prior BOSS $\sigma_{\mathrm{obs}} = 311.1 \pm 12\,\mathrm{km\,s^{-1}}$ ($R_{\mathrm{eff}} = 2.29''$), our BOSS `pPXF-XSL` gives **$346.0 \pm 17.0\,\mathrm{km\,s^{-1}}$** ($+1.68\sigma$ vs Guo+26; aperture-scaled $352.6$ matches DESI $358.1 \pm 15.1$ to $0.24\sigma$). Its group yields new $\zeta_{1/r} = 1.79$ ($99.2$nd pct), **$\kappa_{\mathrm{ext}} = +0.061 \pm 0.038$**, and **$H_0^{\mathrm{MST}} = 70.7^{+22.4}_{-17.2}$** ($58.0^{+17.6}_{-14.0}$ with Guo+26 $\sigma_*$).
  3. **`J0907+6224`** ($\Delta t = +137.9 \pm 16.4\,\mathrm{d}$, first $z_d$ & $\sigma_*$): DESI DR1 gives **$z_d = 0.42119 \pm 0.00004$** (replacing $0.499\sim$, shifting $H_0^{\mathrm{SIS}}$ $-20.5\%$: $59.7 \to 47.5$) plus $+6.64\sigma$ C IV / $+8.72\sigma$ Mg II leakage ($D_n4000 = 1.557$, $f_{\mathrm{QSO}} \approx 0.20$). Deblending lowers raw `FastSpecFit` ($307.6 \to H_0 = 81.8$) via `pPXF` ($279.2$) to **$263.7 \pm 20.6\,\mathrm{km\,s^{-1}}$** ($H_0^{\mathrm{MST}} = 59.2^{+22.7}_{-17.1}$, $\kappa_{\mathrm{ext}} = -0.004 \pm 0.035$).
  4. **Overdense Sightlines:** Clean high-$|b|$ primary lenses ($N = 28$) exceed randoms (median $\zeta_{1/r} = 1.148$, MW $p = 0.0126$; $35.7\%$ at $\zeta_{1/r} > 1.4$), led by `PS J2332-1852` ($+0.096 \pm 0.044$), `J0504-2446` ($+0.063 \pm 0.038$), and `2M1134-2103` ($+0.107 \pm 0.046$).

## Inferred & Scope Boundaries

On $[20, 180]\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($1/H_0$ prior), $D_d$-invariant bounds give **$H_0 = 70.3^{+17.4}_{-14.0}$** (Gold-2; flat linear prior $73.9^{+18.3}_{-14.7}$; Guo+26 `J0941` $61.8^{+15.1}_{-12.2}$) and **$66.5^{+13.5}_{-11.2}\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$** (Primary-3; flat $68.8^{+13.9}_{-11.6}$; LOO $63.6$–$70.3$; Guo+26 `J0941` $60.8^{+12.2}_{-10.2}$; hierarchical free-$\sigma_\lambda$ $72.6^{+11.7}_{-10.4}$, $\lambda_{\mathrm{int}} = 1.009^{+0.179}_{-0.160}$). Forcing $\sigma_\lambda = 0$ shifts hierarchical $H_0$ to $78.6$, raw `FastSpecFit` `J0907` shifts Primary-3 $+7.2$ ($73.6$), and $a_{\mathrm{ani}} = 0.5 \to 5.0$ spans $10$–$18\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$. Our TDCOSMO-7 control recovers $78.3^{+5.7}_{-5.3}$ ($+0.47\sigma$ vs Birrer+2020 $74.5^{+5.6}_{-6.1}$). These $\sim 18\%$ bounds **do not resolve the Hubble tension**; they prove `GraL J1651`'s compression is an internal group MST rather than LOS $\kappa_{\mathrm{ext}}$ and show $90\%$ of newly timed Gaia DR4 lenses require 8–10 m IFU/AO follow-up (`DES J0407` & `2M1134` MUSE are QSO-dominated; low-$|b|$ `J1931-1653` carries a $+0.030$ $\kappa_{\mathrm{ext}}$ floor).

## Reproduce

Run `python3 -I findings/code/gaia-dr4-lensed-qso-kinematics-kappa-ext-mst/reproduce.py` (pure Python stdlib, offline) to verify all frozen tables, TDCOSMO-7 controls, QSO-blending curves, and $H_0$ bounds.

## Corrections

- 2026-12-30: Initial submission.
