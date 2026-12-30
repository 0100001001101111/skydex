---
id: wd-boltzmann-scale-height-mr-law
name: One-Constant Exact-Limit Boltzmann Scale-Height Law for White-Dwarf Radii and Gravitational Redshifts
short_description: One-constant exact-limit Boltzmann scale-height WD M-R-T law beats Nauenberg (1972) across 9,186 white dwarfs
claim: 'Using multi-seed evolutionary symbolic regression strictly on model-independent dynamical white-dwarf masses and eclipse radii (Parsons et al. 2017 detached eclipsing binaries, N = 26 across 25 systems; zero cooling-track masses), we discover a one-constant, exact-asymptotic-limit finite-temperature white-dwarf mass-radius-temperature-composition law: R(M, T_eff, mu_atm) = R_0(M) [1 + exp(-xi_0 / xi)], where R_0(M) = R_* sqrt(1 - (M/M_Ch)^(4/3)) / (M/M_Ch)^(1/3) is Nauenberg (1972)''s relativistic degenerate core radius (R_* = 0.01122 R_sun, M_Ch = 1.454 M_sun, mu_e = 2), xi = k_B T_eff R_0(M) / (mu_atm m_p G M) is the dimensionless atmospheric scale-height ratio built solely from fundamental constants, and xi_0 = (4.426 +/- 0.275) x 10^-5 (95% system-bootstrap CI [3.904, 4.978] x 10^-5). Preserving exact zero-temperature non-relativistic (R ~ M^-1/3), ultra-relativistic Chandrasekhar (R -> 0 as M -> M_Ch at any finite T_eff), and bounded high-T (1 <= R/R_0 < 2) limits, the law achieves
  6.81% system-grouped 5-fold CV RMSE (sMAD = 2.67%) on Parsons+17, beating Nauenberg (18.55%), 1p T-only (10.73%), 1p linear-xi (7.77%), 3p power law (8.78%), 6p quadratic (7.29%), and 46-table Bedard et al. (2020) tracks (8.53%). Frozen without refitting, exact monotone inversion to v_g(R, T_eff) transfers blind zero-shot across 9,160 unique unseen WDs (9,335 channel evaluations across six independent channels): deduplicated Raddi+25 VLT/UVES wide binaries (N = 49 unique stars, incl. 1 DAH; RMSE 3.75 vs 5.18 Nauenberg / 5.49 PL3 / 4.73 Poly6 / 3.88 Bedard+20; cRMSE 3.57 vs 4.16 / 5.44 / 4.73 / 3.74; sMAD 3.07; centered Delta BIC = -11.0 vs Nauenberg, -15.8 vs T-only, -48.9 vs PL3, -46.8 vs Poly6; cutting Hot-Cool drift from +3.73 to +1.10 km/s), 190 zero-Raddi-overlap SDSS DR19 x Gaia DR4 wide binaries (cRMSE 16.02, sMAD 13.89; beats N72/T1/Xi1_lin/Poly6/B20 on cRMSE and beats PL3 on complexity-penalized Delta BIC_ctr = -7.6), SDSS-V DA (N = 2,757; cRMSE 37.611, sMAD 34.113, Delta BIC_ctr
  = -30.7, 100% bootstrap win on cRMSE vs all six baselines), and disjoint eSDSS DA (N = 6,327; cRMSE 33.994, sMAD 31.063, Delta BIC_ctr = -90.5, 100% cRMSE win vs all six baselines). Independently fitting Raddi+25 (N = 49) recovers xi_0 = (3.985 +/- 0.398) x 10^-5 (+0.91 sigma) and predicts blind Parsons+17 radii to 6.49% RMSE (sMAD 3.38%, bias +0.15%). Post-hoc against Bedard+20''s full 3,136-point thick-H DA grid it reaches 2.85% RMSE (-0.18% bias) and, setting mu_atm = 2 with zero extra parameters, reaches 2.10% RMSE on the full 3,260-point thin-H DB grid. Shuffled-T_eff (200x, p < 0.005), zero-T flux-cut selection (100x, 0% fake wins), and planted linear-T (100x, 0% false xi wins) mocks pass cleanly; explicit failure modes on Hyades massive WDs (Pasquini+23: 2.19 vs 1.49 km/s Bedard+20) and cold He-atmosphere Coulomb contraction (Procyon B, Stein 2051 B) are documented.'
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
- White dwarf stars
- Stellar radii
- Stellar masses
- Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-30'
viewer: figure
equation:
  latex: R(M, T_{\mathrm{eff}}, \mu_{\mathrm{atm}}) = R_0(M)\left[1 + \exp\!\left(-\frac{\xi_0}{\xi}\right)\right],\quad \xi = \frac{k_B T_{\mathrm{eff}} R_0(M)}{\mu_{\mathrm{atm}} m_p G M}
  params: xi_0 = (4.426 +/- 0.275) x 10^-5 (mu_atm = 1 for H-rich DA; mu_atm = 2 for He-rich DB with zero extra fitted params); R_0(M) = 0.01122 R_sun * sqrt(1 - (M/1.454)^(4/3)) / (M/1.454)^(1/3)
  baseline: DEB CV 6.81% vs 18.55% N72 / 8.78% PL3 / 7.29% Poly6 / 8.53% B20; blind Raddi+25 (N=49) 3.75 vs 5.18 km/s (dBIC_ctr = -11.0); SDSS-V & eSDSS dBIC_ctr = -30.7 & -90.5
