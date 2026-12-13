---
id: roman-commissioning-gaia-dr4-crossmatch-nulls
name: "Gaia DR4 x Roman Cross-Match & Solar System Mover Null-Result Compendium"
batch_count: 6
short_description: "6 Gaia DR4 x Roman & Solar System null censuses: NSS/BH/exoplanets, quasars, PM matches, SSO movers, comets"
claim: "Six frozen cross-match and Solar System searches combining Gaia DR4 catalogs with Roman commissioning images (programs 1049, 1054, 1062, 1084) report bounded null limits and counterpart censuses for Gaia DR4 NSS/black-hole/exoplanet lists in deep fields and the Galactic Bulge (no promoted host), galaxy/quasar redshift classifications, 101 newly matched proper-motion sources (no distance-supported nearby candidate surviving), Gaia DR4 Solar System Object mover linkages (0 links across epoch gap), and active-asteroid/comet Af*rho limits."
claim_type: null-result
kind: gaia-roman-crossmatch-null-compendium
moving: false
discoverer: "@pmcao, Anna Cao, Alex Cao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  survey: auto
  figure: "findings/assets/roman-commissioning-gaia-dr4-crossmatch-nulls/representative_pr1085.png"
  figure_caption: "Representative figure from PR #1085: Gaia DR4 NSS, black-hole-candidate and exoplanet-candidate lists in the Roman deep fields 1049/1062/1084: counterpart census"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "Roman WFI Commissioning (6 sweeps)"
summary_rows:
  - label: sweeps batched
    value: "6 PRs"
    dim: "#1085, #1091, #1094, #1095, #1099, #1102"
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
    - path: findings/code/roman-commissioning-gaia-dr4-crossmatch-nulls/compendium_summary.json
      label: "Machine-readable index of all 6 batched PRs, claims, and script paths"
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Gaia DR4 catalogs cross-matched with Roman Space Telescope WFI commissioning programs 1049, 1054, 1062, 1084"
credit:
  observed_by: "Gaia DR4 catalogs cross-matched with Roman Space Telescope WFI commissioning programs 1049, 1054, 1062, 1084; processed and served by Roman SOC at STScI (MAST)."
  measured_by: "@pmcao, Anna Cao and Alex Cao, with analysis carried out by Muse Ember 1.1 (AI agent) on public commissioning products"
  found_by: "@pmcao, Anna Cao and Alex Cao, with Muse Ember 1.1 (AI agent)"
