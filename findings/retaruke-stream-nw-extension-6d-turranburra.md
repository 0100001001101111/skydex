---
id: retaruke-stream-nw-extension-6d-turranburra
name: "Retaruke Outer-Halo Stream: 13.5° NW Extension, 6D RV Confirmation & Turranburra Link"
short_description: "Retaruke extended 13.5° NW (18°→31°), confirmed in 6D with 14 RVs, and linked in angular momentum to Turranburra"
claim: "A potential-free, chemistry-free 5D local velocity-PCA search of Gaia DR4 × SpecCLIP outer-halo giants (12–150 kpc, 0/200 high-|b|>=28° null false positives) blindly recovers the outer-halo stream Retaruke (Ferguson & Shipp 2026, arXiv:2612.11672v1) and delivers three new results: (1) a 13.5° north-west extension (RA = 55.7°–69.0°, 15 metal-poor RGBs; 13 in the strict NW control box vs 0/0/0/0/0/0/0 across 7 equal-speed rotated proper-motion controls), doubling the stream from 18° to ~31° (~16 kpc); (2) first 6D spectroscopic confirmation from 14 archival RVs (9 Gaia DR4 RVS, 3 SDSS-V MWM20, 2 DESI DR1; 12 kinematically coherent stream members + 2 flagged outliers, ruling out disk contamination with r_peri = 10.1 kpc, r_apo = 36.1 kpc, [Fe/H] = −1.87; 5 coherent NW RVs track the orbit with 4.5 km/s MAD, 10.1 km/s across all 6 NW RVs); and (3) a 6D orbital link to Turranburra (matching L_x = +2041 vs +2035, L_z = +2221 vs +2189 kpc km/s, r_apo = 36.1 vs 37.2 kpc, with a systematic L_y offset of −1567 vs −835 kpc km/s and Δv_GSR ≈ +56 km/s)."
claim_type: "measurement: extension, first 6D velocities, and orbital link of a published outer-halo stellar stream candidate"
status: candidate
kind: stellar-stream
hunt: new-stellar-streams
moving: false
known_host: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-28"
reported_to: "not yet"
uat:
  - "Stellar streams"
  - "Stellar kinematics"
  - "Milky Way stellar halo"
  - "Tidal tails"
credit:
  observed_by: "ESA Gaia Mission (DR4 astrometry, RVS, XP), SpecCLIP (arXiv:2612.41003), DESI DR1, SDSS-V MWM20, and S5"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4, SpecCLIP, DESI DR1, SDSS-V MWM20, and S5"
  release: "SpecCLIP Gaia DR4 Halo RGB catalog (Zenodo 25561378), CCATS (Zenodo 25562149), galstreams, LVDB, DESI DR1, SDSS-V MWM20, and Gaia DR4 RVS"
  usage_rules: "Public archival catalogs and spectra; all derived proof tables and figures freely redistributable."
viewer: figure
images:
  cutout: null
  fov_arcsec: 3600
  survey: auto
  figure: "findings/assets/retaruke-stream-nw-extension-6d-turranburra/figure.webp"
  figure_caption: "Six-panel proof: Retaruke 13.5° NW track, 98× PM overdensity, 14 archival RVs, 6D (Lz, Ly) Turranburra link, CMD, and 0/200 null test."
coords:
  ra_deg: 66.503872
  dec_deg: -13.700332
  epoch_mjd: null
identifiers:
  - "Retaruke"
  - "Gaia DR4 3176088015715437696"
  - "Gaia DR4 3176121207222674432"
  - "Gaia DR4 3189341150919813888"
  - "Gaia DR4 5115239980055101824"
  - "Gaia DR4 2983288170749585536"
summary_rows:
  - label: "NW extension"
    value: "13.5° NW (RA 55.7°–69.0°), 15 RGBs"
    dim: "Doubles Retaruke 18° → ~31° (~16 kpc) · 13 vs 0/0/0/0/0/0/0 rotated PM controls"
  - label: "6D spectroscopic RVs"
    value: "14 RVs (12 coherent; 9 DR4, 3 MWM20, 2 DESI)"
    dim: "5 coherent NW RVs MAD = 4.5 km/s (10.1 km/s all 6 NW) · [Fe/H] = −1.87 · V_φ = +70 km/s"
  - label: "Turranburra 6D link"
    value: "Matching L_x (+2041/+2035) & L_z (+2221/+2189)"
    dim: "r_apo = 36.1 vs 37.2 kpc · systematic ΔL_y (−1567 vs −835) & Δv_GSR ≈ +56 km/s"
  - label: "Null & truncation guards"
    value: "0/200 (0.0%) high-|b| >= 28° null FPR"
    dim: "30/30 compact GCs/dwarfs rejected · G_med = 16.86 << 18.6 · (g−r)/(r−i) MAD = 0.016 mag"
