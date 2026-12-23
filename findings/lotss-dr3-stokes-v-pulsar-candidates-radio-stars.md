---
id: lotss-dr3-stokes-v-pulsar-candidates-radio-stars
name: "LoTSS DR3 Circular-Polarization (Stokes V) Census Across 6,602 deg²: Two Multi-Epoch Pulsar Candidates, Independent Radio ID of PSR J2218+4737, and Ten New 144 MHz Coherent Radio Stars"
batch_count: 13
short_description: "6,602 deg² LoTSS DR3 Stokes V census: 2 pulsar cands, PSR J2218+4737 radio ID, 10 new radio stars & 32 known pulsars"
subtitle: "379 new DR3 pointings (482 epochs, 32.0% of northern sky) · 189,669-AGN leakage envelope · 14/16 frozen DR2 controls · 45 visually verified detections"
claim: "A systematic 6-arcsec and 20-arcsec circular-polarization (Stokes V, 120-168 MHz) census of 379 brand-new LOFAR LoTSS DR3 pointings (482 epochs) covering 6,601.9 deg² inside r <= 2.75 deg (5,780.9 deg² inside r <= 2.50 deg; 32.0% of the northern sky, exceeding the 5,634 deg² V-LoTSS DR2 footprint)—empirically calibrated against I -> V leakage across 189,669 bright AGN and validated on 16 V-LoTSS DR2 blind controls (15/16 raw, 14/16 frozen, 100% Stokes V sign fidelity)—yields 45 visually verified detections with zero V-LoTSS DR2 overlap: 2 multi-epoch-confirmed, ultra-steep-spectrum, optically empty Galactic-plane pulsar candidates (ILTJ020445.16+665407.7 at 11.64 sigma combined across 2 pointings 18 months apart and ILTJ194051.98+181612.3 at 8.26 sigma combined across 2 epochs 1 week apart), 1 independent 144 MHz Stokes V (-6.41 sigma) and 0.79-arcsec continuum identification of unpublished Fermi-LAT pulsar PSR J2218+4737 (ILTJ221845.50+473714.7), 10 visually verified LoTSS DR3 coherent radio stars/M-dwarfs (AR Psc, NSV 16950, V0833 Tau, AD Leo, 2MASS J14105288+0755406, V1068 Tau, HIP 92549, V0813 And, UX Ari, and HIP 16879), and 32 cleanly separated blind recoveries of known pulsars."
claim_type: archival survey
status: verified
kind: radio-circular-polarization-survey
uat:
  - Radio pulsars
  - Pulsars
  - M dwarf stars
  - RS Canum Venaticorum variable stars
  - Sky surveys
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/fig1_leakage_and_controls.webp
  figure_caption: "Left: Empirical radial I -> V fractional circular-polarization leakage measured across 189,669 bright (I >= 50 mJy/beam) AGN (19,584 20-arcsec LOW-res + 170,085 6-arcsec HIGH-res) with the frozen radial cut max(1.5%, 0.8% + 0.8%*r) and all 45 visually verified LoTSS DR3 detections. Right: Blind V-LoTSS DR2 positive control recovery (15/16 raw, 14/16 frozen, 100% Stokes V sign fidelity)."
  crosshair: false
  cutout_label: "LoTSS DR3 Stokes V leakage calibration, pulsar candidate cutouts, and coherent radio star gallery"
  scale_label: "379 brand-new LoTSS DR3 pointings (6,601.9 deg², 32.0% of northern sky, 120-168 MHz)"
  cutouts:
    - src: findings/assets/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/fig1_leakage_and_controls.webp
      label: "Empirical radial I -> V leakage across 189,669 bright AGN and 15/16 raw (14/16 frozen) blind V-LoTSS DR2 positive controls"
    - src: findings/assets/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/fig2_pulsar_candidates_cutouts.webp
      label: "4-panel Stokes V, Stokes I + V contours, Pan-STARRS DR1, and unWISE cutouts for ILTJ020445.16+665407.7, ILTJ194051.98+181612.3, and ILTJ221845.50+473714.7 (PSR J2218+4737)"
    - src: findings/assets/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/fig3_coherent_radio_stars.webp
      label: "4-panel 6-arcsec Stokes V, Stokes I + V contours, LegacySurvey DR9, and unWISE cutouts for top DR3 coherent radio stars AR Psc, NSV 16950, AD Leo, and 2MASS J14105288+0755406"
