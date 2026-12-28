---
id: gaia-dr4-100pc-dyson-audit-dippers
name: Gaia DR4 4936999799344230400
batch_count: 6
short_description: "100 pc Gaia DR4 Dyson-sphere null (0/35,751 FGK); both JWST M-dwarf targets are pre-MS dippers (1.25 & 2.28 mag)"
claim: "A volume-complete Gaia DR4 + AllWISE + CatWISE2020 + pixel-vetted audit of 329,681 stars within 100 pc yields zero FGK Dyson-sphere candidates (eta_95 < 8.4e-5 in W3), zero unexplained white dwarfs, and shows via new Gaia DR4 66-month photometry and CMD elevation (+0.31 to +1.36 mag above the main sequence) that all 6 surviving high-latitude M-dwarf point sources—including two JWST targets—are young pre-MS disk hosts, with both JWST targets newly identified as extreme multi-magnitude optical dippers (1.25 mag grey and 2.28 mag dust-reddened)."
claim_type: null-result
kind: dyson-sphere-audit-and-prems-dippers
moving: false
discoverer: "Javier Aparicio (@javieraparicio1991-lab), with Antigravity (AI agent)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 33.598896
  dec_deg: -50.193815
  epoch_mjd: 57936.0
identifiers:
  - "Gaia DR4 4936999799344230400"
  - "Gaia DR3 4936999799344230400"
  - "WISEA J021423.69-501137.6"
  - "JWST PID 8301 target"
  - "Gaia DR4 4498941035267186304"
  - "WISEA J180757.18+160041.2"
  - "SDSS J223547.06+114215.6"
  - "2MASS J06564821-5825117"
  - "2MASS J04242429-6904152"
  - "UCAC2 36944937"
images:
  cutouts:
  - src: "findings/assets/gaia-dr4-100pc-dyson-audit-dippers/preview-stamp.webp"
    label: "DSS2 color, 31.4 arcsec across (N up, E left, about 1991)"
    crosshair: false
  - src: "findings/assets/gaia-dr4-100pc-dyson-audit-dippers/cutout.webp"
    label: "DESI Legacy Survey DR10 g/r/z cutout of lead star Gaia DR4 4936999799344230400 (N up, E left, 31.4\" field)"
  fov_arcsec: 31.4
  scale_label: "10\" (~902 AU at 90.2 pc)"
summary_rows:
  - label: "100 pc FGK limit"
    value: "0 / 35,751 W3 (0 / 43,451 W1-W2)"
    dim: "95% CL eta < 8.4e-5 (W3) · < 6.9e-5 (W1-W2)"
  - label: "lead star dipper"
    value: "1.25 mag (68%) grey dips in Gaia DR4"
    dim: "skew_G +2.14 · IQR_BP/RP 1.07 · 69.5sigma (99 transits)"
  - label: "second JWST star"
    value: "2.28 mag (88%) dusty dips · P_rot 2.13 d"
    dim: "Gaia DR4 4498941035267186304 · IQR_BP/RP 1.87 · 124.2sigma"
  - label: "pre-MS CMD test"
    value: "6/6 survivors +0.31 to +1.36 mag above MS"
    dim: "binomial p = 1.0e-4 (6/6) · p = 2.7e-5 (5/6 >= +0.57m)"
  - label: "blind benchmarks"
    value: "LSPM J0207+3331, SBSS 1612+554, TWA 27/28/30B"
    dim: "plus both JWST PID 8301 / M-dwarf disk targets"
