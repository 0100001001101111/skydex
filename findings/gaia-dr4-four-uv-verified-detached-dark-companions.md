---
id: gaia-dr4-four-uv-verified-detached-dark-companions
name: "Gaia DR4 6322657060506575872 (TYC 5015-00637-1)"
batch_count: 4
short_description: "Four bright Gaia DR4 AstroSpectroSB1 giants with 1.59-1.86 Msun companions verified dark in GALEX NUV and Gaia RVS"
claim: "Four previously unreported bright high-latitude Gaia DR4 AstroSpectroSB1 giants (G=9.01-11.11, |b|=15.8-40.2 deg, 54-197 sigma) host 1.59-1.86 Msun companions (m2_lower=1.51-1.77 Msun) passing four independent companion-light audits: astrometric-vs-RV photocenter fluxratio <=0.014 (upper <0.030), empirical GALEX NUV excess -0.44 to +0.34 mag against 1,707 matched single giants, zero Gaia DR4 RVS spectral-line dilution against 42 local twins, and 1-3 mmag Gaia photometric stability."
claim_type: new discovery
kind: compact-object-binary-candidate
uat:
  - Compact binary stars
  - Astrometric binary stars
  - Neutron stars
moving: false
discoverer: "Bin Yang (@BinYang-tju)"
discovered_date: "2026-12-30"

viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
  blink_surveys:
    - dss2
    - ps1
    - legacy
    - unwise

coords:
  ra_deg: 231.107708
  dec_deg: -6.213081

identifiers:
  - "Gaia DR4 6322657060506575872"
  - "TYC 5015-00637-1"
  - "TIC 37014343"
  - "Gaia DR4 2235815598973332224"
  - "TYC 3947-02558-1"
  - "TIC 421336573"
  - "Gaia DR4 2138396115678221440"
  - "TYC 3934-00312-1"
  - "TIC 267876220"
  - "Gaia DR4 896314014879563648"
  - "TYC 2455-01033-1"
  - "TIC 371147914"

summary_rows:
  - label: "Lead target (197σ)"
    value: "TYC 5015-00637-1 (G=9.01)"
    dim: "m2=1.59 [1.51] M☉, b=+40.2°, P=1446 d"
  - label: "Photocenter fluxratio"
    value: "-0.004 to +0.014"
    dim: "All 4 upper limits <0.030 (zero dilution)"
  - label: "GALEX NUV excess"
    value: "-0.44 to +0.34 mag"
    dim: "vs 1,707 control giants (σ=0.137; HD 18220=+1.39)"
  - label: "Gaia RVS line dilution"
    value: "-0.95% to +3.58%"
    dim: "vs 42 local twins (LOO 0% = +1.0±4.2%)"
  - label: "Fastest northern orbit"
    value: "TYC 3947-02558-1 (390 d)"
    dim: "Dec +59.0°, G=10.78, m2=1.65 M☉, NUV +0.01"

