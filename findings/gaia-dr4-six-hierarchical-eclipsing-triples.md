---
id: gaia-dr4-six-hierarchical-eclipsing-triples
name: "Six Uncatalogued Gaia DR4 + TESS Hierarchical Eclipsing Triples"
batch_count: 6
short_description: "Six Gaia DR4 astrometric orbits/jerks confirmed as hierarchical triples via 4-7 yr TESS eclipse timing"
claim: "Independent 4.2-7.1 yr TESS QLP primary and secondary eclipse timing confirms six previously uncatalogued Gaia DR4 hierarchical eclipsing triples: two edge-on nss_two_body_orbit systems with 2027-2029 outer conjunctions (Gaia DR4 569333962747278336 and 5310112679343233792) and four nss_acceleration_astro JerkColour systems exhibiting 29-39 sigma in-phase curvature and cubic S-curve turnovers (Gaia DR4 5289872044643453312, 5242718595136922368, 5515988225810384384, and 5238115829002223744)."
claim_type: link
status: candidate
kind: hierarchical-triple-stars
uat:
  - "Eclipsing binary stars"
  - "Trinary stars"
  - "Astrometric binary stars"
  - "Eclipsing binary minima timing method"
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  figure: "findings/assets/gaia-dr4-six-hierarchical-eclipsing-triples/figure.webp"
  figure_caption: "TESS QLP primary and secondary O-C eclipse timing curves matched to Gaia DR4 outer orbits (top: 569333962747278336 & 5310112679343233792) and cubic S-curve turnovers (bottom: 5289872044643453312 & 5242718595136922368)."
coords:
  ra_deg: 53.063839
  dec_deg: 82.746523
  epoch_mjd: null
identifiers:
  - "Gaia DR4 569333962747278336"
  - "TIC 420736997"
  - "Gaia DR4 5310112679343233792"
  - "TIC 385160546"
  - "Gaia DR4 5289872044643453312"
  - "TIC 410452697"
  - "Gaia DR4 5242718595136922368"
  - "TIC 371679353"
  - "Gaia DR4 5515988225810384384"
  - "TIC 388404465"
  - "Gaia DR4 5238115829002223744"
  - "TIC 399770041"
  - "TYC 9212-3925-1"
summary_rows:
  - label: "569333962747278336 (TIC 420736997)"
    value: "P_out = 409.1 d, i = 86.7 deg (4.5 cyc)"
    dim: "5 conjunctions 2027-2029; credits DR4 Orbital + SB1 + nss_masses"
  - label: "5310112679343233792 (TIC 385160546)"
    value: "P_out = 1364.8 d (clock 1263 d), i = 92.4 deg"
    dim: "conjunction updated 2028-02-05 +/- 45 d (ASAS-SN+TESS); WCS 0.10-0.16 px"
  - label: "5289872044643453312 & 5242718595136922368"
    value: "cubic turnovers d3 = +178 & +365 s/yr^3"
    dim: "in-phase P+S over 7.14 yr (24 sec) & 6.04 yr (8 sec)"
  - label: "5515988225810384384 & 5238115829002223744"
    value: "d2 = +258 (+29 sigma) & +344 (+39 sigma) s/yr^2"
    dim: "DR4 JerkColour sig = 33.5 & 144.1; WCS <= 0.15 px"