viewer_data:
  export_pill: "Gaia DR4 4936999799344230400 · 10-band SED (T_IR = 260 K, gamma = 3.76%)"
  plot:
    mode: spectrum
    x_label: "Wavelength (um)"
    y_label: "log10(nu F_nu / W m^-2)"
    x_log: true
    legend_pos: bottom-left
    series:
      - label: "Observed Gaia DR4 + 2MASS + AllWISE"
        color: "#ff3d5a"
        style: points
        points:
          - [0.5035, -14.7342, 0.0211]
          - [0.5822, -14.1121, 0.0211]
          - [0.7619, -13.7948, 0.0211]
          - [1.235, -13.39, 0.0198]
          - [1.662, -13.4659, 0.02]
          - [2.159, -13.6399, 0.0202]
          - [3.3526, -14.035, 0.0197]
          - [4.6028, -14.2748, 0.0191]
          - [11.5608, -14.7631, 0.0221]
          - [22.0883, -14.9962, 0.0514]
      - label: "Total 2-BB fit (2709 K + 260 K, gamma = 3.76%)"
        color: "#ffffff"
        style: line
        points:
          - [0.45, -15.0058]
          - [0.4988, -14.683]
          - [0.5529, -14.4094]
          - [0.6129, -14.18]
          - [0.6795, -13.9905]
          - [0.7532, -13.8369]
          - [0.8349, -13.7158]
          - [0.9255, -13.6236]
          - [1.0259, -13.5576]
          - [1.1372, -13.5148]
          - [1.2606, -13.4929]
          - [1.3974, -13.4894]
          - [1.549, -13.5023]
          - [1.7171, -13.5296]
          - [1.9034, -13.5697]
          - [2.1099, -13.621]
          - [2.3388, -13.6822]
          - [2.5926, -13.752]
          - [2.8739, -13.8293]
          - [3.1857, -13.9133]
          - [3.5314, -14.003]
          - [3.9145, -14.0975]
          - [4.3393, -14.1959]
          - [4.8101, -14.2964]
          - [5.332, -14.3965]
          - [5.9105, -14.4921]
          - [6.5519, -14.5776]
          - [7.2627, -14.6474]
          - [8.0508, -14.6979]
          - [8.9243, -14.7298]
          - [9.8926, -14.7481]
          - [10.966, -14.76]
          - [12.1558, -14.7717]
          - [13.4747, -14.7883]
          - [14.9368, -14.8123]
          - [16.5575, -14.8454]
          - [18.354, -14.8879]
          - [20.3454, -14.9396]
          - [22.553, -14.9999]
          - [25.0, -15.0682]
      - label: "Stellar photosphere (2709 K)"
        color: "#5bc0eb"
        style: dashed
        points:
          - [0.45, -15.0058]
          - [0.4988, -14.683]
          - [0.5529, -14.4094]
          - [0.6129, -14.18]
          - [0.6795, -13.9905]
          - [0.7532, -13.8369]
          - [0.8349, -13.7158]
          - [0.9255, -13.6236]
          - [1.0259, -13.5576]
          - [1.1372, -13.5148]
          - [1.2606, -13.4929]
          - [1.3974, -13.4894]
          - [1.549, -13.5023]
          - [1.7171, -13.5296]
          - [1.9034, -13.5697]
          - [2.1099, -13.621]
          - [2.3388, -13.6822]
          - [2.5926, -13.752]
          - [2.8739, -13.8293]
          - [3.1857, -13.9133]
          - [3.5314, -14.0031]
          - [3.9145, -14.098]
          - [4.3393, -14.1973]
          - [4.8101, -14.3006]
          - [5.332, -14.4073]
          - [5.9105, -14.517]
          - [6.5519, -14.6295]
          - [7.2627, -14.7442]
          - [8.0508, -14.8611]
          - [8.9243, -14.9799]
          - [9.8926, -15.1002]
          - [10.966, -15.2221]
          - [12.1558, -15.3452]
          - [13.4747, -15.4695]
          - [14.9368, -15.5948]
          - [16.5575, -15.721]
          - [18.354, -15.8481]
          - [20.3454, -15.9758]
          - [22.553, -16.1043]
          - [25.0, -16.2333]
reproduce:
  command: "python3 findings/code/gaia-dr4-100pc-dyson-audit-dippers/reproduce_audit.py"
  files:
    - path: "findings/code/gaia-dr4-100pc-dyson-audit-dippers/reproduce_audit.py"
      label: "Recomputes SED covering factors, 95% Poisson upper limits, and CMD binomial p-values"
    - path: "findings/code/gaia-dr4-100pc-dyson-audit-dippers/catalog_100pc_audit.csv"
      label: "All 6 pixel-vetted M dwarfs, 2 WD benchmarks, and 11 pixel-rejected interlopers"
    - path: "findings/code/gaia-dr4-100pc-dyson-audit-dippers/summary_stats.json"
      label: "Exact 100 pc funnel counts, spectral denominators, upper limits, and empirical controls"
  repo: null
  data_inputs: "ESA Gaia DR4 TAP (gaiadr4.gaia_source, dr3_neighbourhood, nss_multiplicity, ap_emission, vari_summary, vari_rotation_modulation, vari_short_timescale), external.gaiaedr3_gcns_main_1, NASA IRSA TAP (allwise_p3as_psd, catwise_2020, spherex.obscore), DESI Legacy Survey DR10, Pan-STARRS1, and CDS HiPS2FITS AllWISE W3/W4"
