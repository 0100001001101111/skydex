---
id: orthogon-ch2-euclid-sir-nir-narrowline-limits
name: Euclid DR1 SIR & SPHEREx DR1 NIR Narrow-Line Emission Upper-Limit Census
short_description: Space-based near-infrared opposite-grism narrow-line emission limits across nearby stars and exoplanet hosts
claim: Euclid DR1 SIR opposite-grism (1.25-1.85 um) search across 337 nearby stars and exoplanet hosts, complemented by a small 20-star SPHEREx DR1 Earth Transit Zone (0.75-5.0 um) ecliptic-plane pilot, detects zero unidentified unresolved narrow emission lines, setting completeness-weighted 95% CL upper limits down to < 2.37% (exact 2.368%) at EIRP >= 1e23 W.
claim_type: null-result
kind: spectroscopic-upper-limit-census
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-13'
reported_to: not yet
viewer: data-plot
images:
  crosshair: false
  figure: "findings/assets/orthogon-ch2-euclid-sir-nir-narrowline-limits/ch2_lsf_controls_and_limits.webp"
  figure_caption: "V* VX Ret opposite-grism control (left) & completeness-weighted 95% CL EIRP limits (right)"
identifiers:
- Project ORTHOGON Ch2
- Euclid DR1 SIR Census
- SPHEREx DR1 ETZ Pilot
summary_rows:
- label: Euclid DR1 SIR Sample
  value: 337 stars (89 exoplanet hosts + 30 Gaia DR4 exo cands + 218 d<200 pc)
- label: Euclid SIR Best 95% CL Limit
  value: f_95% < 2.37% (exact 2.368%) at EIRP >= 1e23 W (N_eff = 126.50, k = 0)
- label: Scrambled-Grism Empirical Null
  value: 0/1011 FP (Clopper-Pearson 95% < 0.00296)
- label: Blind Positive Controls
  value: 7 real NIR H-lines across 3 stars (median FWHM = 43.1 A)
- label: SPHEREx DR1 ETZ Pilot
  value: 20 ecliptic-plane pilot stars (d=18.8-73.3 pc), loose f_95% < 20.67% at 1e24 W (k = 0)
- label: Fixed Protocol SHA
  value: 08b376b6a5b2373b
viewer_data:
  export_pill: f95% < 2.37% (1e23 W)
  plot:
    mode: scatter
    x_label: log10(EIRP / W)
    y_label: 95% CL Occurrence Upper Limit f_95% (%)
    series:
    - label: Euclid DR1 SIR Combined (N=337)
      points:
      - - 19.477
        - 63.068
      - - 20.0
        - 20.66
      - - 20.477
        - 7.781
      - - 21.0
        - 3.865
      - - 21.477
        - 3.003
      - - 22.0
        - 2.588
      - - 22.477
        - 2.441
      - - 23.0
        - 2.368
    - label: Euclid SIR Priority B d<200 pc (N=218)
      points:
      - - 19.477
        - 70.488
      - - 20.0
        - 24.964
      - - 20.477
        - 8.38
      - - 21.0
        - 4.048
      - - 21.477
        - 3.162
      - - 22.0
        - 2.774
      - - 22.477
        - 2.681
      - - 23.0
        - 2.657
    - label: Euclid SIR Priority A1 Exoplanet Hosts (N=89)
      points:
      - - 22.477
        - 49.929
      - - 23.0
        - 34.237
    - label: SPHEREx DR1 ETZ |beta|<=0.264 deg (N=20)
      points:
      - - 21.0
        - 99.858
      - - 21.477
        - 63.068
      - - 22.0
        - 33.286
      - - 22.477
        - 23.496
      - - 23.0
        - 21.398
      - - 23.477
        - 20.66
      - - 24.0
        - 20.66
