---
id: gaia-dr4-885273024054466688-halo-variable-amplitude-collapse
name: Gaia DR4 885273024054466688
short_description: "Uncataloged outer-halo ~85-day variable whose 1-mag dips collapsed into a clean sinusoid in 2024"
claim: "A pre-registered 12-year Gaia DR4 + ZTF sweep of 419,335 clean stars in a 119.2 sq deg Galactic anticenter patch identifies an uncataloged outer-halo ~85-day variable star candidate (Gaia DR4 885273024054466688 / ZTF18aaaaqjl, Teff ~ 4576 K, logg ~ 1.95) that exhibited irregular 0.96 to 1.14 mag minima from 2015 through 2023 before undergoing a 54% amplitude collapse into a coherent 84.3-day sinusoid in 2024 to 2025, confirmed across two ZTF fields with flat same-field controls."
claim_type: new discovery
kind: variable-star-candidate
moving: false
discoverer: "Sanchay Singh (@Sanchay117)"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: "findings/assets/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/cutout.webp"
  cutout_label: "Legacy Survey DR10 grz (N up, E left)"
  fov_arcsec: 36
  survey: legacy
  blink_surveys: ["dss2", "ps1", "legacy", "unwise"]
  figure: "findings/assets/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/figure.webp"
  figure_caption: "Top: 12-year light curve of Gaia DR4 885273024054466688 bridging Gaia DR4 G (orange, 2014-2019) with ZTF r (black) and ZTF g (green, 2018-2025 across fields 614 and 1659). Bottom left: phase-folded light curve at P = 170.78 d (2 x 85.39 d) contrasting 2018-2023 deep minima (black) with the coherent 2024-2025 sinusoid (red triangles). Bottom right: annual ZTF r P95-P05 amplitude vs three matched same-field control stars."
coords:
  ra_deg: 108.96384223
  dec_deg: 28.53654180
  epoch_mjd: 59303.158
identifiers:
  - "Gaia DR4 885273024054466688"
  - "ZTF18aaaaqjl"
  - "2MASS J07155132+2832114"
  - "WISEA J071551.32+283211.5"
  - "ATO J108.9638+28.5365"
summary_rows:
  - label: period
    value: "84.3 to 85.5 d"
    dim: "Gaia 84.45 d, ATLAS 84.80/169.61 d, ZTF 2024-25 84.32 d (LS=0.697)"
  - label: amplitude drop
    value: "0.82 -> 0.38 mag (r)"
    dim: "54% drop (Levene p = 2.0e-8); g: 1.03 -> 0.51 mag (p = 1.1e-5)"
  - label: host star
    value: "G = 16.79, Teff = 4576 K"
    dim: "logg = 1.95, b = +17.5 deg, dsc_prob_star = 1.0, RUWE = 0.980"
  - label: controls
    value: "0.012 mag nightly RMS"
    dim: "3 matched stars (0.015 mag exposure RMS; max excursion 0.026 mag); 2 ZTF fields"
  - label: sweep context
    value: "419,335 stars / 119.2 sq deg"
    dim: "Gate 1: 7/14 strict (13/14 1-band); Gate 2: 0/50 FPR, 88-100% slow-dip"
reproduce:
  command: "python3 findings/code/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/recompute.py"
  files:
    - path: findings/code/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/recompute.py
      label: Recomputes periodograms, amplitude collapse, field check, color slope, and control RMS
    - path: findings/code/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/gaia_dr4_epochs.csv
      label: Gaia DR4 EpochPhotometry (60 transits, 2014 to 2019)
    - path: findings/code/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/ztf_nightly.csv
      label: ZTF DR nightly medians for target (zr, zg; fields 614 and 1659) and 3 same-field controls
    - path: findings/code/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/known_check_log.csv
      label: Timestamped multi-catalog known-object vetting log including 6 positive CANARY rows
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source and CDN EpochPhotometry (Dec 2026); IRSA/SNAD ZTF DR light curves (fields 614, 1659); ALeRCE ZTF alert broker; 2MASS PSC; AllWISE; Legacy Survey DR10."
credit:
  observed_by: "ESA Gaia (DPAC); Zwicky Transient Facility (ZTF); 2MASS; WISE; DESI Legacy Imaging Surveys"
  measured_by: "Sanchay Singh (analysis with Antigravity AI assistant)"
  found_by: "Sanchay Singh (@Sanchay117)"