credit:
  observed_by: "ESA Gaia mission (DR4), NASA WISE/AllWISE/CatWISE2020, 2MASS, DESI Legacy Imaging Surveys DR10, Pan-STARRS1"
  measured_by: "Javier Aparicio (@javieraparicio1991-lab) with Antigravity (AI agent)"
  found_by: "Javier Aparicio (@javieraparicio1991-lab)"
data:
  survey: "Gaia DR4 + AllWISE + CatWISE2020 + 2MASS + DESI Legacy Survey DR10 / Pan-STARRS1"
  release: "Gaia DR4 (2026-12-02), Gaia GCNS, AllWISE, CatWISE2020, LS-DR10"
  usage_rules: "All data and image cutouts are open public archive products (ESA Gaia Archive, NASA/IPAC IRSA, NOIRLab Legacy Surveys, CDS HiPS2FITS)."
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex llms.txt (939 findings) & technosignature-claims-scorecard-2026"
    - "SIMBAD (Harvard TAP)"
    - "AAVSO VSX API (35s cone searches)"
    - "OpenAlex API, arXiv API, Zenodo API"
    - "Prior literature: Sgro & Song (2021), Suazo et al. (2024, Project Hephaistos), Debes et al. (2019), JWST PID 8301"
  result: "0 of 6 surviving M-dwarf targets appear on Skydex or in AAVSO VSX (0 VSX matches for all 6, including both extreme Gaia DR4 dippers) or in OpenAlex/Zenodo/arXiv by Gaia ID. The infrared excesses of 5480730048994706816, 2729864278282260992, 4655994623337799808, 4498941035267186304, and 4936999799344230400 were previously cataloged in M-dwarf disk / 100 pc Dyson-candidate tables (Sgro & Song 2021; JWST PID 8301), and 3308700559817832576 is a known beta Pic candidate. Their Gaia DR4 66-month multi-magnitude dipper behavior (1.25 mag grey dips in 4936999799344230400; 2.28 mag dusty dips + 2.13 d rotation in 4498941035267186304) and the volume-complete Gaia DR4 100 pc Dyson-sphere upper limits are new."
reported_to: "not yet"
---

## Evidence

We executed a frozen, volume-complete partial Dyson-sphere audit across all **329,681 stars within 100 pc** (`external.gaiaedr3_gcns_main_1`, `gcns_prob > 0.5`), upgraded to **Gaia DR4** (released 2026-12-02) astrometry, multiplicity (`nss_multiplicity`), chromospheric emission (`ap_emission`), and 66-month variability (`vari_summary`, `vari_rotation_modulation`, `vari_short_timescale`), cross-matched to **AllWISE** quality/SNR flags (`allwise_p3as_psd`) and **CatWISE2020** infrared proper motions (`catwise_2020`).

1. **Blind benchmark recovery:** Without any external target list, the frozen pipeline blindly recovered known astrophysical mid-IR excess benchmarks across all stellar classes:
   - White-dwarf warm debris rings: **LSPM J0207+3331** (`Gaia DR4 325899163483416704`, $T = 717\,\text{K}$, $\gamma = 10.3\%$, comoving; Debes et al. 2019) and **SBSS 1612+554** (`Gaia DR4 1429618420396285952`).
   - Young disk-bearing M dwarfs: **TWA 30B**, **TWA 27**, **TWA 28**, and **UCAC2 36944937** (`3308700559817832576`, classified `TTauri` in Gaia DR4 `ap_emission` with $P_{\mathrm{rot}} = 5.448\,\text{d}$).
   - **Two JWST follow-up targets**: **`Gaia DR4 4936999799344230400`** (JWST PID 8301 MIRI LRS Dyson-sphere candidate) and **`Gaia DR4 4498941035267186304`**.

2. **Empirical kinematic control (500 shuffled-PM trials):** Comparing CatWISE2020 infrared proper motion against Gaia DR4 proper motion across all 656 post-DR4 SED candidates confirms **420 / 656 (64.0%)** as comoving ($\Delta\chi^2_{\mathrm{kin}} = \chi^2_{\mathrm{static}} - \chi^2_{\mathrm{match}} \ge 9$ and $\chi^2_{\mathrm{match}} \le 11.8$), versus **13.7 ± 3.6 / 656 (2.09%, max 24)** in 500 random proper-motion permutations (>110$\sigma$ separation).

