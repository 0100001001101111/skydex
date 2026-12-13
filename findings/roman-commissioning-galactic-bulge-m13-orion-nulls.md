---
id: roman-commissioning-galactic-bulge-m13-orion-nulls
name: "Roman Galactic Bulge, M13, Orion & Foreground Star Null-Result Compendium"
batch_count: 14
short_description: "14 Roman Bulge, Orion, M13 & foreground null limits: transits, WDs, AGB/Miras, PNe, YSOs, brown dwarfs"
claim: "Fourteen frozen stellar and cluster searches across Roman commissioning Galactic Bulge (1054), Orion (1083/1028), M13 (1055), and high-latitude deep fields (1049/1062/1084) report bounded null limits and baseline foreground censuses for small-depth bulge transits, bulge planetary nebulae, extreme-AGB stars, bulge white dwarfs (extinction no-go), bulge cluster brightenings, Orion YSOs and within-night variability, M13 white dwarfs and Gaia DR4 membership/variables, L/T brown dwarfs, ultracool-dwarf variability, Miras, and Milky Way star counts."
claim_type: null-result
kind: galactic-stellar-null-compendium
moving: false
discoverer: "@pmcao, Anna Cao, Alex Cao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  survey: auto
  figure: "findings/assets/roman-commissioning-galactic-bulge-m13-orion-nulls/representative_pr1021.webp"
  figure_caption: "Representative figure from PR #1021: Small-depth (0.5-5.5%) transit search in bulge 1054 night 2: limits"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "Roman WFI Commissioning (14 sweeps)"
summary_rows:
  - label: sweeps batched
    value: "14 PRs"
    dim: "#930, #942, #943, #999, #1006, #1019, #1021, #1026, #1033, #1039..."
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
    - path: findings/code/roman-commissioning-galactic-bulge-m13-orion-nulls/compendium_summary.json
      label: "Machine-readable index of all 14 batched PRs, claims, and script paths"
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman Space Telescope WFI commissioning programs 1054 (Bulge), 1083/1028 (Orion), 1055 (M13), and 1049/1062/1084 (foregrounds)"
credit:
  observed_by: "Roman Space Telescope WFI commissioning programs 1054 (Bulge), 1083/1028 (Orion), 1055 (M13), and 1049/1062/1084 (foregrounds); processed and served by Roman SOC at STScI (MAST)."
  measured_by: "@pmcao, Anna Cao and Alex Cao, with analysis carried out by Muse Ember 1.1 (AI agent) on public commissioning products"
  found_by: "@pmcao, Anna Cao and Alex Cao, with Muse Ember 1.1 (AI agent)"
