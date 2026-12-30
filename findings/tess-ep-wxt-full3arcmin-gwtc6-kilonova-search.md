---
id: tess-ep-wxt-full3arcmin-gwtc6-kilonova-search
name: Full-3' Einstein Probe WXT and Fresh GWTC-6.0/O4c TESS Triggered Kilonova Search (Plus Outer-Annulus 616-Sigma Optical Recovery of EP260502a)
short_description: 'Full-3'' TESS 200-s search of 12 EP WXT & 12 O4c GW triggers: 0 kilonovae + 616-sigma prompt EP260502a flare recovery'
claim: 'Zero kilonovae across 12 covered full-3'' Einstein Probe WXT triggers (13 audited; 13 covered 29x29 cutouts, 3,608 active tiles, 180 Silent-NULL purged, median 5-sigma 6h T=19.565; ep260628b S106 excluded as 0.0 d post-ramp non-coverage) and 12 zero-overlap GWTC-6.0/O4c triggers (6,030 GLADE+ 3D-volume gal-sec on TESS; 49 deduplicated gal-sec / 42 unique physical galaxies searched across 6 triggers, 2,918 active tiles, median T=19.260, 22 Silent-NULL purged). Opening the 95-207 arcsec WXT annulus blindly delivers the first prompt 200-s TESS optical superflare light curve (616.2-sigma targeted / 577.9-sigma blind 2x2, dT=-1.443 mag, E_TESS=1.78e34 erg at 27.28 pc) for EP260502a / SIPS J1809-7613 at 106.5 arcsec Gaia / 107.1 arcsec blind TESS (M5e flare counterpart previously identified in GCN #44440/#44444/#44483, missed by prior 95-arcsec TESS search), calibrated by 456 real-pixel Moffat-PRF injections and 5/7 (71.4%) blind real extragalactic TESS controls.'
claim_type: null-result
status: confirmed
kind: kilonova-null-search
moving: false
hunt: kilonovae-in-tess
uat:
- Gravitational wave astronomy
- Time domain astronomy
- Stellar flares
- Transient sources
- Neutron stars
identifiers:
- EP260502a
- SIPS J1809-7613
- EP250430a
- GRB 250430A
- GW250813_223043
- S250813cp
- GW250303_064916
- S250303bf
- GW251007_084908
- S251007bo
- GW250918_035959
- S250918u
- GW250729_060546
- S250729n
- GW250821_010503
- S250821f
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-30'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/figure.webp
  figure_caption: 'Full-3'' EP WXT & fresh GWTC-6.0/O4c TESS search: (A) EP260502a 616-sigma flare, (B) PRF recall, (C) EP depths, (D) GW limits.'
summary_rows:
- label: Track A (EP WXT)
  value: 12 covered triggers (13 cutouts, 3,608 tiles, 0 KNe)
  dim: median 5-sigma 6h T=19.565; 180 Silent-NULL purged; ep260628b S106 excluded
- label: Prompt EP260502a flare
  value: 616.2 sigma (3x3) / 577.9 sigma (2x2) at 106.5"
  dim: 'SIPS J1809-7613 (GCN #44440/#44444/#44483); first prompt TESS peak (E=1.78e34 erg)'
- label: Track B (GWTC-6.0/O4c)
  value: 12 zero-overlap triggers · 49 gal-sec / 42 galaxies
  dim: 0 KNe across 2,918 active tiles; median T=19.260; 22 Silent-NULL purged