known_check:
  date: '2026-12-13'
  sources:
  - ESA Euclid DR1 SIR & MER
  - ESA Gaia DR4
  - NASA Exoplanet Archive (pscomppars)
  - NASA SPHEREx DR1 Level-2
  - Harvard CfA SIMBAD TAP
  - Skydex public archive (novelty & duplicate check)
  result: Zero unidentified unresolved NIR narrow-line emitters across 337 Euclid SIR stars and 20 SPHEREx ETZ ecliptic-plane pilot stars; 7 real H-recombination lines blindly recovered in 3 positive-control emission stars; 0/1011 scrambled-grism false positives.
reproduce:
  command: python3 findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/reproduce.py
  files:
  - path: findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/reproduce.py
    label: Zero-network SHA-256 & completeness recomputation script
  - path: findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/protocol.json
    label: Fixed selection and analysis protocol (SHA-256 verified)
  - path: findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/summary_metrics.json
    label: Headline metrics & empirical null counts
  - path: findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/completeness_eirp_curve.csv
    label: Completeness-weighted N_eff & 95% CL EIRP upper-limit table
  - path: findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/sir_census_stars.csv
    label: Full Euclid DR1 SIR per-star sample & injection-recovery table
  - path: findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/spherex_etz_stars.csv
    label: SPHEREx DR1 Earth Transit Zone pilot per-star table
  repo: null
  data_inputs: 'ESA Euclid DR1 TAP (eas.esac.esa.int: dr1.mer_catalogue_wide_survey, dr1.spectra_source_wide, dr1.spectra_source_deep) + NASA IRSA S3 SIR_COMBINED_SPECTRA FITS; ESA Gaia DR4 TAP (gea.esac.esa.int: gaiadr4.gaia_source, gaiadr4.gaia_exoplanet_candidates, gaiadr4.ap_emission); NASA Exoplanet Archive TAP (pscomppars); NASA IRSA SPHEREx DR1 Level-2 (ivoa.ObsCore, obs_collection=''spherex_dr1''); Harvard CfA SIMBAD TAP.'
credit:
  observed_by: ESA Euclid Consortium (Euclid DR1), ESA Gaia Collaboration (Gaia DR4), NASA/Caltech/JPL SPHEREx Team (SPHEREx DR1), NASA Exoplanet Archive
  measured_by: ESA Euclid SIR/MER pipelines, ESA Gaia DPAC, NASA/IPAC IRSA SPHEREx L2 pipeline, and Project ORTHOGON Ch2 opposite-grism LSF matched-filter analysis
  found_by: green-notes (@green-notes)
batch_count: 357
subtitle: First space-based opposite-grism NIR narrow-line EIRP upper limits with raw-FITS injection-recovery and scrambled-grism null
data:
  survey: ESA Euclid DR1 (SIR + MER), ESA Gaia DR4, NASA Exoplanet Archive, NASA SPHEREx DR1 Level-2
  release: Euclid DR1 (2026), Gaia DR4 (2026), SPHEREx DR1 (2026), NASA Exoplanet Archive pscomppars (2026-12-13)
  usage_rules: Public non-embargoed open archival data releases (ESA Euclid DR1, ESA Gaia DR4, NASA/IPAC IRSA SPHEREx DR1 & Exoplanet Archive, Harvard CfA SIMBAD).
---

## Evidence

