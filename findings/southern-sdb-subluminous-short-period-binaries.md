---
id: southern-sdb-subluminous-short-period-binaries
name: "Three Southern Short-Period sdB and Subluminous Eclipsing Binary Candidates"
batch_count: 3
short_description: "6.42 hr SALT sdB2V, 1.86 hr CVZ hot subdwarf, and 12.04 hr deep EB localized across 6-7 TESS sectors"
claim: "Multi-sector TESSCut harmonic pixel localization (0.03-0.30 px across 6-7 sectors each) establishes three previously unperiodized or unconfirmed Southern short-period binary candidates: a 6.41597 hr modulation on the known SALT sdB2V star Gaia DR4 5842699035034520320 (TIC 313268772), an ultracompact 1.86156 hr red-rising modulation on Southern CVZ hot subdwarf Gaia DR4 5252806816177947008 (TIC 849158599; crediting DR4 vari_short_timescale & Mowlavi+2021), and 6-sector TESS confirmation of the 12.040 hr deep eclipsing binary Gaia DR4 5855452785819020032 (TIC 958733644; crediting DR4 vari_eclipsing_binary & Mowlavi+2021)."
claim_type: new discovery
status: candidate
kind: compact-binary-candidates
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
    - src: "findings/assets/southern-sdb-subluminous-short-period-binaries/cutout_5842.webp"
      label: "Gaia DR4 5842699035034520320 (TIC 313268772, SALT sdB2V, r6 = 0/0)"
    - src: "findings/assets/southern-sdb-subluminous-short-period-binaries/cutout_5252.webp"
      label: "Gaia DR4 5252806816177947008 (TIC 849158599, 1.86 hr CVZ sdB, r6 = 1 FR 0.024)"
    - src: "findings/assets/southern-sdb-subluminous-short-period-binaries/cutout_5855.webp"
      label: "Gaia DR4 5855452785819020032 (TIC 958733644, 12.04 hr EB, r6 = 1 FR 0.125)"
  fov_arcsec: 36
  survey: dss2
  figure: "findings/assets/southern-sdb-subluminous-short-period-binaries/figure.webp"
  figure_caption: "Multi-sector TESSCut phase-folded light curves, Lomb-Scargle periodograms, and WCS localization diagnostics for 5842699035034520320 (top) and 5252806816177947008 / 5855452785819020032 (bottom)."
coords:
  ra_deg: 183.425850
  dec_deg: -71.882628
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5842699035034520320"
  - "TIC 313268772"
  - "Gaia DR4 5252806816177947008"
  - "TIC 849158599"
  - "Gaia DR4 5855452785819020032"
  - "TIC 958733644"
summary_rows:
  - label: "5842699035034520320 (SALT sdB2V)"
    value: "P = 6.41597 hr (2P = 12.8319 hr)"
    dim: "6/6 TESS sectors WCS 0.046-0.295 px; RP > BP"
  - label: "5252806816177947008 (CVZ sdB)"
    value: "P = 1.86156 hr (0.077565 d)"
    dim: "7/7 active sectors WCS 0.049-0.182 px; sd_rp/sd_bp = 1.263"
  - label: "5855452785819020032 (deep EB)"
    value: "P = 12.0401 hr (a4/a2 = +0.64..+0.73)"
    dim: "6/6 active sectors incl S99-S101; WCS 0.033-0.271 px"
reproduce:
  command: "python3 findings/code/southern-sdb-subluminous-short-period-binaries/reproduce.py"
  files:
    - path: findings/code/southern-sdb-subluminous-short-period-binaries/reproduce.py
      label: "Verify summary metrics for all 3 Southern short-period binary candidates"
    - path: findings/code/southern-sdb-subluminous-short-period-binaries/targets_summary.csv
      label: "Coordinates, Gaia DR4/Mowlavi credits, TESS sectors, WCS offsets, and neighbour counts"
  data_inputs: "ESA Gaia DR4 TAP (gaia_source, vari_classifier_result, vari_short_timescale, vari_eclipsing_binary, vari_summary); NASA MAST TESSCut TPFs; VizieR J/A+A/648/A44 (Mowlavi+2021)"
