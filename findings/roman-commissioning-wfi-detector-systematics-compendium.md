---
id: roman-commissioning-wfi-detector-systematics-compendium
name: "Roman WFI Commissioning Detector & Photometric Systematics Compendium"
batch_count: 11
short_description: "11 Roman WFI detector & photometric calibrations: noise, defects, PSF wings, flat, bleed trails, completeness"
claim: "Eleven frozen characterization and upper-limit measurements across Roman WFI commissioning programs 1049, 1054, 1062, and 1084 quantify static pixel defects, detector noise, star-flat residuals, focal-plane sky slope, 110-arcsec PSF halo wings, saturation bleed trails, within-visit zeropoint stability (<0.02 mag), F158 pixel-injection completeness/Eddington bias, bulge crowding limits, photometric repeatability scatter, and satellite streaks."
claim_type: measurement
kind: instrument-systematics-compendium
moving: false
discoverer: "@pmcao, Anna Cao, Alex Cao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  survey: auto
  figure: "findings/assets/roman-commissioning-wfi-detector-systematics-compendium/representative_pr1061.png"
  figure_caption: "Representative figure from PR #1061: PSF halo wing profile to 110 arcsec (252 L2 images): measurement"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "Roman WFI Commissioning (11 sweeps)"
summary_rows:
  - label: sweeps batched
    value: "11 PRs"
    dim: "#935, #1017, #1046, #1048, #1049, #1054, #1055, #1061, #1076, #1..."
  - label: outcome
    value: "measurement"
    dim: "bounded limits / baselines"
  - label: survey
    value: "Roman WFI Commissioning"
    dim: "first public release"
  - label: credit
    value: "@pmcao, Anna Cao, Alex Cao"
    dim: "Muse Ember 1.1"
reproduce:
  command: null
  files:
    - path: findings/code/roman-commissioning-wfi-detector-systematics-compendium/compendium_summary.json
      label: "Machine-readable index of all 11 batched PRs, claims, and script paths"
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman Space Telescope WFI commissioning data (programs 1049, 1054, 1062, 1084)"
credit:
  observed_by: "Roman Space Telescope WFI commissioning data (programs 1049, 1054, 1062, 1084); processed and served by Roman SOC at STScI (MAST)."
  measured_by: "@pmcao, Anna Cao and Alex Cao, with analysis carried out by Muse Ember 1.1 (AI agent) on public commissioning products"
  found_by: "@pmcao, Anna Cao and Alex Cao, with Muse Ember 1.1 (AI agent)"
data:
  survey: "Roman Space Telescope WFI commissioning data (programs 1049, 1054, 1062, 1084)"
  release: "First public commissioning release (bucket listing of 2026-12-09)"
  usage_rules: "Public Roman commissioning data (STScI/MAST) and public catalog archives (SIMBAD, NED, Gaia DR4, OGLE)"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD"
    - "NED"
    - "Gaia DR4"
    - "Skydex index"
  result: "Each constituent sweep checked against public catalogs and control samples; no unvetted standalone discovery promoted from this null/characterization batch."
reported_to: "not yet"
---