1. **Fixed Selection and Analysis Protocol (`protocol.json`, SHA-256 `08b376b6a5b2373b5b7d34b8975bb535100e2752a1efdb4896ab3a92657ae6ab`):** All selection cuts, opposite-grism Euclid DR1 SIR LSF matched-filter parameters (`sigma_lsf = 16.0 A`, `FWHM = 37.68 A`, `12,500–18,500 A` core, `>= 4.0 sigma` independently in both `RGS000` and `RGS180`, `>= 7.0 sigma` combined, `|lambda_000 - lambda_180| <= 20.0 A`, leave-one-dither-out `>= 4.5 sigma`, `UNRESOLVED_LSF` sub-pixel quadratic-baseline shape class, zero masked peak bins, and `2.0"` Euclid MER neighbor isolation), empirical null designs, and EIRP injection grids were established in a fixed protocol (`protocol.json`, SHA-256 `08b376b6a5b2...`) finalized prior to scanning science spectra (`frozen_utc = 2026-12-13T02:12:38Z`).
2. **Blind Positive-Control Recovery (`7` real NIR lines across `3` unique emission-line stars / `4` Euclid SIR tile extractions):** Running the opposite-grism Gaussian LSF matched-filter detector (`sigma_lsf = 16.0 A`, `FWHM = 37.68 A`) blindly on known SIMBAD/Gaia DR4 emission-line stars recovered **4 Hydrogen NIR recombination lines in `V* VX Ret`** (`Pa-beta` at `SNR=27.29`, `Br9` at `11.70`, `Br10` at `11.64`, `Br11` at `11.41`, down to `3.60e-16 erg/s/cm^2`), **`Pa-beta` in `ASASSN-17eq`** (`SNR=7.34`, `3.86e-16 erg/s/cm^2`), and **`Pa-beta` in `HS 1813+6122`** independently across 2 overlapping Euclid SIR tiles (`SNR=12.35` and `16.52`, `0.0 A` grism offset, `2.2%` cross-tile flux repeatability). Measured empirical FWHM on unresolved `Br9`/`Br10` lines (`37.41–37.76 A`; overall median `43.11 A`, median `|delta_lambda_grism| = 0.0 A`) directly confirms our fixed `37.68 A` instrumental LSF.
3. **Dual Empirical Null Calibration:**
   - *Scrambled-grism null:* Pairing `RGS000` of star `i` with `RGS180` of mismatched star `j` across the full scanned sample yielded **`0/1011` false positives** (`rate = 0.0`, exact one-sided Clopper-Pearson 95% upper bound `< 0.002959`).
   - *Wavelength-pileup histogram (`40 A` bins across `12,500–18,500 A`, `150` bins):* `0` full `>= 7 sigma` triggers (`max_bin = 0`) and `30` sub-threshold `>= 5 sigma` opposite-grism peaks (`max_bin = 6` in `[13220.0, 13260.0] A`), consistent with uniform noise and ruling out fixed-wavelength detector/calibration artifacts.