reproduce:
  command: "python3 findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/reproduce.py
      label: "Verify all 6 triple summary rows and attached primary/secondary ETV timing tables"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/triples_summary.csv
      label: "Master 6-triple summary table with Gaia DR4 credits, WCS offsets, and caveats"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_prim_569333962747278336.csv
      label: "Primary eclipse times for Gaia DR4 569333962747278336"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_sec_569333962747278336.csv
      label: "Secondary eclipse times for Gaia DR4 569333962747278336"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_prim_5310112679343233792.csv
      label: "Primary eclipse times for Gaia DR4 5310112679343233792"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_sec_5310112679343233792.csv
      label: "Secondary eclipse times for Gaia DR4 5310112679343233792"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_prim_5289872044643453312.csv
      label: "Primary eclipse times for Gaia DR4 5289872044643453312"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_sec_5289872044643453312.csv
      label: "Secondary eclipse times for Gaia DR4 5289872044643453312"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_prim_5242718595136922368.csv
      label: "Primary eclipse times for Gaia DR4 5242718595136922368"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_sec_5242718595136922368.csv
      label: "Secondary eclipse times for Gaia DR4 5242718595136922368"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_prim_5515988225810384384.csv
      label: "Primary eclipse times for Gaia DR4 5515988225810384384"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_sec_5515988225810384384.csv
      label: "Secondary eclipse times for Gaia DR4 5515988225810384384"
    - path: findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/etv_prim_5238115829002223744.csv
      label: "Primary eclipse times for Gaia DR4 5238115829002223744"
  data_inputs: "ESA Gaia DR4 TAP (vari_eclipsing_binary, nss_two_body_orbit, nss_acceleration_astro, nss_masses, nss_multiplicity); NASA MAST TESS QLP light curves & TESSCut TPFs"
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (DR4 vari_eclipsing_binary, nss_two_body_orbit, nss_acceleration_astro, nss_masses, nss_multiplicity); MIT QLP; MAST TESSCut"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; TESS QLP Cycles 1-7"
  usage_rules: "Public archival data only; no proprietary pixels used"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP, AAVSO VSX, Prsa+2022 TESS EB catalog, Tokovinin MSC, Borkovits/Rappaport/Czavalinga triple catalogs, GAMS triple tables"
    - "arXiv, Zenodo, and live macrogrants/skydex main (checked 2026-12-13 under all 6 Gaia DR4 IDs, TIC IDs, and TYC 9212-3925-1)"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429; SIMBAD + VSX + triple catalogs + arXiv + Zenodo + Skydex were checked directly"
  result: "Zero external variable/EB/triple prior art across all 6 targets (5238115829002223744 has only static Tycho entry TYC 9212-3925-1); all Gaia DR4 NSS and EB tables are explicitly credited."
reported_to: "not yet"
---

## Evidence
All six systems cross-link an ESA Gaia DR4 outer astrometric orbit or `JerkColour` acceleration with an independent 4.2-7.1 yr NASA TESS QLP primary+secondary eclipse-timing variation (ETV) signal, verified via TESSCut WCS difference-image centroids (`0.02-0.56 px`) and matched single-star non-NSS EB negative controls (`18` matched non-NSS EB negative controls plus `RUWE < 1.25` single-star controls):