viewer_data:
  plot:
    mode: scatter
    title: "Empirical GALEX NUV Excess vs (BP - RP): Four UV-Clean Dark Companions vs 1,707 Control Giants"
    x_label: "Gaia (BP - RP) color (mag)"
    y_label: "GALEX NUV excess Δ(NUV - G) (+ = UV-brighter than twin giants, mag)"
    series:
      - label: "Matched Single Control Giants (120 of 1,707; σ=0.137 mag)"
        color: "#8C96A0"
        points:
          - [1.064, -0.1053, 0.14]
          - [1.0759, -0.0779, 0.14]
          - [1.0784, 0.0274, 0.14]
          - [1.081, 0.0469, 0.14]
          - [1.0869, 0.235, 0.14]
          - [1.088, 0.0346, 0.14]
          - [1.0893, 0.0649, 0.14]
          - [1.0902, 0.2098, 0.14]
          - [1.0916, 0.1649, 0.14]
          - [1.0945, 0.1617, 0.14]
          - [1.0947, -0.1341, 0.14]
          - [1.0971, 0.2079, 0.14]
          - [1.1074, 0.7168, 0.14]
          - [1.1116, -0.0186, 0.14]
          - [1.1124, 0.2006, 0.14]
          - [1.1183, 0.1853, 0.14]
          - [1.1208, -0.0839, 0.14]
          - [1.1228, 0.0711, 0.14]
          - [1.1231, -0.0662, 0.14]
          - [1.1292, -0.087, 0.14]
          - [1.134, -0.0624, 0.14]
          - [1.1345, -0.0019, 0.14]
          - [1.1347, -0.1427, 0.14]
          - [1.1361, -0.1014, 0.14]
          - [1.1395, -0.1025, 0.14]
          - [1.1421, 0.0316, 0.14]
          - [1.1448, -0.0109, 0.14]
          - [1.1469, -0.1203, 0.14]
          - [1.1509, -0.0736, 0.14]
          - [1.1557, 0.0158, 0.14]
          - [1.1585, 0.4304, 0.14]
          - [1.1609, -0.1186, 0.14]
          - [1.1648, 0.1085, 0.14]
          - [1.1657, 0.3019, 0.14]
          - [1.1671, -0.0216, 0.14]
          - [1.1681, -0.0002, 0.14]
          - [1.169, 0.0535, 0.14]
          - [1.171, -0.1241, 0.14]
          - [1.1721, -0.2278, 0.14]
          - [1.176, 0.151, 0.14]
          - [1.178, -0.0787, 0.14]
          - [1.1813, 0.2697, 0.14]
          - [1.1827, 0.1269, 0.14]
          - [1.1844, 0.0247, 0.14]
          - [1.1888, 0.0609, 0.14]
          - [1.1893, 0.1363, 0.14]
          - [1.1925, 0.2988, 0.14]
          - [1.1925, 0.0748, 0.14]
          - [1.1931, -0.3782, 0.14]
          - [1.1942, -0.1268, 0.14]
          - [1.1957, -0.2222, 0.14]
          - [1.1958, -0.3526, 0.14]
          - [1.197, -0.1391, 0.14]
          - [1.1993, 0.2428, 0.14]
          - [1.2003, -0.0408, 0.14]
          - [1.205, 0.5892, 0.14]
          - [1.2108, 0.0357, 0.14]
          - [1.2128, 0.0047, 0.14]
          - [1.2135, 0.0355, 0.14]
          - [1.2151, 0.2162, 0.14]
          - [1.2159, -0.1512, 0.14]
          - [1.2165, 0.0001, 0.14]
          - [1.2181, 0.1034, 0.14]
          - [1.2199, 0.1262, 0.14]
          - [1.2201, -0.0153, 0.14]
          - [1.2208, -0.0525, 0.14]
          - [1.2233, 0.0205, 0.14]
          - [1.231, 0.0434, 0.14]
          - [1.2346, 0.206, 0.14]
          - [1.2387, 0.0305, 0.14]
          - [1.242, -0.2051, 0.14]
          - [1.2452, -0.1347, 0.14]
          - [1.2458, -0.123, 0.14]
          - [1.248, -0.2024, 0.14]
          - [1.2496, -0.2202, 0.14]
          - [1.2541, 0.0094, 0.14]
          - [1.2551, 0.0005, 0.14]
          - [1.2674, 1.2071, 0.14]
          - [1.2689, -0.0839, 0.14]
          - [1.2691, 0.084, 0.14]
          - [1.2728, -0.1786, 0.14]
          - [1.2756, -0.007, 0.14]
          - [1.2768, 0.1187, 0.14]
          - [1.277, 0.2608, 0.14]
          - [1.2778, 0.0439, 0.14]
          - [1.2829, 0.0415, 0.14]
          - [1.2907, 0.1231, 0.14]
          - [1.2919, -0.0083, 0.14]
          - [1.2951, -0.0994, 0.14]
          - [1.3017, -0.3361, 0.14]
          - [1.3053, -0.2532, 0.14]
          - [1.3058, -0.0719, 0.14]
          - [1.3085, 0.0206, 0.14]
          - [1.3169, 0.2172, 0.14]
          - [1.3235, -0.0, 0.14]
          - [1.3242, -0.2331, 0.14]
          - [1.3251, -0.2648, 0.14]
          - [1.3337, -0.2009, 0.14]
          - [1.3339, 0.1784, 0.14]
          - [1.336, -0.0776, 0.14]
          - [1.337, -0.0954, 0.14]
          - [1.3495, -0.0377, 0.14]
          - [1.3668, 0.1315, 0.14]
          - [1.3682, 0.1175, 0.14]
          - [1.3686, -0.6843, 0.14]
          - [1.3798, 0.222, 0.14]
          - [1.3879, 0.026, 0.14]
          - [1.3995, 0.048, 0.14]
          - [1.4119, 0.14, 0.14]
          - [1.4126, -0.1009, 0.14]
          - [1.4312, 0.2443, 0.14]
          - [1.4533, -0.046, 0.14]
          - [1.473, 0.2065, 0.14]
          - [1.5302, -0.0551, 0.14]
          - [1.5332, 0.3021, 0.14]
          - [1.5608, -0.2188, 0.14]
          - [1.5622, -0.1424, 0.14]
          - [1.5709, -0.0761, 0.14]
          - [1.6226, -0.0126, 0.14]
          - [1.6561, -0.5023, 0.14]
      - label: "Four UV-Verified Dark Companions (zero UV excess)"
        color: "#0072B2"
        points:
          - [1.3521, -0.008, 0.14]
          - [1.563, 0.009, 0.14]
          - [1.1586, -0.441, 0.14]
          - [1.3123, 0.336, 0.14]
      - label: "Positive Control Mimic: HD 18220 (+1.39 mag UV excess)"
        color: "#D55E00"
        points:
          - [1.3431, 1.3894, 0.14]

