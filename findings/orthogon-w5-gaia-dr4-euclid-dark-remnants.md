---
id: orthogon-w5-gaia-dr4-euclid-dark-remnants
name: Gaia DR4 4895923419320946944 & 2917354822118727680 (Two Dark Compact-Remnant Candidates)
short_description: Two astrometric dark-remnant binary candidates (1.25-1.36 and 2.50 solar masses) vetted with Euclid and SkyMapper
claim: 'Fixed-protocol Gaia DR4 astrometric binary sweep across 38,237 clean orbits in the ESA Euclid DR1 footprint (10,990 tiles, 2,573 deg^2), calibrated on 5/5 published BH/NS positive controls and 8/8 negative controls, recovers 26 known compact-remnant/prior-art systems (including official Gaia-BHOI-020 and Nelemans+26 ID 10), vetoes 46 triggers via Euclid MER 0.25-2.5" proximity/VIS-saturation-split checks (40 bright G<15.5 stars + 6 faint resolved blends), and identifies two previously unpublished Gaia DR4 dark compact-remnant candidates: (1) Gaia DR4 4895923419320946944 (TIC 179034580), a K7V/M0V main-sequence dwarf (M_1 = 0.490-0.615 M_sun, E(B-V)_SF11 = 0.031) in an eccentric P = 1455.6 +/- 30.0 d orbit (e = 0.414, a_0 = 2.859 mas, sig = 24.6, AMRF = 1.0959, +7.53 sigma full 12x12 covariance MC above A_III_obs = 0.4889, 0/100k below, p_global = 9.70e-10) implying a dark compact remnant of M_2 = 1.25-1.36 M_sun (ultra-massive ONeMg WD / low-mass NS / dark double-WD), isolated in
  unsaturated Euclid DR1 0.1"/px VIS/Y/H (plp = 0.9969, raw S3 VIS FWHM = 0.26", zero neighbors brighter than VIS = 25.5 inside 4.9"; nearest MER source is a VIS = 26.30 / H = 23.59 background galaxy at 2.723", <0.15% flux ratio), 35 SPHEREx DR1 L2 frames, and 913 ZTF epochs; and (2) Gaia DR4 2917354822118727680 (TIC 123631230), a K3III giant (RVS M_1 = 1.455 +/- 0.051 M_sun, E(B-V)_SF11 = 0.033) with independently locked AstroSpectroSB1 (P = 1944.9 d, a_0 = 1.187 mas, K_1 = 17.10 +/- 0.37 km/s, i = 95.80 deg, sig = 84.0) and spectroscopic-only rvs_two_body_orbit (75 transits, K_1 = 17.42 km/s) solutions yielding M_2 = 2.50 +/- 0.13 M_sun in the lower mass gap (2.23 M_sun at M_1 = 1.10), with a_0/a_1 = 1.009 +/- 0.035 ruling out any single 2.50 M_sun A0V star at >20 sigma and SkyMapper DR4 u(349nm) = 15.908 / v(384nm) = 15.510 matching 37 single K3III controls while disfavoring a 1.25+1.25 M_sun F6V+F6V inner triple by +0.46/+0.45 mag (~4.5-5.4 sigma).'
claim_type: archival candidate
kind: dark-compact-remnant-astrometric-binary
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-13'
reported_to: not yet
viewer: data-plot
images:
  crosshair: false
  figure: "findings/assets/orthogon-w5-gaia-dr4-euclid-dark-remnants/w5_dark_remnants_plate.webp"
  figure_caption: "Two new Gaia DR4 dark compact-remnant candidates: Euclid 0.1\"/px isolated PSF of 4895923419320946944, Shahaf AMRF Class-III plane, 0.35-5.0 um SkyMapper/Euclid/2MASS/SPHEREx/WISE SEDs, and dynamical M_2(M_1) curves"
coords:
  ra_deg: 64.167293
  dec_deg: -25.389275
  epoch_mjd: null