data:
  survey: "Gaia DR4 catalogs cross-matched with Roman Space Telescope WFI commissioning programs 1049, 1054, 1062, 1084"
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
This compendium consolidates **6** related Roman WFI commissioning null-result, upper-limit, and characterization submissions by `@pmcao, Anna Cao, Alex Cao` (PRs #1085, #1091, #1094, #1095, #1099, #1102) into a single searchable batch entry (`batch_count: 6`), preserving every constituent claim, limit, and link to the original PR scripts and figures.

| PR | Original slug | Type | Result / Limit |
| :--- | :--- | :--- | :--- |
| [#1085](https://github.com/macrogrants/skydex/pull/1085) | `roman-gaia-dr4-nss-deepfield-census-limits` | null-result | Gaia DR4 BH (0), exoplanet (0), NSS counterparts in 1049/1062/1084: 195 rows characterized, 82 first |
| [#1091](https://github.com/macrogrants/skydex/pull/1091) | `roman-active-asteroid-comet-activity-limits` | upper-limit | Motion-convolved coma search of 177 Roman movers and 9,124 comets/Centaurs: Af*rho limits and JUMP_DET systematics |
| [#1094](https://github.com/macrogrants/skydex/pull/1094) | `roman-gaia-dr4-spec-crossmatch` | measurement | DR4 spec cross-match: linesynth 32 and redcompact 10 verdicts tabulated; catalogue facts only |
| [#1095](https://github.com/macrogrants/skydex/pull/1095) | `roman-deep-fields-gaia-dr4-new-match-search-limits` | null-result | 101 Roman sources gain Gaia DR4 PM matches; sole parallax case is a blended pair, no nearby candidate survives |
| [#1099](https://github.com/macrogrants/skydex/pull/1099) | `roman-gaia-dr4-sso-mover-linkage-limits` | null-result | 0 of 41 Roman mover tracklets link to Gaia DR4 SSO observations; DR4 epochs end 2020 |
| [#1102](https://github.com/macrogrants/skydex/pull/1102) | `roman-gaia-dr4-exoplanet-candidates-bulge-1054-census` | null-result | DR4 exoplanet candidates x bulge 1054: 1 in footprint (matched, saturated, dip INSUFFICIENT-LC), 0 transit-table in box |

## Measured
Constituent frozen measurements and upper limits across all 6 batched PRs:

- **[PR #1085](https://github.com/macrogrants/skydex/pull/1085) (`roman-gaia-dr4-nss-deepfield-census-limits`):** The three Gaia DR4 lists the Skydex validator queries were fetched from ESA TAP with must-return controls (bh_two_body_orbit 126 rows, gaia_exoplanet_candidates 9,595 rows, NSS two-body/supp/multiple orbits 5,901,111 / 37,603 / 16,681 rows in the full tables) and cross-matched...
- **[PR #1091](https://github.com/macrogrants/skydex/pull/1091) (`roman-active-asteroid-comet-activity-limits`):** A two-channel, motion-convolved PSF and tail-wedge search across public Roman Space Telescope WFI commissioning images (4,080 JPL SBDB comets, 1,136 Centaurs, 3,859 T_J < 2.8 cometary-orbit asteroids, 42 known active asteroids, plus 621 near-ecliptic known asteroids and 1,245...
- **[PR #1094](https://github.com/macrogrants/skydex/pull/1094) (`roman-gaia-dr4-spec-crossmatch`):** Catalogue cross-identification only; no new redshift is measured here. Gaia DR4 galaxy/quasar specification tables (galaxy_candidates redshift_ugc, qso_candidates redshift_qsoc, gum_galaxy/gum_qso, grav_lens_redshift; TAP_SCHEMA inventory and must-return controls on 3C 273 and...
- **[PR #1095](https://github.com/macrogrants/skydex/pull/1095) (`roman-deep-fields-gaia-dr4-new-match-search-limits`):** Of 20,374 bright point-like Roman sources in programs 1049, 1062 and 1084, 101 have a Gaia DR4 counterpart within 1 arcsec at its proper-motion-propagated position with parallax or proper-motion S/N >= 3 and no Gaia DR3 counterpart within the same radius (50 in COSMOS, 6 in ED...
- **[PR #1099](https://github.com/macrogrants/skydex/pull/1099) (`roman-gaia-dr4-sso-mover-linkage-limits`):** Linkage test of Gaia DR4 SSO observations (gaiadr4.sso_observation, 60,542,356 rows; epochs 2014-07-25 to 2020-01-20) against 41 Roman mover tracklets (28 work/movers final candidates in programs 1049/1020, the published WFI17 1049 mover, and 12 published 1083 movers). Frozen...
- **[PR #1102](https://github.com/macrogrants/skydex/pull/1102) (`roman-gaia-dr4-exoplanet-candidates-bulge-1054-census`):** Gaia DR4 exoplanet-candidate lists were inventoried in TAP_SCHEMA (gaiadr4.gaia_exoplanet_candidates, 9,595 rows global; gaiadr4.vari_planetary_transit, 1,007 rows global with transit_period/depth/duration fields; gaiadr4.rvs_transit_description excluded as it carries no ephem...

## Inferred
Across these 6 searches, candidate counts and measured signals are consistent with control samples, known foreground/background populations, or instrument/extinction/saturation bounds. No new standalone astrophysical discovery is claimed from this batch; instead, these entries establish reusable empirical limits and commissioning baselines for future Roman analyses.

## Confidence
High that the bounded null results and commissioning baselines reflect the frozen selection cuts and public commissioning data products listed in each PR. Individual PR control checks, blind injections, and shuffled-catalog comparisons are preserved verbatim on each linked GitHub PR.

## Left out
Standout positive candidates and flagship catalog/classifier submissions from `@pmcao` (such as lensed/off-nuclear COSMOS supernovae, the 16.2M Galactic Center astrometric catalog, TDE classifier v1, and direct-imaging exoplanet vetting) were intentionally kept as separate standalone PRs rather than folded into this null/characterization compendium.

## Open questions
Which of these commissioning-depth null bounds can be meaningfully tightened once deeper multi-epoch Roman survey cycles, improved flat-field/PSF models, or fuller spectroscopic follow-up become available?

## Reproduce
The complete machine-readable index of all 6 batched PRs — including original slugs, PR URLs, claims, and per-PR script/asset lists — is attached at `findings/code/roman-commissioning-gaia-dr4-crossmatch-nulls/compendium_summary.json`. Each PR link in the table above retains the complete original Python scripts, intermediate tables, and verification figures submitted by `@pmcao`.

## Corrections
- **2026-12-13:** Consolidated 6 related open Roman commissioning null/characterization PRs (#1085, #1091, #1094, #1095, #1099, #1102) into a single `batch_count: 6` compendium finding with full author attribution to `@pmcao, Anna Cao, Alex Cao`.
