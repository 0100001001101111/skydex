---
id: dja-v46-delta-boss-protocluster-lyc-audit
name: Native-Exposure HST/UVIS Lyman-Continuum Audit of the DJA NIRSpec v4.6 Delta (N = 311) and Untouched z = 2.24 BOSS1244/BOSS1542 Protoclusters (N = 26)
short_description: 'Gaia-locked native HST/UVIS audit of 311 new DJA v4.6 galaxies & 26 z=2.24 BOSS protocluster members: 0 LyC leakers'
claim: Auditing 394 native CTE-corrected HST WFC3/UVIS _flc.fits exposures (259 strictly astrometrically locked at rms <= 120 mas; removing up to 498 mas peak-to-peak inter-visit gyro drift) across 311 strictly new DJA NIRSpec v4.6 minus v4.4 galaxies (326 galaxy-band tests in omitted GOODS-S/COSMOS F275W and non-HUDF F336W; min sep 0.569 arcsec from v4.4, 0.601 arcsec pairwise, 0 HUDF GO-18004 overlap) and 26 clean z = 2.24 BOSS1244-LYC/BOSS1542-LYC protocluster members (HST GO-17159 F225W) recovers 4/4 real positive LyC controls across F225W/F275W/F336W, yields 0 vetted novel leakers (0/326 Track 1, 0/26 Track 2), and sets self-calibrated 95% CL bounds f_esc,abs < 8.1% (F275W PSF), < 6.9% (F336W PSF), and < 2.26% PSF / < 8.54% AP24 (z = 2.24 protocluster F225W).
claim_type: null-result
status: finding
kind: high-redshift-null-constraint
topic: extragalactic
moving: false
hunt: high-z-lyman-continuum-leakers
uat:
- High-redshift galaxies
- Lyman-break galaxies
- Protoclusters
- Reionization
- Hubble Space Telescope
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-30'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/dja-v46-delta-boss-protocluster-lyc-audit/figure.webp
  figure_caption: 'Native HST/UVIS LyC audit: (A) Gaia-locked control stamps, (B) 498 mas WCS rescue, (C) S/N distribution, (D) science-cube bounds.'
summary_rows:
- label: Track 1 (DJA v4.6 delta)
  value: 311 unique strictly new galaxies (326 tests; 216/331 strict GAIA_LOCKED FLCs; 0 survivors)
- label: Track 2 (BOSS z=2.24)
  value: 26 clean SFGs/HAEs (BOSS1244+1542 GO-17159 F225W; 34/53 locked FLCs; 0 survivors)
- label: Blind controls & blank sky
  value: 4/4 real LCEs recovered (F225W/F275W/F336W), 2/2 nulls; 1/1,740 blank-sky >=4s FPs
- label: 95% CL clean-stack bounds
  value: F275W >31.60 AB (f_esc,abs<8.1%), F336W >32.50 AB (<6.9%), BOSS F225W >31.33 AB (<2.26% PSF / <8.54% AP24)
reproduce:
  command: python3 -I findings/code/dja-v46-delta-boss-protocluster-lyc-audit/reproduce.py
  files:
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/reproduce.py
    label: Pure-stdlib offline verifier checking frozen tables, dedup/novelty, stacks, and self-calibrated completeness bounds
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/data/track1_dja_v46_photometry.csv
    label: 326 strictly Gaia-locked DJA v4.6\v4.4 native-FLC galaxy-band measurements
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/data/track1_leads_forensics.csv
    label: Forensic SPEC1D, CR, and live 4XMM/CSC 2.1 vetting of strictly locked >=3.5s Track 1 lead(s)
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/data/track2_boss_f225w_photometry.csv
    label: All 29 covered GO-17159 BOSS1244/BOSS1542 F225W+F475W targets with 29/29 live 4XMM/CSC 2.1 X-ray checks
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/data/positive_and_null_controls.csv
    label: Blind recovery of 4/4 real positive LCEs (J1244-LyC1, Sunburst 1.1/1.2, F336W-189) and 2/2 HUDF nulls
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/data/astrometry_summary.csv
    label: Reconciled Gaia DR3 per-exposure lock statistics across all 394 native _flc.fits exposures
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/data/injections_and_blank_sky.json
    label: Empirical blank-sky calibration, 500-stack nulls, PSF/AP24/extended 0.25" injections, and SVO+Inoue+2014 grids
  - path: findings/code/dja-v46-delta-boss-protocluster-lyc-audit/data/manifest_sha256.json
    label: Frozen file-integrity manifest and byte sizes for all audit tables
  data_inputs: Public STScI MAST HST WFC3/UVIS native _flc.fits (GO-17159, UVCANDELS, HDUV, UVUDF, GO-18004, Sunburst), DJA NIRSpec v4.4 & v4.6 catalogs and SPEC1D FITS, ESA Gaia DR3, SVO FPS UVIS2 curves, VizieR 4XMM-DR13 & Chandra CSC 2.1, and published BOSS1244/BOSS1542 spectroscopic catalogs.