1. **`Gaia DR4 569333962747278336` (`TIC 420736997`, `G = 13.54`, `P_in = 5.48449 d`):** Crediting Gaia DR4 `nss_two_body_orbit` (`Orbital`: `P_out = 409.054 d`, `e = 0.1735`, `i_out = 86.70 ± 1.58 deg`, `K_phot = 255.3 s`), Gaia DR4's companion spectroscopic **`SB1`** row (`P = 404.23 ± 4.08 d`, `K_RV = 29.4 ± 3.6 km/s`), **`nss_masses`** (`m1 = 1.33 M_sun`, `m2 = 2.46 M_sun`, `fluxratio = 0.586`), and `vari_eclipsing_binary`. Across 10 QLP sectors (`S19-S86`, `5.05 yr = 4.5` outer cycles), primary and secondary eclipse timings lock onto the exact 409.1 d outer orbit (WCS `0.308-0.555 px`). Predicts 5 outer conjunction windows in 2027-2029 (`2027-05-21 ± 31.9 d`, `2027-11-06 ± 38.3 d`, `2028-07-03 ± 33.4 d`, and two in 2029); because `i_out = 86.7 ± 1.6 deg` (`2.1 sigma` from `90 deg`), outer eclipses are plausible but not guaranteed.
2. **`Gaia DR4 5310112679343233792` (`TIC 385160546`, `G = 13.79`, `P_in = 3.21727 d`):** Crediting Gaia DR4 `nss_two_body_orbit` (`Orbital`: `P_out = 1364.830 d`, `e = 0.1749`, `i_out = 92.43 ± 0.79 deg`, `K_phot = 375.0 s`), `vari_eclipsing_binary`, and `nss_multiplicity` (faint `G = 19.14` resolved source `1.80"` away, `< 0.7%` flux blend, possible wide 4th component). Across 9 QLP sectors (`S09-S90`, `6.11 yr = 1.63` outer cycles), primary and secondary eclipses match the exact Irwin LTTE sign and amplitude (WCS `0.099-0.156 px`), predicting an edge-on outer conjunction on **`2028-11-28 ± 135 d`**.
3. **`Gaia DR4 5289872044643453312` (`TIC 410452697`, `G = 13.68`, `P_in = 2.55245 d`):** Crediting Gaia DR4 `nss_acceleration_astro` (`JerkColour`, `sig = 55.30`), `vari_eclipsing_binary`, and `vari_classifier_result` (`ECL`, `used_in_training = False`), absent from `nss_two_body_orbit`, `nss_multiplicity`, and published GAMS triple catalogs. Across 24 QLP sectors (`7.14 yr`), primary and secondary eclipses trace an identical cubic S-curve (`d3 = +177.8 ± 4.7` vs `+177.5 ± 11.2 s/yr^3`, `0.03 SE` apart; `red_chi2` drops from `13.56` quadratic to `1.7` cubic; `a_z/a_sky = 1.24`). WCS `0.064-0.161 px`; `r < 20"` (`G <= 21`): `3` stars (`maxFR = 0.0285`). Thirty-minute binned eclipse depths vary `0.063-0.078` (`±6%` camera/crowding scatter); omitted low-SNR Sector 9 (`peak_snr = 1.48`) does not alter the ETV.
4. **`Gaia DR4 5242718595136922368` (`TIC 371679353`, `G = 13.90`, `P_in = 0.81562 d`):** Crediting Gaia DR4 `JerkColour` (`sig = 44.64`, `plx = 0.7088 mas`) and `vari_eclipsing_binary` (absent from `nss_two_body_orbit` / `nss_multiplicity`). All 8 QLP sectors (`S10-S90`, `6.04 yr`) show matching primary and secondary cubic turnovers (`d3 = +365` vs `+328 s/yr^3`, `1.5 SE` apart; S37->S90 secondary decline `~1,420 s` matching primary `~1,650 s`). Evaluated at mid-epoch pivot **`BTJD = 2620`**, `d2tau/dt2 = -279.2 ± 15.8 s/yr^2` and `a_z/a_sky = 1.18` (Applegate cycling cannot produce a `44.6 sigma` Gaia DR4 astrometric jerk). WCS `0.022-0.088 px`; `r < 20"` (`G <= 21`): `3` stars (`maxFR = 0.0554`).
5. **`Gaia DR4 5515988225810384384` (`TIC 388404465`, `G = 13.28`, `P_in = 2.55940 d`):** Crediting Gaia DR4 `JerkColour` (`sig = 33.5`, `a_sky = 0.1931 AU/yr^2`) and `vari_eclipsing_binary` (absent from `nss_two_body_orbit` / `nss_multiplicity`). All 8 QLP sectors (`S08-S89`, `6.10 yr`) yield matching in-phase P+S acceleration (`d2 = +258.1 ± 8.9 s/yr^2`, `+29.2 sigma`, plus `+151 s/yr^3` cubic jerk; `|a_z|/a_sky = 2.65`; WCS `0.067-0.103 px`).
6. **`Gaia DR4 5238115829002223744` (`TIC 399770041` / `TYC 9212-3925-1`, `G = 12.45`, `P_in = 1.58035 d` [or `3.16070 d` alias]):** Crediting Gaia DR4 `JerkColour` (`sig = 144.1`, `a_sky = 0.756 AU/yr^2`) and `vari_eclipsing_binary` (absent from `nss_two_body_orbit` / `nss_multiplicity`). All 6 QLP sectors (`S10-S65`, `4.17 yr`, `N = 81` primary eclipses) show `d2 = +344.4 ± 8.9 s/yr^2` (`+38.8 sigma`, `a_z/a_sky = 0.930`, WCS `0.046-0.152 px`). Because no secondary eclipse is detected, `P_in = 1.58035 d` vs `3.16070 d` (identical-twin alias) remains open photometrically (even/odd eclipse timing agrees).