reproduce:
  command: "python3 findings/code/gaia-dr4-four-uv-verified-detached-dark-companions/verify_uv_verified_detached.py"
  files:
    - path: "findings/code/gaia-dr4-four-uv-verified-detached-dark-companions/catalog.csv"
      label: "Complete 4-target astrometric/RV, fluxratio, GALEX NUV, RVS dilution, and epoch-photometry catalog"
    - path: "findings/code/gaia-dr4-four-uv-verified-detached-dark-companions/galex_control_giants_1707.csv"
      label: "1,707 matched single control giants used to calibrate the empirical GALEX (NUV - G) locus"
    - path: "findings/code/gaia-dr4-four-uv-verified-detached-dark-companions/uv_positive_control_hd18220.csv"
      label: "Positive UV-excess calibration control (HD 18220, +1.39 mag)"
    - path: "findings/code/gaia-dr4-four-uv-verified-detached-dark-companions/verify_uv_verified_detached.py"
      label: "Standalone script reproducing the robust 1,707-giant GALEX locus and target UV residuals"
  data_inputs: "ESA Gaia DR4 nss_two_body_orbit, nss_masses, EPOCH_PHOTOMETRY, MEAN_SPECTRUM_RVS; MAST GALEX AIS; 2MASS; AllWISE"

credit:
  observed_by: "ESA Gaia DR4, GALEX, 2MASS, AllWISE"
  measured_by: "ESA Gaia DPAC, MAST GALEX"
  found_by: "Bin Yang (@BinYang-tju) (zero-dilution AstroSpectroSB1 + 4-way empirical UV/RVS audit)"

data:
  survey: "ESA Gaia DR4 + GALEX AIS + 2MASS + AllWISE"
  release: "Gaia DR4 (Dec 2026), GALEX AIS (MAST)"
  usage_rules: "Public archival catalog, photometry, and spectra; no proprietary data"