3. **Real-pixel AllWISE W3/W4 (90″) + DESI LS-DR10 / PS1 (31″) audit:** Visual inspection of all isolated high-latitude (`|b| > 10°`) and white-dwarf survivors eliminated **11 catalog-clean interlopers**: **7** projected onto diffuse Orion / Barnard's Loop infrared cirrus (`l = 191°–214°, b = −13° to −21°`, including white dwarf `GALEX J051806.0+093216`) and **4** with W3/W4 centroids offset 6″–10″ onto background galaxies visible in LS-DR10 (including white dwarf `1137502400216301568` and South Galactic Pole star `5022349870486061440` at `b = −76.9°`). Only **6 M dwarfs** and **2 known WD benchmarks** survive as dead-center compact point sources in W3 and W4.

4. **Empirical CMD pre-main-sequence youth control ($N = 11{,}859$ 100 pc M dwarfs):** A partial Dyson sphere dims its host star optically by $-2.5\log_{10}(1-\gamma)$, shifting it *below* the main sequence. Instead, **all 6/6** pixel-vetted M dwarfs sit **+0.31 to +1.36 mag *above*** the 100 pc Gaia DR4 main sequence median (field fraction $\ge +0.31\,\text{mag}$ is 21.55%, binomial $p = 1.00 \times 10^{-4}$; 5/6 sit $\ge +0.57\,\text{mag}$ vs. 8.67% field rate, $p = 2.73 \times 10^{-5}$; 4/6 sit $\ge +0.84\,\text{mag}$ vs. 3.31%, $p = 1.70 \times 10^{-5}$).

![Empirical 100 pc W1-W3 locus and Gaia DR4 CMD pre-MS youth test](findings/assets/gaia-dr4-100pc-dyson-audit-dippers/fig_cmd_locus.webp)

5. **New Gaia DR4 66-month optical dipper discoveries in both JWST targets:**
   - **`Gaia DR4 4936999799344230400`** (JWST PID 8301, $d = 90.2\,\text{pc}$, $b = -62.0^\circ$): `gaiadr4.vari_summary` (99 FoV transits) reveals deep dimming excursions of **$G_{\max} - G_{\mathrm{med}} = 1.250\,\text{mag}$ (68% light loss; trimmed range 0.788 mag)**, positive dimming skewness across all three Gaia bands (`skew_G = +2.14`, `skew_BP = +2.04`, `skew_RP = +2.51`, 69.5$\sigma$ variability), **nearly achromatic grey dips** ($\mathrm{IQR}_{BP}/\mathrm{IQR}_{RP} = 0.2682/0.2516 = 1.066$), chromospheric activity `activityindex = 0.0394 ± 0.0076` (5.2$\sigma$), and $+0.93\,\text{mag}$ pre-MS CMD elevation.
   - **`Gaia DR4 4498941035267186304`** (JWST target, $d = 59.6\,\text{pc}$, $b = +16.7^\circ$): `gaiadr4.vari_summary` (108 FoV transits) reveals **$2.285\,\text{mag}$ (88% light loss)** dimming dips (`skew_G = +7.26`, 124.2$\sigma$), **classic fine-dust reddening** ($\mathrm{IQR}_{BP}/\mathrm{IQR}_{RP} = 0.0944/0.0504 = 1.874$), rapid rotation **$P_{\mathrm{rot}} = 2.133 \pm 0.091\,\text{d}$** (`vari_rotation_modulation`, 8 segments), and `activityindex = 0.0241 ± 0.0021` (11.3$\sigma$).

![Gaia DR4 66-month dipper vs flare diagnostic and 100 pc upper limits](findings/assets/gaia-dr4-100pc-dyson-audit-dippers/fig_dippers_limits.webp)

## Measured