credit:
  observed_by: "ESA Gaia; NASA TESS; SALT (5842699035034520320)"
  measured_by: "Geier+2019, Culpan+2022, Snowdon+2025 (SALT spectrum of 5842699035034520320); Mowlavi+2021 (unclassified DR2 scatter flags on 5252... and 5855...); Gaia DPAC (DR4 vari_short_timescale, vari_eclipsing_binary, vari_classifier_result); MAST TESSCut"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; Gaia DR2 (Mowlavi+2021); TESS Cycles 1-7"
  usage_rules: "Public archival data only; no proprietary pixels used"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP, AAVSO VSX, ASAS-SN, ATLAS, OGLE, Prsa+2022, Snowdon+2025 SALT sdB list, Mowlavi+2021 (J/A+A/648/A44)"
    - "arXiv, Zenodo, and live macrogrants/skydex main (checked 2026-12-13 under all 3 Gaia DR4 and TIC IDs)"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429; SIMBAD + VSX + VizieR + arXiv + Zenodo + Skydex were checked directly"
  result: "5842699035034520320 is a known SALT sdB2V with no prior variability detection; 5252806816177947008 and 5855452785819020032 have only periodless/unclassified Mowlavi+2021 DR2 scatter flags plus credited Gaia DR4 variability rows."
reported_to: "not yet"
---

## Evidence
All three targets lie in the Southern sky (`Dec = -62.5 deg` to `-71.9 deg`), passed multi-sector TESSCut harmonic pixel localization (`0.03-0.30 px` median offsets across `6-7` sectors each) despite crowded Southern fields, and received unconditional `HOLDS` in independent AI referee audits:

1. **`Gaia DR4 5842699035034520320` (`TIC 313268772`, `G = 15.07`, `BP-RP = +0.109`, `M_G = 4.68`):**
   - **Prior art credited:** Known hot subdwarf (`Geier et al. 2019`, `Culpan et al. 2022`, SALT `sdB2V:He07`, non-detection in `Snowdon et al. 2025`), periodless Gaia DR4 `vari_classifier_result = SDB`.
   - **New TESS variability detection:** Across all 6 TESSCut sectors (`S11, 12, 64, 65, 99, 100`; `44,689` cadences), pixel-level phase-locked harmonic maps lock **`P_dom = 6.41597 hr`** (`2P = 12.8319 hr`) onto the target WCS position in **6/6 sectors** (`0.046-0.295 px`, `SNR = 8.3-30.4`), with `0` classified variable neighbours within `40"`. Redward `RP > BP` dispersion favors a `6.416 hr` reflection binary (`sdB + dM/BD`), though `12.832 hr` ellipsoidal (`2P`, `0.5f = 2.1 sigma`) remains open pending RVs.
2. **`Gaia DR4 5252806816177947008` (`TIC 849158599`, `G = 16.72`, `BP-RP = -0.206`, `M_G = 4.76`):**
   - **Prior art credited:** Unclassified Gaia DR2 scatter entry in `Mowlavi et al. (2021, J/A+A/648/A44, AmpRP = 0.204 > AmpBP = 0.153, no period)` and Gaia DR4 `vari_short_timescale` (`P = 0.0775652 d`, `amp = 0.4189 mag`; absent `vari_eclipsing_binary` and `vari_compact_companion`, `used_in_training = False`).
   - **New 7-sector TESSCut localization:** All 7 active Southern CVZ sectors (`42,796` pts; blank edge Sector 11 excluded) localize **`P = 1.86156 hr`** (`LS SNR = 2,472.4`, `0/200` nulls) to **`0.049-0.182 px`** (`median 0.135 px`, `peak_snr = 10.0-72.7`), overcoming `r < 20"` crowding (`19` stars `G <= 21`, `21` total unfiltered, `maxFR = 13.97`; `r < 6"` has `1` faint star `FR = 0.0238`). Redward Gaia dispersion (`std_rp/std_bp = 1.263`, matching Mowlavi+2021 `AmpRP > AmpBP`) favors an irradiated hot `sdB + dM/BD` reflection binary candidate.
