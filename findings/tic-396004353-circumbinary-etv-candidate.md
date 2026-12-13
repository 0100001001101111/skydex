---
id: tic-396004353-circumbinary-etv-candidate
name: "TIC 396004353 (EVR-CB-003 / GALEX J140155.3-751333)"
short_description: "6.57 yr, 13.9 s peak-to-peak eclipse timing swing in a 3.16 hr sdB+dM binary; planet vs Applegate open"
claim: "Across all 10 TESS SPOC 2-min sectors (and 8 independent 20 s sectors) spanning 6.91 yr, the known HW Vir-type sdB+dM binary TIC 396004353 (EVR-CB-003; Gaia DR4 5790285036556643072) shows an in-phase primary and secondary eclipse-timing swing of 13.9 s peak-to-peak (K = 6.72 s, P_out ~ 6.57 yr, Delta BIC = 169 over pure quadratic). Interpreted as light-travel-time effect, this implies a substellar companion of m_3 sin i = 2.86 M_Jup (2.73-3.05 M_Jup for M_bin = 0.55-0.65 M_sun) at 2.94 AU — still a candidate, because only 1.04 cycles are observed and Applegate magnetic cycling remains energetically open for M_2 >= 0.12 M_sun."
claim_type: new discovery
status: candidate
kind: circumbinary-planet-etv-candidate
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: data-plot
viewer_data:
  plot:
    mode: timeseries
    x_label: "Sector Mid-Epoch BTJD (BJD - 2457000)"
    y_label: "Eclipse Timing O - C (s)"
    series:
      - label: "SPOC PDCSAP Primary Sector Median O-C"
        color: "#2563eb"
        points:
          - [1609.54, -3.778, 0.580]
          - [1638.67, -5.302, 0.575]
          - [2347.69, -0.560, 0.493]
          - [2376.30, -0.260, 0.480]
          - [3082.56, 7.623, 0.488]
          - [3110.44, 8.573, 0.517]
          - [3843.86, -1.101, 0.622]
          - [4055.63, -2.801, 0.568]
          - [4085.75, -4.720, 0.488]
          - [4113.30, -4.230, 0.515]
      - label: "SPOC PDCSAP Secondary Sector Median O-C"
        color: "#ea580c"
        points:
          - [1609.54, -3.878, 1.775]
          - [1638.67, -4.857, 1.972]
          - [2347.69, -1.026, 1.598]
          - [2376.30, 0.815, 2.027]
          - [3082.56, 3.477, 1.854]
          - [3110.44, 6.802, 2.033]
          - [3843.86, -1.758, 2.076]
          - [4055.63, -2.869, 2.257]
          - [4085.75, -2.017, 1.857]
          - [4113.30, 0.522, 2.185]
images:
  cutout: null
  fov_arcsec: 36
  survey: dss2
  figure: "findings/assets/tic-396004353-circumbinary-etv-candidate/figure.webp"
  figure_caption: "TIC 396004353 (EVR-CB-003) 10-sector SPOC primary and secondary eclipse timing O-C curve, raw SAP and 20 s fast-cadence cross-checks, and 10-sector TPF WCS difference-image localization."
coords:
  ra_deg: 210.480688
  dec_deg: -75.226083
  epoch_mjd: null
identifiers:
  - "TIC 396004353"
  - "EVR-CB-003"
  - "GALEX J140155.3-751333"
  - "Gaia DR4 5790285036556643072"
summary_rows:
  - label: "ETV swing (10 sectors)"
    value: "K = 6.72 s (13.9 s peak-to-peak)"
    dim: "P_out ~ 6.57 yr (1.04 cycles); Delta BIC = 169 vs quad"
  - label: "implied m_3 sin i (if LTTE)"
    value: "2.86 M_Jup (a_3 = 2.94 AU)"
    dim: "2.73-3.05 M_Jup for M_bin = 0.55-0.65 M_sun (2.97 at 0.63)"
  - label: "Applegate energy ratio"
    value: "dE_min / E_rad = 0.13 to 4.37"
    dim: "open for M_2 >= 0.12 M_sun; testable in 2027-2029"
  - label: "host binary (credited)"
    value: "P = 0.1315312 d HW Vir (sdB+dM)"
    dim: "Ratzloff+2019 (EVR-CB-003); r6 = 0/0, r20 FR_sum = 0.056"