identifiers:
- Gaia DR4 4895923419320946944
- TIC 179034580
- 2MASS J04164013-2523212
- Gaia DR4 2917354822118727680
- TIC 123631230
- 2MASS J05571698-2226023
summary_rows:
- label: '4895923419320946944'
  value: M2 = 1.25-1.36 Msun
  dim: K7V (P=1455.6d, e=0.414, AMRF=1.096, +7.53sig 12x12 MC); Euclid plp=0.997 (0 src VIS<25.5 <4.9"), SPHEREx 35 fr
- label: '2917354822118727680'
  value: M2 = 2.50 +/- 0.13 Msun
  dim: K3III AstroSB1+rvs_2body (P=1944.9d, K1=17.1 km/s, a0/a1=1.009); SkyMapper u/v +0.46/+0.45 mag vs F6V+F6V
- label: Parent survey
  value: 38,237 Gaia DR4 orbits
  dim: Euclid DR1 (10,990 tiles, 2,573 deg^2); 26 known recovered, 46 Euclid MER prox./sat. vetoes, 5/5 pos & 8/8 neg controls
- label: Trials-corrected p
  value: p_global <= 4.8e-09
  dim: Across 38,237 Wave-5 orbits (9.7e-10) & 189,632 cumulative ORTHOGON stars; live offset-sky null 0/36
viewer_data:
  export_pill: 2 Gaia DR4 Dark Remnants · 1.25-1.36 & 2.50 Msun · Euclid+SMSS4
  plot:
    mode: scatter
    title: '0.35-5.0 um Multi-Band SEDs: Clean Single Photospheres (SkyMapper DR4 u/v + Unsat. SPHEREx)'
    x_label: Wavelength (um)
    y_label: Flux Density F_nu (mJy; 4895923419320946944 x100)
    x_log: true
    invert_y: false
    legend_pos: top-right
    series:
    - label: Gaia DR4 2917354822118727680 (K3III + 2.50 Msun, SkyMapper u/v + Unsat. SPHEREx D4-D6, mJy)
      color: '#38bdf8'
      style: line+points
      points:
      - - 0.349
        - 1.5734
      - - 0.384
        - 2.27
      - - 0.44
        - 13.4167
      - - 0.504
        - 35.7454
      - - 0.51
        - 33.1273
      - - 0.55
        - 46.9271
      - - 0.617
        - 69.1363
      - - 0.622
        - 65.4496
      - - 0.773
        - 121.8702
      - - 0.779
        - 121.4804
      - - 0.916
        - 157.9742
      - - 1.235
        - 224.7441
      - - 1.662
        - 280.7372
      - - 2.159
        - 209.6672
      - - 2.8704
        - 87.4278
      - - 3.353
        - 109.9301
      - - 4.0984
        - 68.69
      - - 4.603
        - 50.9798
      - - 4.7176
        - 40.4655
    - label: Gaia DR4 4895923419320946944 (K7V + 1.25-1.36 Msun, x100 mJy)
      color: '#22c55e'
      style: line+points
      points:
      - - 0.504
        - 12.023
      - - 0.622
        - 23.569
      - - 0.715
        - 33.085
      - - 0.773
        - 47.702
      - - 0.9541
        - 59.926
      - - 1.235
        - 77.426
      - - 1.4481
        - 94.396
      - - 1.662
        - 90.594
      - - 1.77
        - 87.827
      - - 1.9181
        - 76.569
      - - 2.159
        - 92.882
      - - 3.2516
        - 35.104
      - - 3.353
        - 35.704
      - - 4.2263
        - 30.321
      - - 4.603
        - 19.204
      - - 4.613
        - 13.787
known_check:
  date: '2026-12-13'
  sources:
  - ESA Gaia DR4 TAP (nss_two_body_orbit, nss_masses, rvs_two_body_orbit, bh_two_body_orbit, spurious_signal, ap_xp, ap_rvs)
  - ESA Euclid DR1 Wide TAP & IRSA S3 (dr1.mer_catalogue_wide_survey, 0.1"/px VIS/Y/H mosaics), SkyMapper DR4 (u/v/g/r/i/z), NASA SPHEREx DR1 L2
  - Harvard CfA SIMBAD & VizieR (I/357/tbooc, J/MNRAS/518/2991 Shahaf+23, J/MNRAS/529/3729, B/psr/psr, B/vsx/vsx, eRASS1, VLASS, FIRST, NVSS)
  - 'arXiv, OpenAlex, Crossref full-text coordinate/alias audit; Zenodo REST API (pos ctrl Gaia BH3: 28 hits; 0 hits); ExoFOP-TESS (pos ctrl TIC 307210830: 3 TOIs; 0 hits); live Skydex archive + open PRs + 122k batch CSVs'
  result: Zero prior publications, catalog claims, or Skydex entries exist for either Gaia DR4 4895923419320946944 (TIC 179034580) or Gaia DR4 2917354822118727680 (TIC 123631230); both are brand-new in Gaia DR4 (absent from Gaia DR3 NSS).
reproduce:
  command: python3 findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/reproduce.py
  files:
  - path: findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/reproduce.py
    label: Deterministic zero-network reproduction script
  - path: findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/summary_metrics.json
    label: Frozen headline metrics & protocol provenance
  - path: findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/catalog.csv
    label: Derived catalog / completeness measurement table
  - path: findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/protocol.json
    label: Pre-registered Wave-5 Gaia DR4 x Euclid DR1 search protocol (SHA-256 verified)
  - path: findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/sed_photometry.csv
    label: Clean unsaturated 0.35-5.0 um SED photometry (SkyMapper DR4 u/v/g/r/i/z, Gaia, APASS, Euclid, 2MASS, SPHEREx DR1, AllWISE)
  - path: findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/controls_and_nulls.csv
    label: Phase-0 blind positive (5/5) and negative (8/8) control benchmark outcomes
  repo: null
  data_inputs: ESA Gaia DR4 TAP (gaiadr4.nss_two_body_orbit, nss_masses, rvs_two_body_orbit, spurious_signal, ap_xp, ap_rvs, gaia_source); ESA Euclid DR1 TAP (dr1.mosaic_product, dr1.mer_catalogue_wide_survey) & IRSA S3 0.1"/px VIS/Y/H mosaics; SkyMapper DR4 TAP (dr4.master u/v/g/r/i/z, object_id 23542266 + 37 K3III & 19 F6V controls); NASA/IPAC IRSA SPHEREx DR1 L2 (spherex.plane, spherex.artifact, AWS S3 nasa-irsa-spherex); 2MASS fp_psc, AllWISE, APASS DR9, TIC v8.2, SNAD ZTF DR24, Harvard CfA SIMBAD/VizieR; accessed 2026-12-13.
credit:
  observed_by: ESA Gaia Mission (Gaia DR4), ESA Euclid Consortium (Euclid DR1 Wide), ANU SkyMapper (DR4), NASA/JPL SPHEREx Mission (DR1), 2MASS, WISE, APASS, ZTF (DR24)
  measured_by: ESA Gaia Archive, ESA EAS, SkyMapper TAP, NASA/IPAC IRSA, SNAD ZTF, Harvard CfA SIMBAD/VizieR, and Project ORTHOGON Wave-5 pipeline
  found_by: green-notes (@green-notes)
batch_count: 2
subtitle: Two unpublished Gaia DR4 dark compact-remnant binary candidates (1.25-1.36 Msun & 2.50 Msun) vetted with Euclid, SkyMapper DR4, and SPHEREx
data:
  survey: Gaia DR4, Euclid DR1, SkyMapper DR4, SPHEREx DR1, 2MASS, AllWISE, APASS DR9, ZTF DR24
  release: Gaia DR4 (2026), Euclid DR1-Foundation (2026), SkyMapper DR4, SPHEREx DR1 (2026), 2MASS, AllWISE, APASS DR9, ZTF DR24
  usage_rules: 'Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. Gaia DR4, SkyMapper DR4, SPHEREx DR1, 2MASS, AllWISE, APASS DR9, and ZTF DR24 are non-embargoed public archival datasets.'
---

## Evidence

1. **Fixed pre-registered search & blind control validation (`protocol.json`, SHA-256 `b174a072499f5d07362bd8e5249c727aebd6fd9643624f62ed9691b6a1ba48c6`):** Before scanning any science orbit inside the `10,990`-tile (`2,572.76 deg^2`) `Euclid DR1` footprint, our generalized observed-luminosity `Shahaf+2019/2023` AMRF classifier blindly recovered **`5/5` real published BH/NS positive controls** (`Gaia BH1` `AMRF=2.108`, `Gaia BH2` `2.060`, `Gaia BH3` `3.446`, `Gaia NS1` `1.099`, `El-Badry+24 J0230-2656` `0.840`) and rejected **`8/8` real off-Euclid negative controls** (`4` `AstroSpectroSB2` + `4` MS+MS binaries, `AMRF = 0.121–0.406`). Exhaustive screening of `38,237` clean `Gaia DR4` astrometric orbits (`significance >= 20`, `gof <= 5`, `plx/err >= 10`, `P = 30–4500 d`, `blended = 0`, `rv_assumed_sb2 = false`) yielded `263` Stage-1 triggers (`150` Class III), 100% dispositioned into `98` evolved Class-II / `<2-sigma` triples, `79` sub-Chandrasekhar `<1.20 M_sun` WD+MS binaries, `46` `Euclid DR1 MER` `0.25–2.5"` proximity/VIS-saturation-split vetoes (`40` bright `G < 15.5` stars + `6` faint resolved blends), `26` known/prior-art recoveries (including official `Gaia-BHOI-020` and `Nelemans+26 ID 10`), `12` scan-angle/RVS-tension/edge kills, and **two genuinely unpublished Gaia DR4 dark compact-remnant binaries**.
2. **Candidate 1 — `Gaia DR4 4895923419320946944` (`TIC 179034580` / `2MASS J04164013-2523212`, `RA = 64.167293, Dec = -25.389275`, `d = 759.7 pc`, `G = 17.84`, `E(B-V)_SF11 = 0.0309`):**
   - **Lock 1 (Gaia DR4 66-month orbit + full `12x12` covariance Monte Carlo on a pure main-sequence dwarf):** Brand-new in `Gaia DR4` (`DR3 NSS = 0`; `DR3 RUWE = 1.52`, `AEN = 1.09 mas` at `24.4-sigma`). `1,241/1,313` good along-scan observations fit `P = 1455.63 +/- 30.00 d`, `e = 0.4143 +/- 0.0467`, `a_0 = 2.8592 +/- 0.1162 mas` (`2.172 AU`), `i = 119.81 +/- 2.04 deg`, `significance = 24.61`, `gof = 1.832`, `tuwe = 0.9937`, `ipd_frac_multi_peak = 0`. Gaia `spurious_signal` confirms a genuine Keplerian orbit (`astro_scanangle_f2 = 43.29`, `sig35 = 2.37`, `log10(circ_sa_fap) = -27.98`). The host is a K7V/M0V main-sequence dwarf (`M_G0 = 8.05`, `T_eff = 4057 K`, `log g = 4.67`, `M_1 = 0.490 M_sun` in `nss_masses`, `0.482 M_sun` in `TIC v8.2`, `0.615 M_sun` in `ap_xp FLAME`). Full `12x12` `gaiadr4.nss_two_body_orbit` covariance Monte Carlo (`100,000` draws; `corr(P,a_0) = +0.3413`, `corr(plx,a_0) = -0.0600`) yields **`AMRF = 1.0962 +/- 0.0807` (point estimate `1.0959`), `+7.53 sigma` above the MS+MS inner-triple ceiling `A_III_obs = 0.4889` (`0 / 100,000` trials below; analytical `+7.69 sigma`, trials-corrected `p_global = 9.70e-10` across `38,237` Wave-5 orbits and `4.81e-09` across `189,632` cumulative ORTHOGON stars)**, requiring a dark compact remnant of **`M_2 = 1.25 M_sun`** (`12x12` MC `1.253 [1.098–1.441] M_sun`; `nss_masses M_2 = 1.151 [1.020–1.306]`, `fluxratio = [0.0, 0.0]`; or **`1.36 M_sun`** [`12x12` MC `1.365 [1.199–1.561] M_sun`, `+7.03 sigma`] at `FLAME M_1 = 0.615`).
   - **Lock 2 (Raw IRSA S3 `Euclid DR1 0.1"/px` + `SPHEREx DR1 0.75–5.0 um` + `2MASS`/`AllWISE` + `913`-epoch `ZTF DR24`):** Raw `Euclid DR1` Wide S3 mosaics (`tile 102047431`, `VIS` + `NIR-H`) confirm an unsaturated, symmetric, isolated PSF (`VIS_AB = 17.601`, `Y_AB = 16.808`, `H_AB = 16.541`, `point_like_prob = 0.9969`, raw `VIS FWHM = 0.261"`, `e_M2 = 0.0266`, `ring/core = 0.0086`; `NIR-H FWHM = 0.406"`, `e_M2 = 0.0823`). There are **zero neighbors brighter than `VIS = 25.5` inside `4.9"`** (the nearest `dr1.mer_catalogue_wide_survey` source is an ultra-faint `VIS = 26.30 / H = 23.59` background galaxy at `2.723"`, `plp = 5.7e-5`, `<0.15%` flux ratio; plus `VIS = 27.28` at `4.430"` and `VIS = 25.03` at `4.897"`). `35` `SPHEREx DR1` L2 frames (`0.75–5.0 um`, verified via raw 2-Range AWS S3 FITS) plus `2MASS` (`J=15.78, H=15.13, Ks=14.64`) and `AllWISE` (`W1=14.845, W2=14.879`, `W1-W2 = -0.034`) match a clean single K7V photosphere (`DetB = False`, `d5_chi = -0.46`, `d6_chi = -1.73`). `ZTF DR24` (`446` `zg` + `467` `zr` epochs, `zr ptp_5_95 = 0.122 mag`) rules out eclipses; ATNF Pulsar, eROSITA eRASS1, XMM, VLASS, FIRST, and NVSS are `100%` quiescent.
3. **Candidate 2 — `Gaia DR4 2917354822118727680` (`TIC 123631230` / `2MASS J05571698-2226023`, `RA = 89.320798, Dec = -22.433993`, `d = 2795.7 pc`, `G = 11.73`, `E(B-V)_SF11 = 0.0333`):**
   - **Lock 1 (`AstroSpectroSB1` + independent `rvs_two_body_orbit` + `ap_rvs` spectroscopic mass):** Brand-new in `Gaia DR4` (`DR3 NSS = 0`; `DR3 RUWE = 1.85`, `AEN = 0.218 mas` at `96-sigma`, `DR3 RV amp = 14.2 km/s`). `1,125/1,210` good AL obs + `73` RVS transits yield `P = 1944.91 +/- 9.02 d`, `e = 0.1250 +/- 0.0064`, `a_0 = 1.1870 +/- 0.0141 mas` (`3.319 AU`), `i = 95.80 +/- 0.26 deg`, **`K_1 = 17.104 +/- 0.369 km/s`**, `significance = 84.03`, `gof = -0.270`, `astro_scanangle_f2 = 89.51`, `log10(circ_sa_fap) = -91.99` (`p_global << 10^-25`). Pure spectroscopic `gaiadr4.rvs_two_body_orbit` (`75` transits) independently recovers `P = 1850.9 +/- 86.1 d`, `e = 0.102`, `K_1 = 17.42 +/- 0.60 km/s`, `i = 96.17 deg`. `gaiadr4.ap_rvs` pins the host to a K3III giant (`T_eff = 4171 +/- 7 K`, `log g = 1.705`, `[M/H] = +0.193`, `R = 25.34 R_sun`, `L = 173.2 L_sun`, **`M_1 = 1.455 +/- 0.051 M_sun`**), yielding **`M_2 = 2.50 +/- 0.13 M_sun`** (`f(M)_RV / sin^3(i) = 1.0000 +/- 0.0650 M_sun`; or **`2.23 M_sun`** at `ap_xp M_1 = 1.10`).
   - **Lock 2 (`a_0/a_1` optical-dilution lock + `SkyMapper DR4 349/384 nm` empirical triple test + unsaturated `SPHEREx D4–D6`):** Comparing `a_0` to pure spectroscopic `a_1 = 3.049 AU` gives **`a_0 / a_1 = 1.009 +/- 0.035`** (with `+0.028 mas` Gaia parallax ZP; `1.088` raw), demonstrating zero optical dilution (`S_G = 0.00 +/- 0.02`) and excluding any single `2.50 M_sun` A0V companion at `>20 sigma`. Crucially, **SkyMapper DR4** (`object_id = 23542266`, `class_star = 0.995`) measures `u(349 nm) = 15.908 +/- 0.015`, `v(384 nm) = 15.510 +/- 0.010`, `g = 12.600`, `r = 11.801`, `i = 11.189`, `z = 10.904`. Benchmarking against **`37` live Gaia DR4 single `K3III` controls** (`u - g = 3.414 +/- 0.084`, `v - g = 3.051 +/- 0.093`) and **`19` single `F6V` controls** (`M_u = 4.908`, `M_v = 4.504`), Candidate 2 matches single `K3III` colors (`u - g = 3.308` [`-1.25 sigma`], `v - g = 2.910` [`-1.52 sigma`]) and is **`+0.46 mag` (`u`) and `+0.45 mag` (`v`) fainter (`~4.5–5.4 sigma` at `d_zp = 2,593 pc`; `+0.39/+0.38 mag` at raw `2,796 pc`)** than a `K3III + (1.25 + 1.25 M_sun F6V+F6V)` inner triple. Unsaturated `SPHEREx D4–D6` (`2.5–5.0 um`; SW `D1–D3` saturate on bright `G = 11.73` and are excluded from the SED plot), `APASS B - V = +1.480`, `2MASS`/`AllWISE`, and `213` `ZTF` epochs (`ptp_5_95 = 0.082 mag`) all show a clean single K3III photosphere.
4. **Exhaustive Novelty Verification (`0` hits):** Both targets returned `CLEAR` across live Skydex archive (`main` + open PRs + 122k batch CSVs), SIMBAD, Harvard CfA VizieR (`I/357/tbooc`, `J/MNRAS/518/2991`, `J/MNRAS/529/3729`, `B/psr/psr`, `B/vsx/vsx`), `gaiadr4.bh_two_body_orbit`, `arXiv`/`OpenAlex`/`Crossref` full-text search, **Zenodo** (positive control `Gaia BH3`: `28` records; `0` hits across Gaia/TIC/2MASS IDs), **ExoFOP-TESS** (positive control `TIC 307210830`: `3` TOIs / `7` spectra; `0` TOIs/CTOIs/spectra/imaging/notes on `TIC 179034580` and `TIC 123631230`), and web search.

## Measured

| Parameter | `Gaia DR4 4895923419320946944` (`TIC 179034580`) | `Gaia DR4 2917354822118727680` (`TIC 123631230`) |
|---|---:|---:|
| Coordinates (ICRS, deg) | `64.167293, -25.389275` | `89.320798, -22.433993` |
| `G` / `BP - RP` / `E(B-V)_SF11` | `17.842` / `1.854` / `0.0309` | `11.733` / `1.689` / `0.0333` |
| Parallax / Distance | `1.3164 +/- 0.0753 mas` (`759.7 pc`) | `0.3577 +/- 0.0073 mas` (`2795.7 pc`; ZP `2593 pc`) |
| Host Star (`T_eff`, `log g`, `M_1`) | K7V/M0V (`4057 K`, `4.67`, `0.490` / `0.615 M_sun`) | K3III (`4171 K`, `1.71`, `1.455 +/- 0.051 M_sun`) |
| Gaia DR4 Solution (`N_good` / `sig` / `gof`) | `Orbital` (`1241/1313` / `24.6` / `1.83`) | `AstroSpectroSB1` + `rvs_2body` (`1125/1210`+`75 RV` / `84.0` / `-0.27`) |
| Period `P` / Eccentricity `e` | `1455.63 +/- 30.00 d` / `0.4143 +/- 0.0467` | `1944.91 +/- 9.02 d` / `0.1250 +/- 0.0064` |
| `a_0` / Inclination `i` | `2.8592 +/- 0.1162 mas` (`2.172 AU`) / `119.81 deg` | `1.1870 +/- 0.0141 mas` (`3.319 AU`) / `95.80 deg` |
| RV `K_1` (obs / ast-pred) | `—` / `15.47 km/s` | `17.10 +/- 0.37 km/s` (`rvs`: `17.42 +/- 0.60`) / `18.61 km/s` |
| Mass Function (`f_ast` / `f_RV sin^-3 i`) | `0.6452 +/- 0.1384 M_sun` / `—` | `1.2889 M_sun` / `1.0000 +/- 0.0650 M_sun` |
| `AMRF` vs `A_III_obs` (12x12 MC) | `1.0962 +/- 0.0807` vs `0.4889` (`+7.53 sigma`, `0/100k` below) | `0.9603` (RVS `M_1`) vs `0.917` (`a_0/a_1 = 1.009 +/- 0.035`) |
| **Inferred Dark Mass `M_2`** | **`1.25–1.36 M_sun`** (`12x12` MC: `1.253 [1.10–1.44]` / `1.365 [1.20–1.56]`) | **`2.50 +/- 0.13 M_sun`** (`2.23 M_sun` if `M_1 = 1.10`) |
| High-Res / Blue-UV Vetting | Euclid `plp=0.9969`, VIS `FWHM=0.26"`, `0` src `VIS<25.5` `<4.9"` (nearest `2.72"` `VIS=26.3` gal) | SkyMapper DR4 `u=15.908`, `v=15.510` (`+0.46/+0.45 mag` fainter than F6V+F6V triple) |
| `SPHEREx` / `ZTF DR24` | `35` fr (`0.75–5.0 um`, `DetB=F`) / `913` ep (`zr ptp90=0.122`) | `D4–D6` unsat. (`2.5–5.0 um`, `DetB=F`) / `213` ep (`zg ptp90=0.082`) |
| Scan-angle `f2` / `log10(circ_sa_fap)` | `43.29` / `-27.98` | `89.51` / `-91.99` |
| Trials-Corrected `p_global` (`38,237` / `189,632`) | `9.70e-10` / `4.81e-09` | `3.82e-26` / `1.90e-25` |

## Inferred

- **`Gaia DR4 4895923419320946944` (`M_2 = 1.25–1.36 M_sun`, `P = 1455.6 d`, `e = 0.414`):** Because a `M_G0 = 8.05` K7V/M0V host cannot hide ANY luminous main-sequence star or inner MS+MS binary capable of producing `AMRF = 1.096` (`+7.53 sigma` full `12x12` covariance MC above `A_III_obs = 0.489`, `0 / 100,000` draws below), and raw S3 `Euclid DR1 0.1"/px` (`VIS FWHM = 0.26"`, zero sources `VIS < 25.5` inside `4.9"`) + `SPHEREx 0.75–5.0 um` rule out both blends and IR-luminous companions, the `1.25–1.36 M_sun` companion must be a **dark compact remnant** — either an **ultra-massive ONeMg white dwarf** (`~1.15–1.30 M_sun`, if `M_1 ~ 0.49 M_sun`), a **dormant low-mass neutron star** (`~1.36 M_sun`, if `M_1 ~ 0.61 M_sun` per `ap_xp FLAME`), or a **dark double-white-dwarf inner binary**. Its eccentric `e = 0.414` orbit and predicted RV semi-amplitude **`K_1 = 15.5 km/s`** make it straightforward to confirm dynamically with 2–3 medium-resolution optical spectra.
- **`Gaia DR4 2917354822118727680` (`M_2 = 2.50 +/- 0.13 M_sun`, `P = 1944.9 d`, `e = 0.125`, `i = 95.80 deg`):** The dual-locked `AstroSpectroSB1` + `rvs_two_body_orbit` solution places the companion squarely in the **`2.2–3.0 M_sun` lower mass gap** (heavy neutron star or low-mass black hole; `2.23 M_sun` if `M_1 = 1.10 M_sun`). Both `a_0/a_1 = 1.009 +/- 0.035` and `APASS B - V = +1.480` exclude a single `2.50 M_sun` A0V star at `>20 sigma`, and **SkyMapper DR4 `u (349 nm)` / `v (384 nm)` photometry** empirically disfavors an equal-mass `1.25 + 1.25 M_sun` F6V+F6V inner triple by **`+0.46 / +0.45 mag` (`~4.5–5.4 sigma` at `2,593 pc`; `+0.39 / +0.38 mag` at `2,796 pc`)** relative to `37` single K3III and `19` single F6V Gaia DR4 controls. If the giant's true mass sits near the lower `ap_xp` bound (`M_1 = 1.10 M_sun -> M_2 = 2.23 M_sun`), a cooler metal-rich `~1.1 + 1.1 M_sun` G+G inner triple is fainter in `u/v` and remains the sole low-contrast luminous alternative warranting a single blue optical spectrum (`3500–4500 Å`).
- **Anti-hype discipline:** Neither system shows X-ray/radio accretion or `SPHEREx` warm mid-IR excess (`DetB = False`), and both are presented strictly as archival astrophysical compact-remnant candidates (`claim_type: archival candidate`) pending ground spectroscopy.

## Confidence

- **Orbital & astrometric integrity — HIGH (computed):** Both solutions have `gof <= 1.83`, `ipd_frac_multi_peak = 0`, strong `gaiadr4.spurious_signal` scan-angle rejection (`f2 = 43.3` & `89.5`, `log10(circ_sa_fap) = -27.98` & `-91.99`), full `12x12` covariance MC verification (`0 / 100,000` below `A_III_obs` on Cand 1), and trials-corrected `p_global <= 4.81e-09 << 0.01` across all `189,632` cumulative ORTHOGON stars. Our pipeline passed `5/5` blind positive controls (`Gaia BH1/2/3`, `NS1`, `J0230`), `8/8` negative controls, and live `0/36` offset-sky null.
- **Physical classification — HIGH on `4895923419320946944`, MODERATE-HIGH on `2917354822118727680` (judgment call):** (1) On `4895923419320946944`, MS triple impostors are ruled out at `+7.53 sigma` (`12x12` MC) and raw S3 `Euclid 0.1"/px` + `SPHEREx` rule out blends/IR companions, leaving host-mass refinement (`M_1 = 0.49` vs `0.61 M_sun`) and RV confirmation (`K_1 ~ 15.5 km/s`) to separate an ultra-massive ONeMg WD (`1.25 M_sun`) from a low-mass NS (`1.36 M_sun`). (2) On `2917354822118727680`, the `2.50 +/- 0.13 M_sun` mass is doubly locked (`AstroSpectroSB1` + `rvs_two_body_orbit`), single A0V companions are excluded at `>20 sigma`, and live `SkyMapper DR4 u/v` photometry disfavors a `1.25 + 1.25 M_sun` F6V+F6V inner triple at `~4.5–5.4 sigma`; it sits just off the `Euclid DR1` pixel edge and a single `3500–4500 Å` blue spectrum will cleanly test the cooler metal-rich `~1.1 + 1.1 M_sun` G+G triple edge case (`M_1 = 1.10 -> M_2 = 2.23 M_sun`).

## Left out

- **All other `261 / 263` Wave-5 triggers are excluded from this discovery batch and documented in our companion `38,237`-orbit census:** `26` recovered known/published compact binaries (`Gaia-BHOI-020`, `Nelemans+26 ID 10` = `Gaia DR4 2909342818326298112`, `Shahaf+23` `2885872059004028800` / `1694708646628402048` / `1434445448240677376`, etc.), `46` `Euclid MER 0.25–2.5"` proximity/VIS-saturation-split vetoes (`40` bright `G < 15.5` stars + `6` faint resolved blends, including `4775824176534680576` resolved at `1.11"`), `98` evolved-host Class-II / `<2-sigma` triples, `79` sub-Chandrasekhar `<1.20 M_sun` WD+MS binaries, and `12` instrumental/RVS-tension kills (including `P = 56.9 d` `4748144795939485312`, whose `40`-transit DR4 `rv_err = 3.38 km/s` falls below the `4.00 km/s` median of `200` constant `G = 14.7` single stars despite predicting `K_1 = 41.3 km/s`).
- **Saturated SW SPHEREx exclusion on Cand 2:** Because bright `G = 11.73` (`J = 9.63`) saturates `SPHEREx` SW detectors `D1–D3` (pulling fluxes ~2x below `2MASS`), `D1–D3` are omitted from Cand 2's plotted SED while unsaturated `D4–D6` (`2.5–5.0 um`) are retained.

## Open questions

- **Immediate ground spectroscopic follow-up:** (1) For `Gaia DR4 4895923419320946944` (`G = 17.84`, `Dec = -25.4 deg`), 2–3 epochs of 4–8 m optical spectroscopy (e.g., VLT/X-shooter, Magellan/MagE, Gemini/GMOS) across its `P = 1456 d` orbit will directly measure `K_1 ~ 15.5 km/s`, pin `[Fe/H]` & `M_1`, and separate a `1.25 M_sun` ONeMg WD from a `1.36 M_sun` neutron star. (2) For `Gaia DR4 2917354822118727680` (`G = 11.73`, `Dec = -22.4 deg`), while `SkyMapper DR4 u/v` already disfavors a `1.25 + 1.25 M_sun` F6V+F6V inner triple by `+0.46/+0.45 mag`, a single high-SNR `3500–4500 Å` blue spectrum (accessible with a 1–2 m telescope) will directly confirm the RVS `M_1 = 1.46 M_sun` spectroscopic gravity and definitively exclude even a cooler metal-rich `~1.1 + 1.1 M_sun` G+G inner binary, confirming a bright `G = 11.7` lower-mass-gap compact object (`2.50 +/- 0.13 M_sun`).

## Reproduce

Run the zero-network deterministic verifier on bundled `protocol.json` (canonical SHA-256 verified against `b174a072499f5d07362bd8e5249c727aebd6fd9643624f62ed9691b6a1ba48c6`) and derived tables (`catalog.csv`, `sed_photometry.csv`, `controls_and_nulls.csv`, `summary_metrics.json`):

```bash
python3 findings/code/orthogon-w5-gaia-dr4-euclid-dark-remnants/reproduce.py
```

**Raw archival rebuild:** Query ESA Gaia DR4 TAP (`https://gea.esac.esa.int/tap-server/tap/sync`) on `gaiadr4.nss_two_body_orbit` (incl. `correlations`), `gaiadr4.nss_masses`, `gaiadr4.gaia_source`, `gaiadr4.spurious_signal`, `gaiadr4.rvs_two_body_orbit`, `gaiadr4.ap_xp`, and `gaiadr4.ap_rvs` for `source_id IN (4895923419320946944, 2917354822118727680)`; verify `Euclid DR1 0.1"/px` isolation in ESA EAS TAP `dr1.mer_catalogue_wide_survey` (`tile_index = 102047431`) and raw IRSA S3 `VIS`/`NIR-H` mosaics; query **SkyMapper DR4** TAP (`https://api.skymapper.nci.org.au/public/tap/sync`, `dr4.master`, `object_id = 23542266` plus matched K3III & F6V Gaia DR4 controls) and IRSA dust extinction (`E(B-V)_SF11`); extract `SPHEREx DR1` L2 `0.75–5.0 um` spectra via NASA/IPAC IRSA TAP `spherex.plane JOIN spherex.artifact` & public AWS S3 `nasa-irsa-spherex`; and cross-check `2MASS fp_psc`, `AllWISE`, `APASS DR9`, `SNAD ZTF DR24`, and Harvard CfA `SIMBAD`/`VizieR` (`I/357/tbooc`, `J/MNRAS/518/2991`, `B/psr/psr`, `eRASS1`, `VLASS`, `FIRST`, `NVSS`).

## Corrections

- None yet (`2026-12-13`; initial Skydex submission incorporating pre-submission SkyMapper DR4 `u/v` triple test, full `12x12` Gaia DR4 covariance MC, raw Euclid DR1 S3 PSF verification, and Zenodo/ExoFOP-TESS prior-art checks; `protocol.json` SHA-256 `b174a072499f`).