- label: Dual calibration
  value: 456 Moffat-PRF trials · 5/7 (71.4%) real TESS controls
  dim: 75.0% AT2017gfo at T=19.0 (83.3% outer 95-180"); 3/3 GRB/EP controls
reproduce:
  command: python3 -I findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/reproduce.py
  files:
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/reproduce.py
    label: Pure-stdlib offline verifier checking frozen tables, spherical offsets, <15-arcsec dedup, and sensitivity bounds
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/ep260502a_sips_j1809_flare_200s.csv
    label: 'Frozen audit table: ep260502a_sips_j1809_flare_200s.csv'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/ep260502a_sips_j1809_summary.json
    label: 'Frozen audit table: ep260502a_sips_j1809_summary.json'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/ep_wxt_full_circle_limits.csv
    label: 'Frozen audit table: ep_wxt_full_circle_limits.csv'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/ep_wxt_survivors_vetting.csv
    label: 'Frozen audit table: ep_wxt_survivors_vetting.csv'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/expected_metrics.json
    label: 'Frozen audit table: expected_metrics.json'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/gwtc6_fresh_triggers_tess_summary.csv
    label: 'Frozen audit table: gwtc6_fresh_triggers_tess_summary.csv'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/gwtc6_searched_galaxies.csv
    label: 'Frozen audit table: gwtc6_searched_galaxies.csv'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/gwtc6_survivors_vetting.csv
    label: 'Frozen audit table: gwtc6_survivors_vetting.csv'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/hecate_agnh_audit.json
    label: 'Frozen audit table: hecate_agnh_audit.json'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/manifest_sha256.json
    label: 'Frozen audit table: manifest_sha256.json'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/prior_art_gate.json
    label: 'Frozen audit table: prior_art_gate.json'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/real_pixel_injections_summary.csv
    label: 'Frozen audit table: real_pixel_injections_summary.csv'
  - path: findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/data/real_transient_controls.csv
    label: 'Frozen audit table: real_transient_controls.csv'
  data_inputs: 'NASA TESS 200-s FFIs (Sectors 80-111), Einstein Probe WXT/FXT GCN Circulars through #46621, LVK GWTC-6.0 (Zenodo 24406545), GraceDB O4c skymaps, GLADE+, HECATE v1.1, Gaia DR3, AAVSO VSX, ZTF ALeRCE, and JPL Horizons (500@-95).'
credit:
  observed_by: NASA TESS (Sectors 80-111), Einstein Probe WXT/FXT, LIGO-Virgo-KAGRA (GWTC-6.0/O4c), BOOTES-7
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: NASA TESS FFIs (200-s, Sectors 80-111), Einstein Probe WXT/FXT, LVK GWTC-6.0/O4c
  release: 'TESS Sectors 80-111, GCN Circulars to #46621, GWTC-6.0 (Zenodo 24406545), GraceDB O4c'
  usage_rules: Public archival astronomical survey and alert data only.
known_check:
  date: '2026-12-30'
  sources: Live GCN (#46621), arXiv, OpenAlex, NED, CDS SIMBAD, VizieR (VSX, Gaia DR3, Milliquas, GLADE+, HECATE), ZTF ALeRCE, JPL Horizons 500@-95, live Skydex (all 12 prior kilonovae-in-tess entries + 48 prior LVK IDs from Zenodo 25416381)
  result: 'EP team (Liu et al., GCN #44440, #44483) and BOOTES-7 (Wu et al., GCN #44444) previously identified EP260502a as an X-ray/optical flare from M5e dwarf SIPS J1809-7613 (SIMBAD PM* at 0.01", NED 2MASS J18090694-7613239 / WISEA J180906.96-761325.4; BOOTES-7 began 06:23:31 UT on the fading tail); 0 prior TESS detections or prompt peak measurements exist (missed at native_z=2.2 by the prior 95" Skydex search). SIMBAD/NED also catalog EP 250430a (z=0.767, 0.00"). Zero overlap across all 12 GWTC-6.0/O4c triggers.'
---

## Summary Ledger

| Quantity | Verified Value |
| :--- | :--- |
| Track A (EP WXT) | 12 covered wide/missed triggers (13 audited; 13 × 29×29 cutouts, 3,608 active tiles, 180 Silent-NULL purged), median 5σ 6h `T=19.565`; `ep260628b S106` excluded (`0.0 d` post-ramp) |
| Outer-Annulus Recovery | `EP260502a` / `SIPS J1809-7613` at `106.5"` Gaia / `107.1"` blind TESS (>95" cut): `616.2σ` (3×3) / `577.9σ` (2×2 blind), `ΔT=-1.443`, `E_TESS=1.78×10³⁴ erg` |
| Track B (GWTC-6.0/O4c) | 12 zero-overlap triggers (9 with 3D TESS volumes = 6,030 GLADE+ gal-sec; 49 gal-sec / 42 unique physical galaxies searched across 6 triggers, 2,918 active tiles), median `T=19.260`, 22 Silent-NULL purged |
| Final Kilonova Survivors | 0 across both tracks (9 Track A + 9 Track B automated hits resolved) |
| Dual Calibration | 456 real-pixel Moffat-PRF trials (384 EP + 72 GW; 75.0% AT2017gfo at `T=19.0`, 83.3% outer 95–180"); 5/7 (71.4%) real controls (3/3 GRB/EP) |
| HECATE `AGNh='?'` | `5,686 / 6,304` (90.2%) unknown in matched patches (vs 79.9% all-sky) |

## Motivation and Deduplication

Prior targeted `kilonovae-in-tess` entries left two blind spots: (1) `tess-merger-triggers-kilonova-limits` used `15×15` TESScut cutouts (`95"` radius), missing `~75%` of the `2.6'–3.0'` error circles of 12 Einstein Probe (EP) WXT transients and omitting `EP250430a` (`GRB 250430A`, `z=0.767`, `2.9'`, S091); and (2) `tess-1230-uncovered-galaxies-kilonova-null` restricted GraceDB checks to `d_L<=150 Mpc` (48 prior LVK IDs in Zenodo `25416381`), leaving newly released `GWTC-6.0`/O4c BNS, NSBH, and low-mass (`M_2<5 M_sun`) triggers (Zenodo `24406545`) unsearched. We close both gaps with strict deduplication against all 12 prior entries and live prior-art checks (`GCN` `#46621`, `arXiv`, `OpenAlex`, `NED`, `SIMBAD`, `VSX`, `ZTF ALeRCE`, `Skydex`).

## Pipeline and Trap Gates

We avoid unmasked PCA self-subtraction of `5–10 d` kilonovae via deterministic gates:
1. **Active Silicon (`Silent-NULL`):** Each `2×2` tile requires `3×3` median `>=10 e⁻/s`, NaN/zero `<5%`, and `MAD>=0.25 e⁻/s`, purging **180/284** off-chip tiles on `ep250430a` (`S091`) and **22/60** on `S251007bo G1157013` (`S097`).
2. **Ramps, Strap Glints & Out-of-Window Subtraction:** Mask `>=0.50 d` post-start/gap (killing `0.0–0.19 d` ramps) and `>=0.25 d` pre-downlink; subtract an out-of-window reference; run Huber-clipped 2D linear-plane sky subtraction (suppressing `13.7 d` strap glints); and regress 2 outer-border jitter modes fitted strictly outside `[t_0-0.5, t_0+10.0] d`.
3. **Spatial & TESS-Parallax Gates:** Native `200-s` prompt flashes (`>=2` consecutive frames `>=4.0σ`, peak `>=6.5σ`) and `2-hr`/`6-hr` matched filters (`blue`, `fiducial`, `red` KN, `SNR>=6.0`) require `nb4/peak>=0.28`, `dipole<=0.45`, `cutout_snr>=4.0`, drift `<=0.85 px`, border common-mode `<25%` (avoiding naive coincidence collapse), and **JPL Horizons TESS-centric (`CENTER='500@-95'`)** asteroid vetting after `0.35°` SkyBoT pre-screening.

## Results

### Track A: Full-3' Einstein Probe WXT Search

Of 13 audited triggers (`14` cutouts), `ep260628b S106` starts at `dt=+9.12 d` and has `0.0 d` remaining in `[0, +10] d` after start-ramp masking; it is excluded from covered totals. Across **12 covered triggers** (`13 × 29×29` cutouts, `3,608` active tiles over `r<=1.15 R_WXT`, `~4×` larger area, median `5σ` `6-hr` `T=19.565`), **0 kilonovae** survive (`9` automated hits vs `14` off-time nulls). Opening `95"–207"` blindly recovers the first prompt **`200-s` TESS optical superflare light curve of `EP260502a`** — previously identified as an M5e flare on `SIPS J1809-7613` (`G=13.256`, `BP-RP=3.417`, `d=27.28 pc`) by the EP team (GCN `#44440`, `#44483`) and BOOTES-7 fading-tail follow-up (GCN `#44444`, starting `06:23:31 UT`), at offset **`106.5"` Gaia / `107.1"` blind TESS** (outside the prior `95"` cut that logged `native_z=2.2`). Blind `2×2` astrometry matches Gaia to `5.3"` (`0.25 px`) at `577.9σ`; targeted `3×3` photometry peaks at **`616.2σ`** (`+5,695.6 e⁻/s`, `ΔT=-1.443`, peak `T=10.87`, `ED=2,278.4 s`, `E_TESS=1.78×10³⁴ erg`), `+7.38 min` post-onset (`-3.34 min` pre-trigger), recurring at `+8.2 d` (`7.9σ`). The other 8 hits resolve as Galactic-plane variables in `ep240703a` (`6` ZTF hits; `12` off-time nulls), a pre-`t_0` orbit step in `ep250215a` (`115"` from the NOT/FXT afterglow), and a `0.1%` wing pulsation of a `G=10.58` giant `33"` from `ep260502a`'s `mf_2h` hit.

### Track B: Fresh GWTC-6.0 / O4c Triggers

Probing all 217 low-mass `GWTC-6.0` triggers against GraceDB yields **12 zero-overlap triggers** (`P_TESS>=0.5%`), led by BNS `GW250813_223043` (`S250813cp`, `44.2%`, `S95–S96`), `GW250729_060546` (`23.6%`), `GW250821_010503` (`20.1%`), `GW250918_035959` (`14.0%`), `GW251007_084908` (`4.1%`), and `GW250303_064916` (`3.6%`, `p_NS=0.117`). Nine overlap 3D `90%` volumes containing `6,030` GLADE+ galaxy-sectors (`d_L<=250 Mpc`). After pairwise `<15"` physical-galaxy deduplication (removing duplicate `GLADE 1328760` `2.08"` from `GLADE 1151530`), searching **49 galaxy-sectors (42 unique physical galaxies)** across 6 triggers (`2,918` active tiles, median `T=19.260`; `4` `S250303bf S090` rows cover only `0.12 d` / `2.9 hr` at `dt~+9.9 d`) yields **0 kilonovae** (`9` automated hits vs `6` off-time nulls): `VSX` eclipsing binary `ASAS J025211-6925.7` (`3`), an LMC red-giant variable (`PM=1.79 mas/yr`, `3`), a Sector 96 start-edge residual (`2`), and a diffuse post-downlink step (`nb4/peak=1.47`, `46.3"` off-galaxy, `1`). In matched HECATE patches, **`5,686 / 6,304` (90.2%)** carry `AGNh='?'`.

### Dual Calibration

Across **384 real-pixel Moffat-PRF trials** in `29×29` EP cutouts, fiducial `AT 2017gfo` recall is `100%` (`T=16–17`), `75.0%` (`T=18.0`, transmission `0.793`), `83.3%` (`T=18.5`), and `75.0%` (`T=19.0`; **`83.3%` outer `95"–180"`** vs `66.7%` inner); slow `red` (`t_d=5.2 d`) kilonovae reach `83.3%` at `T=18.0` (`0.674` transmission). Across **72 Track B trials**, fiducial recall is `83.3%` (`T=16.5–17.5`) and `50.0%` (`T=18.5`). On **7 real extragalactic TESS controls**, the pipeline recovers **5/7 (71.4%)** (`3/3` GRB/EP counterparts: `GRB 230307A` `76.2σ`, `EP241030a` `551.5σ`, `AT 2026angk` `52.1σ`; `SN 2018fhw` `42.9σ`, `SN 2026aaoq` `231.5σ`), missing `SN 2020fqv`/`SN 2020ftl` to Sector 23 Earthshine (`6/7` raw; `0.71×` real-vs-injected factor).

## Reproducibility

Run `python3 -I findings/code/tess-ep-wxt-full3arcmin-gwtc6-kilonova-search/reproduce.py` offline (pure stdlib) to verify frozen tables, figure integrity, pairwise `<15"` dedup, spherical sky offsets, and every metric.

## Corrections

- 2026-12-30: Initial submission.
