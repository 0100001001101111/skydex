---
id: gaia-dr4-vari-unsupervised-three-roap-stars
name: "Three Uncatalogued Magnetic roAp Stars Recovered from Gaia DR4 VariUnsupervised"
batch_count: 3
short_description: "Three uncatalogued magnetic roAp stars missed by Gaia DR4 supervised classes, led by TIC 61847189's dipole triplet"
claim: "A DPAC-label-free search of Gaia DR4's 18-dimensional VariUnsupervised (VADE_BRIGHT) latent space paired with NASA TESS SPOC 2-minute photometry identifies three uncatalogued magnetic rapidly oscillating Ap (roAp) stars—all omitted from Gaia DR4 VariClassifierResult and absent from Renson & Manfroid (2009): TIC 61847189 (7.93-min Kurtz polarity-reversing dipole triplet, ν₀ = 181.680 d⁻¹, ΔBIC = +825.2, Gaia XP Δa = +9.74 mmag dereddened, Gaia DR4 5.2-yr P_rot = 2.2862 d with anti-phase BP/RP modulation), TIC 398244587 (8.59-min pulsator + second overtone, Δa = +13.33 mmag dereddened, Gaia DR4 double-wave P_rot = 7.7761 d with anti-phase BP/RP modulation), and TIC 439967751 (7.00-min SNR = 23.8 pulsator, Δa = +9.13 mmag dereddened, Gaia DR4 G-band P_rot = 3.1192 d)."
claim_type: new discovery
status: candidate
kind: variable-star
hunt: atypical-chemical-abundances
moving: false
known_host: true
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-28"
reported_to: "not yet"
uat:
  - "Rapidly oscillating Ap star"
  - "Ap stars"
  - "Chemically peculiar stars"
  - "Asteroseismology"
credit:
  observed_by: "ESA Gaia Mission (DR4 VariUnsupervised, EpochPhotometry, NSS, and DR3 XP sampled spectra) and NASA TESS Mission (SPOC 2-min light curves and TPFs)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4/DR3 and NASA TESS"
  release: "Gaia DR4 (VariUnsupervised, EpochPhotometry, GaiaSource, NssTwoBodyOrbit), Gaia DR3 (XP_SAMPLED), and TESS SPOC 2-min Sectors 1–109"
  usage_rules: "Public archival data (ESA Gaia Archive and NASA MAST); all derived proof tables and figures freely redistributable."
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: "findings/assets/gaia-dr4-vari-unsupervised-three-roap-stars/figure.webp"
  figure_caption: "3-star verification: TESS high-frequency spectra, 5.2-yr Gaia DR4 anti-phase BP/RP rotation folds, TPF localization, and XP 5200 Å dips."
coords:
  ra_deg: 109.918661
  dec_deg: -0.530752
  epoch_mjd: null
identifiers:
  - "TIC 61847189"
  - "Gaia DR4 3110217889007997440"
  - "TIC 398244587"
  - "Gaia DR4 3484665335576172032"
  - "TIC 439967751"
  - "Gaia DR4 393059949346351488"
summary_rows:
  - label: "Uncatalogued roAp stars"
    value: "3 confirmed (TIC 61847189, TIC 398244587, TIC 439967751)"
    dim: "All 3 omitted from Gaia DR4 VariClassifierResult and Renson (2009)"
  - label: "Lead TIC 61847189"
    value: "ν₀ = 181.680 d⁻¹ (7.93 min), Kurtz dipole triplet"
    dim: "SNR 20.9 · ΔBIC +825.2 · tan i tan β = 6.14 · Gaia P_rot = 2.2862 d (r_BP,RP = −0.53)"
  - label: "TIC 398244587 & TIC 439967751"
    value: "167.651 d⁻¹ (8.59 min) & 205.580 d⁻¹ (7.00 min)"
    dim: "XP Δa_dered = +13.33 & +9.13 mmag · Gaia P_rot = 7.7761 d (R²_RP = 0.90) & 3.1192 d"
  - label: "Blind latent enrichment"
    value: "11/52 (21.2%) vs 0/57 (0.0%) Ap stars (Δa ≥ +10 mmag)"
    dim: "Fisher p = 1.6×10⁻⁴ · OOF ROC-AUC = 0.8876 (zero DPAC labels) · TPF Δr = 0.20–0.36 px"
