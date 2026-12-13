---
id: roman-commissioning-lmc-stellar-nulls
name: "Roman LMC Stellar Population & Variability Null-Result Compendium"
batch_count: 12
short_description: "12 saturation-audited Roman LMC null searches: Be stars, Miras, PNe, Cepheids, WR, RR Lyrae, RSGs, YSOs, Gaia DR4"
claim: "Twelve frozen saturation-audited colour, CMD, and variability searches across Roman LMC commissioning programs 1018 and 1006 establish scoped null limits and control baselines for Be stars, long-trend Miras, planetary nebulae, Wolf-Rayet stars, red supergiants, YSOs, RR Lyrae, Cepheid instability-strip/two-epoch variability, bar-vs-disc horizontal-branch structure, and Gaia DR4 variable and NSS/black-hole cone cross-matches."
claim_type: null-result
kind: lmc-stellar-null-compendium
moving: false
discoverer: "@pmcao, Anna Cao, Alex Cao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  survey: auto
  figure: "findings/assets/roman-commissioning-lmc-stellar-nulls/representative_pr1016.png"
  figure_caption: "Representative figure from PR #1016: LMC Cepheid instability-strip CMD census via 1006 colours: measurement (saturation-audited)"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "Roman WFI Commissioning (12 sweeps)"
summary_rows:
  - label: sweeps batched
    value: "12 PRs"
    dim: "#929, #933, #946, #1016, #1025, #1037, #1041, #1053, #1063, #106..."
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
    - path: findings/code/roman-commissioning-lmc-stellar-nulls/compendium_summary.json
      label: "Machine-readable index of all 12 batched PRs, claims, and script paths"
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman Space Telescope WFI LMC commissioning programs 1018 and 1006, with OGLE and Gaia DR4 cross-checks"
credit:
  observed_by: "Roman Space Telescope WFI LMC commissioning programs 1018 and 1006, with OGLE and Gaia DR4 cross-checks; processed and served by Roman SOC at STScI (MAST)."
  measured_by: "@pmcao, Anna Cao and Alex Cao, with analysis carried out by Muse Ember 1.1 (AI agent) on public commissioning products"
  found_by: "@pmcao, Anna Cao and Alex Cao, with Muse Ember 1.1 (AI agent)"