### Selection funnel (100 pc Solar Neighborhood)
- GCNS `gcns_prob > 0.5`: **329,681** stars (`ruwe < 1.4`: **274,498**; clean W1+W2: **237,862**; clean W3: **129,048**; clean W4: **23,949**; WDs: **21,792** total / **5,595** with clean W1+W2).
- Clean FGK (`BP-RP < 1.8`, `wd_prob < 0.5`, `ruwe < 1.4`): **43,451** (W1+W2), **35,751** (W3), **20,320** (W4) → **0** survivors after AllWISE quality refit.
- Clean M dwarfs (`BP-RP >= 1.8`, `ruwe < 1.4`): **93,262** (W3), **3,629** (W4).
- Funnel: 329,681 → 11,502 raw IR excess → 3,007 empirical $>5\sigma$ outliers → 734 Dyson-like SED fits → 656 post-Gaia DR4 → 92 clean AllWISE real-detection SED refits → 87 post-CatWISE2020 kinematic veto (70 comoving) → 28 high-latitude (`|b| > 10°`) + WD post-SIMBAD/DR4-NSS → **6 M-dwarf point sources + 2 WD benchmarks** after 90″ W3/W4 & LS-DR10/PS1 pixel vetting.

### All 6 pixel-vetted 100 pc M-dwarf mid-IR excess survivors (Gaia DR4 + AllWISE)

| Gaia DR4 `source_id` | Name / Program | $d$ (pc) | $b$ (°) | $W1-W3$ exc | $T_{\mathrm{IR}}$ (K) | $\gamma$ (%) | $\Delta M_G$ vs MS | Max dip (mag) | Skew $G$ | $\mathrm{IQR}_{BP/RP}$ | Gaia DR4 activity / $P_{\mathrm{rot}}$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `4936999799344230400` | JWST PID 8301 | 90.18 | −62.02 | +1.601 | 260 | 3.76 | +0.93 | **1.250** | **+2.14** | **1.07** | `act=0.0394±0.0076` (5.2$\sigma$), 375 SPHEREx frames |
| `4498941035267186304` | JWST target | 59.61 | +16.69 | +2.119 | 282 | 5.02 | +0.31 | **2.285** | **+7.26** | **1.87** | $P_{\mathrm{rot}}=2.133\pm0.091\,\text{d}$, `act=0.0241±0.0021` (11.3$\sigma$) |
| `5480730048994706816` | 2MASS J06564821-5825117 | 99.29 | −22.18 | +2.152 | 223 | 7.61 | +1.36 | 0.016 | +0.00 | 5.78 | `SOLARLIKE` (89%), 762 SPHEREx frames |
| `2729864278282260992` | SDSS J223547.06+114215.6 | 64.57 | −39.10 | +1.579 | 205 | 5.03 | +0.84 | 0.029 | +0.12 | 7.18 | `act=0.0389±0.0084` (4.6$\sigma$), `SOLARLIKE` (99%), 407 SPHEREx frames |
| `4655994623337799808` | 2MASS J04242429-6904152 | 82.79 | −38.04 | +1.742 | 227 | 6.53 | +0.57 | 0.040 (0.29m flare) | −2.67 | 13.55 | Optical flares (8.5$\sigma$), comoving |
| `3308700559817832576` | UCAC2 36944937 | 84.52 | −19.03 | +1.945 | 253 | 5.95 | +0.98 | 0.083 | −0.56 | 6.93 | DR4 `TTauri` (0.57), $P_{\mathrm{rot}}=5.4483\,\text{d}$, 367 SPHEREx frames |

Full exact unrounded astrometry, 2MASS/AllWISE/CatWISE2020 photometry, proper-motion $\chi^2$, and `vari_summary` columns (plus the 2 WD benchmarks and 11 pixel-rejected interlopers) are archived in `findings/code/gaia-dr4-100pc-dyson-audit-dippers/catalog_100pc_audit.csv`.

## Inferred

- **95% CL Poisson upper limits on partial Dyson spheres ($d \le 100\,\text{pc}$, $\gamma \ge 0.5\%$, $k = 0$ unexplained mature hosts; $\lambda_{95} = 2.9957 / N$):**
  - **FGK Sun-like stars (W1–W2, $300$–$750\,\text{K}$):** $\eta_{95} < 6.9 \times 10^{-5}$ (< 1 in 14,504 stars).
  - **FGK Sun-like stars (W3 12 µm, $150$–$700\,\text{K}$):** $\eta_{95} < 8.4 \times 10^{-5}$ (< 1 in 11,934 stars).
  - **FGK Sun-like stars (W4 22 µm, $100$–$300\,\text{K}$):** $\eta_{95} < 1.5 \times 10^{-4}$ (< 1 in 6,783 stars).
  - **White Dwarfs (W1–W2, excluding known debris-ring WDs):** $\eta_{95} < 5.4 \times 10^{-4}$ (< 1 in 1,867 WDs).
  - **High-latitude mature main-sequence M dwarfs (`|b| > 10°`, W3):** $\eta_{95} < 3.9 \times 10^{-5}$ (< 1 in 25,528 M dwarfs, adopting the 82% `|b| > 10°` sky fraction).