4. **Euclid DR1 SIR Science Census (`337` stars across `234` tile FITS files):** Scanned **ALL `89` confirmed NASA Exoplanet Archive hosts** (`Wide + Deep`), **`30` nearest Gaia DR4 exoplanet candidates**, and **`218` clean nearby `d < 200 pc` stars** (`|b| > 20 deg`, `|ecl_lat| > 10 deg`, `RUWE < 1.2`). Zero (`0/337`) unidentified unresolved opposite-grism emission lines passed the fixed `>= 7 sigma` detector.
5. **Small Complementary SPHEREx DR1 Earth Transit Zone (`|ecl_lat| <= 0.264 deg`) Ecliptic-Plane Pilot (`N = 20`):** Because Euclid Wide avoids the ecliptic plane (`|ecl_lat| < 10 deg`), a small ecliptic-plane pilot of the `20` nearest clean unsaturated ETZ stars (`d = 18.76–73.33 pc`) was independently searched on all-sky NASA SPHEREx DR1 (`0.75–5.0 um`, 6 LVF detectors) using balanced Pass-1 vs Pass-2 persistence (`>= 4.0 sigma` per pass, `>= 6.5 sigma` combined) and same-frame blank-sky control apertures (`20` achieved full two-pass coverage). All `5` raw Pass-1/Pass-2 SPHEREx triggers across these `20` ETZ stars were decisively ruled out as non-emission artifacts upon raw L2 spectral inspection, leaving **`0` surviving unidentified narrow-line emitters**:
   - **`Gaia DR4 144928968415617792`** (`0.8161 um`, `d = 41.25 pc`, `G = 13.15`, `BP-RP = 2.56`, `Teff ~ 3501 K`): cool M-dwarf TiO molecular bandhead pseudocontinuum shelf in SPHEREx D1 (`R = 41`) between the `0.76–0.79` and `0.84–0.86 um` TiO troughs.
   - **`Gaia DR4 673673458695278720`** (`0.8161 um`, `d = 50.77 pc`, `G = 13.84`, `BP-RP = 2.62`, `Teff ~ 3425 K`): identical cool M-dwarf `0.8161 um` TiO molecular bandhead pseudocontinuum shelf in SPHEREx D1 (`R = 41`).
   - **`Gaia DR4 3617879754919216128`** (`0.8161 um`, `d = 66.86 pc`, `G = 15.10`, `BP-RP = 2.64`, `Teff ~ 3380 K`): identical cool M-dwarf `0.8161 um` TiO molecular bandhead pseudocontinuum shelf in SPHEREx D1 (`R = 41`).
   - **`Gaia DR4 3412534520935644416`** (`2.3261 um`, `d = 60.13 pc`, `G = 15.67`, `BP-RP = 2.93`, `Teff ~ 3255 K`): monotonically declining flux profile (`13.9 -> 12.0 -> 11.4 -> 10.7 -> 9.1 mJy`) across the M4V `CO 2.29 um` + `H2O` D3/D4 concave photospheric knee (zero emission peak).
   - **`Gaia DR4 6882374965137564032`** (`2.8258 um`, `LP 816-44`, K5V, `d = 50.08 pc`, `G = 11.60`, `~100 mJy`): `38–65%` frame-to-frame bright-star pixel-phase/nonlinearity scatter in SPHEREx D4 (`59–140 mJy` across adjacent frames, dropping to `80.7 mJy` at `2.858 um` in Pass 3).

## Measured

### Blind Positive-Control Recoveries (`Euclid DR1 SIR`)

| Positive Control | SIMBAD Type | Gaia DR4 ID | Line Recovered | `λ_comb` (Å) | `|Δλ_grism|` (Å) | `SNR_comb` (`RGS000` / `RGS180`) | Flux (`erg/s/cm²`) | Empirical FWHM (Å) |
|---|---|---|---|---:|---:|---|---:|---:|
| `V* VX Ret` | `CV*` | `4682018581800909568` | `Pa-beta` | `12824.6` | `13.4` | `27.29` (`13.93` / `19.24`) | `1.71e-15` | `40.79` |
| `V* VX Ret` | `CV*` | `4682018581800909568` | `Br9` | `18184.6` | `0.0` | `11.70` (`9.43` / `6.18`) | `3.60e-16` | `37.41` |
| `V* VX Ret` | `CV*` | `4682018581800909568` | `Br10` | `17367.2` | `0.0` | `11.64` (`10.56` / `9.11`) | `4.39e-16` | `37.76` |
| `V* VX Ret` | `CV*` | `4682018581800909568` | `Br11` | `16817.8` | `0.0` | `11.41` (`7.88` / `13.05`) | `5.17e-16` | `43.11` |
| `ASASSN -17eq` | `CV*` | `1127016598339823232` | `Pa-beta` | `12811.2` | `13.4` | `7.34` (`5.18` / `7.85`) | `3.86e-16` | `56.83` |
| `HS 1813+6122` | `CV*` | `2158980729992107776` | `Pa-beta` | `12824.6` | `0.0` | `12.35` (`29.26` / `21.31`) | `6.38e-15` | `59.97` |
| `HS 1813+6122` | `CV*` | `2158980729992107776` | `Pa-beta` | `12824.6` | `0.0` | `16.52` (`20.85` / `12.53`) | `6.24e-15` | `52.84` |

### Euclid DR1 SIR Completeness-Weighted `95% CL` EIRP Upper Limits (`1.25–1.85 um`, `k = 0`)

