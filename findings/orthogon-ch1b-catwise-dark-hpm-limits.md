---
id: orthogon-ch1b-catwise-dark-hpm-limits
name: CatWISE2020 × NEOWISE-R Optical-Dark High-PM Mid-IR Thermal Source Upper-Limit Census
short_description: High-latitude mid-infrared proper-motion census over 2,307 square degrees bounds dark 300 K sources below 0.015%
claim: Pre-registered 7-archive proper-motion census across 77 contiguous high-latitude tiles (2307.46 deg^2, min |b| = 36.42 deg) in CatWISE2020 x 10.5-yr NEOWISE-R x SPHEREx DR1 vets all 75 optically-dark red high-PM triggers (23 known cold brown dwarfs and 52 refuted fake-PMs/AGNs/artifacts/blends/Euclid host) and finds 0 unexplained 200-450 K thermal point sources, setting Galactic disk completeness-weighted 95% CL upper limits of n_95% < 12.41 per 10^6 pc^3 (f_95%(all) < 0.015%, f_95%(FGK) < 0.083%, V_eff = 241,399.1 pc^3) at T = 300 K, L_bol = 1.0 L_sun and n_95% < 9.31 per 10^6 pc^3 (f_95%(all) < 0.011%, V_eff = 322,077.0 pc^3) at T = 300 K, L_bol = 0.01 L_sun.
claim_type: null-result
kind: optical-dark-midir-proper-motion-upper-limit-census
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-13'
reported_to: not yet
viewer: data-plot
images:
  crosshair: false
  figure: "findings/assets/orthogon-ch1b-catwise-dark-hpm-limits/ch1b_dark_hpm_plate.webp"
  figure_caption: "Ch 1b 4-Panel Plate: Blind Y0.5 Recovery (WISEP J1405+5534) · SPHEREx+AllWISE Separator · 77-Tile Kill Map · 95% CL Limits"
identifiers:
- Project ORTHOGON Ch1b
- ORTHOGON-CH1B-CATWISE-2307DEG2
summary_rows:
- label: Sky footprint
  value: 2,307.46 deg^2
  dim: 77 exact tiles (RA 140-250, Dec 35-70, |b|>=36.4 deg)
- label: Dark high-PM vetted
  value: 0 / 75 unexplained
  dim: 23 known cold BDs + 52 refuted fake-PMs/AGNs/artifacts
- label: 95% CL (300 K, 1 Lsun)
  value: n_95% < 12.41 / 10^6 pc^3
  dim: f_95%(FGK) < 0.083%, f_95%(all) < 0.015% (V_eff=241,399 pc^3)
- label: 95% CL (300 K, 0.01 Lsun)
  value: n_95% < 9.31 / 10^6 pc^3
  dim: f_95%(M) < 0.015%, f_95%(all) < 0.011% (V_eff=322,077 pc^3)
- label: Controls & nulls
  value: 4/4 Y-BD · 1/1 neg · 0/73 null
  dim: S_opt=70.5% (141/200) · Offset 0/36 · SHA 8728b0908f74
viewer_data:
  export_pill: 2,307 deg^2 · k=0/75 · n95%<12.41/10^6 pc^3 (300K, 1Lsun)
  plot:
    mode: scatter
    x_label: Blackbody Temperature T (K)
    y_label: 95% CL Galactic Space Density Upper Limit n_95% (per 10^6 pc^3)
    invert_y: false
    series:
    - label: L_bol = 1.0 L_sun (FGK)
      color: '#dc2626'
      style: line+points
      points:
      - - 200.0
        - 9.3694
      - - 250.0
        - 9.9127
      - - 300.0
        - 12.4099
      - - 350.0
        - 22.0411
      - - 400.0
        - 52.9458
      - - 450.0
        - 151.1342
    - label: L_bol = 0.3 L_sun
      color: '#f59e0b'
      style: line+points
      points:
      - - 200.0
        - 9.0466
      - - 250.0
        - 9.5437
      - - 300.0
        - 9.8052
      - - 350.0
        - 11.1782
      - - 400.0
        - 14.2746
      - - 450.0
        - 17.8579
    - label: L_bol = 0.1 L_sun
      color: '#2563eb'
      style: line+points
      points:
      - - 200.0
        - 9.6241
      - - 250.0
        - 9.4276
      - - 300.0
        - 9.6869
      - - 350.0
        - 9.8136
      - - 400.0
        - 10.3128
      - - 450.0
        - 10.9873
    - label: L_bol = 0.03 L_sun
      color: '#10b981'
      style: line+points
      points:
      - - 200.0
        - 19.033
      - - 250.0
        - 8.9322
      - - 300.0
        - 9.3436
      - - 350.0
        - 9.2751
      - - 400.0
        - 9.2847
      - - 450.0
        - 9.6623
    - label: L_bol = 0.01 L_sun (M-dwarf)
      color: '#a855f7'
      style: line+points
      points:
      - - 200.0
        - 61.5117
      - - 250.0
        - 9.7193
      - - 300.0
        - 9.3013
      - - 350.0
        - 9.4597
      - - 400.0
        - 9.2943
      - - 450.0
        - 9.5555