## Measured
- Full per-target coordinates, Gaia DR4 parameters, sector baselines, WCS centroid offsets, and primary/secondary ETV timing files (`11` CSVs totaling `108 KB`) are bundled in `findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/`.
- **Selection funnel:** Drawn from `762` Gaia DR4 `nss_two_body_orbit x vari_eclipsing_binary` targets and `276` `JerkColour x vari_eclipsing_binary` targets (`159` bright polar + `117` fainter polar, `34` preflight-clean in the fainter polar bin). All six selected here received unconditional `HOLDS` in independent AI referee audits and have zero external variable/EB/triple prior art.

## Inferred
- For `569333962747278336`, Gaia DR4's `nss_masses` (`m1 = 1.33 M_sun`, `m2 = 2.46 M_sun`) combined with our 4.5-cycle TESS LTTE lock physically identifies a massive `~2.46 M_sun` inner eclipsing binary orbited by a `~1.33 M_sun` tertiary every `409 d`.
- For the four `JerkColour` accelerating systems (`P_out > 6-7 yr`), outer orbital periods and tertiary masses remain degenerate between separation and mass ratio until the outer orbits close or radial velocities are obtained.

## Confidence
- **Computed:** High-SNR TESS primary and secondary eclipse timing matching Gaia DR4 astrometric orbits (`5693...`, `5310...`) or 3D acceleration scales (`a_z/a_sky = 0.93-2.65` on `5289...`, `5242...`, `5515...`, `5238...`), with `< 0.56 px` WCS locks and matched single-star negative controls.
- **Judgment call:** Outer-eclipse observability in 2027-2029 (`5693...` at `86.7 ± 1.6 deg`, `5310...` at `92.4 ± 0.8 deg`) and `1.58 d` vs `3.16 d` period alias on `5238...`. Independently AI-refereed (`HOLDS`; not human peer-reviewed).

## Left out
- On `5289872044643453312`, Sector 9 TESSCut (`peak_snr = 1.48`) was checked separately and excluded from the QLP fit without changing the ETV solution. Additional candidates from the same sweeps that had prior EB catalog entries or caveated fits are omitted from this clean 6-target batch.

## Open questions
- Photometric monitoring across the predicted 2027-2029 outer conjunctions of `569333962747278336` and `5310112679343233792` to search for tertiary eclipses; single-epoch RV pair on `5238115829002223744` (`G = 12.45`) to break `1.58 d` vs `3.16 d`; multi-epoch RVs and Cycle 8+ TESS timings to close the `> 7 yr` outer orbits of the four `JerkColour` systems.

## Reproduce
- Run `python3 findings/code/gaia-dr4-six-hierarchical-eclipsing-triples/reproduce.py` to inspect `triples_summary.csv` and all 11 primary/secondary TESS ETV CSV files.
- Raw QLP light curves, TESSCut TPFs, and Gaia DR4 NSS tables are publicly available via MAST and ESA Gaia TAP.

## Corrections
- **2026-12-29:** Independently verified and incorporated `clocks-with-asas-sn` by Avi Agola (`@Phytonking`). Extending the eclipse-timing baseline to 2016–2026 with ASAS-SN confirms all six third bodies while refining three orbits and demonstrating that our TESS-only cubic ephemerides should not be extrapolated outside 2018–2025: (1) `TIC 420736997` (`569333962747278336`) direct TESS ETVs give pair LTTE `-437.2 ± 35.9 s` anti-phase to Gaia `SB1` (`3.7σ` above Gaia's photometric-`m1` `nss_masses` prediction `293.9 s`), supporting heavier dynamical masses (`~3.4 + 2.7 M_sun`, `l_3 ~ 70%`); (2) `TIC 388404465` (`5515988225810384384`) closes at `P_out = 2,088 d` (`5.72 yr`, replacing `> 6–7 yr`); and (3) `TIC 385160546` (`5310112679343233792`) clock-only period `1,262.8 d` advances the next outer conjunction window to `2028-02-05 ± 45 d`. We credit `@Phytonking`.