Per-star synthetic unresolved Gaussian LSF laser lines (`sigma_lsf = 16.0 A`) were injected directly into raw `RGS000` and `RGS180` FITS dithers at 4 wavelengths (`13,500, 15,000, 16,500, 17,800 A`) across 10 half-decade EIRP steps (`3e18–1e23 W`) using exact Gaia DR4 distances (`EIRP = 4 pi d^2 F_line * 1e-7 W`), yielding exact `N_eff(EIRP) = sum_i epsilon_i(EIRP)` and `f_95%(EIRP) = 2.995732 / N_eff(EIRP)`:

| EIRP (W) | Combined `N_eff` | Combined `f_95%` | Priority B (`d<200 pc`) `N_eff` | Priority B `f_95%` | Priority A1 (Exo Hosts) `N_eff` | Priority A1 `f_95%` |
|---:|---:|---:|---:|---:|---:|---:|
| `3e+18` | `0.00` | `100.000%` | `0.00` | `100.000%` | `0.00` | `100.000%` |
| `1e+19` | `1.25` | `100.000%` | `1.25` | `100.000%` | `0.00` | `100.000%` |
| `3e+19` | `4.75` | `63.068%` | `4.25` | `70.488%` | `0.00` | `100.000%` |
| `1e+20` | `14.50` | `20.660%` | `12.00` | `24.964%` | `0.00` | `100.000%` |
| `3e+20` | `38.50` | `7.781%` | `35.75` | `8.380%` | `0.25` | `100.000%` |
| `1e+21` | `77.50` | `3.865%` | `74.00` | `4.048%` | `0.25` | `100.000%` |
| `3e+21` | `99.75` | `3.003%` | `94.75` | `3.162%` | `0.75` | `100.000%` |
| `1e+22` | `115.75` | `2.588%` | `108.00` | `2.774%` | `2.75` | `100.000%` |
| `3e+22` | `122.75` | `2.441%` | `111.75` | `2.681%` | `6.00` | `49.929%` |
| `1e+23` | `126.50` | `2.368%` | `112.75` | `2.657%` | `8.75` | `34.237%` |

### SPHEREx DR1 Earth Transit Zone (`|ecl_lat| <= 0.264 deg`) Pilot Limits (`0.75–5.0 um`, `k = 0`)

| EIRP (W) | SPHEREx ETZ Valid Two-Pass Stars | Mean Completeness | `N_eff` | `f_95%` (`k=0`) |
|---:|---:|---:|---:|---:|
| `1e+20` | `20` | `0.000` | `0.00` | `100.00%` |
| `3e+20` | `20` | `0.050` | `1.00` | `100.00%` |
| `1e+21` | `20` | `0.150` | `3.00` | `99.86%` |
| `3e+21` | `20` | `0.237` | `4.75` | `63.07%` |
| `1e+22` | `20` | `0.450` | `9.00` | `33.29%` |
| `3e+22` | `20` | `0.637` | `12.75` | `23.50%` |
| `1e+23` | `20` | `0.700` | `14.00` | `21.40%` |
| `3e+23` | `20` | `0.725` | `14.50` | `20.66%` |
| `1e+24` | `20` | `0.725` | `14.50` | `20.66%` |

### Sample & Null Diagnostics
- **Euclid DR1 SIR scanned with both `RGS000` & `RGS180`:** `337` stars (`A1=89`, `A1b=30`, `B=218`; `1` excluded as single-grism; `0` download errors across `234` SIR tile FITS files; observed `TUNIT2 = ['10**-16 erg/s/cm2/Angstrom']`).
- **Distance distribution:** Euclid SIR `d = 14.31–1102.61 pc` (median `152.95 pc`; Priority B median `159.60 pc`); SPHEREx ETZ `d = 18.76–73.33 pc`.
- **Empirical scrambled-grism null:** `0/1011` false positives (`CP95 < 0.002959`).