- **Physical nature of the two JWST dippers:** Under standard pre-MS M-dwarf evolutionary tracks and dipper disk physics, both `4936999799344230400` and `4498941035267186304` are young (<50 Myr) edge-on primordial / "Peter Pan" disk hosts whose warm inner dust ($\sim 260$–$280\,\text{K}$) produces both the mid-IR excess and multi-magnitude occultation dips—fine dust in `4498941035267186304` ($\mathrm{IQR}_{BP}/\mathrm{IQR}_{RP} = 1.87$) versus optically thick or large-grain ($>10\,\mu\text{m}$) clumps in `4936999799344230400` ($\mathrm{IQR}_{BP}/\mathrm{IQR}_{RP} = 1.07$).

## Confidence

- **FGK null, pixel rejections, and Gaia DR4 dipper detections:** High (computed directly from catalog counts, 69.5$\sigma$ and 124.2$\sigma$ Gaia DR4 variability detections, >110$\sigma$ shuffled-PM kinematic control, and $p = 1.0 \times 10^{-4}$ CMD pre-MS elevation test).
- **Physical interpretation of `4936999799344230400`'s grey dips as large-grain/optically thick circumstellar dust:** Moderate-to-high judgment call pending epoch-by-epoch Gaia DR4 light-curve inspection, TESS/SPHEREx DR1 spectroscopy, and published JWST PID 8301 MIRI LRS spectra.

## Left out

- **Galactic plane M dwarfs (`|b| <= 10°`, 43 stars):** Excluded from the final mature M-dwarf upper limit due to severe PAH/infrared cirrus background in AllWISE W3/W4 (all 43 are tracked in the pipeline funnel).
- **Bright WISE-saturated stars (`G < 6.5`, 4 stars):** Excluded because W1/W2 saturation produces spurious W1−W3 colors.
- **Unresolved binaries / YSOs / emission-line stars flagged by Gaia DR4 (`ruwe >= 1.4`, `nss_multiplicity`, `phot_variable_best_class = YSO/CV`, `ap_emission`):** Dropped per pre-registered single-star selection rules (12 stars in `nss_multiplicity` / `ap_emission` at `|b| > 10°`, plus 30 DR4 YSOs and 2 CVs).
- **Raw Gaia DR4 epoch-by-epoch DataLink downloads:** ESA DataLink endpoints timed out during launch traffic on 2026-12-14; all variability statistics are taken directly from official `gaiadr4.vari_summary`, `gaiadr4.vari_rotation_modulation`, and `gaiadr4.vari_short_timescale` TAP tables.

## Open questions

1. **JWST PID 8301 & SPHEREx DR1 spectroscopy:** Extracting the 375–762 overlapping **SPHEREx DR1** spectral frames (0.75–5.0 µm) and public **JWST MIRI LRS** spectra for `4936999799344230400` and `4498941035267186304` will directly test for 10 µm silicate / PAH emission features confirming warm primordial dust versus a featureless blackbody continuum.
2. **Epoch-by-epoch Gaia DR4 + TESS light curves of `4936999799344230400`:** Downloading the 99 raw Gaia DR4 transits (once CDN77/DataLink stabilizes) and TESS sectors will determine whether the 1.25-mag grey dips are quasi-periodic (inner-disk warp at $P_{\mathrm{rot}}$) or stochastic transiting clumps.
3. **Lithium 6708 Å / radial velocities:** High-resolution optical spectroscopy of `4936999799344230400`, `2729864278282260992`, and `5480730048994706816` will lock down their exact 3D Galactic kinematics (U, V, W) and lithium depletion ages.

## Reproduce

Run from the repository root:

```bash
python3 findings/code/gaia-dr4-100pc-dyson-audit-dippers/reproduce_audit.py
```

The script reads `catalog_100pc_audit.csv` and `summary_stats.json` (zero external dependencies beyond `numpy`, `pandas`, `scipy`), recomputes all 2-component blackbody covering factors, verifies all 95% Poisson upper limits, and prints the exact CMD binomial p-values and shuffled-PM control results.

## Corrections

- 2026-12-14: Initial submission.
