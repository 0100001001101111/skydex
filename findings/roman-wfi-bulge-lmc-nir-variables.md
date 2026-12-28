---
id: roman-wfi-bulge-lmc-nir-variables
name: "Two Raw-L2-Verified NASA Roman WFI Near-IR Variables (Galactic Bulge & LMC Bar)"
batch_count: 2
short_description: "Deep ~1.0 mag Bulge ingress candidate and 7.27 hr F146=23.04 LMC contact binary verified in raw Roman L2 pixels"
claim: "Raw matched-dither (< 0.031 px) Level-2 pixel verification of NASA Roman Space Telescope WFI Commissioning Programs 1054 and 1018 confirms two previously uncatalogued near-infrared variables with 0.00 px difference-image bullseyes and zero saturated pixels: Roman J175157.37-283415.8 (F146 = 18.655, 0.991 mag raw L2 Bulge ingress over 5.37 hr corroborated by VIRAC2 13497321018490 KsSkew = +1.555) and Roman J052150.83-691550.1 (F146 = 23.040, two-epoch 13.09 d phase-locked 7.271 hr LMC Bar contact binary candidate)."
claim_type: new discovery
status: candidate
kind: roman-wfi-nir-variable-stars
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: "findings/assets/roman-wfi-bulge-lmc-nir-variables/preview-stamp.webp"
    label: "First panel: Roman J175157.37-283415.8 — Program 1054 wfi16 raw L2 matched-dither sequence"
    crosshair: false
  fov_arcsec: 8
  survey: "auto"
  figure: "findings/assets/roman-wfi-bulge-lmc-nir-variables/figure.webp"
  figure_caption: "Raw Roman WFI Level-2 stratified cutout grids and matched-dither difference images showing 0.00 px bullseyes and zero saturation for Roman J175157.37-283415.8 (top, Bulge Program 1054) and Roman J052150.83-691550.1 (bottom, LMC Bar Program 1018)."
coords:
  ra_deg: 267.989037
  dec_deg: -28.571046
  epoch_mjd: null
identifiers:
  - "Roman J175157.37-283415.8"
  - "VIRAC2 13497321018490"
  - "Roman J052150.83-691550.1"
summary_rows:
  - label: "Roman J175157.37-283415.8 (Bulge)"
    value: "0.991 mag raw L2 ingress (5.37 hr)"
    dim: "F146 = 18.655; 0.00 px bullseye (SNR 547); VIRAC2 KsSkew = +1.555"
  - label: "Roman J052150.83-691550.1 (LMC)"
    value: "P = 7.2711 hr (+/-0.088 hr alias)"
    dim: "F146 = 23.040; EpA+EpB 13.09 d span; 0.00 px bullseye"
  - label: "L2 pixel hygiene"
    value: "dpx <= 0.031 px, sat35 = 0"
    dim: "aperture-invariant (r = 2.0-4.0 px); zero background correlation"
  - label: "empirical control rank"
    value: "k = 1/1,096 (1054); k = 0/1,289 (1018)"
    dim: "matched quiet controls across all 18 WFI detectors"
reproduce:
  command: "python3 findings/code/roman-wfi-bulge-lmc-nir-variables/reproduce.py"
  files:
    - path: findings/code/roman-wfi-bulge-lmc-nir-variables/reproduce.py
      label: "Verify raw L2 photometry metrics and 13.09 d half-cycle alias spacing"
    - path: findings/code/roman-wfi-bulge-lmc-nir-variables/roman_targets_summary.json
      label: "Derived L2 photometry, matched-dither bullseye, VIRAC2, neighbour, and control metrics"
  data_inputs: "NASA MAST Roman Space Telescope WFI Commissioning Programs 1054 (wfi16) and 1018 (wfi08) public Level-2 images & source catalogs; VVV/VIRAC2; ESA Gaia DR4 TAP"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Commissioning Programs 1054 & 1018); VISTA/VVV"
  measured_by: "STScI Roman SOC (L2 images/catalogs); Smith et al. (VIRAC2); ESA Gaia DPAC (DR4 crowding checks)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "Roman WFI Commissioning; VVV/VIRAC2; Gaia"
  release: "Roman Programs 1054 & 1018 (L2); VIRAC2; Gaia DR4"
  usage_rules: "Public archival MAST Roman commissioning data only"