images:
  figure: findings/assets/wd-boltzmann-scale-height-mr-law/figure.webp
  figure_caption: 'Boltzmann WD M-R-T law: (A) collapsed inflation vs xi, (B) blind v_g transfer, (C) cross-channel RMSEs, (D) null & mock audit.'
summary_rows:
- label: flagship law (k=1)
  value: R_0(M) [1 + exp(-xi_0 / xi)], xi_0 = (4.426 +/- 0.275) x 10^-5
  dim: 1 fitted constant · zero pivot constants · exact T->0, M->0, M->M_Ch limits · bounded in [1,2)
- label: Parsons+17 DEB CV (N=26)
  value: 6.81% RMSE · 2.67% sMAD (5-fold system-grouped)
  dim: vs N72 18.55% · T1 10.73% · Xi1_lin 7.77% · PL3 8.78% · Poly6 7.29% · B20 8.53%
- label: Raddi+25 UVES (N=49)
  value: 3.75 RMSE · 3.57 cRMSE · 3.07 sMAD · dBIC_ctr = -11.0
  dim: unique stars · vs N72 5.18/4.16 · PL3 5.49/5.44 (-48.9) · Poly6 4.73/4.73 (-46.8) · B20 3.88/3.74
- label: SDSS x Gaia DR4 WB (190)
  value: 16.02 RMSE · 16.02 cRMSE · 13.89 sMAD (dBIC_ctr = -3.9)
  dim: beats N72/T1/Xi1_lin/Poly6/B20 on cRMSE (89-100% boot); PL3 edges cRMSE (15.90) but loses dBIC_ctr (-7.6)
- label: SDSS-V & eSDSS (9,084)
  value: SDSS-V cR=37.611 (sM 34.11) · eSDSS cR=33.994 (sM 31.06)
  dim: 100% cRMSE boot win vs all 6 baselines (N72/T1/Xi1_lin/PL3/Poly6/B20) · dBIC_ctr = -30.7 / -90.5
- label: Reverse, grid & mocks
  value: R25->DEB 6.49% · B20 DA 2.85% / DB(mu=2) 2.10% · Mocks 0%
  dim: rev xi_0=3.985+/-0.398 (+0.91s) · full 3,136/3,260 grid · shuf p<0.005 · flux & linear-T mocks 0/100
