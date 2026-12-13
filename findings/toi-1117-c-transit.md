---
id: toi-1117-c-transit
name: TOI-1117 c transit confirmation
short_description: Six-sector TESS transit detection and validation of HARPS radial-velocity sub-Neptune TOI-1117 c
subtitle: 167.5 pc G5V · P = 4.57865 d · 2.65 R⊕ · 12.1σ GP · 6.6σ HARPS RV phase lock · FPP = 0.0077 (M=1) / 3.9e-4 (M=20)
claim: Public 2019 and 2026 TESS SPOC photometry of TOI-1117 (TIC 295541511) confirms transits of the radial-velocity sub-Neptune TOI-1117 c at P = 4.578651 d (Rp = 2.65 R⊕, 12.09σ exact-GP, 6.60σ HARPS RV phase lock, TRICERATOPS FPP = 0.00774 M=1 / 3.9e-4 M=20), independently validating the transit signal credited to Barbaste (2026).
claim_type: confirmation
status: candidate
kind: exoplanet-transit-confirmation
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-07'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - unwise
coords:
  ra_deg: 273.602226
  dec_deg: -66.419808
  epoch_mjd: null
identifiers:
- TOI-1117
- TOI-1117 c
- TIC 295541511
- Gaia DR3 6436995652638923392
summary_rows:
- label: period & radius
  value: P = 4.578651 d · 2.65 R⊕
  dim: Locks in phase with HARPS RV planet TOI-1117 c (6.60σ)
- label: TESS detection
  value: 12.09σ exact-GP · 6 sectors
  dim: 2026 S100–103 discovery + fit-blind 2019 S13 holdout
- label: statistical validation
  value: FPP = 0.00774 (M=1) · 3.9×10⁻⁴ (M=20)
  dim: TRICERATOPS + speckle + Gaia DR3 RUWE = 1.001
- label: host star
  value: G5V dwarf, 167.5 pc, T = 10.41
  dim: Known inner planet TOI-1117 b at 2.228 d
- label: preprint DOI
  value: 10.5281/zenodo.24923376
  dim: Published 2026-12-07 on Zenodo (credits Barbaste 2026)
viewer_data:
  plot:
    mode: phase
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - points:
      - - -9.503
        - -57.5
        - 59.5
      - - -8.909
        - 31.9
        - 68.9
      - - -8.315
        - -27.4
        - 67.8
      - - -7.721
        - -23.4
        - 67.4
      - - -7.127
        - 28.0
        - 64.0
      - - -6.533
        - -1.5
        - 64.8
      - - -5.939
        - 27.7
        - 67.4
      - - -5.345
        - -34.3
        - 68.4
      - - -4.752
        - 109.1
        - 70.7
      - - -4.158
        - 13.0
        - 73.2
      - - -3.564
        - 49.0
        - 68.9
      - - -2.97
        - 104.5
        - 70.2
      - - -2.376
        - -236.2
        - 66.7
      - - -1.782
        - 20.9
        - 74.8
      - - -1.188
        - 48.2
        - 68.5
      - - -0.594
        - -465.9
        - 66.5
      - - 0.0
        - -562.3
        - 59.5
      - - 0.594
        - -391.8
        - 75.0
      - - 1.188
        - -139.0
        - 68.2
      - - 1.782
        - 28.8
        - 73.3
      - - 2.376
        - -19.7
        - 63.0
      - - 2.97
        - -13.4
        - 64.6
      - - 3.564
        - -14.8
        - 63.8
      - - 4.158
        - -252.8
        - 69.9
      - - 4.752
        - 56.4
        - 70.1
      - - 5.345
        - -69.2
        - 70.3
      - - 5.939
        - 104.0
        - 76.9
      - - 6.533
        - 15.8
        - 68.4
      - - 7.127
        - 48.5
        - 71.1
      - - 7.721
        - -35.4
        - 76.9
      - - 8.315
        - 126.4
        - 79.1
      - - 8.909
        - 46.8
        - 64.5
      - - 9.503
        - -142.5
        - 73.3
      label: SPOC PDCSAP (binned)
    - points:
      - - -9.503
        - -61.3
        - 63.9
      - - -8.909
        - -5.9
        - 63.3
      - - -8.315
        - -12.2
        - 64.1
      - - -7.721
        - 52.7
        - 69.2
      - - -7.127
        - 60.5
        - 73.6
      - - -6.533
        - 63.8
        - 67.4
      - - -5.939
        - 46.2
        - 73.2
      - - -5.345
        - 20.9
        - 72.6
      - - -4.752
        - 158.7
        - 75.8
      - - -4.158
        - -29.6
        - 71.6
      - - -3.564
        - 65.8
        - 68.6
      - - -2.97
        - 92.5
        - 71.9
      - - -2.376
        - -235.2
        - 66.7
      - - -1.782
        - 24.0
        - 77.6
      - - -1.188
        - 189.2
        - 69.9
      - - -0.594
        - -415.2
        - 66.0
      - - 0.0
        - -439.5
        - 62.8
      - - 0.594
        - -222.8
        - 73.9
      - - 1.188
        - -6.0
        - 70.7
      - - 1.782
        - 78.3
        - 67.3
      - - 2.376
        - 29.0
        - 66.4
      - - 2.97
        - -43.0
        - 64.9
      - - 3.564
        - 45.7
        - 74.4
      - - 4.158
        - -76.3
        - 75.2
      - - 4.752
        - 90.3
        - 73.5
      - - 5.345
        - -7.7
        - 72.7
      - - 5.939
        - 146.1
        - 72.8
      - - 6.533
        - 14.0
        - 61.7
      - - 7.127
        - 19.5
        - 72.5
      - - 7.721
        - -23.4
        - 82.2
      - - 8.315
        - 155.1
        - 80.4
      - - 8.909
        - -60.4
        - 71.1
      - - 9.503
        - -135.4
        - 73.4
      label: SPOC SAP (binned)
