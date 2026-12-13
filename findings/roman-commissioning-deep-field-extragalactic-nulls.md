---
id: roman-commissioning-deep-field-extragalactic-nulls
name: "Roman Deep Fields Extragalactic, Lensing & Background Null-Result Compendium"
batch_count: 25
short_description: "25 COSMOS/EDFS/PFAC extragalactic null limits: lensing, shear, AGN/quasars, voids, cirrus, GRB, EBL, morphology"
claim: "Twenty-five frozen searches and baseline measurements across Roman commissioning deep fields COSMOS (1049), EDFS (1062), and PFAC (1084) establish bounded null limits and control-matched baselines for galaxy-galaxy lensing, weak-lensing peaks, cosmic shear, dual AGN, quasar colour-locus point sources, AGN variability, inter-cluster filaments, tidal dwarf condensations, void galaxy properties, Galactic cirrus, EBL sky-fluctuation power, prompt GRB counterparts, and galaxy morphology distributions."
claim_type: null-result
kind: extragalactic-null-compendium
moving: false
discoverer: "@pmcao, Anna Cao, Alex Cao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  survey: auto
  figure: "findings/assets/roman-commissioning-deep-field-extragalactic-nulls/representative_pr931.webp"
  figure_caption: "Representative figure from PR #931: Quasar colour-locus point-source search in EDFS/PFAC/COSMOS: limits"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "Roman WFI Commissioning (25 sweeps)"
summary_rows:
  - label: sweeps batched
    value: "25 PRs"
    dim: "#916, #917, #924, #926, #931, #932, #934, #939, #998, #1000, #10..."
  - label: outcome
    value: "null-result"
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
    - path: findings/code/roman-commissioning-deep-field-extragalactic-nulls/compendium_summary.json
      label: "Machine-readable index of all 25 batched PRs, claims, and script paths"
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman Space Telescope WFI commissioning deep fields (programs 1049 COSMOS, 1062 EDFS, 1084 PFAC)"
credit:
  observed_by: "Roman Space Telescope WFI commissioning deep fields (programs 1049 COSMOS, 1062 EDFS, 1084 PFAC); processed and served by Roman SOC at STScI (MAST)."
  measured_by: "@pmcao, Anna Cao and Alex Cao, with analysis carried out by Muse Ember 1.1 (AI agent) on public commissioning products"
  found_by: "@pmcao, Anna Cao and Alex Cao, with Muse Ember 1.1 (AI agent)"