known_check:
  date: "2026-12-13"
  sources:
    - "OGLE-BLG-ECL & OGLE-LMC-ECL, VIVACE (Molnar+2022), EROS-2 (VizieR II/390), AAVSO VSX, SIMBAD TAP, Gaia DR3/DR4 variable tables"
    - "Existing macrogrants/skydex Roman LMC entries (explicit 3.0-arcsec exclusion mask of 103,210 coordinates including prior Skydex Roman LMC findings; live main re-checked 2026-12-13)"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429; OGLE + VIVACE + EROS-2 + VSX + SIMBAD + Skydex were checked directly"
  result: "Both sources are absent from OGLE, VIVACE, EROS-2, VSX, SIMBAD, and all existing Skydex Roman findings. Roman J175157.37-283415.8 matches static infrared star VIRAC2 13497321018490 (unclassified, KsSkew = +1.555)."
reported_to: "not yet"
---

## Evidence
Both candidates were directly localized in **raw Level-2 WFI pixel arrays** using exact matched-dither frame pairs (`dpx <= 0.031 px`) to eliminate sub-pixel PSF/bad-pixel dither artifacts:

1. **`Roman J175157.37-283415.8` (Program `1054`, `wfi16`, Galactic Bulge):**
   - **Raw L2 pixel verification:** Across 30 Epoch-B exposures (`5.37 hr`), independent raw L2 aperture photometry (`r = 3.5 px`) measures a monotonic dimming of **`0.991 mag`** (`p90-p10 = 0.955 mag`; catalog `1.016 mag`). Exact matched-dither differencing (`dpx = 0.031 px`) yields **`0.949 mag`** dimming with a **`0.00 px` bullseye (`SNR = 547`)** and **`sat35 = 0`** saturated pixels. Dimming is aperture-invariant across `r = 2.0-4.0 px` (`1.046 -> 0.953 mag`).
   - **Independent VVV/VIRAC2 corroboration:** Matches `VIRAC2 13497321018490`, whose 273-epoch `Ks` skewness is **`KsSkew = +1.555`** (strongly positive, favoring recurrent eclipsing drops rather than a one-off transient).
   - **Crowding:** Unfiltered Gaia DR4 finds `3` neighbours (`G <= 21`) within `5"` (`maxFR = 0.3728`), with the nearest at `3.08"` (**`28 Roman WFI pixels`** away, completely resolved).
   - **Caveat:** Only a single `5.37 hr` ingress without observed egress is covered in Program `1054`, so the orbital period is unknown and a dust dipper / occultation cannot be ruled out from Roman alone (hence framed cautiously as an *eclipse ingress candidate*).
