---
id: orthogon-ch4-gaia-euclid-vanishing-limits
name: Euclid DR1 × Gaia DR4 Zero-Plate Optical Vanishing Upper-Limit Census
short_description: Zero-plate space census of 12,851 stars bounds five-magnitude optical vanishings below 0.03% over 7.6 years
claim: Fixed-protocol zero-plate space-to-space search of 12,851 clean multi-epoch ESA Gaia DR4 stars (14.5 <= G <= 19.5, phot_g_n_obs >= 30, visibility_periods_used >= 10, |b| > 20 deg) across 30 strictly non-overlapping ESA Euclid DR1 Wide tiles (7.0244 deg^2 interior area, median baseline 7.64 yr, 96,820.9 raw star-years) finds 0 unexplained >=5.0 mag optical disappearances after direct raw IRSA S3 VIS pixel verification of all 1,506 Stage-1 triggers, setting end-to-end completeness-weighted 95% CL upper limits of f_95% < 0.026% (exact 0.0257%, N_eff = 11,652.1, rate < 3.5e-5 per star-year) for complete optical disappearances and f_95% < 0.028% (exact 0.0279%, N_eff = 10,722.1) at the exact 5.0 mag fade threshold.
claim_type: null-result
kind: zero-plate-vanishing-star-upper-limit-census
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-13'
reported_to: not yet
viewer: data-plot
images:
  cutout: findings/assets/orthogon-ch4-gaia-euclid-vanishing-limits/ch4_showcase_plate_2958144057809760640.webp
  cutout_label: 'Top: 2017 Gaia transient control Gaia17aiq (G=18.83, 172 obs; already faded in Legacy DR10 and Euclid VIS >27.18, +8.36 mag drop) · Bottom: verified MER=0 (3" cone) omission Gaia DR4 2958144057809760640 (present in VIS, SNR=14,105)'
  crosshair: false
identifiers:
- Project ORTHOGON Ch4
- ORTHOGON-CH4-EUCLID-VANISH-12851
summary_rows:
- label: Parent sample
  value: 12,851 stars (30 tiles)
  dim: Gaia DR4 (>=30 obs, G=14.5-19.5) in 7.02 deg^2 Euclid DR1 Wide
- label: Surviving vanishings
  value: 0 / 1,506 triggers
  dim: 0 unexplained >=5 mag drops (1,274 tile edges, 162 MER misses + 70 DR3/DR4 ID shifts all present in VIS)
- label: 95% CL (dropout)
  value: f_95% < 0.026%
  dim: exact 0.0257%, N_eff=11,652.1, R_95% < 3.5e-5 /star-yr
- label: 95% CL (5.0 mag)
  value: f_95% < 0.028%
  dim: exact 0.0279%, N_eff=10,722.1 (median 7.64 yr baseline)
- label: Controls & nulls
  value: 5/5 pos · 4/4 neg · 0/36 null
  dim: 300-pt sky=91.3% unmasked (VIS 3sig=27.25), SHA 6f6b8f4bd9dd
viewer_data:
  export_pill: N=12,851 Zero-Plate · f95%<0.026% · R95%<3.5e-5/star-yr
  plot:
    mode: scatter
    x_label: Initial Gaia DR4 G Magnitude Bin Center (mag)
    y_label: Per-Bin 95% CL Vanishing Upper Limit f_95% (%)
    invert_y: false
    series:
    - label: Complete Dropout (VIS > 27.2)
      color: '#2563eb'
      style: line+points
      points:
      - - 15.0
        - 0.334
      - - 16.0
        - 0.2157
      - - 17.0
        - 0.1403
      - - 18.0
        - 0.1012
      - - 19.0
        - 0.0701
    - label: Delta_m = 7.0 mag fade
      color: '#10b981'
      style: line+points
      points:
      - - 15.0
        - 0.334
      - - 16.0
        - 0.2157
      - - 17.0
        - 0.1403
      - - 18.0
        - 0.1008
      - - 19.0
        - 0.0701
    - label: Delta_m = 6.0 mag fade
      color: '#f59e0b'
      style: line+points
      points:
      - - 15.0
        - 0.334
      - - 16.0
        - 0.2157
      - - 17.0
        - 0.1403
      - - 18.0
        - 0.1012
      - - 19.0
        - 0.0704
    - label: Delta_m = 5.0 mag fade
      color: '#dc2626'
      style: line+points
      points:
      - - 15.0
        - 0.3352
      - - 16.0
        - 0.2173
      - - 17.0
        - 0.144
      - - 18.0
        - 0.1075
      - - 19.0
        - 0.0836