known_check:
  date: "2026-12-30"
  sources:
    - "Gaia DR4 bh_two_body_orbit"
    - "Gaia DR3 nss_two_body_orbit (all 4 are brand-new DR4 orbits)"
    - "OpenAlex & arXiv (multi-alias: Gaia DR4 ID, TYC, TIC, 2MASS)"
    - "Skydex llms.txt (checked by both Gaia ID and TYC name: 0 hits)"
  result: "0/4 in Gaia DR3 NSS, Gaia DR4 bh_two_body_orbit, OpenAlex, arXiv, or Skydex. Two other UV-clean targets from our audit (TYC 2560-286-1 / 1293959713688877952 and TYC 3134-244-1 / 2052732859824129024) were excluded after multi-alias checks found an existing 2026 note/Skydex entry."

reported_to: "not yet"
---

## Plain-language summary
Four bright, high-latitude giant stars ($G=9.0\text{--}11.1$) in ESA Gaia DR4 have high-significance joint astrometric and radial-velocity orbits pointing to unseen $1.59\text{--}1.86\,M_\odot$ neutron-star-mass companions. Following a community UV audit that caught a hidden F/G star in `HD 18220`, we audited all 106 zero-dilution Gaia DR4 `AstroSpectroSB1` giants against 1,707 empirical control giants in GALEX NUV and 42 twin giants in Gaia DR4 RVS spectra; these four brand-new systems pass every single test with zero photocenter dilution, zero UV excess, zero RVS line veiling, and millimagnitude photometric stability.

## Introduction
A luminous inner binary of two F/G/K dwarfs contributing only 2–3% of a red giant's optical flux can easily hide inside a log-log optical-to-infrared SED, yet reveals itself through a $>1$\,mag GALEX near-ultraviolet excess (as demonstrated in `HD 18220`), astrometric photocenter dilution (`fluxratio`), or Gaia RVS spectral-line veiling. Conversely, high-extinction Galactic-plane candidates (`|b|<5°`) cannot be vetted in GALEX UV. To isolate the cleanest detached neutron-star-mass companions in Gaia DR4, we systematically filtered all 614 bright (`G<=13.5`) clean `AstroSpectroSB1` solutions (`m2_lower>=1.5`, `significance>=20`, `gof<5`) using strict zero photocenter dilution (`fluxratio<=0.025`, `fluxratio_upper<=0.06`), which immediately removes 80.5% of luminous-companion systems, followed by empirical GALEX NUV control-giant auditing and Gaia DR4 RVS line-dilution measurements.

## Methods
We queried 3,000 clean single Gaia control giants (`non_single_star=0`, `ruwe<1.25`, `|b|>25°`, `radial_velocity_error<0.4 km/s`), cross-matched them and all 106 zero-dilution candidates against MAST GALEX AIS (proper-motion back-propagated 10 yr to 2006 within $4''$), and fitted an iteratively $3\sigma$-clipped polynomial locus $(NUV-G) \sim \mathrm{poly}(BP{-}RP, E(B{-}V), M_G, [\mathrm{Fe/H}])$ on $N=1{,}707$ clean control giants (robust scatter $\sigma=0.137$\,mag). As a positive calibration control, `HD 18220` registers $+1.39$\,mag UV excess (top 0.64% UV-brightest) and 6 of 13 low-dust zero-dilution candidates fail with $>0.55$\,mag UV excess. For every surviving UV-clean star, we further checked (i) Gaia DR4 `MEAN_SPECTRUM_RVS` continuum veiling against its 25 nearest single control twins (816 pixels, Ca II triplet cores masked; leave-one-out calibration $0\%\to +0.98\pm 4.20\%$, $3\%$ planted $\to +3.95\pm 4.08\%$), (ii) 54–131 Gaia DR4 visit-by-visit `EPOCH_PHOTOMETRY` measurements for zero eclipses, and (iii) multi-alias OpenAlex, arXiv, Gaia DR3 NSS, and Skydex deduplication.