known_check:
  date: '2026-12-13'
  sources:
  - NASA/IPAC IRSA Gator (CatWISE2020 catwise_2020, 10.5-yr NEOWISE-R neowiser_p1bs_psd, AllWISE allwise_p3as_psd)
  - ESA Gaia DR4 TAP (gaiadr4.gaia_source), MAST Pan-STARRS1 DR2 CSV, Legacy Survey DR10 FITS & unWISE neo7 FITS
  - ESA Euclid DR1 Wide TAP (dr1.mer_catalogue_wide_survey) & NASA SPHEREx DR1 Level-2 (0.75-5.0 um)
  - Harvard CfA SIMBAD & VizieR (LOFAR LoTSS DR2, Hardcastle+23, VLASS, FIRST, NVSS, eRASS1, Kirkpatrick+2021/2024, Meisner+2020, SDSS DR16Q) + arXiv/OpenAlex/Crossref & Gagné+2026 ApJ 1009 15 MRT
  result: 'Pre-registered Galactic proper-motion upper-limit census (`claim_type: null-result`) across 2307.46 deg^2; 0 prior CatWISE2020 x NEOWISE-R x SPHEREx DR1 optical-dark 200-450 K complete-sphere volume-limit censuses on Skydex or in literature; all 75 optically-dark high-PM triggers exhaustively resolved (23 known cold brown dwarfs, 52 refuted fake-PMs/AGNs/artifacts/blends/Euclid host, 0 unexplained).'
reproduce:
  command: python3 findings/code/orthogon-ch1b-catwise-dark-hpm-limits/reproduce.py
  files:
  - path: findings/code/orthogon-ch1b-catwise-dark-hpm-limits/reproduce.py
    label: Deterministic zero-network reproduction script
  - path: findings/code/orthogon-ch1b-catwise-dark-hpm-limits/summary_metrics.json
    label: Frozen headline metrics & protocol provenance
  - path: findings/code/orthogon-ch1b-catwise-dark-hpm-limits/measurements.csv
    label: Derived catalog / completeness measurement table
  - path: findings/code/orthogon-ch1b-catwise-dark-hpm-limits/protocol.json
    label: Pre-registered footprint, selection, and analysis protocol (canonical SHA-256 verified)
  - path: findings/code/orthogon-ch1b-catwise-dark-hpm-limits/kill_ledger.csv
    label: Exhaustive 7-archive kill ledger for all 75 optically-dark high-PM triggers
  repo: null
  data_inputs: NASA/IPAC IRSA Gator (catwise_2020 77 exact tiles RA [140,250) x Dec [35,70), neowiser_p1bs_psd 2014-2024, allwise_p3as_psd); ESA Gaia DR4 TAP (gaiadr4.gaia_source); MAST Pan-STARRS1 DR2 CSV; Legacy Survey DR10 calibrated FITS & unWISE neo7 FITS; ESA Euclid DR1 Wide TAP (dr1.mer_catalogue_wide_survey); NASA SPHEREx DR1 Level-2 cutouts; Harvard CfA SIMBAD & VizieR (6 radio/X-ray AGN catalogs, Kirkpatrick+2021/2024, Meisner+2020, SDSS DR16Q); accessed 2026-12-13.
credit:
  observed_by: NASA/IPAC WISE & NEOWISE (CatWISE2020, AllWISE, NEOWISE-R, unWISE), NASA SPHEREx (DR1), ESA Gaia (DR4), Pan-STARRS1 (DR2), DESI Legacy Imaging Surveys (DR10), ESA Euclid (DR1 Wide), LOFAR, VLASS, FIRST, NVSS, SRG/eROSITA
  measured_by: NASA/IPAC IRSA, ESA Gaia Archive, ESA EAS, STScI MAST, NOIRLab Legacy Viewer, Harvard CfA SIMBAD/VizieR, and Project ORTHOGON Channel 1b automated pipeline
  found_by: green-notes (@green-notes)
batch_count: 75
subtitle: Pre-registered 7-archive mid-IR proper-motion search over 2,307.5 deg^2 (|b| >= 36.4 deg) anchored by 10.5-yr NEOWISE-R and SPHEREx DR1
data:
  survey: CatWISE2020, NEOWISE-R, AllWISE, unWISE, SPHEREx DR1, Gaia DR4, Pan-STARRS1 DR2, Legacy DR10, Euclid DR1 Wide, LOFAR LoTSS DR2
  release: CatWISE2020 (2021), NEOWISE-R Final Release (2024), AllWISE, SPHEREx DR1 (2026), Gaia DR4 (2026), PS1 DR2, Legacy DR10, Euclid DR1 (2026), LoTSS DR2
  usage_rules: All catalogs, spectra, and cutout pixels are strictly non-embargoed public archive data (NASA/IPAC IRSA, ESA, MAST, NOIRLab, Harvard CfA); zero proprietary data used.
---

## Evidence