2. **`Roman J052150.83-691550.1` (Program `1018`, `wfi08`, LMC Bar):**
   - **Two-epoch raw L2 phase lock:** At `F146 = 23.040 AB` (`190` EpA + `536` EpB exposures separated by **`13.09 d`**, including `19.7 hr` = `2.7` continuous orbits in EpB), raw L2 matched-dither pairs (`dpx = 0.0064-0.0112 px`) reproduce **`0.18-0.23 mag`** variability at a **`0.00 px` bullseye** with `sat35 = 0` and zero background correlation (`Corr(mag, bg) ~ 0`), locking phase across the `13.09 d` gap at `P_orb = 7.2711 hr`.
   - **Crowding & alias disclosure:** Unfiltered Gaia DR4 lists `5` stars (`G <= 21`) within `5"`, the nearest at `1.62"` (**`14.7 Roman WFI pixels`** away — cleanly resolved at Roman's `0.11"/px` scale). The `13.09 d` (`295 hr`) gap between EpA and EpB permits discrete half-cycle count aliases spaced by **`±0.088 hr`** (`7.183`, `7.271`, `7.359 hr`). Without multi-band `F087/F213` color, a faint `3.64 hr` RRc/SX Phe pulsator with slight harmonic asymmetry remains a minor secondary alternative to a W UMa contact binary.
- **Selection funnel & blind controls:**
  - Program `1054`: `79` blind unsaturated isolated triggers -> top `10` vetted (1 lead trigger was caught and withdrawn as known `VIVACE 403809`); `N = 1,096` matched quiet controls (`emp_rank_k = 1` for `Roman J175157.37-283415.8`) plus `380` blind `OGLE-BLG-ECL` positive controls.
  - Program `1018`: `71,279` two-epoch isolated unsaturated stars outside the `103,210`-coord LMC exclusion mask; `N = 1,289` matched quiet controls (`emp_rank_k = 0` for `Roman J052150.83-691550.1`) plus `148` blind `OGLE-LMC-ECL` positive controls; `3` bad-pixel dither dropouts were honestly killed in the companion sweep.

## Measured
- **`Roman J175157.37-283415.8`:** `RA = 267.989037 deg`, `Dec = -28.571046 deg`, `F146 = 18.655`, `F087 - F213 = +3.04`, raw L2 depth `0.991 mag` (`r = 3.5 px`, `p90-p10 = 0.955 mag`), `dpx = 0.031 px`, `0.00 px` bullseye (`SNR = 547`), `sat35 = 0`, `r < 5"` Gaia DR4 neighbours `3` (`>= 3.08"` = `28 px`).
- **`Roman J052150.83-691550.1`:** `RA = 80.461777 deg`, `Dec = -69.263910 deg`, `F146 = 23.040`, `P_orb = 7.2711 hr` (`±0.088 hr` discrete alias family), `T0 = 61373.81023 MJD`, `cat p95-p05 = 0.367 mag`, `dpx = 0.0064-0.0112 px`, `0.00 px` bullseye, `sat35 = 0`, `r < 5"` Gaia DR4 neighbours `5` (`>= 1.62"` = `14.7 px`).

## Inferred
- `Roman J175157.37-283415.8` is a strong Galactic Bulge eclipsing-binary ingress candidate (`~1.0 mag` drop + `VIRAC2 KsSkew = +1.555`), pending a second eclipse to establish its period.
- `Roman J052150.83-691550.1` is a faint (`F146 = 23.04`) LMC Bar short-period contact-binary candidate (`7.27 hr`), with a `3.64 hr` pulsator as a secondary alternative pending `F087/F213` color.

## Confidence
- **Computed:** Raw L2 matched-dither pixel localization (`0.00 px` bullseyes, `sat35 = 0`), aperture invariance, `VIRAC2` skewness, and `> 1,000`-star matched quiet-control rank floors.
- **Judgment call:** Physical binary class on `Roman J175157.37-283415.8` (single ingress) and `W UMa` vs faint pulsator + `±0.088 hr` alias selection on `Roman J052150.83-691550.1`. Independently AI-refereed (`HOLDS`; not human peer-reviewed).

## Left out
- One Program `1054` trigger (`Roman J174454.88-285053.8`) was identified as known `VIVACE 403809` during verification and excluded; shallower or caveated candidates from the same sweeps are omitted from this clean 2-target package.

## Open questions
- Extracting the full 273-epoch VVV/VIRAC2 `Ks` light curve of `VIRAC2 13497321018490` (or a second Roman Bulge epoch) will determine the period of `Roman J175157.37-283415.8`.
- A third Roman epoch and `F087/F213` color check on `Roman J052150.83-691550.1` will break the `±0.088 hr` cycle-count alias and confirm LMC main-sequence W UMa luminosity consistency.

## Reproduce
- Run `python3 findings/code/roman-wfi-bulge-lmc-nir-variables/reproduce.py` to verify the bundled metrics and analytical half-cycle alias spacing (`roman_targets_summary.json`).
- Public raw L2 Roman WFI frames are on MAST under Commissioning Programs `1054` (`wfi16`) and `1018` (`wfi08`).

## Corrections
- None yet.

![Roman J175157.37-283415.8 — Program 1054 wfi16 raw L2 matched-dither sequence](findings/assets/roman-wfi-bulge-lmc-nir-variables/cutout_gc02.webp)

![Roman J052150.83-691550.1 — Program 1018 wfi08 raw L2 matched-dither sequence](findings/assets/roman-wfi-bulge-lmc-nir-variables/cutout_lmc05.webp)
