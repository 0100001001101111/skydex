---
id: gaia-dr4-voparquet-tperiastron-schema-audit
name: "ESA Gaia DR4 Orbital Tables: +2,739.375-Day VOParquet <TIMESYS> Defect & TAP arg_periastron2 Unit Error"
short_description: "Gaia DR4 orbital VOParquet XML tags J2017.5 t_periastron as J2010.0 (+2739.375 d, 6.59M rows) & arg_periastron2 km/s"
claim: "Across all 7 official ESA Gaia DR4 orbital VOParquet tables (6,595,803 primary orbital solutions), the embedded IVOA VOTable-Parquet v1.0 XML header binds t_periastron* to <TIMESYS timeorigin='2455197.5'> (J2010.0 TCB), whereas numerical values are referenced to J2017.5 TCB (JD 2457936.875) — an exact +2,739.375-day contradiction verified empirically on 14 eccentric orbits (Delta chi2 = +3,166,037; Gaia BH1 AL RMS 1.586 -> 0.036 mas). In addition, 1,188,430 eclipse_time_* rows in NssTwoBodyOrbit omit ref= despite using J2017.5, and both the upstream Gaia DR4 TAP Data Model and VOParquet XML declare unit='km / s' (km.s**-1) on arg_periastron2 and arg_periastron2_error across 2,623 rows storing degrees."
claim_type: archival audit
kind: data-release-schema-defect
uat:
  - Astrometry
  - Astronomy databases
  - Binary stars
moving: false
discoverer: "River Baig (@AlchemistChaos)"
discovered_date: "2026-12-19"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-voparquet-tperiastron-schema-audit/figure.webp
  figure_caption: "Phase-folded Gaia DR4 RVS radial velocities for four benchmark binaries (Gaia BH4, SB1 P=22.1 d, AstroSpectroSB1 P=726 d, and Gaia BH3) comparing published orbital models under the XML-declared J2010.0 origin (dashed red) versus true J2017.5 (solid blue); the 8-orbit weighted mean offset is +2,739.37505 +/- 0.00336 d (+0.02 sigma from exact J2017.5 - J2010.0, Sum Delta chi2 = 2,322,575; 14-orbit expanded proof Delta chi2 = +3,166,037)."
coords: null
identifiers:
  - "ESA Gaia DR4 NssTwoBodyOrbit / NssTwoBodyOrbitSupp / BhTwoBodyOrbit / RvsTwoBodyOrbit / NssMultipleOrbits / NssMultipleOrbitsSupp / RvCombinedOrbitalSolutions"
summary_rows:
  - label: Primary defect
    value: "t_periastron* XML J2010.0 vs true J2017.5 (+2,739.375 d)"
    dim: "all 7 official orbital VOParquet tables (6,595,803 primary rows; 99.9994% inside [-P/2, +P/2] around J2017.5, 34 VIMO rows)"
  - label: Empirical proof
    value: "Delta chi2_RV = +3,166,037.03 (14/14 orbits unanimous)"
    dim: "fitted shift +2,739.37505 +/- 0.00336 d (+4.6 s); Gaia BH1 AL RMS 1.586 -> 0.036 mas (Delta chi2_AL = +40,813.5)"
  - label: Bonus defect A
    value: "eclipse_time_primary/secondary omit ref= (1,188,430 rows)"
    dim: "NssTwoBodyOrbit (0 in _supp); 96.45% positive, tied to t_periastron at median |Delta phi| = 0.00000 across 1.14M circular EBs"
  - label: Bonus defect B
    value: "arg_periastron2* labeled 'km / s' in TAP + VOParquet XML"
    dim: "2,623 rows in NssMultipleOrbits* storing degrees [0, 360); max(err) = 572,957,786,112 = 10^10 rad * 180/pi"
  - label: Community advisory
    value: "DR4 ipd_gof_harmonic_amplitude ~41.5x larger than DR3"
    dim: "45.7% of clean RUWE < 1.2 DR4 stars exceed classic DR3 0.15 blend threshold; EpochAstrometryGoldenSample omits <TIMESYS>"
reproduce:
  command: "python3 findings/code/gaia-dr4-voparquet-tperiastron-schema-audit/reproduce_dr4_tperi_bug.py"
  files:
    - path: findings/code/gaia-dr4-voparquet-tperiastron-schema-audit/reproduce_dr4_tperi_bug.py
      label: Standalone live ESA CDN77 VOParquet XML & 8-orbit empirical reproducer (~40 s)
    - path: findings/code/gaia-dr4-voparquet-tperiastron-schema-audit/repro_results.json
      label: Structured empirical verification output JSON
    - path: findings/code/gaia-dr4-voparquet-tperiastron-schema-audit/esa_voparquet_xml_extract.txt
      label: Verbatim IVOA.VOTable-Parquet.content XML extracts from official ESA shards
  repo: "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.0.0"
  data_inputs: "Official ESA Gaia DR4 CDN77 VOParquet shards verified against ESA _MD5SUM.txt plus ARI Heidelberg / ASI-SSDC Gaia DR4 TAP schemas. Offline 5-second verification archive: doi:10.5281/zenodo.25403308."
credit:
  observed_by: "ESA Gaia (DPAC)"
  measured_by: "River Baig (with Google Antigravity / Gemini 4 Neon)"
  found_by: "River Baig (triple-blind multi-lane verification & fresh blind audit)"