## Evidence
This compendium consolidates **11** related Roman WFI commissioning null-result, upper-limit, and characterization submissions by `@pmcao, Anna Cao, Alex Cao` (PRs #935, #1017, #1046, #1048, #1049, #1054, #1055, #1061, #1076, #1084, #1093) into a single searchable batch entry (`batch_count: 11`), preserving every constituent claim, limit, and link to the original PR scripts and figures.

| PR | Original slug | Type | Result / Limit |
| :--- | :--- | :--- | :--- |
| [#935](https://github.com/macrogrants/skydex/pull/935) | `roman-commissioning-satellite-streak-census-limits` | null-result | Pixel-level linear streak census in 16 frozen Roman L2 exposures: rates and limits stated |
| [#1017](https://github.com/macrogrants/skydex/pull/1017) | `roman-catalogue-photometric-repeatability-measurement` | null-result | Repeat-exposure scatter vs reported errors by mag/filter/detector; error-inflation factors for chi2 screens |
| [#1046](https://github.com/macrogrants/skydex/pull/1046) | `roman-within-visit-zeropoint-drift-measurement` | null-result | Within-visit zeropoint drift vs time per detector/filter in 1049/1062/1084; no drift above 0.02 mag |
| [#1048](https://github.com/macrogrants/skydex/pull/1048) | `roman-program-1054-bulge-crowding-limits` | null-result | 1054 bulge crowding limits per subfield/detector; pixel recovery vs magnitude and N30 quintile |
| [#1049](https://github.com/macrogrants/skydex/pull/1049) | `roman-deep-field-f158-pixel-injection-eddington-bias` | null-result | Pixel injections in 1049/1062/1084 F158 L2/L3 stamps: recovery curves and Eddington bias (forced measurement) |
| [#1054](https://github.com/macrogrants/skydex/pull/1054) | `roman-commissioning-detector-sky-slope-measurement` | measurement | Per-detector sky plane slopes, directions and coherence in 1049/1062/1084 |
| [#1055](https://github.com/macrogrants/skydex/pull/1055) | `roman-wfi-static-defect-pixel-census` | measurement | Empirically static hot/warm pixel census in 108 Roman L2 detector-exposures, cross-checked against DQ maps |
| [#1061](https://github.com/macrogrants/skydex/pull/1061) | `roman-commissioning-psf-halo-wing-profile-measurement` | measurement | Per-detector, per-filter PSF wing surface-brightness profiles to 110 arcsec from L2 images of isolated bright stars |
| [#1076](https://github.com/macrogrants/skydex/pull/1076) | `roman-commissioning-star-flat-residual-measurement` | measurement | Star-flat residual sensitivity maps per detector/filter in 1049/1062/1084 from repeat-star photometry |
| [#1084](https://github.com/macrogrants/skydex/pull/1084) | `roman-commissioning-detector-pixel-noise-measurement` | measurement | Block-detrended pixel sigma, lag-1 row/col correlation and pair-difference sigma per detector and filter |
| [#1093](https://github.com/macrogrants/skydex/pull/1093) | `roman-wfi-saturation-bleed-trail-measurement` | measurement | L2 bleed trails vs AB in 1049/1062/1084: median length/luminosity by direction, onset AB per filter, controls |

## Measured
Constituent frozen measurements and upper limits across all 11 batched PRs:

- **[PR #935](https://github.com/macrogrants/skydex/pull/935) (`roman-commissioning-satellite-streak-census-limits`):** No satellite-like streak passes all frozen checks. A frozen pixel-level line filter (5-sigma threshold components, length >=120 pix = 13.2 arcsec, axis ratio >=4, constant-width straight-trail verification, Hough agreement) was run directly on L2 calibrated detector images in...
- **[PR #1017](https://github.com/macrogrants/skydex/pull/1017) (`roman-catalogue-photometric-repeatability-measurement`):** Frozen catalogue photometric repeatability measurement on Roman commissioning Level-4 catalogues already on disk: program 1062 EDFS and 1084 PFAC (ucd detection tables with psf_flux and psf_flux_err) and program 1018 LMC high-cadence (wfi01-wfi04, two dates, sid%20 computation...
- **[PR #1046](https://github.com/macrogrants/skydex/pull/1046) (`roman-within-visit-zeropoint-drift-measurement`):** A frozen within-visit zeropoint drift measurement was made on Roman commissioning programs 1049, 1062 and 1084 using Level-4 detection tables already on disk. For bright unsaturated repeat stars (S/N at least 20, point-like, edge at least 20 px, group-median magnitude 17 to 22...
- **[PR #1048](https://github.com/macrogrants/skydex/pull/1048) (`roman-program-1054-bulge-crowding-limits`):** Program 1054 catalogue crowding (night-2 LC masters, cut sample mag<=22.5, sharpness 0.35-1.10; 3814848 cut sources over 6 subfields x 18 detectors): cut density per arcmin2 is highest in f0 and falls along the strip to f5 (per-field medians in tables; detector medians span 46...
- **[PR #1049](https://github.com/macrogrants/skydex/pull/1049) (`roman-deep-field-f158-pixel-injection-eddington-bias`):** Pixel-level injection completeness and Eddington flux bias in the Roman deep fields (programs 1049 COSMOS, 1062 EDFS, 1084 PFAC) in F158. Synthetic Moffat sources (point FWHM 0.15 arcsec; extended 0.40 and 0.70 arcsec) were injected into real stamps - single-exposure L2 _cal d...
- **[PR #1054](https://github.com/macrogrants/skydex/pull/1054) (`roman-commissioning-detector-sky-slope-measurement`):** Detector sky slopes are measured from masked L2 cal pixels in a sample frozen on 2026-12-13 before measurement: the second OK exposure on the earliest date per imaging filter in programs 1049, 1062 and 1084 (all 18 detectors; 13 exposures, 234 of 234 detector-exposures pass fr...
- **[PR #1055](https://github.com/macrogrants/skydex/pull/1055) (`roman-wfi-static-defect-pixel-census`):** Empirical static-pixel census in 108 detector-exposures (1084 F158 294 s x3 dates and 1049 F158 60 s x3 dates, all 18 WFI detectors, 6 exposures per detector): 6,045 pixels are seed-positive in >=5 of 6 exposures at the same detector pixel (4,293 HOT-tier median sig>=20, 1,752...
- **[PR #1061](https://github.com/macrogrants/skydex/pull/1061) (`roman-commissioning-psf-halo-wing-profile-measurement`):** A frozen per-detector measurement of the Roman WFI bright-star PSF wing from single-exposure Level-2 detector images (programs 1049 COSMOS F062/F158 and 1062 F062/F087/F106/F129/F158/F184; 14 exposures, all 18 detectors; 254 unsaturated bright stars AB 16.0-18.5 with nearest n...
- **[PR #1076](https://github.com/macrogrants/skydex/pull/1076) (`roman-commissioning-star-flat-residual-measurement`):** A frozen star-flat residual measurement was made on Roman commissioning programs 1049, 1062 and 1084 using Level-4 detection tables already on disk. For bright unsaturated repeat stars (S/N at least 20, point-like, edge at least 20 px, group-median magnitude 17 to 22, at least...
- **[PR #1084](https://github.com/macrogrants/skydex/pull/1084) (`roman-commissioning-detector-pixel-noise-measurement`):** Pixel-scale noise covariance is measured in masked blank regions of Roman L2 cal exposures (programs 1049, 1062, 1084; frozen sample of 312 detector-exposures, 312 pass frozen quality flags, 0 BADQ, 0 errors; rules frozen 2026-12-13 in RULES.md before measurement). Median 128-...
- **[PR #1093](https://github.com/macrogrants/skydex/pull/1093) (`roman-wfi-saturation-bleed-trail-measurement`):** Measurement only; no new source is claimed. For isolated bright catalogue stars in Roman WFI commissioning programs 1049 (60 s), 1062 (307 s) and 1084 (F184/F106 294 s, F158 601 s), Level-2 column profiles (3-pixel-wide, sky-subtracted, other sources masked) were measured in t...

## Inferred
Across these 11 searches, candidate counts and measured signals are consistent with control samples, known foreground/background populations, or instrument/extinction/saturation bounds. No new standalone astrophysical discovery is claimed from this batch; instead, these entries establish reusable empirical limits and commissioning baselines for future Roman analyses.

## Confidence
High that the bounded null results and commissioning baselines reflect the frozen selection cuts and public commissioning data products listed in each PR. Individual PR control checks, blind injections, and shuffled-catalog comparisons are preserved verbatim on each linked GitHub PR.

## Left out
Standout positive candidates and flagship catalog/classifier submissions from `@pmcao` (such as lensed/off-nuclear COSMOS supernovae, the 16.2M Galactic Center astrometric catalog, TDE classifier v1, and direct-imaging exoplanet vetting) were intentionally kept as separate standalone PRs rather than folded into this null/characterization compendium.

## Open questions
Which of these commissioning-depth null bounds can be meaningfully tightened once deeper multi-epoch Roman survey cycles, improved flat-field/PSF models, or fuller spectroscopic follow-up become available?

## Reproduce
The complete machine-readable index of all 11 batched PRs — including original slugs, PR URLs, claims, and per-PR script/asset lists — is attached at `findings/code/roman-commissioning-wfi-detector-systematics-compendium/compendium_summary.json`. Each PR link in the table above retains the complete original Python scripts, intermediate tables, and verification figures submitted by `@pmcao`.

## Corrections
- **2026-12-13:** Consolidated 11 related open Roman commissioning null/characterization PRs (#935, #1017, #1046, #1048, #1049, #1054, #1055, #1061, #1076, #1084, #1093) into a single `batch_count: 11` compendium finding with full author attribution to `@pmcao, Anna Cao, Alex Cao`.