coords: null
identifiers:
  - "ILTJ020445.16+665407.7"
  - "ILTJ194051.98+181612.3"
  - "ILTJ221845.50+473714.7"
  - "PSR J2218+4737"
summary_rows:
  - label: New DR3 sky swept
    value: "6,601.9 deg² (32.0% N sky)"
    dim: "379 valid pointings (482 epochs: 340 6\" + 39 20\"); 5,780.9 deg² at r <= 2.50° (> 5,634 deg² V-LoTSS DR2)"
  - label: Blind DR2 controls
    value: "15/16 raw · 14/16 frozen"
    dim: "100% Stokes V sign fidelity, 0.1\"-3.7\" offsets vs Callingham et al. (2023)"
  - label: Leakage envelope
    value: "189,669 bright AGN"
    dim: "|V|/I >= max(1.5%, 0.8% + 0.8%*r); 94 cleaned-catalog AGN leakage events cleanly vetoed"
  - label: Pulsar discoveries
    value: "2 gold cands + 1 Fermi ID"
    dim: "ILTJ020445.16+665407.7 (11.64σ), ILTJ194051.98+181612.3 (8.26σ), PSR J2218+4737 (0.79\" ID)"
  - label: Radio stars & pulsars
    value: "10 DR3 stars · 32 known PSRs"
    dim: "45 visually verified total (0 V-LoTSS DR2 overlap); 9 |V|>I noise tails & 8 artifacts transparently vetoed"
reproduce:
  command: "python3 findings/code/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/reproduce.py"
  files:
    - path: findings/code/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/reproduce.py
      label: Offline verification of sky area, 189,669-AGN leakage bins, 16 DR2 controls, multi-epoch SNRs, spectral indices, and 45-source catalog
    - path: findings/code/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/verified_dr3_stokesv_catalog.csv
      label: Complete 45-source visually verified LoTSS DR3 Stokes V catalog (2 pulsar candidates, 1 Fermi pulsar radio ID, 10 DR3 radio stars, 32 known pulsars)
    - path: findings/code/lotss-dr3-stokes-v-pulsar-candidates-radio-stars/survey_summary.json
      label: Archive inventory, 16 blind DR2 control benchmarks, 189,669-AGN radial leakage tables, multi-epoch logs, and full veto accounting
  repo: null
  data_inputs: "Public LOFAR LoTSS DR3 Stokes V/I dirty images (SURF Data Repository stokes_small.tar, 120-168 MHz) and cleaned Stokes I catalog (vo.astron.nl lotss_dr3.main_sources), cross-matched against V-LoTSS DR2 (Callingham et al. 2023), ATNF Pulsar Catalogue, Pulsar Survey Scraper, GalacticMSPs, Gaia DR3/DR4, Pan-STARRS DR1, LegacySurvey DR9, unWISE, NVSS, and VLASS."
credit:
  observed_by: "LOFAR Surveys Key Science Project (LoTSS DR3 public archive via ASTRON VO and SURF Data Repository)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "LOFAR Two-metre Sky Survey Data Release 3 (LoTSS DR3, 120-168 MHz)"
  release: "Public LoTSS DR3 Stokes V/I pointing archives (SURF) and lotss_dr3.main_sources (ASTRON TAP)"
  usage_rules: "All input radio images and cross-match catalogs are public non-embargoed astronomical archives; only compact derived tables and WebP cutouts are redistributed here."