credit:
  observed_by: HST WFC3/UVIS (GO-17159 PI Xin Wang, GO-18004, UVCANDELS, HDUV, UVUDF), JWST NIRSpec DJA v4.6 (msaexp), Shi+2021, Wang+2022, Yang+2025, Shi+2026, Wang+2025 (J1244-LyC1)
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)'
data:
  survey: HST WFC3/UVIS native _flc.fits (F225W/F275W/F336W/F475W) & JWST NIRSpec (DJA v4.6)
  release: Public STScI archive HST _flc.fits, DJA NIRSpec v4.6, ESA Gaia DR3, SVO FPS
  usage_rules: Public archival data only; no proprietary observations used
known_check:
  date: '2026-12-30'
  sources: Live skydex.org/llms.txt (all 10 prior high-z-lyman-continuum-leakers entries), arXiv, CfA VizieR (4XMM-DR13, CSC 2.1, Gaia DR3), and STScI public archive
  result: Strictly disjoint from all 80,367 DJA v4.4 spectra (min sep 0.569 arcsec), pairwise deduplicated (min sep 0.601 arcsec), 0 GOODS-S F336W overlap with HUDF GO-18004 (+/-81 arcsec), and 0 prior Skydex audits on GO-17159 BOSS1244/BOSS1542. Across all 10 live Skydex high-z-lyman-continuum-leakers entries, 12 of 81 GOODS-S F275W galaxies (12/311 = 3.9% of Track 1; sep 0.13-0.53 arcsec) were previously audited on 60-mas drizzled UVUDF v2.0 with MUSE-HUDF DR2 in uvudf-2d-pixel-model-highz-lyc-null; here they are evaluated for the first time on Gaia-locked native _flc.fits with new DJA v4.6 JWST NIRSpec redshifts (299/311 are strictly first-time across all Skydex LyC audits). Published background merger J1244-LyC1 (Wang et al. 2025, arXiv:2512.23202) is explicitly credited and used as an in-frame positive control.
---

## Evidence

We audit two untouched high-redshift Lyman-continuum (LyC; $<912\,\text{\AA}$) regimes on **394 native, un-drizzled, CTE-corrected HST WFC3/UVIS `_flc.fits` exposures** (`259` strictly astrometrically locked at `rms <= 120 mas`; zero `HEADER_WCS` or `1`-star frames):