known_check:
  date: "2026-12-28"
  sources:
    - "Holdsworth et al. (2021, 2024) TESS roAp catalogs"
    - "Balona (2022) TESS Ap/roAp catalog (J/MNRAS/510/5743)"
    - "Rolo et al. (2026) TESS roAp survey"
    - "Renson & Manfroid (2009) Ap/Am/HgMn catalog"
    - "AAVSO VSX, SIMBAD, VizieR, arXiv, OpenAlex, and live Skydex"
  result: "Zero prior roAp, high-frequency pulsation, Ap chemical peculiarity, or AAVSO VSX variable-star entries found for any of the three stars across all checked catalogs, literature archives, and live Skydex findings/PRs. All three are absent from our earlier supervised Gaia DR4 roAp search because Gaia DR4 VariClassifierResult omits them; Gaia DR4 NssTwoBodyOrbit lists wide ~1065 d astrometric orbits for TIC 398244587 and TIC 439967751, and NED carries only a benign WISEA catalog entry (WISEA J071940.47-003150.6 at 0.1\") on the bright foreground star TIC 61847189."
reproduce:
  command: "python3 -I findings/code/gaia-dr4-vari-unsupervised-three-roap-stars/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-roap-stars/reproduce.py"
      label: "Offline Python 3 stdlib verifier (table integrity, Gaia DR4 EpochPhotometry rotational refits, and metric assertions)"
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-roap-stars/confirmed_roap_stars.csv"
      label: "Frozen TESS oblique-pulsator, TPF, Gaia XP Δa, NSS, and Gaia DR4 EpochPhotometry summary table (N=3)"
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-roap-stars/gaia_dr4_epoch_photometry_3stars.csv"
      label: "Clean Gaia DR4 G/BP/RP transit photometry (5.2–5.4 yr baselines) for the three confirmed stars"
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-roap-stars/manifest.json"
      label: "File integrity digests and corpus-level blind-spot, OOF ROC, and Fisher enrichment summary"
---

## What was found

Auditing `278` Gaia DR4-matched known magnetic rapidly oscillating Ap (roAp) stars shows that DPAC's supervised `VariClassifierResult` (`ACV`/`CP`/`SXARI`) misses **`58/101` (`57.4%`)** of known roAp stars present in Gaia DR4's unsupervised 18-dimensional `VariUnsupervised` (`VADE_BRIGHT`) manifold. Taking the union with `VariUnsupervised` lifts total known-roAp recall `1.85×` (`24.5% → 45.3%`).

Screening bright A/F stars in `VADE_BRIGHT` (`G < 12.0`, `0.00 ≤ BP − RP ≤ 0.65`) with a DPAC-label-free 18D latent cascade (5-fold OOF `ROC-AUC = 0.8876`; blind Gaia XP Maitzen `Δa ≥ +10 mmag` Ap enrichment `11/52` [`21.2%`] vs `0/57` [`0.0%`] in random controls, Fisher `p = 1.6×10⁻⁴`) and vetting the top 60 uncatalogued TESS SPOC 2-minute targets yields **three brand-new, uncatalogued magnetic roAp stars** (all omitted by DPAC and absent from Renson & Manfroid 2009):