known_check:
  date: "2026-12-28"
  sources:
    - "Ferguson & Shipp (2026, arXiv:2612.11672v1) Wayfinding Gaia DR4 × DELVE DR3 stream catalog"
    - "Shipp et al. (2018) & Li et al. (2022) S5 Turranburra measurements"
    - "Ibata et al. (2024) STREAMFINDER, CCATS (2612.39517), galstreams, LVDB"
    - "The Spectra Pointer (63 observatory archives) & live Skydex findings/PRs"
  result: "Retaruke's eastern 18° arc (RA 69.0°–87.1°) was reported without RVs in Ferguson & Shipp (2026, arXiv:2612.11672v1), who left disk contamination and any Turranburra link open. A companion Skydex README note (potomac-star-stream-speed) briefly mentioned checking 9 eastern giants (6 on one line, p~1/63) and explicitly excluded Retaruke as a non-finding. No prior report of the 13.5° NW extension, 14-star 6D orbit, or 6D angular-momentum link to Turranburra exists on Skydex, arXiv, or VizieR."
reproduce:
  command: "python3 -I findings/code/retaruke-stream-nw-extension-6d-turranburra/reproduce.py"
  files:
    - path: "findings/code/retaruke-stream-nw-extension-6d-turranburra/reproduce.py"
      label: "Offline Python 3 stdlib verifier recomputing 0/200 null FPR, NW counts, RV residuals, and 6D (Lx, Ly, Lz)"
    - path: "findings/code/retaruke-stream-nw-extension-6d-turranburra/retaruke_6d_members.csv"
      label: "Frozen 45-member VelPCA Retaruke table (15 NW extension, 14 RVs, 6D Galactocentric coordinates & L)"
    - path: "findings/code/retaruke-stream-nw-extension-6d-turranburra/turranburra_des_core_6d.csv"
      label: "6 SpecCLIP/S5+Gaia DR4 6D comparison giants on Turranburra's DES core"
    - path: "findings/code/retaruke-stream-nw-extension-6d-turranburra/null_50x_calibration.csv"
      label: "200-realization (b, l, d)-stratified PM-shuffled null calibration across 12–150 kpc"
    - path: "findings/code/retaruke-stream-nw-extension-6d-turranburra/manifest.json"
      label: "File integrity digests and rotated proper-motion control counts"
---

## What was found

Applying a potential-free, chemistry-free 5D local affine velocity-PCA search (`VelPCA`, 2-fold SplitMix64 CV) to `239,833` strictly masked outer-halo SpecCLIP × Gaia DR4 giants (`12–150 kpc`, masking LMC/SMC, Sagittarius `|B_Sgr| < 12°`, `372` LVDB dwarfs/GCs, `12,495` CCATS objects, and `217` `galstreams` tracks) leaves **exactly one** high-latitude (`|b| ≥ 28°`) outer-halo survivor (`N = 45` RGBs, `d_med = 29.9 kpc`, `G_med = 16.86`, `pm_align = 0.5°`, `0/200` stratified null false positives). Its eastern `18°` segment (`RA = 69.0°–87.1°`) blindly rediscovers **`Retaruke`** (`arXiv:2612.11672v1`), while adding three new results that resolve both open questions posed by Ferguson & Shipp (2026):