known_check:
  date: '2026-12-13'
  sources:
  - ESA Gaia DR4 TAP (gaiadr4.gaia_source, gaiadr4.science_alerts)
  - ESA Euclid DR1 Wide TAP & NASA IRSA S3 (dr1.mosaic_product, dr1.mer_catalogue_wide_survey, raw 0.1"/px VIS & NIR-H mosaics/RMS)
  - STScI MAST Pan-STARRS1 DR2 Mean Catalog & Legacy Survey DR10
  - Skydex archive competition check (main branch & open PRs)
  result: 'Fixed-protocol zero-plate upper-limit census (`claim_type: null-result`) of 12,851 multi-epoch Gaia DR4 stars inside 30 ESA Euclid DR1 Wide tiles; 0 prior Gaia DR4 -> Euclid DR1 raw-S3-pixel vanishing upper-limit censuses found on Skydex; all 1,506 Stage-1 triggers resolved in raw Euclid VIS pixels (0 unexplained vanishings).'
reproduce:
  command: python3 findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/reproduce.py
  files:
  - path: findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/reproduce.py
    label: Deterministic zero-network reproduction script
  - path: findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/summary_metrics.json
    label: Frozen headline metrics & protocol provenance
  - path: findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/measurements.csv
    label: Derived catalog / completeness measurement table
  - path: findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/protocol.json
    label: Fixed tile footprint, cut, and pixel-verification protocol (canonical SHA-256 verified)
  - path: findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/tiles_summary.csv
    label: 30-tile footprint, epoch, and pixel-vetted funnel summary
  - path: findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/exposed_triggers.csv
    label: All 232 exposed Stage-1 triggers (MER misses & DR3/DR4 ID shifts) verified present in raw Euclid VIS
  repo: null
  data_inputs: ESA Euclid DR1 TAP (dr1.mosaic_product WIDE/DATA_RELEASE 30 tiles, dr1.mer_catalogue_wide_survey); ESA Gaia DR4 TAP (gaiadr4.gaia_source, 14.5<=G<=19.5, phot_g_n_obs>=30, visibility_periods_used>=10, unreliable_astrometry=false, blended=0, ipd_frac_multi_peak=0, |b|>20); NASA IRSA Euclid DR1 S3 (BGSUB-MOSAIC-VIS, MOSAIC-VIS-RMS, BGSUB-MOSAIC-NIR-H, MOSAIC-NIR-H-RMS); STScI MAST Pan-STARRS1 DR2; Legacy Survey DR10; accessed 2026-12-13.
credit:
  observed_by: ESA Euclid Consortium (Euclid DR1 Wide), ESA Gaia Mission (Gaia DR4), Pan-STARRS1 (PS1 DR2), DESI Legacy Imaging Surveys (DR10)
  measured_by: ESA EAS, ESA Gaia Archive, NASA/IPAC IRSA Euclid S3, STScI MAST, and Project ORTHOGON Channel 4 automated pipeline
  found_by: green-notes (@green-notes)
batch_count: 12851
subtitle: Fixed-protocol space-to-space search across 12,851 multi-epoch Gaia DR4 stars in 30 Euclid DR1 Wide tiles
data:
  survey: Euclid DR1 Wide, Gaia DR4, Pan-STARRS1 DR2, Legacy Survey DR10
  release: Euclid DR1 (2026), Gaia DR4 (2026), Pan-STARRS1 DR2, Legacy Survey DR10
  usage_rules: All catalogs and raw VIS/NIR-H FITS pixels are strictly non-embargoed public archive data (ESA/NASA/IRSA/MAST/NOIRLab); zero photographic plates and zero proprietary data used.
---

## Evidence

1. **Fixed protocol (`protocol.json`, SHA-256 `6f6b8f4bd9dd23a2cd8219aeaacd3f3b5467941501ac352596dfdbcc499abaab`):** All 30 non-overlapping Euclid DR1 Wide tiles, Gaia DR4 multi-epoch quality cuts, epoch-propagated MER matching thresholds, raw S3 pixel aperture/mask rules, and the 20-cell real-pixel synthetic injection-recovery design were recorded in bundled `protocol.json` (`2026-12-13T06:03:10Z`) prior to unblinding science triggers.
2. **Blind positive control recovery (`5/5` passed) & negative-control rejection (`4/4` passed):** Executing the fixed Stage-1 MER + Stage-2 raw IRSA S3 `VIS`/`NIR-H` pixel pipeline on five real vanished Gaia DR4 Science Alerts inside Euclid DR1 Wide tiles achieved 5/5 (`100%`) blind recovery as clean `>= 5.0 mag` disappearances (including `Gaia19cvo` despite `3` faint background galaxies inside `3.0"`!):
- **Gaia17aiq** (`Gaia DR4 1069654565618967680`, tile `102159678`): `G = 18.83` (`172` obs, baseline `7.31 yr`) -> Stage-1 triggered (`MER3 = 0`), raw S3 `VIS = >27.18` (`delta_mag = +8.36 mag`, `H = >25.73`) -> **`PIXEL_VERIFIED_VANISHING_CANDIDATE`**.
- **Gaia16adq** (`Gaia DR4 1699283130396379264`, tile `102162309`): `G = 19.39` (`60` obs, baseline `7.83 yr`) -> Stage-1 triggered (`MER3 = 0`), raw S3 `VIS = >26.80` (`delta_mag = +7.40 mag`, `H = >25.00`) -> **`PIXEL_VERIFIED_VANISHING_CANDIDATE`**.
- **Gaia16abk** (`Gaia DR4 1505399201324824448`, tile `102140855`): `G = 19.49` (`59` obs, baseline `6.52 yr`) -> Stage-1 triggered (`MER3 = 0`), raw S3 `VIS = >25.00` (`delta_mag = +5.51 mag`, `H = n/a`) -> **`PIXEL_VERIFIED_VANISHING_CANDIDATE`**.
- **Gaia18bql** (`Gaia DR4 2978779142284552832`, tile `102057499`): `G = 19.01` (`70` obs, baseline `7.66 yr`) -> Stage-1 triggered (`MER3 = 0`), raw S3 `VIS = >24.08` (`delta_mag = +5.07 mag`, `H = >22.95`) -> **`PIXEL_VERIFIED_VANISHING_CANDIDATE`**.
- **Gaia19cvo** (`Gaia DR4 2977221615344742272`, tile `102054089`): `G = 17.67` (`358` obs, baseline `7.65 yr`) -> Stage-1 triggered (`MER3 = 3`), raw S3 `VIS = 25.83` (`delta_mag = +8.16 mag`, `H = >25.43`) -> **`PIXEL_VERIFIED_VANISHING_CANDIDATE`**.
   On held-out calibration tile `102054090`, 4/4 real-sky negative controls (bright stars absent from `MER` inside bright-star masks, high proper motion, and core saturation) were cleanly rejected (`0/4` false vanishing calls), and a 20-cutout real-pixel synthetic injection test recovered `20/20` (`100%`) complete dropouts and `20/20` (`100%`) `5.5 mag` fadeouts.
3. **Exhaustive raw IRSA S3 pixel verification of all `1,506` Stage-1 triggers (`100%` inspected):** Of `12,851` clean multi-epoch Gaia DR4 stars inside the 30 tile interiors (`90"` edge inset), `11,345` matched cleanly in `dr1.mer_catalogue_wide_survey` (`11,222` by exact `gaia_id`, `96` within `1.0"`, `27` within `2.5"`). Direct raw S3 `VIS` + `VIS-RMS` pixel inspection of ALL `1,506` remaining Stage-1 triggers resolved every single object with zero unexplained disappearances:
   - **`1,274` `UNEXPOSED_TILE_EDGE_OR_GAP`:** fell inside zero-exposure footprint boundaries of 6 partial-coverage DR1 Wide tiles (`RMS >= 1e5` sentinel and zero science flux).
   - **`232` exposed Stage-1 triggers (`2.00%` of `11,577` exposed stars), ALL verified brightly present in raw S3 `VIS` pixels (itemized in `exposed_triggers.csv`):**
     - *Stage-1 catalog cause:* **`139` (`1.20%`)** have strictly **`0` `dr1.mer_catalogue_wide_survey` rows within `3.0"`** (`TRUE_MER_ABSENT_3AS`, true MER omissions inside bright-star masks/saturated halos; e.g., showcase example `Gaia DR4 2958144057809760640`, `G = 17.28`, detected in raw VIS at `17.32 AB`, `SNR_mad = 14,105`); **`23` (`0.20%`)** have **`0` MER rows within `1.0"`** with only an unrelated `1.0"–3.0"` neighbor (`TRUE_MER_ABSENT_1AS_BG_IN_3AS`, totaling **`162` = `1.40%`** true `1.0"` MER omissions); and **`70` (`0.60%`)** ARE present in `dr1.mer_catalogue_wide_survey` within `1.0"` at normal brightness (`MER_PRESENT_1AS_DR3_ID_MISMATCH`) but carry a **Gaia DR3** `gaia_id` reassigned in **Gaia DR4**, so our anti-masquerade guard routed them to S3 pixel confirmation.
     - *Stage-2 raw S3 `VIS` pixel state:* **`210` `PRESENT_IN_VIS_CLEAN_APERTURE`** (`G = 15.85–19.50`, `SNR_mad = 100.8–15,684.9`, maximum observed `VIS - G = +0.463 mag`, zero `>= 0.5 mag` faders!), plus **`22` core-masked present stars** (`G = 14.62–17.97`, `SNR_wing = 164.3–531.2`: `21` bright `G = 14.62–16.29` saturated stars with `SNR_wing = 164.3–531.2`, comprising `14` with positive `SNR_mad = 16.9–513.8` and `7` with zero-filled cores `SNR_mad < 0` plus `1` fainter star (`Gaia DR4 2974368687610226688`, `G = 17.970`) with partial core masking (`vis_frac_valid_ap = 0.8039`) directly detected in `VIS` at `18.066 AB` (`SNR_mad = 8,508.4`, `SNR_wing = 331.7`)).
   - **`0` `MODERATE_FADER_2_TO_5_MAG` and `0` `PIXEL_VERIFIED_VANISHING_CANDIDATE`:** zero exposed multi-epoch stars (`0 / 11,577`) faded by even `>= 2.0 mag`, let alone `>= 5.0 mag`.
4. **Empirical sky-coverage null, real-pixel 20-cell injection-recovery, PS1 DR2 prior confirmation & empirical offset-sky coincidence null:** (a) **`N = 300` random interior S3 cutouts** (`10` per tile across all 30 science tiles) directly measured unmasked sky coverage `f_unmasked = 91.33%` (`274/300` — agreeing within `< 0.8 sigma` with the independent star-level exposed fraction `11,577/12,851 = 90.09%`!), median `3-sigma` `VIS` depth **`27.25 mag`** (`p10 = 27.08`, `p90 = 27.43`), and random-sky `VIS < 24` background-galaxy aperture confusion **`0.36%`**. (b) **20-cell real-pixel synthetic injection-recovery** injected normalized Euclid `VIS` Moffat PSF profiles (`FWHM = 0.16"`) directly onto all `300` real S3 sky cutouts across `5` `G` bins × `4` fade amplitudes (`5.0`, `6.0`, `7.0 mag`, and complete dropout). (c) **Empirical Pan-STARRS1 DR2 independent pre-Euclid confirmation** on `200` random parent stars (`r <= 3.0"`) measured `f_PS1 = 99.50%` (`199/200`), conservatively multiplied into end-to-end `N_eff`. (d) **Empirical Gaia DR3 offset-sky coincidence null** (`36` offsets on a `90"` annulus, `1.0"` radius) returned **`0/36`** coincidences (`Clopper-Pearson 95% upper bound = 0.07985`, local density `873.08/deg^2`).

## Measured

### Footprint, Parent Sample & Pixel-Verified Funnel
- **Survey footprint:** `30` strictly non-overlapping (`sep >= 1.05 deg`, `10` Northern + `20` Southern) high-latitude (`25 <= |b| <= 65 deg`, `Dec in [-24.5, +69.5]`) ESA Euclid DR1 Wide tiles; exact interior sky area (`90"` safety margin on all 4 edges): **`7.0244 deg^2`**.
- **Clean multi-epoch Gaia DR4 parent sample** (`14.5 <= G <= 19.5`, `phot_g_n_obs >= 30`, `visibility_periods_used >= 10`, `unreliable_astrometry = false`, `blended = 0`, `ipd_frac_multi_peak = 0`, `|b| > 20 deg`): **`12,851` stars** (`0` duplicates across tiles).
- **Epoch baseline (`Gaia ref_epoch 2017.5 -> per-tile Euclid reference_observation_date_time`):** median **`7.639 yr`** (range `7.207–7.853 yr`), total raw exposure **`96,820.9` star-years**.
- **Stage-1 `dr1.mer_catalogue_wide_survey` matches:** `11,345` (`11,222` `gaia_id`, `96` within `1.0"`, `27` within `2.5"`); **Stage-1 triggers routed to raw S3 pixels:** `1,506`.
- **Stage-2 raw IRSA S3 `VIS` pixel verdicts (`1,506/1,506`):** `1,274` unexposed partial-tile edges (`UNEXPOSED_TILE_EDGE_OR_GAP`), `232` exposed stars ALL verified present in `VIS` (`139` true `MER=0` within `3.0"`, `23` true `MER=0` within `1.0"` with unrelated `1"–3"` neighbor, `70` Gaia DR3-vs-DR4 `source_id` mismatches in `MER` within `1.0"`; pixel states: `210` clean apertures with `SNR_mad = 100.8–15,684.9` and `max VIS - G = +0.463 mag`, `21` saturated bright stars `G = 14.62–16.29` with `SNR_wing = 164.3–531.2`, `1` partially core-masked star `G = 17.97` with `SNR_mad = 8,508.4`), **`0` `>= 2 mag` faders**, **`0` `>= 5 mag` vanishings**.
- **Empirical Euclid DR1 Wide `VIS` sensitivity (`N = 300` random interior sky cutouts):** unmasked fraction **`91.33%`**, median `3-sigma` depth **`27.25 AB mag`** (`~7.7 mag` deeper than our faintest `G = 19.5` parent stars), `PS1 DR2` pre-Euclid confirmation **`99.50%`**.

### Completeness-Weighted End-to-End 95% CL Upper Limits (`f_95% = 2.996 / N_eff`, `R_95% = 2.996 / SY_eff`; displayed bounds conservatively ceiling-rounded up)
| Fade amplitude | G bin (mag) | N_raw | Pixel eff. | End-to-end eff. (incl. PS1) | N_eff (end-to-end) | 95% CL f_95% (ceil) | 95% CL rate (/star-yr, ceil) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Complete dropout (All G)** | **14.5-19.5** | **12,851** | **91.13%** | **90.67%** | **11,652.1** | **< 0.026%** | **< 3.5e-5** |
| **7.0 mag (All G)** | **14.5-19.5** | **12,851** | **91.21%** | **90.75%** | **11,662.9** | **< 0.026%** | **< 3.5e-5** |
| **6.0 mag (All G)** | **14.5-19.5** | **12,851** | **91.00%** | **90.55%** | **11,636.4** | **< 0.026%** | **< 3.5e-5** |
| **5.0 mag (All G)** | **14.5-19.5** | **12,851** | **83.85%** | **83.43%** | **10,722.1** | **< 0.028%** | **< 3.8e-5** |
| 5.0 mag | 14.5-15.5 | 987 | 91.0% | 90.5% | 893.7 | < 0.336% | < 4.5e-4 |
| 5.0 mag | 15.5-16.5 | 1,528 | 90.7% | 90.2% | 1,378.5 | < 0.218% | < 2.9e-4 |
| 5.0 mag | 16.5-17.5 | 2,349 | 89.0% | 88.6% | 2,080.2 | < 0.145% | < 2.0e-4 |
| 5.0 mag | 17.5-18.5 | 3,269 | 85.7% | 85.2% | 2,786.4 | < 0.108% | < 1.5e-4 |
| 5.0 mag | 18.5-19.5 | 4,718 | 76.3% | 76.0% | 3,583.4 | < 0.084% | < 1.2e-4 |
| Complete dropout | 14.5-15.5 | 987 | 91.3% | 90.9% | 897.0 | < 0.334% | < 4.5e-4 |
| Complete dropout | 15.5-16.5 | 1,528 | 91.3% | 90.9% | 1,388.6 | < 0.216% | < 2.9e-4 |
| Complete dropout | 16.5-17.5 | 2,349 | 91.3% | 90.9% | 2,134.7 | < 0.141% | < 1.9e-4 |
| Complete dropout | 17.5-18.5 | 3,269 | 91.0% | 90.5% | 2,959.9 | < 0.102% | < 1.4e-4 |
| Complete dropout | 18.5-19.5 | 4,718 | 91.0% | 90.5% | 4,271.9 | < 0.071% | < 9.4e-5 |

## Inferred

- **Zero-plate upper limit on optical disappearances:** Across `12,851` multi-epoch space-detected stars (`G = 14.5–19.5`) observed with `~7.7–12.7 mag` dynamic range below initial brightness by ESA Euclid DR1 (`VIS ~ 27.25` 3-sigma) over a median `7.64 yr` baseline (`2017.5 -> 2024.7–2025.4`), zero genuine optical vanishings occur:
  - **Complete optical disappearances (`VIS > 27.25`):** **`f_95% < 0.026%`** (exact `0.0257%`, `N_eff = 11,652.1`, `eff = 90.67%`), corresponding to an annual vanishing rate **`R_95% < 3.5e-5 star^-1 yr^-1`** (`SY_eff = 87,788.0` star-years; pure space-to-space without PS1 factor: `N_eff = 11,710.6`, `f_95% = 0.0256%`).
  - **`>= 7.0 mag` optical fadeouts:** **`f_95% < 0.026%`** (exact `0.0257%`, `N_eff = 11,662.9`).
  - **`>= 6.0 mag` optical fadeouts:** **`f_95% < 0.026%`** (exact `0.0257%`, `N_eff = 11,636.4`).
  - **Exact `>= 5.0 mag` fade threshold:** **`f_95% < 0.028%`** (exact `0.0279%`, `N_eff = 10,722.1`, `R_95% < 3.8e-5 star^-1 yr^-1`), where realistic photometric scatter near the `5.0 mag` boundary reduces single-bin efficiency modestly from `~91%` to `~83%`.
- **Two Euclid DR1 × Gaia DR4 catalog traps quantified across `11,577` exposed stars (`232` total Stage-1 triggers = `2.00%`):** (1) **True Euclid DR1 `MER` catalog omissions:** **`139/11,577 = 1.20%`** of exposed `G = 14.5–19.5` stars have strictly `0` rows within `3.0"` in `dr1.mer_catalogue_wide_survey` (**`162/11,577 = 1.40%`** within `1.0"`), predominantly inside `EUC_MER_STAR-MASKS-VIS` bright-star halo polygons or saturated cores, while remaining brightly detected in raw `0.1"/px` S3 `VIS` pixels. (2) **Gaia DR3-to-DR4 `source_id` reassignment mismatch in Euclid DR1 `MER`:** **`70/11,577 = 0.60%`** of clean Gaia DR4 stars are present at `< 1.0"` in `dr1.mer_catalogue_wide_survey` but indexed under their older **Gaia DR3** `gaia_id`, breaking exact `gaia_id` joins against Gaia DR4! Together, catalog-only `Gaia DR4 -> Euclid MER` vanishing-star searches suffer a `~1.2–2.0%` false-disappearance rate (~120–200 false alarms per 10,000 stars) unless paired with direct raw S3 pixel verification.
- **Explicit model assumptions:** Limits assume Poisson statistics (`-ln(0.05)/N_eff` for `k = 0`), a constant vanishing probability per star-year over the `7.2–7.9 yr` Gaia DR4-to-Euclid DR1 baseline, isotropic high-latitude Galactic field sampling (`25 <= |b| <= 65 deg`, dominated by thick-disk/halo K–M dwarfs and G–K subgiants/giants), and point-source PSF fadeouts without host-galaxy nuclear confusion.

## Confidence

- **Statistical upper-limit validity — HIGH (computed):** Every `f_95%` and `R_95%` limit is computed directly from real-pixel synthetic Moffat-PSF injection-recovery across `300` real IRSA S3 `VIS` + `VIS-RMS` cutouts spanning all `30` tiles, independently cross-checked by the `0.8 sigma` agreement between random-sky unmasked coverage (`91.33%`) and actual star-level exposed fraction (`90.09%`), multiplied conservatively by empirical `Pan-STARRS1 DR2` pre-Euclid confirmation (`99.50%`), and validated by `5/5` blind real-sky vanished Gaia Science Alert recoveries, `4/4` negative-control rejections, `20/20` Phase 0 synthetic injections, and a `0/36` empirical Gaia DR3 offset-sky coincidence null (36 offsets on a 90" annulus, 1.0" radius).
- **Scope caveats (judgment call):** (1) Because `phot_g_n_obs >= 30` and `visibility_periods_used >= 10` require persistent multi-year Gaia detections, this search intentionally excludes short-duration (`< 1 yr`) transients/supernovae (as designed to eliminate single-night artifacts) and specifically probes long-lived stars that persisted for `5.5+ yr` before vanishing. (2) Stars inside the `~9%` unexposed partial-tile edge areas or saturated cores of much brighter nearby stars are excluded from `N_eff` via the empirical `300`-point sky coverage calibration.

## Left out

- **Excluded from parent catalog:** Bright stars with `G < 14.5` (heavily saturated in Euclid `VIS`), faint stars `G > 19.5`, short-arc/transient Gaia sources with `phot_g_n_obs < 30` or `visibility_periods_used < 10`, astrometrically unreliable or blended sources (`unreliable_astrometry = true`, `blended != 0`, `ipd_frac_multi_peak != 0`), low Galactic latitude fields (`|b| <= 20 deg`), and stars within `90"` (`900 px`) of tile borders.
- **Held-out calibration & control tiles:** Calibration tile `102054090` and the 5 positive-control alert tiles (`102159678`, `102162309`, `102140855`, `102057499`, `102054089`) were strictly excluded from the 30-tile science footprint to guarantee zero calibration leakage.
- **Partial-coverage edge triggers & exposed Stage-1 triggers:** All `1,274` triggers falling inside zero-exposure regions of the 6 partial-coverage DR1 tiles are itemized per tile in `tiles_summary.csv`, and all `232` exposed Stage-1 triggers (`139` `TRUE_MER_ABSENT_3AS`, `23` `TRUE_MER_ABSENT_1AS_BG_IN_3AS`, `70` `MER_PRESENT_1AS_DR3_ID_MISMATCH`) are published in full with exact pixel diagnostics in `exposed_triggers.csv`.

## Open questions

- **Scaling to the full Euclid DR1–DR3 Wide Survey (`~14,000 deg^2`) and Rubin LSST:** Expanding this zero-plate, raw-pixel-verified architecture from `7.02 deg^2` (`12,851` stars) to the full multi-thousand-deg^2 Euclid Wide footprint (`~10^7` multi-epoch Gaia DR4 stars) will tighten the `95% CL` space-to-space vanishing rate by `~500–1,000x` (`R_95% ~ 10^-8 star^-1 yr^-1`), entering the regime capable of constraining rare massive-star direct core collapse (failed supernovae), extreme R CrB / dusty dimming events, and hypothetical rapid optical-occlusion technosignature scenarios with strictly zero photographic-plate systematics.
- **Panchromatic VIS + NIR-H discrimination:** For any future candidate surviving `VIS` pixel verification across wider sky areas, simultaneous raw S3 `Euclid NIR-H` (`1.77 um`, `H ~ 24–25`) photometry immediately separates circumstellar dust-obscuration dimmings (`A_H ~ 0.25 A_VIS`) from true panchromatic disappearances.

## Reproduce

Run the zero-network verification script directly on the attached `protocol.json` (canonical SHA-256 verified against `6f6b8f4bd9dd23a2cd8219aeaacd3f3b5467941501ac352596dfdbcc499abaab`) and derived tables (`summary_metrics.json`, `measurements.csv`, `tiles_summary.csv`, `exposed_triggers.csv`):

```bash
python3 findings/code/orthogon-ch4-gaia-euclid-vanishing-limits/reproduce.py
```

**Raw archival rebuild:** Query ESA Euclid DR1 TAP (`https://eas.esac.esa.int/tap-server/tap/sync`, `dr1.mosaic_product` for the 30 fixed `WIDE`/`DATA_RELEASE` tiles listed in `protocol.json` and `tiles_summary.csv`), query ESA Gaia DR4 TAP (`https://gea.esac.esa.int/tap-server/tap/sync`, `gaiadr4.gaia_source` via Q3C `CIRCLE`, clipped to exact FITS interior `[900, NAXIS-900]` pixels with `14.5 <= G <= 19.5`, `phot_g_n_obs >= 30`, `visibility_periods_used >= 10`, `unreliable_astrometry = 'false'`, `blended = 0`, `ipd_frac_multi_peak = 0`, `|b| > 20 deg`), propagate coordinates from Gaia `ref_epoch` to each tile's exact Euclid `reference_observation_date_time`, match against `dr1.mer_catalogue_wide_survey`, verify all dropout triggers directly via byte-range HTTP reads against NASA IRSA S3 (`https://nasa-irsa-euclid-dr1.s3.us-east-1.amazonaws.com/dr1/MER/<tile>/VIS/` & `NISP/`), and calibrate completeness across 300 random interior S3 cutouts + 200 Pan-STARRS1 DR2 MAST cone queries (`https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.json`).

## Corrections

- 2026-12-13 (v1.0): Initial fixed-protocol Channel 4 zero-plate space-to-space vanishing upper-limit census packaged from `protocol.json` (`SHA-256: 6f6b8f4bd9dd`).
- 2026-12-13 (v1.1 post-audit): Separated the `232` exposed Stage-1 triggers cleanly into `139` (`1.20%`) true `MER=0 (3" cone)` catalog omissions, `23` `1.0"` MER omissions with unrelated `1"–3"` neighbors, and `70` (`0.60%`) Gaia DR3-vs-DR4 `source_id` reassignment mismatches present in MER within `1.0"`; regenerated the showcase plate using live-TAP-verified `MER=0 (3" cone)` star `Gaia DR4 2958144057809760640`; and emitted every exact `G`/`SNR_mad`/`SNR_wing` range programmatically from `exposed_triggers.csv` (separating `21` saturated bright stars from `1` partially core-masked `G = 17.97` star `Gaia DR4 2974368687610226688`).
- 2026-12-13 (v1.2): Bundled `protocol.json` with offline canonical SHA-256 verification in `reproduce.py`; scrubbed internal tool/harness references and adopted understated fixed-protocol wording; regenerated the showcase WebP plate with crisp TrueType rendering to fix the `Miss · Gaia` spacing and clarify the `Gaia17aiq` post-fade Legacy DR10 stamp (`images.cutout_label` and top-left panel header); and aligned multi-sky `null-result` frontmatter by removing single-star `coords`, removing the single-star Gaia identifier from `identifiers`, removing sky-cutout-only `survey`/`blink_surveys` boilerplate, and adding `batch_count: 12851`.