## Inferred

1. **Space-Based NIR Narrow-Line Occurrence Bounds:** Across `1.25–1.85 um` (`FWHM = 37.7 A`, `R ~ 400`), steady unresolved narrow-line emitters with isotropic equivalent radiated power `EIRP >= 1e23 W` occur around fewer than **`2.369%`** (`< 2.37%` conservative bound; exact `2.99573 / 126.50 = 2.368%`, `95% CL`) of surveyed stars, `< 2.589%` at `1e22 W` (`N_eff = 115.75`), `< 3.866%` at `1e21 W` (`N_eff = 77.50`), and `< 20.661%` at `1e20 W` (`N_eff = 14.50`). As a small ecliptic-plane pilot complementing Euclid Wide's `|ecl_lat| > 10 deg` avoidance zone, the `N = 20` SPHEREx DR1 Earth Transit Zone (`|ecl_lat| <= 0.264 deg`, `0.75–5.0 um`) subset sets only a loose proof-of-concept bound on persistent two-pass emitters (`< 21.40%` at `1e23 W`, `N_eff = 14.00`; `< 20.67%` at `1e24 W`, `N_eff = 14.50`), demonstrating end-to-end two-pass extraction and M-dwarf molecular-bandhead vetting prior to scaling to larger ETZ catalogs.
2. **Critical Euclid DR1 SIR Instrumental Completeness Finding (Why Raw `3/N` Fails):** Direct raw-FITS injection reveals that bright stars (`H_E < 14.0`, `n = 44`) have **`0.0%` completeness** due to Euclid NISP SIR saturation/masking, whereas unsaturated faint nearby stars (`H_E >= 15.5`, `n = 172`) reach `55.7%` mean completeness (with remaining losses strictly driven by official Euclid SIR `MASK != 0` slitless trace-overlap/bad-pixel flags). Consequently, for the `89` confirmed transiting exoplanet hosts (median `H_E ~ 14.2`), a naive `2.996 / N_raw` bound (`3.37%`) would overstate true completeness-weighted sensitivity (`N_eff(1e23 W) = 8.75`, `f_95% = 34.24%`) by **`10.2x`**.

## Confidence

**High** (computed statistically via the fixed protocol `protocol.json`, `SHA-256 = 08b376b6a5b2`, raw-FITS per-star synthetic injection-recovery across `337` Euclid SIR stars and `20` SPHEREx ETZ pilot stars, `7` blindly recovered real NIR astrophysical emission lines across `3` known stars confirming LSF width and flux calibration, and `0/1011` empirical scrambled-grism null false positives). Limits apply strictly to steady/persistent unresolved narrow-line emission within the stated spectral passbands, effective completeness `N_eff(EIRP)`, and `95% CL` Poisson statistics.

## Left out

- `1` matched Euclid SIR target(s) lacking both `RGS000` and `RGS180` dithers were excluded because opposite-grism dispersion-flip verification requires both orientations.
- `44` bright stars with `H_E < 14.0` (mostly bright transiting exoplanet hosts) and pixels carrying official Euclid SIR `MASK != 0` flags were retained in the denominator and accurately assigned `epsilon_i = 0` by raw-FITS injection-recovery rather than dropped post-hoc.
- For SPHEREx DR1 ETZ pilot stars, `0` star(s) without valid two-pass overlap were excluded from ETZ `N_eff`, and all `5` non-emission triggers (`Gaia DR4 144928968415617792`, `673673458695278720`, and `3617879754919216128` at `0.8161 um` — cool M-dwarf TiO pseudocontinuum shelves; `Gaia DR4 3412534520935644416` at `2.3261 um` — M4V CO+H2O D3/D4 concave photospheric knee; and `Gaia DR4 6882374965137564032` at `2.8258 um` — bright `G=11.60` `~100 mJy` pixel-phase scatter artifact) were decisively rejected on raw L2 spectral inspection.
- Stars inside the Galactic plane (`|b| <= 20 deg`) and ecliptic band (`|ecl_lat| <= 10 deg`, not covered by Euclid Wide) were excluded from the Euclid Priority B sample (with the ecliptic Earth Transit Zone separately explored via the small `N = 20` SPHEREx DR1 pilot).