1. **`TIC 61847189` (`Gaia DR4 3110217889007997440`, flagship)** — Exhibits a textbook Kurtz polarity-reversing oblique dipole triplet (`i + β > 90°`) in TESS `S33` at `ν₀ = 181.68029 d⁻¹` (`7.93 min`, `A₀ = 0.141 mmag`) flanked by rotational sidebands at `ν₀ − f_rot = 181.2424 d⁻¹` (`0.365 mmag`) and `ν₀ + f_rot = 182.1182 d⁻¹` (`0.502 mmag`, `SNR = 20.94`, `ΔBIC_M0 = +825.2`, `ΔBIC_sideband = +298.7`, `tan i tan β = 6.14`). Independent 5.2-year Gaia DR4 `EpochPhotometry` (`108` `G`, `101` `BP`, `100` `RP` transits over `1,897 d`) locks the exact global peak in all channels to **`P_rot = 2.28624 d`** (`f = 0.43740 d⁻¹` vs TESS `0.43789 d⁻¹`) with strong anti-phase `BP/RP` rare-earth flux redistribution (`A_BP = 6.45`, `A_RP = 13.98`, `A_{BP-RP} = 18.76 mmag`, `R²_RP = 0.850`, `Δφ(BP, RP) = 129.5°`, `r(BP, RP) = −0.525`). Gaia XP confirms the `5200 Å` depression (`Δa = +9.25 mmag`, `+9.74 mmag` dereddened); `RUWE = 1.04`, zero NSS flags.
2. **`TIC 398244587` (`Gaia DR4 3484665335576172032`)** — Top-ranked latent hit with strong Gaia XP `Δa = +12.46 mmag` (`+13.33 mmag` dereddened, `dep5200 = 4.91%`), zero Gaia neighbors within `42″`, and a coherent `S36` mode at `ν₀ = 167.65060 d⁻¹` (`8.59 min`, `SNR = 8.38`, `ΔBIC_M0 = +68.5`) plus a second overtone at `173.130 d⁻¹` (`Δν = 63.4 μHz`). Gaia DR4 `EpochPhotometry` (`1,948 d`) reveals its true double-wave rotation period **`P_rot = 7.77605 d`** (`2×` TESS's `3.91 d` half-wave) with anti-phase `BP/RP` redistribution (`A_BP = 8.26`, `A_RP = 10.84`, `A_{BP-RP} = 18.87 mmag`, `R²_RP = 0.902`, `Δφ = 142.8°`, `r = −0.356`). Gaia DR4 `NssTwoBodyOrbit` lists a wide astrometric binary (`P_orb = 1069 d`, `e = 0.25`, `sig = 62.0`).
3. **`TIC 439967751` (`Gaia DR4 393059949346351488`)** — High-SNR `7.00-min` pulsator in `S57` (`ν₀ = 205.58001 d⁻¹`, `A = 0.358 mmag`, `SNR = 23.79`, `ΔBIC_M0 = +704.0`), with reddening-corrected Gaia XP `Δa = +9.13 mmag` (`+3.78 mmag` raw at `E(BP − RP) = 0.135`, `dep5200 = 3.88%`). Gaia DR4 `G` photometry (`120` transits over `1,963 d`) independently recovers `P_rot = 3.11915 d` (`A_G = 1.42 mmag`, `Δχ²_emp = 54.5`, matching TESS `3.1136 d`). Wide Gaia DR4 astrometric binary (`P_orb = 1063 d`, `e = 0.18`, `sig = 108.2`).

## Measured

| Star (`Gaia DR4`) | `G` / `Teff` | XP `Δa` raw/dered | Sec | `ν₀` (`d⁻¹`) / `P` | SNR (SAP) | `ΔBIC` (M0/M1) | Transfer `Δχ²` | TPF `Δr` | Gaia `P_rot` (`d`) / `r(BP,RP)` |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `TIC 61847189` (`3110217889007997440`) | `11.12`/`7702K` | `+9.25`/`+9.74` | `33` | `181.680`/`7.93m` | `20.9` (`20.7`) | `+825.2`/`+308.5` | `+419.2`/`+443.7` | `0.33 px` | `2.28624` / `−0.525` |
| `TIC 398244587` (`3484665335576172032`) | `11.27`/`7517K` | `+12.46`/`+13.33` | `36` | `167.651`/`8.59m` | `8.4` (`7.9`) | `+68.5`/`+9.6` | `+38.4`/`+50.6` | `0.20 px` | `7.77605` / `−0.356` |
| `TIC 439967751` (`393059949346351488`) | `10.43`/`7640K` | `+3.78`/`+9.13` | `57` | `205.580`/`7.00m` | `23.8` (`23.7`) | `+704.0`/`+9.8` | `+454.3`/`+279.5` | `0.36 px` | `3.11915` / `+0.095` |

All three pass half-sector bidirectional transfer, `4/4` detrending/bound perturbations, sentinel-corruption leakage (`max Δ = 0.0`), pixel-level TPF localization (`peak_dist = 0.0–1.0 px`), and wide-mask sideband concealment on `TIC 61847189` (`±0.15/±0.35 d⁻¹`: `Δχ² = +429/+528`).

## Confidence & Left out

**Confidence:** High. Every star combines independent evidence across three space-mission modalities: (i) TESS 2-minute high-frequency pulsation localized on-target in TPF pixels, (ii) Gaia XP `5200 Å` depression (`Δa_dered = +9.1` to `+13.3 mmag`), and (iii) 5.2-year Gaia DR4 `EpochPhotometry` rotational period lock—including anti-phase `BP/RP` rare-earth flux redistribution in `TIC 61847189` and `TIC 398244587`. Because `TIC 398244587` and `TIC 439967751` have wide (`~1065 d`) Gaia DR4 astrometric companions (common among roAp stars), high-resolution imaging and spectroscopy are warranted to measure companion flux ratios and rare-earth (`Nd III`, `Pr III`, `Eu II`) lines.

**Left out:** Eight light-curve-only high-frequency candidates (`60–141 d⁻¹`) were vetoed as chemically normal δ Scuti/roA stars by negative Gaia XP `Δa` (`−4.6` to `−18.4 mmag`). One additional two-sector high-frequency candidate with anti-phase Gaia DR4 rotational modulation was withheld pending optical spectroscopy because Gaia DR3 `XP_SAMPLED` is empty.

## Reproduce

Run `python3 -I findings/code/gaia-dr4-vari-unsupervised-three-roap-stars/reproduce.py` (Python 3 stdlib only, offline) to check table integrity, refit the 5.2-year Gaia DR4 `G/BP/RP` rotational curves from the frozen transit table, and assert all reported metrics.

## Corrections

None yet (initial submission `2026-12-28`).