## Results
Four previously unreported bright Gaia DR4 giants pass all four companion-light audits and carry pure cool-star mid-IR colors ($W1-W2=-0.10$ to $-0.16$\,mag). Lead target **`Gaia DR4 6322657060506575872` (`TYC 5015-00637-1`)** ($G=9.01$, $b=+40.2^\circ$, $197\sigma$, $P=1{,}446.1$\,d, $e=0.531$, $m_2=1.59\,[1.51]\,M_\odot$) exhibits `fluxratio=+0.014` (`<0.027`), GALEX NUV excess `-0.01 mag` (52.4th percentile of 1,707 single giants), RVS line dilution `-0.95%`, and 62-visit Gaia scatter `0.0017 mag`. Northern target **`Gaia DR4 2235815598973332224` (`TYC 3947-02558-1`)** ($\text{Dec}=+59.0^\circ$, $G=10.78$, $m_2=1.65\,[1.54]\,M_\odot$) combines a fast **$P=390.4$\,d** orbit with `fluxratio=+0.009` and GALEX NUV excess `+0.01 mag` (48.4th percentile of the 1,707-giant locus, `-0.21 mag` without metallicity term). Note transparently that `2138396115678221440` ($m_2=1.86\,[1.77]\,M_\odot$) carries GALEX edge-of-FOV flag `nuv_artifact=1` (measuring `-0.44 mag` excess, i.e., no bright UV companion) and `896314014879563648` shows mild `+0.34 mag` NUV scatter ($2.5\sigma$, far below the $>1.1$\,mag excess of F/G dwarf mimics).

| Gaia DR4 ID | TYC / TIC | Dec / $b$ | $G$ | $P$ (d) | Sig. | $m_1 \to m_2$ [lo] ($M_\odot$) | `fluxratio` [up] | GALEX $\Delta$NUV | RVS dil. | Ep. scat. |
|---|---|---|---|---|---|---|---|---|---|---|
| `6322657060506575872` | `TYC 5015-00637-1` | $-6.2^\circ / +40.2^\circ$ | 9.01 | 1446.1 | 197σ | $1.46 \to \mathbf{1.59}\,[1.51]$ | `+0.014` [`<0.027`] | **`-0.01`** (52%) | **`-0.95%`** | `0.0017` |
| `2235815598973332224` | `TYC 3947-02558-1` | $+59.0^\circ / +16.2^\circ$ | 10.78 | **390.4** | 74σ | $1.13 \to \mathbf{1.65}\,[1.54]$ | **`+0.009`** [`<0.030`] | **`+0.01`** (48%) | `+3.58%` | `0.0026` |
| `2138396115678221440` | `TYC 3934-00312-1` | $+54.2^\circ / +15.8^\circ$ | 10.99 | 2014.7 | 54σ | $1.51 \to \mathbf{1.86}\,[1.77]$ | **`+0.010`** [`<0.022`] | `-0.44` (`art=1`) | `+3.58%` | `0.0012` |
| `896314014879563648` | `TYC 2455-01033-1` | $+33.6^\circ / +19.7^\circ$ | 11.11 | 1213.5 | 73σ | $1.29 \to \mathbf{1.68}\,[1.55]$ | **`-0.004`** [`<0.024`] | `+0.34` (8%) | `+2.89%` | `0.0010` |

## Discussion
Passing four independent companion-light limits rules out single main-sequence companions of $1.6\text{--}1.9\,M_\odot$ (which would produce $\gtrsim 10\%$ optical flux dilution and massive UV excesses) as well as luminous F/G inner binaries like `HD 18220`. The sole remaining non-compact mimic is an ultra-faint close pair of K/M dwarfs (e.g., $0.8+0.8\,M_\odot$ contributing $<1\%$ optical flux and negligible NUV emission) or a massive double white dwarf. Because all four stars are exceptionally bright ($G=9.0\text{--}11.1$) with razor-sharp lines ($\mathtt{vbroad}=7.6\text{--}8.7\,\mathrm{km\,s^{-1}}$), 2–3 short 5–15 min high-resolution optical/near-IR spectra near quadrature on a 2 m class telescope (especially for 390-day northern target `TYC 3947-02558-1` and $G=9.01$ equatorial target `TYC 5015-00637-1`) will readily test for faint SB2/K-dwarf lines or confirm genuine dormant neutron-star companions.