known_check:
  date: "2026-12-22"
  sources:
    - "V-LoTSS DR2 catalog (Callingham et al. 2023, A&A 670, A124)"
    - "ATNF Pulsar Catalogue (4,503 pulsars incl. 241 ecliptic-coordinate MSPs)"
    - "Pulsar Survey Scraper (288-arcsec radius) and GalacticMSPs (600-arcsec radius)"
    - "AAVSO VSX, arXiv (title/abstract), Gaia DR3/DR4, Pan-STARRS DR1, AllWISE/unWISE, NVSS, VLASS"
    - "Skydex archive (all 13,189 files checked; cross-referenced with companion finding multimessenger-spherex-euclid-tsz-gaia-erosita)"
    - "CDS/CfA SIMBAD and OpenAlex (unavailable: HTTP 404/timeout and rate-limit during 2026-12-22 automated audit; offset by ATNF, PSS, GalacticMSPs, VSX, arXiv, and visual cutout vetting)"
  result: "Zero V-LoTSS DR2 overlap across all 45 verified sources. ILTJ020445.16+665407.7 and ILTJ194051.98+181612.3 are absent from ATNF, Pulsar Survey Scraper, GalacticMSPs, VSX, arXiv, and prior Skydex claims. ILTJ221845.50+473714.7 provides an independent 144 MHz Stokes V and 0.79-arcsec continuum identification of unpublished Fermi-LAT pulsar PSR J2218+4737 (Clark et al., in prep). All 32 known pulsars are cleanly separated as blind recoveries. Among the 10 new LoTSS DR3 144 MHz Stokes V stars, AR Psc, V0833 Tau, and UX Ari have prior 887.5 MHz Stokes V detections in ASKAP RACS-low2, and the pre-visual-vetting LoTSS DR3 list was previously ingested into our companion Gaia DR4 binary-vs-SPI classification table (multimessenger-spherex-euclid-tsz-gaia-erosita)."
reported_to: "not yet"
---

## Plain-language summary
Circularly polarized meter-wavelength radio emission cleanly isolates extreme magnetospheres—radio pulsars and magnetically active stars—because ordinary background galaxies emit virtually zero circular polarization. By sweeping `6,602 deg²` of brand-new LOFAR LoTSS DR3 sky outside V-LoTSS DR2, calibrating instrumental leakage across `189,669` bright galaxies, and visually inspecting every finalist, we blindly recover `32` known pulsars and identify two multi-epoch-confirmed Galactic-plane pulsar candidates, an independent 144 MHz radio counterpart to the unpublished Fermi-LAT pulsar `PSR J2218+4737`, and ten brand-new LoTSS DR3 circularly polarized stars and M-dwarfs.

## Introduction
V-LoTSS DR2 (Callingham et al. 2023) established 120–168 MHz circular-polarization (`Stokes V`) imaging as a dispersion- and acceleration-free pulsar and stellar-magnetosphere finder. Partitioning all `2,551` public LoTSS DR3 pointings against the `841` LoTSS DR2 mosaics yields `1,523` DR3-only and `187` DR2-border fields (`1,710` new/border total), all with `100.0%` `stokes_small.tar` archive completeness (`415` online in standard storage, `1,295` in cold archive). Sweeping the online DR3-new fields surpasses the published V-LoTSS DR2 sky area while probing previously unexplored Galactic latitudes at `6"` resolution.