data:
  survey: "Gaia DR4"
  release: "Gaia DR4 (Dec 2026)"
  usage_rules: "Public ESA Gaia DR4 VOParquet and TAP metadata."
known_check:
  date: "2026-12-19"
  sources:
    - "ESA Gaia DR4 Known Issues page (cosmos.esa.int)"
    - "arXiv, Zenodo, GitHub, Skydex"
  result: "Unreported on ESA Gaia DR4 Known Issues, arXiv, Zenodo, and Skydex as of 2026-12-19."
reported_to: "Prepared for ESA Gaia Helpdesk (gaia-helpdesk@esa.int) & Zenodo doi:10.5281/zenodo.25403308 (2026-12-19)"
---

## Plain-language summary
The numerical orbital times in ESA's new Gaia DR4 catalog are completely accurate, but their machine-readable VOParquet XML file headers label 6.59 million periastron timestamps with the wrong reference date (`J2010.0` instead of `J2017.5`) — silently shifting phase-folded orbits by exactly 7.5 years (`+2,739.375 days`) in standards-compliant astronomy parsers. We also document missing time-reference tags on 1.19 million eclipsing-binary crossing times and an upstream TAP/XML unit error declaring a degree-valued orbital angle (`arg_periastron2`) in `km / s`.

## Introduction
Gaia DR4 ships official binary and black-hole orbital tables as IVOA VOParquet v1.0 files embedding normative `<TIMESYS>` metadata alongside epoch radial velocities and astrometry that use the `J2010.0` (`JD 2455197.5`) time origin. Automated pipelines combining DR4 catalog orbits with DR4 epoch telemetry or ground-based spectroscopy rely directly on those headers.

## Methods
We extracted verbatim `IVOA.VOTable-Parquet.content` headers directly from untouched official ESA CDN77 Parquet shards verified against ESA's `_MD5SUM.txt`, checked all 6,595,803 primary orbital rows across the 7 orbital tables, and inspected ARI Heidelberg and ASI/SSDC Gaia DR4 TAP schemas. To test the numerical zero-point empirically with zero free orbital parameters, we phase-folded 14 eccentric Gaia DR4 orbits (spanning `BhTwoBodyOrbit`, `NssTwoBodyOrbit`, `NssTwoBodyOrbitSupp`, `RvsTwoBodyOrbit`, and `NssMultipleOrbits`, including Gaia BH1, BH2, BH3, and BH4) against 531 clean DR4 RVS epochs and 1D along-scan astrometry, scanning constant time offsets across a 27.4-year baseline.

## Results
| Table / Column Defect | Scope | XML / TAP Metadata | True Numerical Convention | Proof Metric |
| :--- | :--- | :--- | :--- | :--- |
| `t_periastron*` (7 orbital tables) | `6,595,803` primary rows | `timeorigin="2455197.5"` (`J2010.0`) | `JD 2457936.875` (`J2017.5`, `+2,739.375 d`) | `Delta chi2_RV = +3,166,037.03` (`+2739.37505 +/- 0.00336 d`) |
| `eclipse_time_primary/secondary` | `1,188,430` rows (`NssTwoBodyOrbit`) | `ref=` omitted (sole `<TIMESYS>` is `J2010.0`) | `J2017.5` (`96.45%` positive) | `median(|Delta phi|) = 0.00000` across `1.14M` circular EBs |
| `arg_periastron2` & `_error` | `2,623` rows (`NssMultipleOrbits*`) | `unit="km / s"` (`km.s**-1`) in TAP + XML | Degrees `[0.000, 359.744]` | `max(err) = 572,957,786,112 = 10^10 rad * 180/pi` |

In Gaia BH1 along-scan astrometry, evaluating the published orbit with the XML header's `J2010.0` origin inflates residuals from `0.036 mas` to `1.586 mas` (`Delta chi2_AL = +40,813.5`). The non-modular Gaia BH3 orbit (`P = 4253 d`) and a 27.4-year multi-orbit scan uniquely isolate `J2017.5` over every competing Gaia epoch (`J2010.0`, `DR1`–`DR3`, `J2017.0`, `J2018.0`) by `Delta chi2 > 104,000`. As an auxiliary advisory for DR4 binary hunters, matched clean stars (`RUWE < 1.2`) show `ipd_gof_harmonic_amplitude` shifted upward by `~41.5x` relative to DR3 (`45.7%` exceed the classic DR3 `0.15` blend threshold), and `EpochAstrometryGoldenSample` omits `<TIMESYS>`.

## Discussion
The stored numerical orbital elements in Gaia DR4 are sound (`99.9994%` of primary `t_periastron / P` values lie symmetrically in `[-0.5, +0.5]` around `J2017.5`, with `34` `VIMO` exceptions); only the machine-readable XML `<TIMESYS>` binding, omitted `eclipse_time_*` reference attribute, and upstream `arg_periastron2` unit string require correction. Until ESA DPAC issues updated metadata or a Known Issues entry, users parsing Gaia DR4 orbital VOParquet files should explicitly override `t_periastron*` and `eclipse_time_*` to `BJD_TCB = 2457936.875 + value` and treat `arg_periastron2*` as degrees; the attached standalone script reproduces the proof directly from ESA CDN77 in ~40 seconds.