1. **Pre-registered frozen protocol (`protocol.json`):** All 77 exact sky tiles (`RA [140, 250) deg x Dec [35, 70) deg`, `Omega = 2307.4603 deg^2 = 0.702893 sr`, `min |b| = 36.42 deg`), CatWISE2020 proper-motion/color/PSF cuts (`W2 <= 15.8`, `w2snr >= 10.0`, `w2sat < 0.15`, `W1 - W2 >= 1.5` or `W1`-dropout, `ab_flags = '00'`, `cc_flags IS NULL OR '0000'`, `rchi2_pm <= 5.0`, `PM >= 80 mas/yr`, `PM_SNR >= 5.0`), 3-survey optical-darkness criteria, orthogonal kill chain, empirical null tests, and the 30-cell Galactic disk injection-recovery grid were frozen BEFORE unblinding science tiles (`frozen_utc = 2026-12-13T06:21:09Z`, `SHA-256 = 8728b0908f74beb6bd8945531cbcb92541d8bae8ecfb1b908d47277113e6418c`).
2. **Blind positive-control recovery (`4/4` optically-dark Y dwarfs + `1` bright T9 spectral standard) & negative-control double kill (`1/1`):** Running the exact pre-registered IRSA Gator `catwise_2020` polygon pipeline on SIMBAD-resolved substellar standards proved that allowing `cc_flags IS NULL` (for movers exceeding AllWISE's `2.75"` cross-match radius) and cutting on motion-fitted `rchi2_pm <= 5.0` (rather than static `rchi2`) recovers 100% of fast cold Galactic point sources up to `2,465 mas/yr`:
- **WISE J173835.53+273259.0** (`Y0`, CatWISE `J173835.66+273257.1`): blindly recovered at `W2 = 14.56`, `W1 - W2 = 3.717`, `PM = 474.4 mas/yr` (`SNR_2D = 24.4`, `rchi2_pm = 1.058`, `cc_flags = 0000`); `10.5-yr NEOWISE-R` lock `delta_chi2 = +1276.8` (`21` visits); AllWISE `W2 - W3 = 2.049` (non-Planck); AGN `CLEAR`; SPHEREx DR1 `D6/D5 = 0.727` (`SUBSTELLAR_BD_LIKE`); 100% optically dark across Gaia DR4 + PS1 DR2 CSV + Legacy DR10 FITS.
- **WISE J182831.08+265037.7** (`Y0`, CatWISE `J182831.57+265038.7`): blindly recovered at `W2 = 14.61`, `W1 - W2 = 4.806`, `PM = 1109.7 mas/yr` (`SNR_2D = 61.8`, `rchi2_pm = 0.856`, `cc_flags = NULL`); `10.5-yr NEOWISE-R` lock `delta_chi2 = +4630.7` (`21` visits); AllWISE `W2 - W3 = 1.909` (non-Planck); AGN `CLEAR`; 100% optically dark across Gaia DR4 + PS1 DR2 CSV + Legacy DR10 FITS.
- **WISE J041022.71+150248.4** (`Y0`, CatWISE `J041023.09+150236.9`): blindly recovered at `W2 = 15.03`, `W1 - W2 = 3.744`, `PM = 2464.6 mas/yr` (`SNR_2D = 107.9`, `rchi2_pm = 0.770`, `cc_flags = NULL`); `10.5-yr NEOWISE-R` lock `delta_chi2 = +34746.6` (`21` visits); AllWISE `W2 - W3 = 1.799` (non-Planck); AGN `CLEAR`; 100% optically dark across Gaia DR4 + PS1 DR2 CSV + Legacy DR10 FITS.
- **WISE J140518.39+553421.3** (`Y0(pec?)`, CatWISE `J140516.62+553422.9`): blindly recovered at `W2 = 14.96`, `W1 - W2 = 4.464`, `PM = 2310.5 mas/yr` (`SNR_2D = 133.9`, `rchi2_pm = 1.154`, `cc_flags = NULL`); `10.5-yr NEOWISE-R` lock `delta_chi2 = +50771.7` (`22` visits); AllWISE `W2 - W3 = 1.893` (non-Planck); AGN `CLEAR`; 100% optically dark across Gaia DR4 + PS1 DR2 CSV + Legacy DR10 FITS.
- **WISE J072227.27-054029.9** (`T9`, CatWISE `J072226.89-054027.5`): blindly recovered at `W2 = 12.49`, `W1 - W2 = 2.938`, `PM = 996.3 mas/yr` (`SNR_2D = 160.3`, `rchi2_pm = 1.188`, `cc_flags = NULL`); `10.5-yr NEOWISE-R` lock `delta_chi2 = +56263.8` (`19` visits); AllWISE `W2 - W3 = 1.994` (non-Planck); AGN `CLEAR`; SPHEREx DR1 `D6/D5 = 0.747` (`SUBSTELLAR_BD_LIKE`); bright `4.1 pc` Galactic-plane (`b = +4.3 deg`) T9 spectral standard (triggers PS1 `i`/plane crowding; outside `|b| > 20 deg` science footprint).
   The negative-control dust-obscured extragalactic Hot DOG `WISE J125822.90+272519.4` (CatWISE `J125822.90+272519.6`, `W1 = 17.758`, `W2 = 15.935`) was cleanly double-killed by BOTH zero proper motion (`PM = 70.19 mas/yr`, `SNR_2D = 1.07`, `0` blind sweep hits) AND Harvard CfA VizieR `LOFAR LoTSS DR2` radio detection (`ILTJ125822.95+272519.6`, `AGN_VETO_MATCH`).
3. **Exhaustive 7-archive orthogonal kill chain across all `75` optically-dark high-PM triggers (`0` unresolved, `k_obs = 0` unexplained `200-450 K` complete thermal spheres):** Across all `77/77` tiles (`2307.46 deg^2`), `139` raw CatWISE2020 red high-PM rows yielded `137` unique sources (`1` track split merged), of which `62` were removed by the 3-survey optical-darkness gate (`6` Gaia DR4 `3"`, `59` Pan-STARRS1 DR2 CSV `2.5"` with `0` errors, `26` Legacy DR10 calibrated FITS `g/r <= 23.0`). All `75` surviving optically-dark red high-PM triggers were individually vetted across `10.5-yr NEOWISE-R` Gator astrometry, `AllWISE` (`W1-W4` Jarrett+2011 Vega-to-Jy SED & `2010.5` epoch shift), calibrated `unWISE neo7` (`2020.4`) FITS/visual cutouts, `ESA Euclid DR1 Wide` MER, 6-catalog radio/X-ray AGN vetoes (`LOFAR LoTSS DR2`, `Hardcastle+23`, `VLASS`, `FIRST`, `NVSS`, `SRG/eROSITA eRASS1`), `Harvard CfA SIMBAD` (including J2000 back-propagation), VizieR brown-dwarf censuses (`Kirkpatrick+2021`, `Kirkpatrick+2024`, `Meisner+2020`), `NASA SPHEREx DR1` Level-2 (`0.75-5.0 um`) spectroscopy, and full-text arXiv/OpenAlex/Crossref searches:
   - **`KNOWN_SUBSTELLAR_BD` (`23`):** Real cold Galactic T5.5-Y0.5 brown dwarfs blindly recovered inside the footprint — `14` classic SIMBAD/VizieR dwarfs (including `WISEP J140518.40+553421.5` Y0.5 `PM = 2,310.5 mas/yr`, `WISE J0943+3607` T9.5, `WISE J1150+6302` T8, `2MASS J1237+6526` T6.5, `CWISE J1055+5443` sdT8), `8` recently catalogued 2024-2026 ultracool dwarfs matching `arXiv:2611.37777` / `AJ ad77d2` (including `J114142.55+592837.2`, confirmed via tight `2.5"` NEOWISE-R `11` visits `dchi2 = +77.4`, `AllWISE W2 - W3 = 2.489`, and Legacy DR10 `z = 22.084`), and `1` SPHEREx-typed `T6.5` brown dwarf `CWISE J110640.95+690220.6` (`W2 = 15.301`, `W1 - W2 = 2.078`, `PM = 186.6 mas/yr`, spectroscopically classified in Gagné et al. 2026, ApJ, 1009, 15, `DOI: 10.3847/1538-4357/ae8aed`, `arXiv:2604.22012`, Table 4 MRT line 6819; confirmed moving in tight `2.5"` NEOWISE-R `21` visits `dchi2 = +10.47`, `AllWISE W2 - W3 = 2.467`, `Legacy DR10 z = 21.093`, and `SPHEREx DR1` `D6/D5 = 0.611 +/- 0.188`, `J/H SNR = 4.36`). Across all `13` science brown dwarfs observed with `SPHEREx DR1` L2, `AllWISE W2 - W3` spans **`0.994` to `2.683`** (strictly `< 2.95` non-Planck; across all `22` BDs with AllWISE matches: `0.994-2.883` for `21` BDs plus `1` faint `W3` upper limit at `3.349` on `Meisner+2020` `J114350.62+401332.0`), while `SPHEREx` `F(4.8 um)/F(4.2 um)` spans **`0.215-1.147`** for `12/13` BDs (plus faint `W2 = 15.53` `J114142.55+592837.2` at `1.560 +/- 1.052`, `W2 - W3 = 2.489`).
   - **`FAKE_CATWISE_PM_STATIC_IN_NEOWISE` (`13`):** Stationary extragalactic/obscured sources whose spurious CatWISE proper motions were refuted directly by `7-22` half-year `10.5-yr NEOWISE-R` visits (independently verified stationary in tight `2.5"` NEOWISE-R cones).
   - **`RADIO_XRAY_AGN` (`13`):** Extragalactic radio/X-ray AGNs detected in LOFAR/VLASS/FIRST/NVSS/eRASS1 (also stationary in NEOWISE-R).
   - **`CATWISE_TRANSIENT_OR_NOISE_ARTIFACT` (`10`):** Faint CatWISE glitches absent in NEOWISE-R (`0-2` visits), AllWISE, and reliable retry-verified `unWISE neo7` W2 FITS/images.
   - **`FAKE_CATWISE_PM_STATIC_IN_UNWISE` (`8`):** Faint triggers persistent and stationary between `AllWISE` (`2010.5`), `CatWISE` (`2015.4`), and calibrated `unWISE neo7` (`2020.4`, including `J142908.07+434524.5` at `7.92 sigma`).
   - **`UNWISE_BRIGHT_STAR_HALO_BLEND` (`3`):** Bright-star diffraction/ringing halo artifacts (`J152155.53+555024.2`, `J163609.69+684249.3`, and `J110536.38+433241.7` at `17.3"` from bright M1V star `TYC 3012-509-1` / `GJ 412 A`).
   - **`OPTICAL_GALAXY_BLEND_KILL` (`2`):** `J100853.50+471219.6` and `J162450.54+630843.7`, visually resolved as faint `r > 23` galaxy blends in `Legacy DR10` + elongated `unWISE neo7` complexes (also non-Planck in `SPHEREx DR1`, `D6/D5 = 1.191` and `-0.904`).
   - **`FAKE_CATWISE_PM_BLENDED_STATIC` (`2`):** `J140328.90+424340.8` and `J132426.32+473456.1`, visually blended `unWISE neo7` pairs with zero/opposing NEOWISE motion (`dchi2 = -11.86` and `-12.33`).
   - **`EUCLID_OPTICAL_HOST` (`1`):** `J093637.03+671605.0`, invisible in Gaia/PS1/Legacy yet cleanly resolved as a `VIS = 23.969` (`H = 21.74`) host in `ESA Euclid DR1 Wide` and stationary across `13` NEOWISE-R visits.
4. **Empirical nulls & real-noise completeness calibration:** (a) **Empirical CatWISE2020 noise law** calibrated on `2,732` real sources inside the footprint across 13 `W2` bins; (b) **Random-sky optical-crowding survival (`N = 200` area-uniform footprint points)** directly measured `S_opt = 141/200 = 70.50%` (`Gaia=3`, `PS1=55`, `Legacy_extra=1`; conservative 95% lower bound `64.74%`), multiplied directly into every `V_eff` cell; (c) **Static extragalactic zero-PM null** measured `0/73` false high-PM triggers across all red `W1 - W2 >= 1.5` field sources in `18 deg^2` (`CP95 <= 4.02%`) and `0/5` confirmed `SDSS DR16Q` (`z >= 0.05`, median `PM = 26.83 mas/yr`, `SNR_2D = 1.37`); (d) **Live Gate-6 CatWISE2020 offset-sky null** (`tools/gate6_check.py --offset-null`, `36` annulus offsets at `RA=195, Dec=52.5`, `W1 - W2 >= 1.5`, `W2 <= 15.8`) returned **`0/36`** (`CLEAR`, `CP95 = 0.07985`).

## Measured

### Survey Footprint & Trigger Attrition Funnel
- **Pre-registered contiguous footprint:** `77` exact non-overlapping spherical rectangles (`RA [140, 250) deg x Dec [35, 70) deg`), exact solid angle **`Omega = 2307.4603 deg^2`** (`0.702893 sr`, `5.593%` of the full sky), minimum Galactic latitude **`min |b| = 36.42 deg`**.
- **Raw CatWISE2020 red high-PM rows (`77/77` tiles complete):** **139** -> `PM_SNR_1D >= 5.0`: **138** -> `15"` track-split deduplicated: **137** (`1` merged).
- **3-survey optical-darkness rejections:** **62** (`6` Gaia DR4 `3"`, `59` Pan-STARRS1 DR2 CSV `2.5"`, `26` Legacy DR10 FITS `1.44"`).
- **Optically-dark high-PM triggers vetted:** **75** (`23` known cold brown dwarfs + `52` refuted fake-PMs/AGNs/artifacts/blends/Euclid host) -> **surviving unexplained `200-450 K` complete thermal point sources:** **`0` (`k_obs = 0`)**.

### 30-Cell Completeness-Weighted Galactic Disk Volume & 95% CL Upper Limits (`50,000` importance-sampled MC draws/cell, `h_z = 300 pc`, `S_opt = 70.50%`, conservative ceiling rounding)
| T (K) | L_bol (L_sun) | Host class | d_min_sat (pc) | d_med (pc) | V_eff (pc^3) | n_95% (per 10^6 pc^3, ceil) | N_eff (all stars) | f_95% all stars (ceil) | f_95% host class (ceil) |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 200 | 0.01 | M-dwarf (0.01-0.1 Lsun) | 1.5 | 57.1 | 48,701.8 | < 61.52 | 4,139.7 | < 0.073% | < 0.097% |
| 200 | 0.03 | M-dwarf (0.01-0.1 Lsun) | 2.6 | 91.2 | 157,397.0 | < 19.04 | 13,378.7 | < 0.023% | < 0.030% |
| 200 | 0.10 | M-dwarf (0.01-0.1 Lsun) | 4.7 | 127.6 | 311,274.8 | < 9.63 | 26,458.4 | < 0.012% | < 0.016% |
| 200 | 0.30 | FGK (0.3-1.0 Lsun) | 8.2 | 130.6 | 331,145.8 | < 9.05 | 28,147.4 | < 0.011% | < 0.061% |
| 200 | 1.00 | FGK (0.3-1.0 Lsun) | 15.0 | 129.4 | 319,736.6 | < 9.37 | 27,177.6 | < 0.012% | < 0.063% |
| 250 | 0.01 | M-dwarf (0.01-0.1 Lsun) | 4.6 | 126.1 | 308,225.0 | < 9.72 | 26,199.1 | < 0.012% | < 0.016% |
| 250 | 0.03 | M-dwarf (0.01-0.1 Lsun) | 7.9 | 132.0 | 335,387.0 | < 8.94 | 28,507.9 | < 0.011% | < 0.014% |
| 250 | 0.10 | M-dwarf (0.01-0.1 Lsun) | 14.5 | 128.1 | 317,760.8 | < 9.43 | 27,009.7 | < 0.012% | < 0.015% |
| 250 | 0.30 | FGK (0.3-1.0 Lsun) | 25.1 | 129.0 | 313,897.9 | < 9.55 | 26,681.3 | < 0.012% | < 0.064% |
| 250 | 1.00 | FGK (0.3-1.0 Lsun) | 45.8 | 131.6 | 302,210.7 | < 9.92 | 25,687.9 | < 0.012% | < 0.067% |
| 300 | 0.01 | M-dwarf (0.01-0.1 Lsun) | 9.0 | 130.6 | 322,077.0 | < 9.31 | 27,376.5 | < 0.011% | < 0.015% |
| 300 | 0.03 | M-dwarf (0.01-0.1 Lsun) | 15.6 | 129.2 | 320,618.9 | < 9.35 | 27,252.6 | < 0.011% | < 0.015% |
| 300 | 0.10 | M-dwarf (0.01-0.1 Lsun) | 28.5 | 129.9 | 309,255.3 | < 9.69 | 26,286.7 | < 0.012% | < 0.016% |
| 300 | 0.30 | FGK (0.3-1.0 Lsun) | 49.4 | 134.2 | 305,525.7 | < 9.81 | 25,969.7 | < 0.012% | < 0.066% |
| 300 | 1.00 | FGK (0.3-1.0 Lsun) | 90.2 | 147.6 | 241,399.1 | < 12.41 | 20,518.9 | < 0.015% | < 0.083% |
| 350 | 0.01 | M-dwarf (0.01-0.1 Lsun) | 13.9 | 129.1 | 316,682.4 | < 9.46 | 26,918.0 | < 0.012% | < 0.015% |
| 350 | 0.03 | M-dwarf (0.01-0.1 Lsun) | 24.2 | 129.0 | 322,988.0 | < 9.28 | 27,454.0 | < 0.011% | < 0.015% |
| 350 | 0.10 | M-dwarf (0.01-0.1 Lsun) | 44.1 | 129.7 | 305,262.5 | < 9.82 | 25,947.3 | < 0.012% | < 0.016% |
| 350 | 0.30 | FGK (0.3-1.0 Lsun) | 76.4 | 141.1 | 267,997.2 | < 11.18 | 22,779.8 | < 0.014% | < 0.075% |
| 350 | 1.00 | FGK (0.3-1.0 Lsun) | 139.4 | 177.7 | 135,916.0 | < 22.05 | 11,552.9 | < 0.026% | < 0.147% |
| 400 | 0.01 | M-dwarf (0.01-0.1 Lsun) | 18.7 | 130.3 | 322,318.7 | < 9.30 | 27,397.1 | < 0.011% | < 0.015% |
| 400 | 0.03 | M-dwarf (0.01-0.1 Lsun) | 32.3 | 130.0 | 322,653.1 | < 9.29 | 27,425.5 | < 0.011% | < 0.015% |
| 400 | 0.10 | M-dwarf (0.01-0.1 Lsun) | 59.0 | 136.0 | 290,488.2 | < 10.32 | 24,691.5 | < 0.013% | < 0.017% |
| 400 | 0.30 | FGK (0.3-1.0 Lsun) | 102.2 | 155.5 | 209,864.5 | < 14.28 | 17,838.5 | < 0.017% | < 0.096% |
| 400 | 1.00 | FGK (0.3-1.0 Lsun) | 186.6 | 215.3 | 56,581.1 | < 52.95 | 4,809.4 | < 0.063% | < 0.353% |
| 450 | 0.01 | M-dwarf (0.01-0.1 Lsun) | 22.8 | 129.1 | 313,509.9 | < 9.56 | 26,648.3 | < 0.012% | < 0.015% |
| 450 | 0.03 | M-dwarf (0.01-0.1 Lsun) | 39.4 | 129.8 | 310,042.9 | < 9.67 | 26,353.6 | < 0.012% | < 0.016% |
| 450 | 0.10 | M-dwarf (0.01-0.1 Lsun) | 72.0 | 141.2 | 272,655.0 | < 10.99 | 23,175.7 | < 0.013% | < 0.018% |
| 450 | 0.30 | FGK (0.3-1.0 Lsun) | 124.7 | 167.6 | 167,753.9 | < 17.86 | 14,259.1 | < 0.022% | < 0.120% |
| 450 | 1.00 | FGK (0.3-1.0 Lsun) | 227.6 | 251.4 | 19,821.7 | < 151.14 | 1,684.8 | < 0.178% | < 1.008% |

## Inferred

- **First Galactic proper-motion-anchored bounds on optically-dark `200-450 K` thermal point sources:** Anchoring Galactic proximity directly via CatWISE2020 + 10.5-yr NEOWISE-R proper motion (`PM >= 80 mas/yr`, `>= 5 sigma`) eliminates the extragalactic Hot DOG / dust-obscured AGN background that dominates static AllWISE high-latitude sweeps, while `SPHEREx DR1` (`F(4.8 um)/F(4.2 um)`) and `AllWISE` (`W2 - W3`) cleanly separate natural cold T/Y brown dwarfs from single-temperature `200-450 K` blackbodies.
- **Headline `95% CL` local Galactic space-density & per-star occurrence limits (conservatively ceiling-rounded from exact values in `measurements.csv`):**
  - **`T = 300 K`, `L_bol = 1.00 L_sun` (solar-luminosity room-temperature complete sphere):** `V_eff = 241,399.1 pc^3` (`d_min_sat = 90.2 pc`, `d_med = 147.6 pc`), **`n_95% < 12.41` per `10^6 pc^3`** (exact `12.4099`), **`f_95%(all stars) < 0.015%`** (`N_eff = 20,518.9`), **`f_95%(FGK) < 0.083%`** (`N_eff = 3,621.0`).
  - **`T = 300 K`, `L_bol = 0.01 L_sun` (M-dwarf-luminosity room-temperature sphere):** `V_eff = 322,077.0 pc^3` (`d_min_sat = 9.0 pc`, `d_med = 130.6 pc`), **`n_95% < 9.31` per `10^6 pc^3`** (exact `9.3013`), **`f_95%(all stars) < 0.011%`** (`N_eff = 27,376.5`), **`f_95%(M-dwarfs) < 0.015%`** (`N_eff = 20,612.9`).
  - **Cooler solar-luminosity complete spheres:** At `T = 250 K, 1.0 L_sun`: `V_eff = 302,210.7 pc^3`, **`f_95%(FGK) < 0.067%`** (`n_95% < 9.92` per `10^6 pc^3`); at `T = 200 K, 1.0 L_sun`: `V_eff = 319,736.6 pc^3`, **`f_95%(FGK) < 0.063%`** (`n_95% < 9.37` per `10^6 pc^3`).
  - **Warm luminous saturation boundary:** For `T = 400-450 K, L_bol = 1.0 L_sun`, WISE `W2 < 6.8` bright saturation pushes `d_min_sat` out to `186.6-227.6 pc`, narrowing the high-PM kinematic volume to `V_eff = 56,581.1` / `19,821.7 pc^3` (`f_95%(FGK) < 0.353%` / `< 1.008%`).
- **Explicit model assumptions:** Single-temperature isotropic blackbody emission `B_nu(lambda, T)` with Jarrett et al. (2011) Vega zero points (`W1 = 309.540 Jy`, `W2 = 171.787 Jy`, `W3 = 31.674 Jy`, `W4 = 8.363 Jy`), exponential Galactic thin-disk scale height `h_z = 300 pc`, Schoenrich et al. (2010) solar motion `(11.1, 12.24, 7.25) km/s`, thin-disk dispersion `(35, 25, 20) km/s` with `15 km/s` asymmetric drift, local stellar midplane densities `n_all = 0.085 pc^-3`, `n_FGK = 0.015 pc^-3`, and `n_M = 0.064 pc^-3` (Reyle et al. 2021 / Kirkpatrick et al. 2024), empirical CatWISE2020 `sigma_pm(W2)` noise, empirical `S_opt = 70.50%`, and logistic `NEOWISE-R` faint single-epoch roll-off (`W2_50 = 15.25`).

## Confidence

- **Statistical upper-limit validity — HIGH (computed):** Every `V_eff`, `n_95%`, and `f_95%` value is computed via `50,000` `d`-uniform importance-sampled Galactic disk Monte Carlo draws per cell (`< 0.3%` MC variance), calibrated directly to the real `2,732`-source footprint CatWISE2020 PM noise law and empirical `N = 200` random-sky optical-darkness survival (`S_opt = 70.50%`), and backed by `4/4` blind Y-dwarf optical-dark recoveries, `23` in-footprint known cold brown dwarf recoveries, `1/1` Hot DOG negative-control double kill, `0/73` static red field zero-PM null, and `0/36` live Gate-6 offset-sky null.
- **Honest accounting of `S_opt = 70.50%` (computed & verified):** Because our conservative `Pan-STARRS1 DR2` `2.5"` optical-darkness cut vetoes any `g/r/i <= 23.0` row including single-exposure (`nDetections = 1`) detections (`55/197 = 27.9%` random-sky hit rate vs `1.5%` Gaia DR4 and `0.5%` extra Legacy DR10 FITS), `29.5%` of random sky lines of sight are falsely vetoed. Measuring `S_opt = 70.50%` empirically using the identical code on `N = 200` footprint points and multiplying it directly into `V_eff` prevents any overstatement of survey sensitivity (using the conservative 95% Clopper-Pearson lower bound `S_opt = 64.74%` would relax all limits by only `8.9%`).
- **Scope caveat (judgment call):** Very low transverse-velocity objects (`v_perp < 20 km/s` beyond `~50 pc`), ultra-cold `T < 180 K` sources (dropping out of CatWISE `W2` at `d > 20-40 pc`), or bright saturated `W2 < 6.8` nearby (`d < 90 pc` for `300 K, 1 L_sun`; `d < 228 pc` for `450 K, 1 L_sun`) complete spheres fall outside the unsaturated `PM >= 80 mas/yr` selection window and are explicitly excluded by `d_min_sat` and the kinematic completeness integral.

## Left out

- **Low-latitude & outside-footprint sky:** Galactic plane (`|b| <= 20 deg`; actual footprint maintains `|b| >= 36.42 deg`) and regions outside the exact `77`-tile `RA [140, 250) x Dec [35, 70)` Northern Galactic Cap patch (`2,307.46 deg^2`, `5.59%` of sky).
- **Bright saturated & slow-moving sources:** Sources with `w2sat >= 0.15` (`W2 < 6.8`, accounted for via `d_min_sat` in `V_eff`), `W2 > 15.8` or `w2snr < 10`, `PM < 80 mas/yr` or `PM_SNR < 5.0`, `ab_flags != '00'`, `rchi2_pm > 5.0`, or non-clean AllWISE `cc_flags` (when an AllWISE match exists within `2.75"`).
- **Phase-0 T9 spectral standard (`UGPS J072227.51-054031.2`):** Located at `b = +4.3 deg` (`d = 4.1 pc`), this bright T9 dwarf passed CatWISE2020 blind recovery, `10.5-yr NEOWISE-R` (`delta_chi2 = +56,264`), and `SPHEREx DR1` (`D6/D5 = 0.747`), while triggering Pan-STARRS1 `i`-band / low-latitude plane crowding; it is reported transparently as a bright spectral-discriminator control alongside our `4/4` high-latitude/optically-dark Y-dwarf end-to-end controls.
- **All `75` vetted triggers:** Every single one of the `75` optically-dark red high-PM triggers (all `23` recovered known cold brown dwarfs and all `52` refuted artifacts, radio/X-ray AGNs, static NEOWISE/unWISE fake PMs, bright-star halos, galaxy blends, and the Euclid DR1 optical host) is itemized transparently in the attached `kill_ledger.csv` and logged in the workspace rejected ledger.

## Open questions

- **Scaling to the full extragalactic CatWISE2020 × NEOWISE-R × SPHEREx DR1 sky (`~27,000 deg^2`, `|b| > 20 deg`):** Expanding this pre-registered proper-motion framework from `2,307.46 deg^2` (`5.59%` of sky) to the full high-latitude sky — paired with a `PS1 nDetections >= 2` optical-darkness refinement recovering the `27.9%` single-epoch crowding loss — will tighten local Galactic space-density upper limits on optically-dark `200-450 K` complete thermal spheres (testing the classic 1960 Freeman Dyson `>99%`-occluded waste-heat hypothesis without extragalactic Hot DOG contamination) by an additional factor of `~15x` (pushing `f_95%(FGK)` below `0.006%` at `300 K`).
- **Bridging bright saturated nearby sources (`W2 < 6.8`) & sub-`200 K` cold regimes:** Combining all-sky `IRAS`/`AKARI`/`AllWISE W3-W4` multi-epoch astrometry (unsaturated for bright `W2 < 6.8` objects inside `90-228 pc`) with deeper `NEO Surveyor` (`4-10 um`) proper-motion baselines will close both the bright nearby saturation inner hole (`d < d_min_sat`) and the `T = 100-200 K` ultra-cold substellar/thermal regime.

## Reproduce

Run the deterministic zero-network verification script directly on the bundled pre-registered protocol and frozen tables (`protocol.json`, `summary_metrics.json`, `measurements.csv`, `kill_ledger.csv`):

```bash
python3 findings/code/orthogon-ch1b-catwise-dark-hpm-limits/reproduce.py
```

**Raw archival rebuild:** Query NASA/IPAC IRSA Gator (`https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query`, `catalog=catwise_2020`, `spatial=Polygon`) across the `77` contiguous `10 x 5 deg` exact RA/Dec tiles spanning `RA [140, 250) deg x Dec [35, 70) deg` with `w2mpro <= 15.8`, `w2snr >= 10`, `w2sat < 0.15`, `(w1mpro IS NULL OR w1mpro - w2mpro >= 1.5)`, `ab_flags = '00'`, `(cc_flags IS NULL OR cc_flags = '0000')`, `rchi2_pm <= 5.0`, `PM >= 80 mas/yr`, `PM_SNR_2D >= 5.0`, and `PM_SNR_1D >= 5.0`; deduplicate track splits within `15"`; filter optical darkness via ESA Gaia DR4 TAP (`3.0"`), MAST Pan-STARRS1 DR2 CSV (`2.5"`, `g/r/i <= 23.0`), and Legacy DR10 calibrated FITS cutouts (`g/r <= 23.0`, `SNR >= 5`); vet every surviving trigger via IRSA Gator `neowiser_p1bs_psd` (`10.5-yr` linear PM), `allwise_p3as_psd` (`W1-W4` Jarrett+2011 Vega-to-Jy SED), calibrated `unWISE neo7` FITS/images, ESA `Euclid DR1 Wide` MER, Harvard CfA SIMBAD & VizieR (6 radio/X-ray AGN catalogs + Kirkpatrick+2021/2024 + Meisner+2020), and NASA `SPHEREx DR1` Level-2 `0.75-5.0 um` cutouts.

## Corrections

- 2026-12-13: Initial pre-registered Channel 1b null-result census packaged from frozen `protocol.json` (`SHA-256: 8728b0908f74`) with 100%-resolved `75/75` kill ledger, empirical `S_opt = 70.50%`, `d`-uniform importance-sampled 30-cell Galactic disk volume limits (`< 0.3%` MC variance), conservative ceiling rounding, and structured YAML `credit:`/`data:`.
- 2026-12-13 (v1.1 post-audit): Re-vetted `J114142.55+592837.2` (`KNOWN_SUBSTELLAR_BD`, tight `2.5"` NEOWISE-R `11` visits `dchi2 = +77.4`, `arXiv:2611.37777` + `AllWISE W2 - W3 = 2.489`) and `J110640.95+690220.6` (tight `2.5"` NEOWISE-R `21` visits, `SPHEREx DR1` `D6/D5 = 0.611 +/- 0.188`, `J/H SNR = 4.36`, `Legacy DR10 z = 21.093`; later matched to Gagné et al. 2026 in `v1.3` below; `k_obs = 0` for `200-450 K` spheres unchanged); re-queried all `HTTP_429` `unWISE neo7` FITS cleanly (reclassifying `J142908.07+434524.5` to `FAKE_CATWISE_PM_STATIC_IN_UNWISE` and removing broken `unwise_neo1` `u1_pk=0.0` strings); refreshed `phase0_controls.json` optical provenance with verified `PS1 DR2 CSV + Legacy DR10 FITS` (`0` errors); deduplicated `all_reasons` across all `75` rows and updated Panels B/C.
- 2026-12-13 (v1.2 schema alignment): Aligned multi-tile null-result frontmatter with Channels 1-4 (`coords`-free header, removed single-object cutout scale boilerplate, added `batch_count: 75` matching the 75 vetted triggers, cleaned `identifiers` to `Project ORTHOGON Ch1b` / `ORTHOGON-CH1B-CATWISE-2307DEG2`), bundled the untouched pre-registered `protocol.json` (`frozen_utc = 2026-12-13T06:21:09Z`, `SHA-256 = 8728b0908f74...`), and upgraded offline `reproduce.py` to self-verify `protocol.json` SHA-256; all scientific limits, 30-cell table, `kill_ledger.csv`, and diagnostic plate are unchanged.
- 2026-12-13 (v1.3 literature relabel): Relabeled `CWISE J110640.95+690220.6` from uncatalogued to `KNOWN_SUBSTELLAR_BD` after independent machine-readable table verification matched it to Gagné et al. (2026), ApJ, 1009, 15 (`DOI: 10.3847/1538-4357/ae8aed`, `arXiv:2604.22012`, Table 4 MRT line 6819, `SpType = T6.5`); updated counts to `23` known cold brown dwarfs + `52` refuted (`0` uncatalogued, `75/75` vetted) and regenerated Panels B/C of `ch1b_dark_hpm_plate.webp`. All 30 completeness-weighted upper limits, `k_obs = 0` for `200-450 K` complete spheres, and frozen `protocol.json` (`SHA-256 = 8728b0908f74...`) are unchanged.