reproduce:
  command: python3 findings/code/toi-1117-c-transit/verify.py
  files:
  - path: findings/code/toi-1117-c-transit/catalog.csv
    label: Machine-readable catalog of ephemerides, stellar parameters, vetting metrics, FPP, and Zenodo DOIs
  - path: findings/code/toi-1117-c-transit/verify.py
    label: Self-contained public-MAST transit verification script
  - path: findings/code/toi-1117-c-transit/folds.json
    label: Measured local-linear binned PDCSAP & SAP phase-fold series
  repo: null
  data_inputs: 'Public NASA MAST TESS SPOC 2-min light curves, MIT QLP / TessCut FFIs, ESA Gaia DR3/DR4 TAP, ExoFOP-TESS. Published Zenodo reproducibility bundles: https://zenodo.org/records/24923376.'
credit:
  observed_by: NASA TESS Mission (SPOC / MIT QLP / MAST), ESA Gaia DR3 & DR4, and archival ExoFOP speckle/AO programs where noted
  measured_by: Anton Wilhelm Doos (@dlab-anton) with AI-assisted transit search and vetting pipeline
  found_by: Anton Wilhelm Doos (@dlab-anton); crediting prior radial-velocity discovery and Barbaste (2026)
data:
  survey: TESS SPOC 2-min + public HARPS RVs + Gaia DR3
  release: Public MAST Sectors 13, 100–103
  usage_rules: Public non-embargoed archive data
known_check:
  date: '2026-12-13'
  sources:
  - NASA Exoplanet Archive (pscomppars & toi)
  - ExoFOP-TESS (TOIs, CTOIs, planet_parameters)
  - SIMBAD & AAVSO VSX
  - Zenodo & OpenAlex literature search
  - colindm/exofinder & eumemic/exoplanets community catalogs
  - Skydex findings/*.md (810 existing entries)
  result: TOI-1117 c was previously known from HARPS radial velocities and independently noted as a transit candidate by Barbaste (2026); absent from NEA transiting catalog and ExoFOP TOIs as of 2026-12-13. Credited transparently as a confirmation/validation.
reported_to: Zenodo 10.5281/zenodo.24923376 (2026-12-07)
---

## Evidence
Masking known inner planet `TOI-1117 b` (`P = 2.2281 d`) across 2026 TESS SPOC `Sectors 100–103` and projecting backward onto untouched `2019 Sector 13` confirms a `12.09σ` exact-GP transiting signal at `P = 4.578651 d` (`T0 = 2461110.58931 BJD_TDB`) that phase-locks at `6.60σ` with the published HARPS radial-velocity orbit of `TOI-1117 c`. Local-linear phase folding (`22` transits across `5` SPOC sectors) recovers matching dips in `PDCSAP` (`333.8 ± 31.6 ppm`, `10.57σ`) and raw `SAP` (`248.5 ± 32.4 ppm`, `7.67σ`, odd/even `= 2.83σ`). Full statistical validation is published in [Zenodo 10.5281/zenodo.24923376](https://zenodo.org/records/24923376), explicitly crediting Barbaste (2026) for independent prior transit identification.

## Measured
- **Host star:** `TOI-1117` (`TIC 295541511`, `Gaia DR3 6436995652638923392`), `RA = 273.602226°`, `Dec = -66.419808°`, `Tmag = 10.405`, `d = 167.5 pc`, `Gaia DR3 RUWE = 1.001`.
- **Ephemeris:** `P = 4.578651 d`, `T0 = 2461110.58931 BJD_TDB`.
- **Local-linear folded depth (`22` transits):** `PDCSAP = 333.8 ± 31.6 ppm` (`10.57σ`), `SAP = 248.5 ± 32.4 ppm` (`7.67σ`).

## Inferred
- Adopting `R* = 1.024 R☉`, `Teff = 5635.0 K`, the transit implies `Rp = 2.65 R⊕`, `S = 351.0 S⊕`, and `Teq = 1102.2 K` (`A_B = 0.3`).

## Confidence
**Computed statistical validation + RV phase lock:** `TRICERATOPS` `FPP_M1 = 0.00774`, `FPP_M20 = 3.9 × 10⁻⁴`, locked at `6.60σ` to public HARPS radial velocities ([Zenodo 10.5281/zenodo.24923376](https://zenodo.org/records/24923376)). Statistical validation does not constitute dynamical mass confirmation.

## Left out
In-transit cadences of `TOI-1117 b` (`P = 2.2281 d`) and nonzero TESS quality flags are masked.

## Open questions
Joint photodynamical + RV refinement combining all 2026 TESS sectors with precision ground-based transits to tighten the bulk density of `TOI-1117 c`.

## Reproduce
Run `python3 findings/code/toi-1117-c-transit/verify.py` or download the full Wave 2 bundle from [Zenodo 10.5281/zenodo.24923376](https://zenodo.org/records/24923376).

## Corrections
- 2026-12-13: Fixed `viewer_data.plot.series[*].label` key (was `name`) so compact homepage & mobile plot legends render cleanly.