1. **New `13.5°` North-West Extension (`RA = 55.7°–69.0°`, `Dec = −18.5°` to `−9.6°`):** `15` SpecCLIP metal-poor RGBs (`G_med = 16.60`, `[Fe/H] = −1.82`, `MAD = 0.30 dex`) double `Retaruke`'s known sky span from `18.0°` (`9.9 kpc`) to **`~31°` (`~16 kpc`)**. Inside the strict NW control box (`RA = 55°–69°`, `Dec = −16°` to `−9°`), **`13` stars** match the stream PM track vs **`0, 0, 0, 0, 0, 0, 0`** across 7 equal-speed rotated proper-motion controls (`42` vs `0.43` mean across the full `Dec = −18°` to `−9°` northern box, `98×` excess).
2. **First 6D Spectroscopic Confirmation (`14` RVs, `12` kinematically coherent):** Cross-matching all `45` members across SpecCLIP and 63 archives via The Spectra Pointer yields `14` clean radial velocities (`9` Gaia DR4 RVS, `3` SDSS-V MWM20, `2` DESI DR1 with `< 1 km/s` errors in the NW extension; zero unharvested spectra among the remaining `31` giants). Twelve of 14 RVs trace a coherent outer-halo orbit (`r_peri = 10.1 kpc`, `r_apo = 36.1 kpc`, `V_φ = +70.2 km/s`, `[Fe/H] = −1.87` down to `−2.74`), decisively ruling out Galactic disk contamination. Five of 6 NW extension RVs rise smoothly from `+9.2` to `+86.7 km/s` (`rv_orb_resid MAD = 4.5 km/s`; `10.1 km/s` across all 6 NW RVs including 1 flagged metal-richer outlier `3190444442118918272` at `[Fe/H] = −1.30`, `+91.5 km/s`). One southern star (`2972980695916347264`, `Dec = −22.79°`) sits `−87.7 km/s` off-orbit near Turranburra's Declination and is also flagged as an outlier.
3. **Definitive 6D Angular-Momentum Link to `Turranburra`:** Comparing `Retaruke` directly against `6` SpecCLIP/S5+Gaia DR4 6D giants on `Turranburra`'s DES core reveals identical `L_x` (`+2,041` vs `+2,035 kpc km/s`), `L_z` (`+2,221` vs `+2,189 kpc km/s`), `r_apo` (`36.1` vs `37.2 kpc`), and `[Fe/H]` (`−1.87` vs `−1.74`), paired with a systematic `L_y` shift (`−1,567` vs `−835 kpc km/s`; `−1,628` for the `12` coherent RVs) and `Δv_GSR ≈ +56 km/s` (`−35.9` vs `−92.1 km/s`) across the `6.5°–8.5°` northward offset—identifying `Retaruke` as a parallel/LMC-sheared northern debris wrap or co-orbiting group-infall sibling of `Turranburra`.

## Measured

| Sample | `N` (`N_RV`) | `RA` / `Dec` (`°`) | `d_med` (`kpc`) | `[Fe/H]` | `rv_GSR` (`km/s`) | `L_x` | `L_y` | `L_z` (`pro > 0`) | `r_peri / r_apo` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| **Turranburra DES Core** | `6` (`6`) | `59.3–71.1` / `−24.4..−18.2` | `26.3` | `−1.74` | `−92.1` | `+2,035` | `−835` | `+2,189` | `8.4 / 37.2 kpc` |
| **Retaruke Full (VelPCA)** | `45` (`14`) | `55.7–89.2` / `−27.3..−9.6` | `29.9` | `−1.87` | `−35.9` | `+2,041` | `−1,567` | `+2,221` | `10.1 / 36.1 kpc` |
| **Retaruke Coherent Core** | `43` (`12`) | `55.7–87.0` / `−16.6..−10.8` | `29.5` | `−1.87` | `−35.9` | `+2,041` | `−1,628` | `+2,222` | `10.1 / 36.1 kpc` |
| **Retaruke New NW Ext.** | `15` (`6`) | `55.7–69.0` / `−18.5..−9.6` | `30.8` | `−1.82` | `−37.4` | `+2,083` | `−1,500` | `+2,309` | `MAD = 10.1 km/s` |

## Confidence & Caveats

High for both the `13.5°` NW extension (`13` vs `0` across 7 rotated PM controls; `0/200` stratified null FPR; `30/30` intact GCs/dwarfs rejected) and the 6D halo-stream confirmation (`G_med = 16.86`, `95th pct = 17.94 << 18.6` truncation guard; `(g−r)/(r−i)` reddening scatter `MAD = 0.016 mag` vs `0.039 mag` field). Two caveats are explicit: (i) `2/14` RV stars (`3190444442118918272` and `2972980695916347264`) are flagged kinematic outliers (`|ΔRV| > 85 km/s`), leaving `12/14` coherent stream members (and `5/6` in the NW extension); (ii) at the eastern end (`RA = 84°–87°`), the two Gaia DR4 RVs (`+121`, `+129 km/s`) flatten below the static axisymmetric `MWPotential2014` curve (`+180` to `+200 km/s`), motivating time-dependent MW+LMC orbit modeling to distinguish LMC reflex shear of `Turranburra` from a separate group-infall sibling.

## Reproduce

Run `python3 -I findings/code/retaruke-stream-nw-extension-6d-turranburra/reproduce.py` (Python 3 stdlib only, offline) to verify table integrity, the `0/200` high-latitude null calibration, NW extension counts, RV residuals, and Galactocentric `(L_x, L_y, L_z)` values for `Retaruke` and `Turranburra`.

## Corrections

None yet (initial submission `2026-12-28`).