data:
  survey: "Roman Space Telescope WFI commissioning programs 1054 (Bulge), 1083/1028 (Orion), 1055 (M13), and 1049/1062/1084 (foregrounds)"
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
This compendium consolidates **14** related Roman WFI commissioning null-result, upper-limit, and characterization submissions by `@pmcao, Anna Cao, Alex Cao` (PRs #930, #942, #943, #999, #1006, #1019, #1021, #1026, #1033, #1039, #1051, #1068, #1086, #1104) into a single searchable batch entry (`batch_count: 14`), preserving every constituent claim, limit, and link to the original PR scripts and figures.

| PR | Original slug | Type | Result / Limit |
| :--- | :--- | :--- | :--- |
| [#930](https://github.com/macrogrants/skydex/pull/930) | `roman-orion-within-night-variability-search-limits` | null-result | No pixel-verified within-night variable in the Roman Orion mosaic; catalogue passers are repeat-scatter artefacts |
| [#942](https://github.com/macrogrants/skydex/pull/942) | `roman-orion-yso-colour-census-limits` | null-result | Frozen Roman colours recover no known Orion YSOs (0/1159); 901 red survivors are mostly uncatalogued |
| [#943](https://github.com/macrogrants/skydex/pull/943) | `roman-ucd-candidate-within-visit-variability-search-limits` | null-result | No claim-ready within-visit variable among 186 pm ultracool-dwarf candidates (Kepler + COSMOS); limits stated |
| [#999](https://github.com/macrogrants/skydex/pull/999) | `roman-pfac-mira-long-period-red-variable-search-limits` | null-result | No >30 d red variable >=20% among 85 red PFAC stars (2,649 searched); limits stated |
| [#1006](https://github.com/macrogrants/skydex/pull/1006) | `roman-gaia-foreground-star-census-measurement` | measurement | Gaia PLX5 foreground stars in Roman 1049/1062/1084: 6785 Roman-matched of 33632 in boxes; by mag/colour/distance |
| [#1019](https://github.com/macrogrants/skydex/pull/1019) | `roman-commissioning-milky-way-star-counts` | null-result | F158/F146 star counts in COSMOS, EDFS, PFAC and Kepler fields with catalogue-level completeness |
| [#1021](https://github.com/macrogrants/skydex/pull/1021) | `roman-commissioning-bulge-small-depth-transit-search-limits` | null-result | Small-depth (0.5-5.5%) BLS transit search of 2282987 bulge star series; 0 unresolved pixel-pass candidate(s) |
| [#1026](https://github.com/macrogrants/skydex/pull/1026) | `roman-commissioning-lt-brown-dwarf-cmd-locus-limits` | limits | Frozen very-red L/T locus box shows no excess over scrambles in any tier; zero Gaia-supported candidates |
| [#1033](https://github.com/macrogrants/skydex/pull/1033) | `roman-m13-wd-sequence-cmd-search-limits` | null-result | M13 WD CMD box (1055): no cluster excess in tiers A/B; 3 blue passers unresolved, none claimed |
| [#1039](https://github.com/macrogrants/skydex/pull/1039) | `roman-program-1054-bulge-pn-colour-search-limits` | null-result | 1054 bulge PN colour search: known-PN recovery near zero in frozen boxes; no candidates |
| [#1051](https://github.com/macrogrants/skydex/pull/1051) | `roman-program-1054-bulge-extreme-agb-colour-census-limits` | null-result | 1054 bulge extreme-AGB red census: no excess in frozen boxes; LPV recovery + saturation limits |
| [#1068](https://github.com/macrogrants/skydex/pull/1068) | `roman-commissioning-bulge-single-cluster-brightening-limits` | null-result | Single-cluster brightening search in 1054 bulge night 2; 0 claim-ready candidate(s), limits stated |
| [#1086](https://github.com/macrogrants/skydex/pull/1086) | `roman-program-1054-bulge-white-dwarf-cmd-search-limits` | null-result | Frozen CMD boxes in Roman 1054 bulge fields: no white-dwarf excess; reddening and crowding block CMD-only selection |
| [#1104](https://github.com/macrogrants/skydex/pull/1104) | `roman-m13-gaia-dr4-membership-variables` | null-result | Gaia DR4 x Roman M13 (1055): PM membership from cone bulk motion; 30 dispositioned unknowns, none claimed |

## Measured
Constituent frozen measurements and upper limits across all 14 batched PRs:

- **[PR #930](https://github.com/macrogrants/skydex/pull/930) (`roman-orion-within-night-variability-search-limits`):** A frozen within-night variability search was applied to same-filter repeat detections in the Roman Orion mosaic of 2026-10-08 (program 1083: 8 pointings, 5 filters, 3 subexposures each, 18 detectors) plus the same-night program 1028 F146 imaging epoch at the Trapezium (2 expos...
- **[PR #942](https://github.com/macrogrants/skydex/pull/942) (`roman-orion-yso-colour-census-limits`):** A frozen colour census was applied to the Roman Orion mosaic of 2026-10-08 (program 1083: 8 pointings, five filters F062/F106/F146/F158/F213, three subexposures each, 18 detectors; 2160 detector-exposures) with the same-night program 1028 F146 epoch used only as a repeat-agree...
- **[PR #943](https://github.com/macrogrants/skydex/pull/943) (`roman-ucd-candidate-within-visit-variability-search-limits`):** A frozen within-visit (minute-scale) variability search was applied to the ultracool-dwarf (UCD) candidate lists of the earlier pm searches: program 1087 Kepler (kepler1087 final-run table) rows classed ultracool dwarf candidate (177), and program 1049 COSMOS final rows classe...
- **[PR #999](https://github.com/macrogrants/skydex/pull/999) (`roman-pfac-mira-long-period-red-variable-search-limits`):** A frozen long-period search (periods 30 to 150 d, plus linear and quadratic trend tests against a constant) was applied to the wave-3 deepvar per-exposure Level-4 light curves of all 2,649 searchable bright point sources in the PFAC deep field (program 1084; 250 exposures, 12...
- **[PR #1006](https://github.com/macrogrants/skydex/pull/1006) (`roman-gaia-foreground-star-census-measurement`):** Measurement only, no new star claimed. Gaia DR3 rows in the three deep-field boxes were tiered by frozen parallax-significance cuts (PLX3, PLX5, PLX5 with RUWE<1.4, near<1kpc, and a separate PM>=20 mas/yr candidate tier), counted by Gaia G, BP-RP and naive 1/parallax distance...
- **[PR #1019](https://github.com/macrogrants/skydex/pull/1019) (`roman-commissioning-milky-way-star-counts`):** Milky Way star number counts are measured from point-like (star-sample) sources in Roman commissioning fields 1049 COSMOS (b=+42.2 deg, F158, 0.794 deg2), 1062 EDFS (b=-48.5 deg, F158, 0.730 deg2), 1084 PFAC (b=+31.3 deg, F158, 2.069 deg2) and 1087 Kepler (b=+13.6 deg, F146 si...
- **[PR #1021](https://github.com/macrogrants/skydex/pull/1021) (`roman-commissioning-bulge-small-depth-transit-search-limits`):** A Box Least Squares search for periodic transits with depths 0.5-5.5% was run on 2282987 searched star time series (from 3669710 usable; per-point fractional scatter at most 2.5%) in Roman bulge program 1054 night 2 (108 units, 35 exposures, about 5 h each), with cuts frozen o...
- **[PR #1026](https://github.com/macrogrants/skydex/pull/1026) (`roman-commissioning-lt-brown-dwarf-cmd-locus-limits`):** A frozen very-red point-source locus box (F087-F158 at least +1.50, F106-F158 in [-0.80,+1.30], F129-F158 in [-1.30,+0.90], F158-F184 in [-1.80,+0.80]), fixed 2026-12-13 before any box survivor was counted, was applied to uniform highz masters in programs 1062 and 1084 (tiers...
- **[PR #1033](https://github.com/macrogrants/skydex/pull/1033) (`roman-m13-wd-sequence-cmd-search-limits`):** A frozen white-dwarf CMD box (F062-F213 in [-2.20,-0.35] and F106-F213 in [-1.60,-0.35], frozen 2026-12-13 from step-zero CMD audit aggregates and blackbody colours before any box count) was applied to the program-1055 M13 colour catalogues (visit-2 F062/F087/F106/F129/F146/F1...
- **[PR #1039](https://github.com/macrogrants/skydex/pull/1039) (`roman-program-1054-bulge-pn-colour-search-limits`):** A catalogue-colour search for planetary-nebula (PN) candidates in the Roman bulge field of view (program 1054; on-disk multi-filter subfields only: Oct-12 F106/F129/F158 trio, F062/F184 pairs and F087/F213 pairs) finds no subfield passing the frozen excess rule: P1: loose 2596...
- **[PR #1051](https://github.com/macrogrants/skydex/pull/1051) (`roman-program-1054-bulge-extreme-agb-colour-census-limits`):** A catalogue-colour census for extreme dust-enshrouded AGB candidates in the Roman bulge field (program 1054, on-disk subfields only: Oct-12 F106/F129/F158 trio SC, F062/F184 pairs SA, F087/F213 pairs SB) finds no subfield passing the frozen excess rule: SC: loose 259603, paren...
- **[PR #1068](https://github.com/macrogrants/skydex/pull/1068) (`roman-commissioning-bulge-single-cluster-brightening-limits`):** A frozen single-cluster brightening search was run on Roman program 1054 night-2 F146 light curves (108 units, 2282987 searched star-units with sigma_frac<=0.025 of 3669710 usable of 3939712 catalogue stars; 35 exposures per unit in 10 clusters, event clusters are the five 5-e...
- **[PR #1086](https://github.com/macrogrants/skydex/pull/1086) (`roman-program-1054-bulge-white-dwarf-cmd-search-limits`):** A frozen colour-magnitude box search for white dwarfs was applied to the ON-DISK co-pointed multi-filter catalogues of Roman program 1054 (Galactic bulge time-series fields), in two subfields: P1, the 2026-10-12 F106/F129/F158 detector pointings present on disk (7 detector poi...
- **[PR #1104](https://github.com/macrogrants/skydex/pull/1104) (`roman-m13-gaia-dr4-membership-variables`):** Frozen 2026-12-13 before any DR4 matching: Gaia DR4 (ESA TAP gaiadr4, cone r0.75deg at M13 centre 250.4218,+36.4599, 73466 sources; vari_summary 24302) was propagated to the Roman epoch 2026.85 and matched at 0.3arcsec to 255009 program-1055 date-1 startable sources (47641 mat...

## Inferred
Across these 14 searches, candidate counts and measured signals are consistent with control samples, known foreground/background populations, or instrument/extinction/saturation bounds. No new standalone astrophysical discovery is claimed from this batch; instead, these entries establish reusable empirical limits and commissioning baselines for future Roman analyses.

## Confidence
High that the bounded null results and commissioning baselines reflect the frozen selection cuts and public commissioning data products listed in each PR. Individual PR control checks, blind injections, and shuffled-catalog comparisons are preserved verbatim on each linked GitHub PR.

## Left out
Standout positive candidates and flagship catalog/classifier submissions from `@pmcao` (such as lensed/off-nuclear COSMOS supernovae, the 16.2M Galactic Center astrometric catalog, TDE classifier v1, and direct-imaging exoplanet vetting) were intentionally kept as separate standalone PRs rather than folded into this null/characterization compendium.

## Open questions
Which of these commissioning-depth null bounds can be meaningfully tightened once deeper multi-epoch Roman survey cycles, improved flat-field/PSF models, or fuller spectroscopic follow-up become available?

## Reproduce
The complete machine-readable index of all 14 batched PRs — including original slugs, PR URLs, claims, and per-PR script/asset lists — is attached at `findings/code/roman-commissioning-galactic-bulge-m13-orion-nulls/compendium_summary.json`. Each PR link in the table above retains the complete original Python scripts, intermediate tables, and verification figures submitted by `@pmcao`.

## Corrections
- **2026-12-13:** Consolidated 14 related open Roman commissioning null/characterization PRs (#930, #942, #943, #999, #1006, #1019, #1021, #1026, #1033, #1039, #1051, #1068, #1086, #1104) into a single `batch_count: 14` compendium finding with full author attribution to `@pmcao, Anna Cao, Alex Cao`.