reproduce:
  command: "python3 findings/code/tic-396004353-circumbinary-etv-candidate/reproduce.py"
  files:
    - path: findings/code/tic-396004353-circumbinary-etv-candidate/reproduce.py
      label: "Load 850 individual primary eclipse timings and verify O-C range and mass scaling"
    - path: findings/code/tic-396004353-circumbinary-etv-candidate/tic396004353_pri_etv.csv
      label: "Individual TESS SPOC 2-min primary eclipse mid-times and O-C residuals"
    - path: findings/code/tic-396004353-circumbinary-etv-candidate/sector_medians_and_applegate.json
      label: "10-sector primary/secondary medians, Keplerian LTTE parameters, and Applegate table"
  data_inputs: "NASA MAST TESS SPOC 2-min light curves & TPFs (Sectors 11, 12, 38, 39, 65, 66, 93, 99, 100, 101) + 20 s fast-cadence SPOC light curves (8 sectors); ESA Gaia DR4 TAP"
credit:
  observed_by: "NASA TESS; ESA Gaia; Evryscope; GALEX"
  measured_by: "TESS-SPOC; Gaia DPAC (DR4); Ratzloff et al. (2019, EVR-CB-003 discovery); Baran et al. (2021)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "TESS; Gaia"
  release: "TESS SPOC Sectors 11-101; Gaia DR4"
  usage_rules: "Public archival data only; no proprietary pixels used"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP (known HW Vir sdB+dM binary EVR-CB-003 / GALEX J140155.3-751333, Ratzloff+2019, Baran+2021; no published ETV orbit or circumbinary companion)"
    - "ExoFOP-TESS (0 TOIs, 0 CTOIs, 0 planet parameters), NASA Exoplanet Archive, AAVSO VSX, Gaia DR4 nss_* (RUWE = 0.944, no NSS orbit)"
    - "Serialized 8-alias search across arXiv, Zenodo, and live macrogrants/skydex main (2026-12-13) covering TIC 396004353, GALEX J140155.3-751333, EVR-CB-003, and Gaia DR4 5790285036556643072"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429; SIMBAD bibliography + 8-alias arXiv + Zenodo + Exoplanet Archive + Skydex were checked directly"
  result: "Known HW Vir binary (credited to Ratzloff+2019 / Baran+2021); no prior eclipse-timing orbit or circumbinary planet claim found."
reported_to: "not yet"
---

## Evidence
- **Complete 10-sector SPOC baseline (zero omitted sectors):** All 10 available TESS SPOC 2-min sectors (`S11, 12, 38, 39, 65, 66, 93, 99, 100, 101`, spanning 2,524 d = 6.91 yr) show a smooth, coherent primary eclipse `O-C` excursion from `-5.30 ± 0.58 s` (`S12`) up to `+8.57 ± 0.52 s` (`S66`) and back down to `-4.72 ± 0.49 s` (`S100`).
- **Pipeline, cadence, and apsidal controls:**
  - Raw un-detrended `SPOC SAP` and 8 independent sectors of `20 s` fast-cadence SPOC photometry reproduce the exact same `O-C` curve (ruling out CBV detrending or 2-min cadence-sampling artifacts).
  - Secondary eclipses at phase `0.50` track the primary eclipses in phase (`d2` same sign, `|diff| = 0.26 SE`; `d3` same sign, `|diff| = 0.61 SE`), ruling out apsidal motion.
  - 10-sector SPOC TPF WCS difference images lock the eclipse onto the target position, and Gaia DR4 unfiltered neighbours show `r < 6"`: **`0/0`** (`FR_sum = 0.000`) and `r < 20"`: `4/4` (`maxFR = 0.0499`, `FR_sum = 0.0556`).
- **Selection funnel & blind controls:** Selected from `51` strictly non-NSS blue PCEBs and sharp low-mass EBs in our non-NSS compact-binary ETV sweep; `5` other triggers (`TIC 300330083`, `TIC 359552286`, `TIC 306829659`, `TIC 233060434`, `TIC 200781878`) were honestly killed (active M+M spot/Applegate or low-significance noise), leaving `0` Tier-1 confirmations and `1` caveated candidate (`TIC 396004353`). Blind positive control `RR Cae` (`TIC 219244444`) was recovered blindly (`Delta BIC = 763.9`).