## Methods
We processed `379` valid brand-new LoTSS DR3 pointings (`482` epochs: `340` at `6"` full resolution and `39` at `20"` resolution), covering an exact non-overlapping northern sky area of `5,780.9 deg²` inside `r <= 2.50°` (`28.0%` of the northern sky) and `6,601.9 deg²` inside `r <= 2.75°` (`32.0%`, exceeding V-LoTSS DR2's `5,634 deg²`). Primary-beam-corrected Stokes V and I planes were streamed via HTTP byte-range reads of `image_full_{high,low}_stokesV*.dirty.corr.fits`. Local noise used `σ_V = max(1.4826·MAD, σ_clip)` in a `[2θ_b, 8θ_b]` annulus, paired with PSF compactness (`core_frac >= 0.25`, `nb3_ratio >= 0.25`, `peak_to_ann_max >= 1.35`) and bright-source sidelobe vetoes within `15'`. Empirical `I -> V` leakage was measured across `189,669` bright (`I >= 50 mJy/beam`) AGN (`19,584` 20" + `170,085` 6"), freezing `|V|/I >= max(1.5%, 0.8% + 0.8%·r_deg)` against both same-epoch dirty Stokes I and the cleaned `6"` catalog (`lotss_dr3.main_sources`). Detection cuts required `|V|/σ_V >= 5.5` with a coincident Stokes I match (`>= 6.5` without, or `>= 6.8` multi-epoch same-sign combined), followed by mandatory 4-panel visual inspection enforcing `<3"` V-to-I coincidence and `|V| <= I_same-epoch`. On `16` online V-LoTSS DR2 blind controls (`12` at 20", `4` at 6"), the frozen pipeline recovered `15/16` (`93.8%`) raw—including brown dwarf `BDR J1750+3809` at `-5.25σ`—and `14/16` (`87.5%`) under frozen cuts with `100%` Stokes V sign fidelity and `0.1"–3.7"` offsets.

## Results
From `213` initial candidates across the `379` new pointings, automated cuts vetoed `94` bright-AGN leakage events via `lotss_dr3.main_sources` and `35` `<6.5σ` Stokes-I-absent excursions, leaving `84` sources for visual inspection. Visual vetting confirmed **`45` astrophysical detections** (`0` V-LoTSS DR2 overlap): **`2` uncatalogued Galactic-plane pulsar candidates**, **`1` independent 144 MHz radio ID of unpublished Fermi-LAT pulsar `PSR J2218+4737`** (Clark et al., in prep), **`10` brand-new LoTSS DR3 coherent radio stars/binaries** (noting prior 887.5 MHz RACS-low2 Stokes V detections for `AR Psc`, `V0833 Tau`, and `UX Ari`, and cross-referencing our companion Gaia DR4 binary/SPI classification in `multimessenger-spherex-euclid-tsz-gaia-erosita`), and **`32` cleanly separated known pulsar blind recoveries** (`30` classic ATNF including ecliptic MSPs `PSR J0740+6620` at `+23.9σ` and `PSR J0358+4155` at `+6.1σ`, plus `2` FAST GPPS/Pulsar Survey Scraper pulsars `PSR J1930+1708g` and `PSR J1936+2458g`, alongside a separate `90.8"` single-dish association between `ILTJ204139.56+455145.5` and `PSR J2041+46_P`).

| Source / Star | Class | RA, Dec (deg) | Epochs / Mode | V (mJy) | SNR_V (Comb) | I_DR3 (mJy) | Pol. frac. | Key Signature |
|---|---|---|---:|---:|---:|---:|---:|---|
| `ILTJ020445.16+665407.7` | **Uncat. PSR cand.** | `31.1882, +66.9025` | `P033+66`,`P026+66` | `-1.09/-1.21` | `-9.8` (**11.64σ**) | `16.41` | `6.7%` | α<-1.15, empty <3", l=130.1° b=+5.0° |
| `ILTJ194051.98+181612.3` | **Uncat. PSR cand.** | `295.2162, +18.2702` | `P294+18` (2 ep) | `+1.30/+1.84` | `+6.4` (**8.26σ**) | `17.43` | `10.5%` | α<-1.17, empty <3", l=54.8° b=-2.2° |
| `ILTJ221845.50+473714.7` | **Fermi `J2218+4737` ID** | `334.6898, +47.6210` | `P333+48` (6") | `-0.68` | **`-6.41σ`** | `6.89` | `9.9%` | Unresolved `s_code=S`, 0.79" offset, α<-0.86 |
| `AR Psc` (`HIP 6454`) | DR3 star (RS CVn) | `20.7372, +7.4207` | `P021+09`,`P021+06` | `+9.88` | `+17.1` (**18.61σ**) | `5.77` | `88–100%` | Multi-pointing flare (d=45.5 pc, G=7.08) |
| `NSV 16950` (`HIP 31989`) | DR3 star (binary) | `100.2674, +53.3980` | `P101+52` (6") | `+2.52` | **`+17.42σ`** | `2.41` | `104.5%` | Active binary (d=170.1 pc, G=7.33) |
| `V0833 Tau` (`HIP 21482`) | DR3 star (BY Dra) | `69.2026, +27.1316` | `P068+26` (20") | `+2.72` | **`+14.59σ`** | `2.59` | `105.0%` | Flare binary (d=17.4 pc, μ=275 mas/yr) |
| `AD Leo` (`GJ 388`) | DR3 M-dwarf | `154.8977, +19.8695` | `P152+19` (6") | `-4.78` | **`-13.47σ`** | `3.97` | `120.4%` | 4.97 pc flare M-dwarf (flaring epoch) |
| `2MASS J14105288+0755406` | DR3 M-dwarf | `212.7199, +7.9281` | `P213+10` (6") | `+7.62` | **`+12.30σ`** | `2.17` | `>100%` | 34.1 pc M-dwarf burst (I_ep=11.7 mJy) |
| `V1068 Tau` | DR3 star (TTS) | `64.1171, +28.1260` | `P064+29` (20") | `+1.70` | **`+9.48σ`** | `1.48` | `114.9%` | Active Taurus star (d=129.8 pc, G=12.07) |
| `HIP 92549` | DR3 star (binary) | `282.8949, +52.9771` | `P283+53` (6") | `+0.61` | **`+8.95σ`** | `1.04` | `58.6%` | Naked-eye star (G=5.31, d=26.5 pc) |
| `V0813 And` | DR3 star (BY Dra) | `348.5944, +48.3984` | `P348+48` (6") | `-0.63` | **`-6.89σ`** | `0.54` | `111.5%` | Crisp 6" Stokes V/I (d=60.3 pc, G=9.01) |
| `UX Ari` (`HIP 16042`) | DR3 star (RS CVn) | `51.6481, +28.7149` | `P051+31` (20") | `-2.04` | **`-6.42σ`** | `2.06` | `99.3%` | Classic RS CVn binary (d=50.5 pc, G=6.33) |
| `HIP 16879` (`P056+26`) | DR3 star (binary) | `54.2976, +25.9896` | `P056+26` (6") | `-1.27` | **`-5.80σ`** | `0.81` | `~100%` | High-PM binary (d=36.6 pc, μ=360 mas/yr) |

## Discussion
Enforcing `|V| <= I_same-epoch` and 4-panel visual inspection transparently withheld `9` single-epoch `6.5–7.1σ` Stokes-I-absent dirty-image noise/RFI tails (`|V|/I_loc = 166%–765%`, matching the `~5–15` excursions expected across `~3.5×10^8` independent `6"` beams) plus `8` visual vetoes (`4` offset-I noise peaks at `5"–10"`, `2` calibration ripples, and bright-AGN sidelobes). Although `ILTJ020445.16+665407.7` and `ILTJ194051.98+181612.3` satisfy every multi-epoch polarization, ultra-steep-spectrum (`α < -1.15` vs. VLASS 3 GHz `<0.5 mJy`), and optically empty criterion for radio pulsars, obscured steep-spectrum binaries or radio-loud substellar objects cannot be excluded from continuum maps alone. Targeted LOFAR/FAST/GBT beamformed pulsation searches toward both candidates—and staging the remaining `1,295` archived DR3-new pointings—provide the decisive confirmation and next survey step.