data:
  survey: "Roman Space Telescope WFI commissioning deep fields (programs 1049 COSMOS, 1062 EDFS, 1084 PFAC)"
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
This compendium consolidates **25** related Roman WFI commissioning null-result, upper-limit, and characterization submissions by `@pmcao, Anna Cao, Alex Cao` (PRs #916, #917, #924, #926, #931, #932, #934, #939, #998, #1000, #1005, #1013, #1023, #1027, #1028, #1029, #1034, #1038, #1047, #1052, #1060, #1066, #1069, #1071, #1082) into a single searchable batch entry (`batch_count: 25`), preserving every constituent claim, limit, and link to the original PR scripts and figures.

| PR | Original slug | Type | Result / Limit |
| :--- | :--- | :--- | :--- |
| [#916](https://github.com/macrogrants/skydex/pull/916) | `roman-galaxy-galaxy-lens-search-limits` | null-result | Blue arc/double features 2-10 arcsec around red ellipticals in 1062/1084/1049: counts match controls, no verified lens |
| [#917](https://github.com/macrogrants/skydex/pull/917) | `roman-commissioning-cirrus-search-limits` | null-result | Roman cirrus search in EDFS/PFAC smoothed L3 blocks: no filament passes frozen checks; limits stated |
| [#924](https://github.com/macrogrants/skydex/pull/924) | `roman-commissioning-pure-disk-galaxy-census-limits` | measurement | Pure-disk (bulgeless) fraction in Roman deep fields: catalogue proxy vs magnitude/colour plus blind pixel census |
| [#926](https://github.com/macrogrants/skydex/pull/926) | `roman-commissioning-knotty-galaxy-search-limits` | null-result | Clumpy-galaxy census in Roman deep fields: 0 clear multi-knot galaxies in frozen top-20 vs 1/30 controls |
| [#931](https://github.com/macrogrants/skydex/pull/931) | `roman-quasar-locus-point-source-search-limits` | null-result | QSO-locus point sources in Roman 1062/1084/1049: no excess over controls; limits stated |
| [#932](https://github.com/macrogrants/skydex/pull/932) | `roman-commissioning-grand-design-spiral-census-limits` | measurement | Grand-design clear in 3 of 60 top-ranked face-on galaxies, 0 of 45 matched controls; blind tests done |
| [#934](https://github.com/macrogrants/skydex/pull/934) | `roman-commissioning-edfs1062-agn-epoch-variability-limits` | null-result | EDFS 1062 catalogue AGN epoch variability: no excess over stars after renormalisation; 1 pixel-verified brightening |
| [#939](https://github.com/macrogrants/skydex/pull/939) | `roman-commissioning-intercluster-filament-search-limits` | null-result | Galaxy bridges between 4 verified cluster pairs (1049, 1084): no filament passes controls; limits stated |
| [#998](https://github.com/macrogrants/skydex/pull/998) | `roman-commissioning-grb-overlap-limits` | null-result | No GRB of Aug-Dec 2026 fell in a Roman image; 0.07 Fermi bursts expected imaged within 30 days |
| [#1000](https://github.com/macrogrants/skydex/pull/1000) | `roman-highlat-udg-and-ring-galaxy-search-limits` | null-result | Multi-band UDG and ring-galaxy search across 12 Roman fields: 3 known Fornax LSBGs recovered; limits measured |
| [#1005](https://github.com/macrogrants/skydex/pull/1005) | `roman-commissioning-inclined-barred-disk-search-limits` | null-result | No clear bar in 60 top-ranked inclined disks or 30 controls; three aligned weak cases only |
| [#1013](https://github.com/macrogrants/skydex/pull/1013) | `roman-commissioning-pfac-galaxy-size-photoz-relation` | measurement | PFAC median r50 by z_phot x mag (z<0.5 validated range only): size tracks magnitude, not z; estimator scatter dominates |
| [#1023](https://github.com/macrogrants/skydex/pull/1023) | `roman-commissioning-tidal-dwarf-condensation-search-limits` | null-result | No tidal-dwarf-like condensation passes pixel+catalogue+isolation in 15 merger tail zones (6 inspected) |
| [#1027](https://github.com/macrogrants/skydex/pull/1027) | `roman-dual-agn-coloured-pair-search-limits` | null-result | Both-members AGN-coloured pairs at 1-10 arcsec in 1062/1084: no population excess; 31 tentative pixel-pass pairs |
| [#1028](https://github.com/macrogrants/skydex/pull/1028) | `roman-commissioning-intracluster-point-source-limits` | measurement | Point-like source density between cluster members in 19 known clusters vs rotated/offset controls: limits |
| [#1029](https://github.com/macrogrants/skydex/pull/1029) | `roman-commissioning-hii-galaxy-colour-search-limits` | null-result | HII-galaxy colour kink box in 1062/1084: no excess over shuffled/mirror controls; limits only |
| [#1034](https://github.com/macrogrants/skydex/pull/1034) | `roman-commissioning-deep-field-cosmic-shear-two-point-limits` | measurement | Field xi_plus/xi_minus for bright extended galaxies in 1062 and 1084, with jackknife errors, nulls and limits |
| [#1038](https://github.com/macrogrants/skydex/pull/1038) | `roman-commissioning-galaxy-ellipticity-distribution-measurement` | measurement | Galaxy ellipticity distributions vs mag/colour/size in Roman deep fields, star-locus corrected per mag bin |
| [#1047](https://github.com/macrogrants/skydex/pull/1047) | `roman-commissioning-galaxy-asymmetry-distribution-measurement` | measurement | CAS-type A distribution for 144 bright extended galaxies in Roman fields 1049/1062/1084 |
| [#1052](https://github.com/macrogrants/skydex/pull/1052) | `roman-commissioning-galaxy-position-angle-alignment-limits` | measurement | Galaxy PA alignment vs separation in 1049/1062/1084 F158, jackknife errors, PSF/star nulls, unit-weight cos2(dPA) |
| [#1060](https://github.com/macrogrants/skydex/pull/1060) | `roman-commissioning-galaxy-colour-red-fraction-measurement` | measurement | Red fraction vs magnitude in COSMOS/EDFS/PFAC; step-zero bimodality, frozen separators, completeness stated |
| [#1066](https://github.com/macrogrants/skydex/pull/1066) | `roman-commissioning-galaxy-galaxy-lensing-limits` | measurement | Stacked e_t around isolated m158 18-22 lenses by luminosity bin in 1049/1062/1084, with nulls and limits |
| [#1069](https://github.com/macrogrants/skydex/pull/1069) | `roman-commissioning-void-galaxy-properties-limits` | null-result | Matched mag/colour/size distributions inside frozen 2D void apertures vs field controls (1049/1062/1084) |
| [#1071](https://github.com/macrogrants/skydex/pull/1071) | `roman-commissioning-aperture-mass-weak-lensing-peak-search-limits` | measurement | Aperture-mass peak counts vs rotated-source noise in 1049, 1062 and 1084; no claim-ready peak |
| [#1082](https://github.com/macrogrants/skydex/pull/1082) | `roman-commissioning-sky-fluctuation-power-limits` | measurement | Sky fluctuation std vs scale (0.11-28 arcsec) per program/filter from masked L2 pixels, vs frozen nulls |

## Measured
Constituent frozen measurements and upper limits across all 25 batched PRs:

- **[PR #916](https://github.com/macrogrants/skydex/pull/916) (`roman-galaxy-galaxy-lens-search-limits`):** A frozen catalogue search for galaxy-galaxy strong lensing — blue arc or double-counterimage features at radii 2 to 10 arcsec around individual red, bright, extended ellipticals (F158 aper04 AB 17.0-21.0, red colour, r50 at least 0.22 arcsec; 7,414 lens galaxies in programs 10...
- **[PR #917](https://github.com/macrogrants/skydex/pull/917) (`roman-commissioning-cirrus-search-limits`):** A blind search for Galactic cirrus was run on smoothed Roman L3 F158 coadds in a contiguous 4x4 sky-cell block in Euclid Deep Field South (program 1062, mean Galactic latitude b=-48.7 deg; searched trimmed area 0.015 deg2) with an identical-pipeline offset field in PFAC (progr...
- **[PR #924](https://github.com/macrogrants/skydex/pull/924) (`roman-commissioning-pure-disk-galaxy-census-limits`):** A frozen catalogue concentration-plus-size ranking of resolved extended F158 sources in Roman deep fields 1049, 1062 and 1084 (parents 41304 + 92863 + 233584; AB 19.0-24.5, semimajor at least 0.20 arcsec), followed by blind pixel inspection of the top 12 ranked bulgeless-proxy...
- **[PR #926](https://github.com/macrogrants/skydex/pull/926) (`roman-commissioning-knotty-galaxy-search-limits`):** No clear multi-knot galaxy is found in the frozen top-20 (0/60); the single clear case (1 total) is in the 30 control galaxies and is a known COSMOS2015 galaxy at 0.26 arcsec (SIMBAD). Visual pixel inspection (decisive) of 9.96-arcsec L3 F158 (and F106 where present) stamps fo...
- **[PR #931](https://github.com/macrogrants/skydex/pull/931) (`roman-quasar-locus-point-source-search-limits`):** A search for point sources in the z~1-2.5 quasar colour locus (detected in all required Roman filters; frozen boxes in the attached rules) in programs 1062 (EDFS), 1084 (PFAC) and, as a single-colour secondary tier, 1049 (COSMOS) finds no population in excess of shifted-box or...
- **[PR #932](https://github.com/macrogrants/skydex/pull/932) (`roman-commissioning-grand-design-spiral-census-limits`):** A frozen pixel census of bright, extended, face-on-ish F158 sources in the Roman commissioning deep fields 1049 (COSMOS), 1062 (EDFS) and 1084 (PFAC) measures how many inspected galaxies show a clear two-arm grand-design spiral pattern. The parent sample (AB 18.0-23.0, S/N at...
- **[PR #934](https://github.com/macrogrants/skydex/pull/934) (`roman-commissioning-edfs1062-agn-epoch-variability-limits`):** In EDFS program 1062 (epochs 2026-09-29 and 2026-10-11, six filters), 46 of 959 testable catalogue-selected AGN candidates pass a frozen cross-epoch screen (>=15% change at >=5 sigma including a per-filter ensemble floor, in at least two filters with the same sign) after per-f...
- **[PR #939](https://github.com/macrogrants/skydex/pull/939) (`roman-commissioning-intercluster-filament-search-limits`):** A frozen search for galaxy filaments/bridges on the axes between verified cluster pairs in the Roman commissioning fields finds no filament that passes its pre-set criteria. The verified-centre audit (19 centres from the wave-1 cluster search, read-only) leaves only four eligi...
- **[PR #998](https://github.com/macrogrants/skydex/pull/998) (`roman-commissioning-grb-overlap-limits`):** 'None of the 66 gamma-ray bursts and Einstein Probe events of 2026-08-15 to 2026-12-08 with an arcsecond or arcminute position lies inside a public Roman WFI commissioning image (nearest: EP260920b,
- **[PR #1000](https://github.com/macrogrants/skydex/pull/1000) (`roman-highlat-udg-and-ring-galaxy-search-limits`):** A blind two-channel morphological search of high-latitude multi-band Roman WFI commissioning L3 sky-cell mosaics for
- **[PR #1005](https://github.com/macrogrants/skydex/pull/1005) (`roman-commissioning-inclined-barred-disk-search-limits`):** An ellipticity/size-ranked visual pixel census of moderately inclined disk galaxies (ellipticity 0.30-0.60) in the Roman commissioning deep fields 1049, 1062 and 1084 finds no clear stellar bar. The frozen parent sample (AB 18.5-23.0, S/N at least 20, extended, semimajor 0.60-...
- **[PR #1013](https://github.com/macrogrants/skydex/pull/1013) (`roman-commissioning-pfac-galaxy-size-photoz-relation`):** Using the frozen wave-3 colour photo-z values for PFAC (program 1084) galaxies (validated on held-out DESI only at z<0.5: NMAD 0.086, regression slope 0.24), median apparent F158 size r50 increases strongly toward bright magnitudes (about 0.66 arcsec at m158 19-20 down to abou...
- **[PR #1023](https://github.com/macrogrants/skydex/pull/1023) (`roman-commissioning-tidal-dwarf-condensation-search-limits`):** A search for dwarf-like condensations along tidal tails was made in frozen axis-aligned strips (2.5-10 arcsec along the tail axis, within 1.5 arcsec perpendicular) around 15 late-stage merger systems (3 PR741 clear mergers + 12 tidalstage highlighted S2/S3 systems) in programs...
- **[PR #1027](https://github.com/macrogrants/skydex/pull/1027) (`roman-dual-agn-coloured-pair-search-limits`):** Search for pairs in which BOTH members are point-like and pass the frozen qsolocus PR931 z~1-2.5 quasar colour box (1062P: F062-F158 [-0.40,+1.05], F106-F158 [-0.35,+0.50], F158-F184 [-0.35,+0.45]; 1084A: F087-F158 [-0.50,+0.60] with the same F106/F184 cuts), at 1.0-10.0 arcse...
- **[PR #1028](https://github.com/macrogrants/skydex/pull/1028) (`roman-commissioning-intracluster-point-source-limits`):** Point-like (r50158<0.15 arcsec and fwhm158<0.22 arcsec, 20.0<=m158<=24.5, S/N>=5) source surface density in the intracluster zone (cluster disc minus red-sequence member-galaxy exclusion discs) of 14 headline-eligible measured known clusters (13 in program 1049 + 1 in 1062, pa...
- **[PR #1029](https://github.com/macrogrants/skydex/pull/1029) (`roman-commissioning-hii-galaxy-colour-search-limits`):** A catalogue colour search for HII-galaxy candidates in Roman 1062 (EDFS, six filters) and 1084 (PFAC, five filters) finds no population in excess of controls. The frozen box (written 2026-12-13 before any real colour count) requires detection at S/N at least 5 every filter (8...
- **[PR #1034](https://github.com/macrogrants/skydex/pull/1034) (`roman-commissioning-deep-field-cosmic-shear-two-point-limits`):** Field cosmic-shear two-point correlations xi_plus and xi_minus were measured (as a bounded null) from bright extended galaxies (kron m158 20.0-24.0) in Roman commissioning programs 1062 and 1084, using per-exposure Level-4 catalogue ellipticities in F158 with per-exposure-dete...
- **[PR #1038](https://github.com/macrogrants/skydex/pull/1038) (`roman-commissioning-galaxy-ellipticity-distribution-measurement`):** Catalogue ellipticity distributions of resolved galaxies in Roman deep fields 1049, 1062 and 1084 (consolidated L3-cell L4 catalogues, primary F158, AB 19-25, S/N at least 10, semimajor at least 0.20 arcsec; pooled n=401517 in the five magnitude bins), tabulated versus magnitu...
- **[PR #1047](https://github.com/macrogrants/skydex/pull/1047) (`roman-commissioning-galaxy-asymmetry-distribution-measurement`):** A CAS-type asymmetry index A (180-degree rotation comparison, size-adaptive aperture, centroid minimisation, background/masked-noise correction; RULES.md frozen 2026-12-13 before any real A) was measured on a stratified random sample of bright extended F158 galaxies (18<=m158<...
- **[PR #1052](https://github.com/macrogrants/skydex/pull/1052) (`roman-commissioning-galaxy-position-angle-alignment-limits`):** Pairwise major-axis position-angle coherence was measured (as a bounded null) from bright extended galaxies (kron F158 mag 20-24, median ellipticity at least 0.20) in Roman commissioning deep fields 1049, 1062 and 1084 (F158 per-exposure Level-4 catalogues, per-exposure-detect...
- **[PR #1060](https://github.com/macrogrants/skydex/pull/1060) (`roman-commissioning-galaxy-colour-red-fraction-measurement`):** Colour-selected red fractions vs apparent magnitude are measured for catalogue galaxies in programs 1049 (COSMOS), 1062 (EDFS) and 1084 (PFAC), using F062-F158 in 1049/1062 and F106-F184 in 1084. Step-zero histograms of bright high-S/N galaxies (20-24 mag) were searched for bi...
- **[PR #1066](https://github.com/macrogrants/skydex/pull/1066) (`roman-commissioning-galaxy-galaxy-lensing-limits`):** Stacked galaxy-galaxy tangential shear was measured (as a bounded null) around isolated foreground-galaxy candidates in Roman commissioning programs 1049, 1062 and 1084, binned by apparent lens luminosity (kron m158 18-20, 20-21, 21-22). Sources are bright extended galaxies (m...
- **[PR #1069](https://github.com/macrogrants/skydex/pull/1069) (`roman-commissioning-void-galaxy-properties-limits`):** Inside the frozen PR851 2D projected-underdensity apertures (R=4 arcmin) in Roman programs 1049, 1062 and 1084, 2 of 9 corrected primary tests pass the amended frozen rule (1049 m158, 1062 log10r50), but rotated void-pattern controls reproduce comparable median differences and...
- **[PR #1071](https://github.com/macrogrants/skydex/pull/1071) (`roman-commissioning-aperture-mass-weak-lensing-peak-search-limits`):** Aperture-mass Gaussian-weighted tangential-shear weak-lensing peak search in Roman commissioning deep fields 1049, 1062 and 1084 at kernel scales sigma 60, 120 and 240 arcsec. Bright extended galaxies (kron m158 20.0-24.0, per-exposure-detector PSF-vector-corrected Level-4 F15...
- **[PR #1082](https://github.com/macrogrants/skydex/pull/1082) (`roman-commissioning-sky-fluctuation-power-limits`):** Residual spatial fluctuation power of masked sky pixels is measured vs angular scale in Roman L2 commissioning exposures (programs 1049, 1062, 1084; frozen sample of 312 detector-exposures, 312 pass the frozen quality flags, 0 BADQ, 0 errors) with a plane-detrended binned-vari...

## Inferred
Across these 25 searches, candidate counts and measured signals are consistent with control samples, known foreground/background populations, or instrument/extinction/saturation bounds. No new standalone astrophysical discovery is claimed from this batch; instead, these entries establish reusable empirical limits and commissioning baselines for future Roman analyses.

## Confidence
High that the bounded null results and commissioning baselines reflect the frozen selection cuts and public commissioning data products listed in each PR. Individual PR control checks, blind injections, and shuffled-catalog comparisons are preserved verbatim on each linked GitHub PR.

## Left out
Standout positive candidates and flagship catalog/classifier submissions from `@pmcao` (such as lensed/off-nuclear COSMOS supernovae, the 16.2M Galactic Center astrometric catalog, TDE classifier v1, and direct-imaging exoplanet vetting) were intentionally kept as separate standalone PRs rather than folded into this null/characterization compendium.

## Open questions
Which of these commissioning-depth null bounds can be meaningfully tightened once deeper multi-epoch Roman survey cycles, improved flat-field/PSF models, or fuller spectroscopic follow-up become available?

## Reproduce
The complete machine-readable index of all 25 batched PRs — including original slugs, PR URLs, claims, and per-PR script/asset lists — is attached at `findings/code/roman-commissioning-deep-field-extragalactic-nulls/compendium_summary.json`. Each PR link in the table above retains the complete original Python scripts, intermediate tables, and verification figures submitted by `@pmcao`.

## Corrections
- **2026-12-13:** Consolidated 25 related open Roman commissioning null/characterization PRs (#916, #917, #924, #926, #931, #932, #934, #939, #998, #1000, #1005, #1013, #1023, #1027, #1028, #1029, #1034, #1038, #1047, #1052, #1060, #1066, #1069, #1071, #1082) into a single `batch_count: 25` compendium finding with full author attribution to `@pmcao, Anna Cao, Alex Cao`.