## Measured
- **Position & Gaia DR4 astrometry:** `RA = 210.480688 deg`, `Dec = -75.226083 deg`, `G = 13.5336`, `BP-RP = -0.2166`, `parallax = 1.7340 ± 0.0082 mas` (`d = 576.7 pc`), `RUWE = 0.9443`, `astrometric_excess_noise = 0.0`.
- **Linear ephemeris:** `P = 0.131531246 d` (`3.15675 hr`), `T0 = 1601.385451 BTJD`, primary eclipse depth `46.5%`, secondary eclipse depth `8.6%` below reflection peak.
- **Keplerian LTTE fit:** `K = 6.72 s`, `P_out ~ 6.57 yr` (`1.04` cycles covered), `Delta BIC = 169.0` over a pure quadratic ephemeris.
- **Unfiltered Gaia DR4 neighbours:** `r < 6"`: `0/0` (`FR_sum = 0.000`); `r < 20"`: `4/4` (`FR_sum = 0.0556`); `r < 42"`: `33/33` (`FR_sum = 0.6859`).

## Inferred
- **Circumbinary planet hypothesis (if pure LTTE):** Assuming canonical HW Vir mass `M_bin = 0.59 M_sun` (`0.47 sdB + 0.12 dM`), the timing amplitude yields **`m_3 sin i = 2.86 M_Jup`** (`2.73-3.05 M_Jup` across `M_bin = 0.55-0.65 M_sun`; `2.97 M_Jup` for `0.63 M_sun`) at `a_3 = 2.94 AU`. The corresponding astrometric reflex at `576.7 pc` is `~0.025 mas`, fully consistent with Gaia DR4's quiet `RUWE = 0.944`.
- **Applegate magnetic-cycling alternative (explicitly open):** Thin-shell minimum-energy ratios `Delta E_min / E_rad` (amplitude convention) are **`4.37` (`M_2 = 0.10 M_sun`)**, **`0.56` (`M_2 = 0.12 M_sun`)**, and **`0.13` (`M_2 = 0.15 M_sun`)**. Because nearly all prior HW Vir ETV planet claims failed when extended past 1-2 cycles (Pulley et al. 2022) and `Delta E_min / E_rad < 1` for `M_2 >= 0.12 M_sun`, Applegate cycling is **not** ruled out.

## Confidence
- **Computed:** The `13.9 s` peak-to-peak, in-phase primary+secondary eclipse-timing modulation is high-SNR, reproducible across PDCSAP, raw SAP, and 20 s fast-cadence TESS photometry (`Delta BIC = 169` over quadratic).
- **Judgment call:** Physical origin (`~2.9 M_Jup` circumbinary companion vs magnetic quadrupole variation in the M-dwarf secondary) remains **unproven candidate-level** until a second full cycle is observed. Independently AI-refereed as `HOLDS WITH CAVEATS` (not human peer-reviewed).

## Left out
- No available TESS SPOC sectors were omitted (`10/10` 2-min and `8/8` 20 s sectors checked). Five rejected triggers from the same 51-target sweep are omitted here as non-candidates.

## Open questions
- High-precision (`<= 1 s`) ground-based or future TESS primary eclipse mid-times in **2027-2029** (`BTJD 4500-5200`) will decisively test whether `O-C` executes the predicted turnaround and second rise of the `6.57 yr` cycle or breaks phase as seen in Applegate-driven HW Vir systems.

## Reproduce
- Run `python3 findings/code/tic-396004353-circumbinary-etv-candidate/reproduce.py` to inspect all 850 bundled SPOC primary eclipse timings (`tic396004353_pri_etv.csv`), verify the 10-sector medians, and recompute the `M_bin`-dependent `m_3 sin i` mass scaling.
- Full SPOC 2-min and 20 s light curves and TPFs are public on NASA MAST under `TIC 396004353` (Sectors 11-101).

## Corrections
- None yet.