reproduce:
  command: python3 -I findings/code/wd-boltzmann-scale-height-mr-law/reproduce.py
  files:
  - path: findings/code/wd-boltzmann-scale-height-mr-law/reproduce.py
    label: Pure-stdlib offline verifier recomputing CV, blind cross-channel transfer (incl. PL3 & Poly6), reverse transfer, and null mocks
  - path: findings/code/wd-boltzmann-scale-height-mr-law/summary_validation.json
    label: Frozen machine-readable validation metrics, visual benchmarks, mocks, and integrity manifest
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/parsons17_debs.csv
    label: Parsons et al. (2017) detached eclipsing binary white dwarfs (N = 26)
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/raddi25_uves_wb.csv
    label: Deduplicated Raddi et al. (2025) VLT/UVES wide-binary white dwarfs (N = 49)
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/pasquini23_hyades_espresso.csv
    label: Pasquini et al. (2023) Hyades VLT/ESPRESSO massive white dwarfs (N = 8)
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/sdss_gaia_dr4_wb_clean.csv
    label: Zero-Raddi-overlap SDSS DR19 x Gaia DR4 wide-binary white dwarfs (N = 190)
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/sdssv_clean_da.csv
    label: SDSS-V DA white-dwarf gravitational-redshift sample (N = 2,757)
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/esdss_disjoint_clean_da.csv
    label: Disjoint eSDSS DA white-dwarf gravitational-redshift sample (N = 6,327)
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/bedard20_grid_eval.csv
    label: Post-hoc Bedard et al. (2020) thick-H DA and thin-H DB cooling-grid comparison table
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/visual_astrometric_benchmarks.csv
    label: Nearby dynamical/lensing benchmark white dwarfs (Sirius B, 40 Eri B, Procyon B, Stein 2051 B)
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/pysr_pareto_frontier.csv
    label: Multi-seed PySR Pareto frontiers across eclipsing-binary and gravitational-redshift runs
  - path: findings/code/wd-boltzmann-scale-height-mr-law/data/frozen_manifest.json
    label: Frozen file-integrity manifest for all nine observational CSV tables
  data_inputs: 'Public peer-reviewed observational catalogs: Parsons et al. (2017, MNRAS 470, 4473), Raddi et al. (2025, A&A 695, A131), Pasquini et al. (2023, MNRAS 522, 3710), Bond et al. (2015, 2017), Sahu et al. (2017), SDSS DR19 DA White Dwarf VAC (Crumpler et al. 2025), ESA Gaia DR4 GaiaSourceWithRv, and Bedard et al. (2020) Montreal cooling sequences (post-hoc benchmark only).'
credit:
  observed_by: VLT/X-shooter, VLT/UVES, VLT/ESPRESSO, HST, SDSS-I-V/BOSS, ESA Gaia DR3/DR4
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis on public Parsons+17, Raddi+25, Pasquini+23, Crumpler+25 & Gaia DR4 catalogs; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted symbolic regression and independent automated verification; not human peer-reviewed)'
data:
  survey: Parsons+17 DEBs, Raddi+25 VLT/UVES, Pasquini+23 VLT/ESPRESSO, Nearby Visual/Lensing Benchmarks, SDSS DR19 DA VAC x Gaia DR4 RVS
  release: Public archival releases (2015–2026)
  usage_rules: All observational catalogs and benchmark tracks are public archival datasets.
known_check:
  date: '2026-12-30'
  sources:
  - Public scaling-law index and symbolic-regression-laws archive (20 prior entries; 0 on white dwarfs)
  - arXiv & OpenAlex literature checks (Nauenberg 1972; Parsons+17; Bedard+20; Arseneau+24/25/26; Crumpler+24/25; Raddi+25)
  result: Zero prior submissions target white dwarfs and no published study reports the one-constant exact-limit Boltzmann scale-height mass-radius law R_0(M)[1 + exp(-xi_0/xi)] trained strictly on model-independent dynamical and gravitational-redshift observations.
reported_to: not yet
---

## Summary

Analytic white-dwarf mass–radius relations have relied for five decades on Nauenberg (1972)'s zero-temperature formula, $R_0(M)$, while finite-temperature inflation requires multi-table cooling grids (e.g., Bédard et al. 2020). Training multi-seed `PySR` strictly on model-independent dynamical masses and eclipse radii—excluding all cooling-track mass or $\log g$ columns—we discover a single-constant, exact-asymptotic-limit law:

$$R(M, T_{\mathrm{eff}}, \mu_{\mathrm{atm}}) = R_0(M)\left[1 + \exp\!\left(-\frac{\xi_0}{\xi}\right)\right], \qquad \xi \equiv \frac{k_B T_{\mathrm{eff}} R_0(M)}{\mu_{\mathrm{atm}}\,m_p G M} = \frac{k_B T_{\mathrm{eff}}}{\mu_{\mathrm{atm}}\,m_p c\,v_{g,0}(M)},$$