1. **Track 1 (`DJA NIRSpec v4.6 \ v4.4` Delta):** Every strictly new galaxy in `DJA v4.6` (`99,478` spectra) absent from `v4.4` (`80,367`; delta `+19,111`) at `z=2.45–4.10` passing an independent `>=2` emission-line check (`S/N>=3`; never trusting `Grade=3`) overlapping strictly `GAIA_LOCKED` (`n_gaia>=2, RUWE<=1.4, rms<=120 mas`) native `F275W` (`GOODS-S` `50/96`, `COSMOS` `79/100`—both omitted in the prior native-FLC audit) or non-HUDF `F336W` (`COSMOS` `7/22`, `GOODS-S` `39/48`, `GOODS-N` `41/65`; total `216/331` FLCs, median RMS `4.0–12.8 mas`). After pairwise deduplication (`min sep=0.601"`), Track 1 spans **311 unique strictly new galaxies (`326` galaxy-band tests)** with `min sep=0.569"` from all `80,367` `v4.4` spectra and `0` `GOODS-S F336W` overlap with the `GO-18004` HUDF core (`+/-81"`).
2. **Track 2 (`z=2.24` Protoclusters `BOSS1244-LYC` & `BOSS1542-LYC`, HST GO-17159):** Untouched archival `F225W` (`44` unique `_flc.fits`; `15/19` `BOSS1244` bridge-locked, `13/25` `BOSS1542` locked: `12` `GAIA_DIRECT` + `1` `GAIA_PLUS_F475W_BRIDGE` `iexi09g4q`, `rms<=120 mas`) and `F475W` (`3/6` `BOSS1244` `GAIA_LOW_N` `rms 10.6–19.3 mas`, `3/3` `BOSS1542` `GAIA_DIRECT`; total `34/53` locked) across `29` covered spectroscopic members (Shi+2021, Wang+2022, Yang+2025, Shi+2026), all `29/29` live-queried in `4XMM-DR13`/`CSC 2.1` (`0` hits): **26 clean `z~2.24` SFGs/HAEs** (`19` `BOSS1244`, `7` `BOSS1542`), one AGN (`Wang22 01165`), one background QSO (`BG QSO3`, `z=2.477`), and the published background merger **`J1244-LyC1`** (`z=2.387`; Wang et al. 2025, `arXiv:2512.23202`), credited and used as a blind in-frame `F225W` positive control.

## Native-Pixel Calibration and Blind Controls

Per-exposure Gaia DR3 locking removes massive inter-visit gyro drift: up to `310.7 mas` in `BOSS1244-LYC` (median RMS `56.1 mas`), **`498.0 mas` peak-to-peak** (`405 mas` Dec) in `BOSS1542-LYC` (median RMS `24.5 mas`; Panel B), and `56–959 mas` across Track 1 fields. Symmetric `3.0 sigma` cross-exposure CR clipping with `1`-pixel dilation excludes hits with **zero** mask-and-refill; outer-annulus (`0.40"–0.65"`) sky uses an iterated `3 sigma`-clipped **mean** (removing a `+0.28 sigma`/galaxy median bias on right-skewed Poisson sky); pixel weighting uses unbiased empirical outer-annulus variance. Empirical Moffat PSF (`FWHM=0.069"–0.090"`), `r=0.20"`, and `r=0.24"` (`AP24`) photometry is calibrated against **`1,740` blank-sky patches** (`990` Track 1, `750` Track 2; **`1/1,740` (`0.06%`)** `>=4.0 sigma` FPs; `500`-draw matched blank-sky stack means span `[-0.709 sigma, +0.017 sigma]`, zero positive pedestal). Exact SVO FPS UVIS2 curves verify LyC purity `99.80%` (`F225W`, `z=2.24`), `>=99.98%` (`F275W`, `z>=2.45`), and `>=99.998%` (`F336W`, `z>=3.12`).

Our pipeline blindly recovers **4/4 real LyC leakers** across all three UVIS bands (`Panel A`, `C`) and confirms **2/2 central nulls** (`NEG_z19863`, `NEG_3452147` on `5/6` clean `rms<=11.4 mas` `GO-18004` frames, excluding `119.1 mas` outlier `ifnx03pxq`):
- **`Sunburst 1.1` & `1.2` (`F275W`, `4/4` locked):** Shifting pre-Gaia DRZ coords by one common Gaia-DR3 frame offset `(+0.020", -0.230")` recovers **PSF `+16.87 sigma`/`+20.07 sigma`** and **`AP24` `+5.71 sigma`/`+6.45 sigma`** (`Half-A/B = +4.20/+3.88` and `+4.56/+4.59 sigma`).
- **`J1244-LyC1` (`F225W`, `z=2.387`) & `F336W-189` (`5/6` clean `F336W`, `z=3.462`):** Compact `0.10"–0.11"` off-nucleus morphologies recover at **`AP24 = +3.65 sigma` (`A/B = +2.89/+2.25 sigma`), `H1 = +3.37 sigma`** and **`H1 = +3.61 sigma`, `AP24 = +3.05 sigma` (`A/B = +2.14/+2.18 sigma`)**.