data:
  survey: "Roman Space Telescope WFI LMC commissioning programs 1018 and 1006, with OGLE and Gaia DR4 cross-checks"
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
This compendium consolidates **12** related Roman WFI commissioning null-result, upper-limit, and characterization submissions by `@pmcao, Anna Cao, Alex Cao` (PRs #929, #933, #946, #1016, #1025, #1037, #1041, #1053, #1063, #1065, #1078, #1081) into a single searchable batch entry (`batch_count: 12`), preserving every constituent claim, limit, and link to the original PR scripts and figures.

| PR | Original slug | Type | Result / Limit |
| :--- | :--- | :--- | :--- |
| [#929](https://github.com/macrogrants/skydex/pull/929) | `roman-commissioning-lmc-be-colour-search-limits` | null-result | LMC 1018 Be colour search: no H-alpha proxy exists; red-excess box tested against known Be stars and controls |
| [#933](https://github.com/macrogrants/skydex/pull/933) | `roman-lmc-mira-long-trend-search-limits` | null-result | Cross-epoch long-trend search in LMC 1018: 0 passers in 55-star parent; saturation/baseline limits |
| [#946](https://github.com/macrogrants/skydex/pull/946) | `roman-lmc-pn-colour-search-limits` | null-result | LMC PN colour search via 1006: known-PN recovery 0/12 in frozen box; HII/Be degeneracy, no candidates |
| [#1016](https://github.com/macrogrants/skydex/pull/1016) | `roman-lmc-cepheid-instability-strip-cmd-census-measurement` | null-result | LMC Cepheid strip CMD census (1006 colours, no periods): 499528 unsaturated strip sources; bright Cepheids saturated |
| [#1025](https://github.com/macrogrants/skydex/pull/1025) | `roman-lmc-wolf-rayet-colour-census-limits` | null-result | LMC WR colour census (1006 colours): 10 unsaturated box passers, shuffle 1326; bright WR tier saturated |
| [#1037](https://github.com/macrogrants/skydex/pull/1037) | `roman-lmc-rr-lyrae-search-limits` | null-result | LMC RR Lyrae search limits: 670/742 OGLE recovered blind, 0 new claim-ready |
| [#1041](https://github.com/macrogrants/skydex/pull/1041) | `roman-lmc-red-supergiant-bright-cmd-census-limits` | null-result | LMC bright-red RSG diagnostic census (F158<18): saturated counts measured, no per-star claims |
| [#1053](https://github.com/macrogrants/skydex/pull/1053) | `roman-lmc-yso-colour-variability-census-limits` | null-result | LMC YSO census 1006+1018: 976 red-excess, CV 4 vs shuffle 5, 0 candidates |
| [#1063](https://github.com/macrogrants/skydex/pull/1063) | `roman-lmc-bar-disc-cmd-census-measurement` | null-result | LMC bar-vs-disc slice census (1018/1006): HB fraction equal bar vs rotated; other differences footprint-confounded |
| [#1065](https://github.com/macrogrants/skydex/pull/1065) | `roman-program-1018-known-cepheid-two-epoch-variability-measurement` | null-result | 1018 known Cepheids: two-epoch Dmag vs OGLE phase; unsaturated n=2, saturated slope 0.35+/-0.15 |
| [#1078](https://github.com/macrogrants/skydex/pull/1078) | `roman-lmc-gaia-dr4-variable-correlation-measurement` | measurement | DR4 vars in Roman LMC footprint: 2382 unexplained, 53 pass SIMBAD gate; RR/Cepheid box recovery |
| [#1081](https://github.com/macrogrants/skydex/pull/1081) | `roman-lmc-gaia-dr4-nss-bh-cone-measurement` | measurement | DR4 NSS/BH/RV in LMC cone x Roman 1018/1006: 72 rows, 0 BH, 1 saturation-caveated anomaly candidate |

## Measured
Constituent frozen measurements and upper limits across all 12 batched PRs:

- **[PR #929](https://github.com/macrogrants/skydex/pull/929) (`roman-commissioning-lmc-be-colour-search-limits`):** A catalogue-colour search for Be / emission-line star candidates in the Roman LMC field (program 1018 footprint; colours from the overlapping program-1006 pointing on 2026-11-09) finds 1667 frozen-box passers from 690,817 parent sources, against shifted-box, blue-mirror and co...
- **[PR #933](https://github.com/macrogrants/skydex/pull/933) (`roman-lmc-mira-long-trend-search-limits`):** BASELINE FIRST: the 1018 F146 visit-mean epochs are 12.598 d apart (Date A median MJD 61361.820, 216 exposures over 6.88 h on 2026-11-17; Date B median MJD 61374.417, 648 exposures over 21.21 h on 2026-11-29/30; full span 13.182 d), and with the program-1006 F146 epoch (median...
- **[PR #946](https://github.com/macrogrants/skydex/pull/946) (`roman-lmc-pn-colour-search-limits`):** A catalogue-colour search for planetary-nebula (PN) candidates in the Roman LMC field (program 1018 footprint; colours from the overlapping program-1006 pointing on 2026-11-09) finds 125 frozen-box passers from 955,855 parent sources (blue parent 68591), against shifted-box, b...
- **[PR #1016](https://github.com/macrogrants/skydex/pull/1016) (`roman-lmc-cepheid-instability-strip-cmd-census-measurement`):** A catalogue-level colour-magnitude census of the Cepheid instability-strip region was measured in the Roman LMC field (program 1018, F146 only) using program-1006 eight-filter colours restricted to the 1018 footprint, with rules frozen on 2026-12-13 before any strip box was co...
- **[PR #1025](https://github.com/macrogrants/skydex/pull/1025) (`roman-lmc-wolf-rayet-colour-census-limits`):** A saturation-audited Wolf-Rayet colour census was measured in the Roman LMC field (program 1018, F146 only; colours from program 1006 visit 01001001 idx 047), with rules frozen on 2026-12-13 before any WR box was counted. The step-zero audit re-measures the lmcrgb saturation w...
- **[PR #1037](https://github.com/macrogrants/skydex/pull/1037) (`roman-lmc-rr-lyrae-search-limits`):** A frozen RR Lyrae search of the Roman program 1018 LMC field (date B 2026-11-29/30, 21.2 h, F146) was run on a horizontal-branch box (F146 19.0-20.6, F062-F158 -0.90 to +0.30, at LMC distance modulus 18.48 M_F146 0.52-2.12) of 46666 searched stars, periods 0.20-0.90 d, a range...
- **[PR #1041](https://github.com/macrogrants/skydex/pull/1041) (`roman-lmc-red-supergiant-bright-cmd-census-limits`):** A catalogue-level bright-red census was measured in the Roman LMC field (program 1018, F146 only) using program-1006 eight-filter colours restricted to the 1018 footprint, with rules frozen on 2026-12-13 before the bright box was counted. This entry is the bright complement of...
- **[PR #1053](https://github.com/macrogrants/skydex/pull/1053) (`roman-lmc-yso-colour-variability-census-limits`):** A frozen red-excess colour census plus 1018 cross-epoch variability search for young stellar object (YSO) candidates in the Roman LMC field (program 1018 footprint; colours from the overlapping program-1006 pointing on 2026-11-09) selects 976 colour passers (807 strong) from 5...
- **[PR #1063](https://github.com/macrogrants/skydex/pull/1063) (`roman-lmc-bar-disc-cmd-census-measurement`):** A catalogue-level bar-versus-disc census was measured in the Roman LMC field (program 1018 F146 plus program 1006 colours) with geometry and boxes frozen on 2026-12-12 before any regional CMD count, reusing read-only the whole-field RGB box G of the earlier RGB/AGB census and...
- **[PR #1065](https://github.com/macrogrants/skydex/pull/1065) (`roman-program-1018-known-cepheid-two-epoch-variability-measurement`):** For OGLE/VMC Cepheids matched in the Roman program 1018 footprint, the observed epoch-B-minus-A F146 delta-magnitude (median separation 12.597 d) was compared with the delta predicted from published OGLE periods, times of maximum and I-band amplitudes (sinusoid predictions, ex...
- **[PR #1078](https://github.com/macrogrants/skydex/pull/1078) (`roman-lmc-gaia-dr4-variable-correlation-measurement`):** Measurement and limits, no new variable claimed. Gaia DR4 variable tables were correlated with the Roman LMC program 1018 footprint plus 1006 colours (TAP queries 2026-12-13, canary-checked, cached). Of the DR4 variables in the footprint, 2382 pass the frozen unexplained-objec...
- **[PR #1081](https://github.com/macrogrants/skydex/pull/1081) (`roman-lmc-gaia-dr4-nss-bh-cone-measurement`):** Gaia DR4 non-single-star, black-hole-candidate and RV orbital tables were inventoried through TAP_SCHEMA (reusing the cached muse_gaia4nss inventory read-only for the six deep-field tables) and queried in a frozen 0.65-degree cone at (80.282573,-69.482153) around the Roman pro...

## Inferred
Across these 12 searches, candidate counts and measured signals are consistent with control samples, known foreground/background populations, or instrument/extinction/saturation bounds. No new standalone astrophysical discovery is claimed from this batch; instead, these entries establish reusable empirical limits and commissioning baselines for future Roman analyses.

## Confidence
High that the bounded null results and commissioning baselines reflect the frozen selection cuts and public commissioning data products listed in each PR. Individual PR control checks, blind injections, and shuffled-catalog comparisons are preserved verbatim on each linked GitHub PR.

## Left out
Standout positive candidates and flagship catalog/classifier submissions from `@pmcao` (such as lensed/off-nuclear COSMOS supernovae, the 16.2M Galactic Center astrometric catalog, TDE classifier v1, and direct-imaging exoplanet vetting) were intentionally kept as separate standalone PRs rather than folded into this null/characterization compendium.

## Open questions
Which of these commissioning-depth null bounds can be meaningfully tightened once deeper multi-epoch Roman survey cycles, improved flat-field/PSF models, or fuller spectroscopic follow-up become available?

## Reproduce
The complete machine-readable index of all 12 batched PRs — including original slugs, PR URLs, claims, and per-PR script/asset lists — is attached at `findings/code/roman-commissioning-lmc-stellar-nulls/compendium_summary.json`. Each PR link in the table above retains the complete original Python scripts, intermediate tables, and verification figures submitted by `@pmcao`.

## Corrections
- **2026-12-13:** Consolidated 12 related open Roman commissioning null/characterization PRs (#929, #933, #946, #1016, #1025, #1037, #1041, #1053, #1063, #1065, #1078, #1081) into a single `batch_count: 12` compendium finding with full author attribution to `@pmcao, Anna Cao, Alex Cao`.