with $R_0(M) = R_*\sqrt{1-(M/M_{\mathrm{Ch}})^{4/3}}/(M/M_{\mathrm{Ch}})^{1/3}$ ($R_* = 0.01122\,R_\odot$, $M_{\mathrm{Ch}} = 1.454\,M_\odot$, $\mu_e = 2$) and one dimensionless constant $\xi_0 = (4.426 \pm 0.275)\times 10^{-5}$ (system-grouped bootstrap 95% CI $[3.904, 4.978]\times 10^{-5}$) fitted solely to $N=26$ detached eclipsing binary (DEB) white dwarfs (Parsons et al. 2017; 25 systems, $0.316\text{--}0.840\,M_\odot$, $3{,}570\text{--}63{,}000\,\mathrm{K}$). Built purely from fundamental constants (zero arbitrary pivots), $\xi$ enforces exact $T_{\mathrm{eff}}\to 0$ ($R\to R_0\propto M^{-1/3}$), exact Chandrasekhar ($R\to 0$ as $M\to M_{\mathrm{Ch}}$ at any finite $T_{\mathrm{eff}}$), and bounded high-$T$ ($1 \le R/R_0 < 2$) limits.

## Cross-Channel Validation & Baselines

Because $R(M, T_{\mathrm{eff}})$ decreases strictly monotonically with $M$, freezing $\xi_0$ predicts gravitational redshift $v_g(R_{\mathrm{phot}}, T_{\mathrm{eff}}) = G M(R_{\mathrm{phot}}, T_{\mathrm{eff}})/(c R_{\mathrm{phot}})$ with zero shared measurement between spectroscopic $v_g$ and photometric $R_{\mathrm{phot}}$. Across **9,186 unique WDs** (`9,160` unseen + `26` DEB train; `9,361` total channel evaluations, accounting for `173/190` Gaia DR4 wide binaries shared with single-star SDSS-V/eSDSS under distinct companion-subtracted $v_g$ targets and `2` Raddi+25 stars in eSDSS), every same-input baseline (including exact closed-form `PL3` and `Poly6`) is scored on every channel:

| Channel ($N$) | Metric | N72 ($k=0$) | T1 ($k=1$) | $\xi$-lin ($k=1$) | PL3 ($k=3$) | Poly6 ($k=6$) | Bédard+20 | **Boltzmann ($k=1$)** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Parsons+17 CV (26)** | RMSE/sMAD (%) | 18.55/12.37 | 10.73/10.25 | 7.77/3.82 | 8.78/4.73 | 7.29/5.60 | 8.53/4.00 | **6.81/2.67** |
| **Raddi+25 UVES (49)** | cRMSE/sMAD | 4.16/2.94 | 4.20/3.00 | 3.78/3.13 | 5.44/3.39 | 4.73/2.45 | 3.74/3.03 | **3.57**/3.07 |
| **Pasquini+23 (8)** | RMSE/cRMSE/sMAD | 3.21/1.23/1.35 | 4.10/1.54/1.02 | 1.75/1.47/0.62 | 2.59/1.75/1.10 | 1.72/1.59/0.84 | **1.49/1.38**/0.97 | 2.19/1.80/**0.76** |
| **SDSS$\times$DR4 WB (190)** | cRMSE/sMAD | 16.41/14.91 | 16.48/13.95 | 16.11/14.13 | **15.90/13.65** | 16.08/14.04 | 16.14/14.06 | 16.02/13.89 |
| **SDSS-V DA (2,757)** | cRMSE/sMAD | 37.876/34.11 | 37.991/34.44 | 37.690/34.19 | 38.058/33.70 | 37.891/34.12 | 37.701/33.95 | **37.611**/34.11 |
| **eSDSS DA (6,327)** | cRMSE/sMAD | 34.262/31.24 | 34.277/31.11 | 34.063/31.15 | 34.388/31.29 | 34.278/31.28 | 34.076/31.10 | **33.994/31.06** |
| **Reverse R25$\to$DEB** | RMSE/sMAD (%) | 18.55/12.37 | 13.61/9.41 | 10.61/5.73 | — | — | 8.53/4.00 | **6.49/3.38** |