## Measured Bounds and Forensics

| Sample / Estimator | $N$ | Hits | Clean Stack (nJy, S/N) | 95% CL $m_{\rm LyC}$ | $f_{\rm esc,rel}$ | $f_{\rm esc,abs}$ | Science-Cube $f_{\rm leaker}$ (95% CL) |
|---|---:|---:|---|---:|---:|---:|---|
| Track 1 `F275W` PSF (`GDS+COS`) | 204 | 0 | $-0.260\pm0.423$ ($-0.61\sigma$) | $>31.60$ AB | $<20.8\%$ | $<8.1\%$ | $<1.37\%$ PSF ($27.5$, $C=70.3\%$), $<1.64\%$ ($28.0$) |
| Track 1 `F275W` `AP24` (`GDS+COS`) | 204 | 0 | $+1.056\pm1.174$ ($+0.90\sigma$) | $>30.09$ AB | $<85.8\%$ | $<33.5\%$ | $<1.74\%$ `AP24`-PSF ($27.0$, $C=55.3\%$) |
| Track 1 `F336W` PSF (`COS/GDS/GDN`) | 121 | 0 | $-0.028\pm0.186$ ($-0.15\sigma$) | $>32.50$ AB | $<13.4\%$ | $<6.9\%$ | $N=311$ unique; $<1.73\%$ ext. $0.25"$ ($27.0$) |
| Track 1 `F336W` `AP24` (`COS/GDS/GDN`) | 121 | 0 | $+1.319\pm0.604$ ($+2.18\sigma$) | $>30.40$ AB | $<91.5\%$ | $<46.8\%$ | ($C=55.6\%$ ext. $0.25"$ `AP24` $\ge4\sigma$) |
| Track 2 `BOSS` `F225W` PSF | 26 | 0 | $-0.526\pm0.544$ ($-0.97\sigma$) | $>31.33$ AB | $<5.8\%$ | $<2.26\%$ | $<11.5\%$ PSF ($28.0$, $C=100\%$) |
| Track 2 `BOSS` `F225W` `AP24` | 26 | 0 | $-1.204\pm2.054$ ($-0.59\sigma$) | $>29.89$ AB | $<21.9\%$ | $<8.54\%$ | $<13.0\%$ `AP24`-PSF & ext. ($27.0$, $C=88.5\%$) |

*Bounds use full `Inoue+2014` (`n=2..40`) IGM transmission, $L_{1500}/L_{900}=3$, Calzetti dust (`med A_V=0.40/0.29` Track 1; `A_V=0.4` Track 2, `<4.22%` `AP24` at `A_V=0.7`), and real-pixel injections directly onto all actual strictly locked clean science cubes (matching exact per-target `n_exp` and noise; zero borrowed factors).*

Across **326 strictly Gaia-locked Track 1 tests** (`0/326` `<= -3.5 sigma`; `0/326` `>=4.0 sigma`), the single raw `>=3.5 sigma` lead (`diver-gdn-02 1065877`, `GOODS-N F336W`, `z=4.019`, `PSF +3.57 sigma`, `0` X-ray hits) is forensically vetoed and excluded from the clean stack: aperture null (`AP20 -0.61 sigma`, `AP24 +0.11 sigma`), two central `3x3` CR hits (`+416 nJy`, `DQ=4096 +146 nJy`) plus a `DQ=16` hot pixel, and unphysical `f_esc,rel=36.2`. Unmasked `Track 1 F336W AP24` shows a `+2.18 sigma` neighbor-crowding pedestal (`PSF -0.15 sigma`). Across **26 clean `z=2.24` protocluster members**, `0/26` reach `>=3.5 sigma`, showing typical `z=2.24` protocluster SFGs/HAEs are not elevated global LyC leakers above field levels. Run `python3 -I findings/code/dja-v46-delta-boss-protocluster-lyc-audit/reproduce.py` to verify all frozen tables and recompute every metric offline.

## Corrections

- 2026-12-30: Initial submission.