3. **`Gaia DR4 5855452785819020032` (`TIC 958733644`, `G = 17.18`, `BP-RP = +0.599`, `M_G = 5.44`, `b = -6.3 deg`):**
   - **Prior art credited:** Unclassified DR2 scatter entry in `Mowlavi et al. (2021, AmpG = 0.210, no period)`, plus Gaia DR4 `vari_eclipsing_binary` (`P = 0.5016705 d`, `depth_pri = 1.84 mag`, `depth_sec = 1.58 mag`), `vari_short_timescale` (`P/2 = 0.250836 d`), and `vari_classifier_result = ECL` (`used_in_training = False`).
   - **New 6-sector TESSCut confirmation:** All **6 active sectors** (including newly verified `S99, S100, S101`) lock **`P = 12.0401 hr`** (`LS SNR = 1,557.8`, `0/200` nulls) onto the target at **`0.033-0.271 px`** (`median 0.127 px`, `peak_snr = 21.3-49.4`) with deep detached/semi-detached eclipses (`a4/a2 = +0.64 to +0.73` in every sector), despite heavy `< 20"` crowding (`23` stars `G <= 21`, `25` unfiltered total, `maxFR = 22.29`; `r < 6"`: `1` star `FR = 0.1252`). **Extinction caveat:** Because `BP-RP = +0.599` at `b = -6.3 deg` (`d ~ 2.2 kpc`) has unconstrained Galactic-plane reddening (`Gaia ag = -0.076` unreliable), we do **not** label this star intrinsically blue without optical spectroscopy.

## Measured
- Full coordinates, Gaia photometry, periods, sector counts, WCS ranges, and neighbour counts are bundled in `findings/code/southern-sdb-subluminous-short-period-binaries/targets_summary.csv`.
- **Selection funnels:** Drawn from two Southern-sky Gaia DR4 compact-star sweeps (`1,624` bright Southern targets -> `169` preflight-gated -> `105` killed as prior art; and `565` faint Southern CVZ targets -> `99` offline-catalog-clean -> `5` killed by Rucinski/WCS cuts). Positive controls, negative controls, and synthetic injections were validated in both hunts.

## Inferred
- `5842699035034520320` and `5252806816177947008` are strong irradiated hot-subdwarf reflection binary candidates (`sdB + dM/BD` or `He-WD + dM`), pending phase-resolved spectroscopy to distinguish reflection (`1P`) from ellipsoidal (`2P`) or magnetic rotation and measure companion masses.
- `5855452785819020032` is a confirmed deep `12.04 hr` eclipsing binary whose intrinsic luminosity/temperature class requires extinction-corrected spectroscopy.

## Confidence
- **Computed:** 6-to-7-sector TESSCut WCS pixel locks (`0.03-0.30 px`), `0/200` permutation nulls, and Gaia/TESS period agreement.
- **Judgment call:** Exact binary component types (`sdB+dM` vs `BD` vs magnetic hot star; reddened subluminous vs main-sequence EB for `5855...`) require spectroscopy. Independently AI-refereed (`HOLDS`; not human peer-reviewed).

## Left out
- Sector 11 on `5252806816177947008` is blank/off-chip (`tgt_snr = 1.46`) and legitimately excluded. Solar-type `vari_compact_companion` ellipsoidal confirmations from the same sweeps are separated into a dedicated confirmation batch so physical classes are not mixed.

## Open questions
- Phase-resolved optical spectroscopy (SALT/VLT) on `5842699035034520320` (`G = 15.07`) and `5252806816177947008` (`G = 16.72`) to measure radial-velocity semi-amplitudes `K_1` and check for irradiated emission lines; classification spectrum + multiband eclipse light curves on `5855452785819020032` (`G = 17.18`) to measure extinction and component temperatures.

## Reproduce
- Run `python3 findings/code/southern-sdb-subluminous-short-period-binaries/reproduce.py` to verify `targets_summary.csv`.
- Raw archival inputs are public via ESA Gaia DR4 TAP, VizieR (`J/A+A/648/A44`), and MAST TESSCut.

## Corrections
- None yet.