On deduplicated Raddi+25 (`N=49`, 47 DA, 1 DAZ, 1 magnetic DAH), raw RMSE falls from `5.18` (N72) to `3.75 km/s` (`dBIC_raw = -27.9`, `dBIC_ctr = -11.0` vs N72, `-48.9` vs PL3, `-46.8` vs Poly6), cutting Hot ($\ge 15\,\mathrm{kK}$) minus Cool drift from `+3.73 ± 1.14` (`+3.3σ`) to `+1.10 ± 1.07 km/s` (`+1.0σ`). On `SDSS×DR4 WB`, `PL3` edges raw/centered scatter (`15.90` vs `16.02`) while losing on complexity-penalized `dBIC_ctr` (`-7.6`); on `SDSS-V` and `eSDSS`, Boltzmann achieves `100%` bootstrap wins on `cRMSE` vs all six baselines (`dBIC_ctr = -30.7`, `-90.5` vs N72; `-80.9`, `-163.3` vs PL3; `-80.5`, `-149.0` vs Poly6). Bulk `sMAD` on Raddi+25 and SDSS-V stays near-tied with `N72`/`B20` because cool canonical-mass stars dominate the median while thermal inflation acts on hot/low-mass stars, whereas Parsons+17, WB190, and eSDSS improve on both `cRMSE` and `sMAD`. Independent fitting of Raddi+25 alone recovers $\xi_0 = (3.985 \pm 0.398)\times 10^{-5}$ (`+0.91σ`) and predicts blind DEB radii to `6.49%` RMSE (`bias +0.15%`). Post-hoc against Bédard+20's full grid ($0.35\text{--}1.30\,M_\odot$, $5\text{--}50\,\mathrm{kK}$), it matches `3,136` thick-H DA points to `2.85%` (`bias -0.18%`) and `3,260` thin-H DB points to `2.10%` at $\mu_{\mathrm{atm}} = 2$ with zero extra parameters.

## Ablations, Null Controls & Where It Fails

- **Ablations & mocks:** Dropping gravity coupling (`T1`) or replacing bounded $\exp(-\xi_0/\xi)$ with linear $a\xi$ degrades `cRMSE` on Raddi+25 (99.2%/96.3% boot win), WB190 (100%/97.8%), SDSS-V (100%), and eSDSS (100%); in parent ablation tests, adding a 2nd Coulomb or amplitude parameter degrades DEB CV (+0.25%/+0.70%) and SDSS `cRMSE` (`0%` win) and is dropped. Shuffled-$T_{\mathrm{eff}}$ permutations on Raddi+25 (200$\times$) yield `4.379 ± 0.180` vs real `3.747 km/s` (`p < 0.005`); 100$\times$ zero-$T$ flux-cut mocks worsen `cRMSE` by `+0.618 ± 0.138 km/s` (`0/100` fake wins); 100$\times$ planted linear-$T$ mocks select `T1` in `100/100` trials (`0%` false wins).
- **Where it fails:** (1) On massive Hyades WDs (`Pasquini+23`, $0.68\text{--}0.84\,M_\odot$) and Sirius B (`+3.54%`), $\exp(-\xi_0/\xi)$ underpredicts thick-H inflation vs Bédard+20 (`2.19` vs `1.49 km/s`); (2) since $1+\exp(-\xi_0/\xi)\ge 1$, it cannot capture the $\sim 2\text{--}3\%$ Hamada–Salpeter Coulomb contraction of cold He-atmosphere WDs (`Procyon B -2.67%`, `Stein 2051 B -1.73%`; `40 Eri B -4.95%`); (3) SDSS-V and eSDSS exhibit a $3.9\,\mathrm{km\,s^{-1}}$ residual zero-point offset on `rv_corv_asym_corr` ($+1.06$ vs $-2.84\,\mathrm{km\,s^{-1}}$; $4.8\,\mathrm{km\,s^{-1}}$ raw mean difference), requiring centered-scatter evaluation.

## Reproduce

Run `python3 -I findings/code/wd-boltzmann-scale-height-mr-law/reproduce.py` (pure Python stdlib, offline, ~25 s) to verify all nine frozen CSV tables and regenerate `summary_validation.json`.

## Corrections

- 2026-12-30: Initial submission.