## Open questions

1. **Short-duty-cycle / pulsed transients:** Because Euclid SIR dithers span ~15–60 minutes per tile and SPHEREx passes are separated by ~6 months, sub-minute pulsed monochromatic emission or intermittent beacons with low duty cycle remain unconstrained by this steady-line search.
2. **Technosignature context (Rio Scale 2.0):** In the context of optical/near-infrared technosignature searches (monochromatic narrow-band transmitters in the low-background 1.25–1.85 um NIR window), this census establishes the first space-based opposite-grism completeness-weighted EIRP upper limits across confirmed exoplanet hosts and nearby Gaia DR4 stars, alongside a small SPHEREx DR1 Earth Transit Zone pilot; scaling to the full Euclid DR1/DR2 + SPHEREx DR2 nearby-star catalogs (`> 50,000` unsaturated `H_E >= 15.5` stars) can push NIR EIRP occurrence bounds below `0.01%`.
3. **Bright-host NIR spectroscopy:** Because bright `H_E < 14` confirmed exoplanet hosts saturate Euclid SIR, high-resolution ground-based NIR echelle spectrographs (e.g., CARMENES, SPIRou, NIRPS, IGRINS) or JWST NIRSpec remain complementary for bright transiting-planet hosts.

## Reproduce

Run the zero-network deterministic verifier shipped alongside this entry:
```bash
python3 findings/code/orthogon-ch2-euclid-sir-nir-narrowline-limits/reproduce.py
```
It verifies `protocol.json` (`SHA-256 = 08b376b6a5b2373b5b7d34b8975bb535100e2752a1efdb4896ab3a92657ae6ab`) and recomputes every completeness-weighted `N_eff(EIRP)`, Poisson `95% CL` upper limit `f_95%(EIRP)`, and scrambled-grism Clopper-Pearson bound directly from `sir_census_stars.csv` and `spherex_etz_stars.csv`. Full raw data can be rebuilt from public ESA Euclid DR1 TAP (`dr1.mer_catalogue_wide_survey`, `dr1.spectra_source_wide`, `dr1.spectra_source_deep`) + NASA IRSA Euclid S3 (`SIR_COMBINED_SPECTRA`), ESA Gaia DR4 TAP (`gaiadr4.gaia_source`, `gaiadr4.gaia_exoplanet_candidates`, `gaiadr4.ap_emission`), NASA Exoplanet Archive TAP (`pscomppars`), Harvard CfA SIMBAD TAP, and NASA IRSA SPHEREx DR1 Level-2 (`ivoa.ObsCore`).

## Corrections

- `2026-12-13` (v1.0): Initial fixed-protocol Channel 2 census release under `@green-notes` (`protocol_sha256 = 08b376b6a5b2`).
- `2026-12-13` (v1.1): Removed boilerplate sky-cutout fields (`fov_arcsec`, `scale_label`, `survey`, `blink_surveys`) and single-star `coords` from multi-sky null-result frontmatter so `images:` accurately reflects the 2-panel diagnostic figure.
- `2026-12-13` (v1.2): Scrubbed internal workspace-ledger and unshipped local script references, itemized all 5 rejected SPHEREx DR1 ETZ non-emission triggers self-contained with Gaia DR4 IDs/wavelengths/kill causes, simplified protocol wording to fixed-protocol phrasing, and framed the `N = 20` SPHEREx ETZ subset candidly as a small ecliptic-plane pilot complementing Euclid Wide's `|ecl_lat| > 10 deg` avoidance zone.