data:
  survey: "Gaia DR4 + ZTF + AllWISE + 2MASS"
  release: "Gaia DR4 (Dec 2026); ZTF DR (via SNAD/IRSA); AllWISE; 2MASS PSC; Legacy Survey DR10"
  usage_rules: "All data are public archive releases with no proprietary restrictions."
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP (Harvard mirror, r=15\")"
    - "AAVSO VSX via VizieR (B/vsx/vsx, r=15\")"
    - "ASAS-SN Variable Stars (II/366/catv2021, r=15\")"
    - "ZTF Periodic Variables Chen+2020 (J/ApJS/249/18, r=10\")"
    - "Catalina Sky Survey Drake+2014 (J/ApJS/213/9, r=10\")"
    - "Gaia DR3 variable catalogues (I/358 vclassre/vcep/vlpv, r=10\")"
    - "Gaia DR4 vari_classifier_result, vari_cepheid, vari_rrlyrae, vari_lpv, vari_eb, vari_yso, vari_agn"
    - "ATLAS Variable Stars Heinze+2018 (J/AJ/156/241/table4, r=15\")"
    - "NED TAP, Milliquas v8, LAMOST DR7, ALeRCE ZTF, OpenAlex/arXiv, and Skydex (874 entries)"
  result: "Absent from SIMBAD, VSX, ASAS-SN, ZTF Chen+2020, Catalina, Gaia DR3 variable tables, OpenAlex/arXiv, and Skydex. In Gaia DR4, phot_variable_score = 0.999993 but phot_variable_best_class is NaN and all dedicated class tables (Cepheid, LPV, EB, YSO, RR Lyr, AGN) are empty. ATLAS Heinze+2018 lists only an unclassified irregular/half-dubious entry (ATO J108.9638+28.5365: Class=IRR, P_IRR=0.513, P_dubious=0.476, P_LPV=0.010, P_Mira=0.0, fp-domper-o=84.80 d, fp-domper-c=169.61 d)."
reported_to: "not yet"
---

## Evidence

- **Blind sweep context (LongFade pilot `PILOT-ANTICENTER-N1`):** Pre-registered sweep of `RA in [102.0, 114.0] deg`, `Dec in [+28.0, +40.0] deg` (`119.2 sq deg`, `419,335` Stage-1 clean Gaia DR4 stars in `12.5 <= G <= 18.0`, `1,937` ALeRCE ZTF alert objects with `ndet >= 10` since 2020). Pre-blind calibration passed Gate 1 blind recovery (`7/14` strict dual-band recovery and `13/14` single-band triggers across known Skydex/SIMBAD dippers and R CrB stars) and Gate 2 synthetic injection on 50 real quiet ZTF stars in `CAL-QUIET-N1` (`0/50` zero-injection false positives; `88% to 100%` completeness for `>= 0.50 mag`, `FWHM >= 150 d` dips; `92% to 96%` for secular fades `>= 0.50 mag`).
- **Four-survey period consistency:** Independent Lomb-Scargle scans recover the same `~85 d` fundamental timescale across Gaia DR4 `G` (2014-2019: `84.45 d`, LS power `0.464` across 60 transits; `84.55 d` on 35 nightly medians), ATLAS `o`/`c` (2015-2017: `84.80 d` / double `169.61 d`), ZTF `r` 2018-2023 (`85.50 d`, LS `0.265` vs 99% shuffle `0.040`), ZTF `g` 2018-2023 (`85.12 d`, LS `0.222`), and ZTF `r` 2024-2025 (`84.32 d`, LS `0.697`).
- **2024 to 2025 amplitude collapse across two independent ZTF fields:** Between 2018-2023 (`n = 349` nights in `zr`, `265` in `zg`) and 2024-2025 (`n = 112` nights in `zr`, `74` in `zg`), the 95th-to-5th percentile amplitude dropped by 54% in `zr` (`0.817 -> 0.375 mag`, Levene `p = 2.00e-8`) and 51% in `zg` (`1.030 -> 0.507 mag`, Levene `p = 1.15e-5`). The bright envelope remained steady (`P05 = 16.33 mag` in both 2024 and 2025 vs `16.17 to 16.40 mag` in 2018-2023) while deep `17.1 to 17.3 mag` minima vanished and sinusoidal coherence jumped (`LS power 0.265 -> 0.697`). Both independent ZTF fields confirm the drop on nightly medians: field 614 (`0.833 -> 0.377 mag`, faintest `17.332 -> 16.744`) and field 1659 (`0.574 -> 0.331 mag`, faintest `17.078 -> 16.707`).
- **Control stars and null tests:** Three matched same-field Gaia DR4 control stars within 3.2 arcmin (`G = 16.62 to 16.80`) stay flat across all 8 years (`0.0117 to 0.0123 mag` nightly robust RMS; `0.0146 to 0.0158 mag` per-exposure RMS; max excursion `0.024 to 0.026 mag` during deep minima; `0` control dips). On 200 scrambled-time permutations of the target ZTF `r` light curve, temporal smoothness (`Abbe = 0.1031`) yields `0/200` null hits (`p = 0.00498`; episode area `1/200`, `p = 0.00995`).
- **Isolated stellar point source:** Legacy Survey DR10 cutout shows an isolated point source with zero Gaia DR4 neighbors within 3 arcsec (`ruwe = 0.980`, `ipd_frac_multi_peak = 0`, `blended = 0`, `classprob_dsc_combmod_star = 1.0`, `classprob_dsc_combmod_quasar = 1.05e-8`).

## Measured

- **Astrometry (Gaia DR4):** `RA = 108.96384223 deg`, `Dec = +28.53654180 deg` (`l = 189.24 deg`, `b = +17.52 deg`); `parallax = -0.0142 +- 0.0426 mas`; `pmra = +0.081 mas/yr`, `pmdec = -0.506 mas/yr`; `RUWE = 0.980`.
- **Photometry & SED:** Gaia DR4 `G = 16.786` (`BP - RP = 1.486`, `60` transits from MJD `56914.15` to `58772.13`, full `G` range `1.056 mag`: `16.383` to `17.439`); Pan-STARRS1 `g = 17.788`, `r = 16.833`, `i = 16.388`, `z = 16.268`, `y = 16.102`; 2MASS `J = 14.678 +- 0.038`, `H = 14.438 +- 0.061`, `K = 14.224 +- 0.074` (`J - K = 0.454`); AllWISE `W1 = 13.847`, `W2 = 13.600` (`W1 - W2 = 0.247`), `W3` undetected (`SNR = -1.2`, `ph_qual = AAUU`).
- **Gaia DR4 GSP-Phot parameters:** `Teff = 4576 K`, `logg = 1.95`, `[M/H] = -0.35`, `A_G = 0.50`, `E(BP-RP) = 0.25`, `distance_gspphot = 23.5 kpc`.
- **ZTF DR light curve (`1,069` `zr` and `389` `zg` clean exposures, MJD `58204.21` to `60968.46`):** Bright baseline `m0(r) = 16.375`, `m0(g) = 17.330`; deepest sustained episode in March 2021 (MJD `59280` to `59312`: `0.957 mag` in `zr`, `1.141 mag` in `zg`); color-magnitude correlation across `257` same-night pairs shows significant reddening when faint (`Spearman rho(r, g-r) = +0.479`, `p = 3.87e-16`, slope `d(g-r)/dr = +0.153`, paired dip depth ratio `delta_g / delta_r = 1.073`, IQR `0.165`).
- **Alternating-minima test at `P = 170.78 d` (`2 x 85.39 d`):** Over 2018-2023, median primary-window `r` (`16.672`, `n = 95`) vs secondary-window `r` (`16.685`, `n = 80`) yields Mann-Whitney `p = 0.468` (no phase-locked strict deep/shallow alternation over 6 years; deep minima recurred at irregular multiples of `~85 d`: spacings `92, 345, 411, 247, 78, 462 d`).

## Inferred

- **Outer-halo evolved giant / post-AGB pulsator candidate:** Zero parallax (`-0.014 +- 0.043 mas`), low proper motion (`0.51 mas/yr`, corresponding to `~57 km/s` tangential velocity at `23.5 kpc`), `logg = 1.95`, `Teff = 4576 K`, and an `~85 d` pulsation timescale place the star in the outer Galactic disk/halo (`~15 to 30 kpc` if an RGB/AGB giant, or `~40 to 80 kpc` if a luminous Type II Cepheid / RV Tauri pulsator obeying the K-band period-luminosity relation, where `M_K ~ -5.3 to -6.0` for `K = 14.22`).
- **Physical cause of the 2024 amplitude collapse:** The abrupt disappearance of `1.0 to 1.2 mag` irregular minima while the `84.3 d` bright-state oscillation became cleanly sinusoidal (`LS power 0.697`) resembles pulsation-mode switching / amplitude modulation seen in semi-regular and RV Tauri variables (e.g., R Sct or U Mon low-amplitude episodes), or cessation of episodic circumstellar dust condensation. Because AllWISE `W3` is undetected (upper limit only) and `W1 - W2 = 0.247`, there is no detected hot dust excess, favoring an intrinsic pulsation-regime transition (with cool dust not ruled out).

## Confidence

- **Detection and 2024 amplitude collapse:** High, quantitatively computed (`p_shuffle = 0.00498`, Levene `p = 2.0e-8` in `zr` and `1.1e-5` in `zg`, confirmed across two independent ZTF fields with 3 flat controls at `0.015 mag` RMS, and `~85 d` period independently recovered in Gaia DR4, ATLAS, and ZTF).
- **Physical classification (RV Tauri / Type II Cepheid vs semi-regular AGB/halo giant):** Judgment call at candidate status; optical spectroscopy is needed to distinguish exact evolutionary class and metallicity.

## Left out

- In the broader `PILOT-ANTICENTER-N1` sweep (`419,335` clean Gaia DR4 stars, `1,937` ALeRCE objects), 8 other Stage-3 survivors were excluded from novel stellar status and logged in `data/pilot_ch2_complete.json` and `data/pilot_sweep_results.json`: 5 known Galactic variables (including `ASASSN-14gu`, `EB*` systems, and `AB?` giants), 3 extragalactic AGN/blazars (`7C 070948.20+370109.00`, `RX J0706.5+3744`, and Gaia DR4 `AGN` `873578691397095296`), plus `Gaia DR4 892841619720463488` (excluded during deep vetting because `gaiadr4.vari_long_period_variable` lists `score_lpv = 1` and its ZTF light curve shows ordinary ~540 d semiregular LPV oscillation).
- No ZTF exposures were dropped by `catflags` because SNAD serves `catflags == 0` ZTF DR light curves (`1,458` target `zr`+`zg` exposures retained).

## Open questions

- An optical classification spectrum (e.g., spectral type, `[Fe/H]`, radial velocity, and check for Balmer/TiO/CH/CN shock emission features characteristic of RV Tauri or W Virginis stars).
- Continued 2026 to 2027 monitoring in ZTF and Rubin/LSST to test whether the `84.3 d` low-amplitude sinusoidal state persists or resumes `1.0+ mag` deep minima.

## Reproduce

Run from repository root:
```bash
python3 findings/code/gaia-dr4-885273024054466688-halo-variable-amplitude-collapse/recompute.py
```
The script reads `gaia_dr4_epochs.csv` and `ztf_nightly.csv` in the same folder and reproduces every quoted period, amplitude-collapse p-value, field-by-field metric, color-magnitude correlation, and control-star RMS.

## Corrections
