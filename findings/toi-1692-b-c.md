---
id: toi-1692-b-c
name: TOI-1692 b & c
short_description: Statistically validated pair of warm Neptunian planets (5.24 and 7.64 Earth radii) orbiting the late-F star TOI-1692
subtitle: '337.8 pc late-F star (T = 10.74) · b: 17.73 d, 5.24 R⊕ (FPP = 0.00088) · c: 32.21 d, 7.64 R⊕ (FPP = 1.9e-7) · Pure M = 1'
claim: 'Public TESS SPOC 120-s photometry across 29 sectors (out of 36 total TESS sectors) combined with Keck2 10 m NIRC2 K-band adaptive optics, Gemini-N 8 m ''Alopeke speckle imaging, archival SAI-2.5m speckle imaging, NOT/FIES and FLWO/TRES reconnaissance spectra, and Gaia DR4 astrometry independently statistically validates both inner TESS Objects of Interest TOI-1692.01 and TOI-1692.02 (initial CTOI TIC 288636342.02 by Ethan Kruse) as a two-planet warm Neptunian system around TIC 288636342 (TYC 4574-518-1) with pure M = 1 unboosted TRICERATOPS probabilities: TOI-1692 b (P = 17.728742 d, Rp = 5.24 R⊕, FPP = 0.000877, NFPP = 0.000000) and TOI-1692 c (P = 32.207901 d, Rp = 7.64 R⊕, FPP = 1.9e-7, NFPP = 0.000000). The outer candidate TOI-1692.03 (171.86 d / Brown 2026 85.93 d, 10.5281/zenodo.23297362) is masked from out-of-transit baselines and is neither claimed nor validated here. Statistical validation does not constitute dynamical mass confirmation.'
claim_type: confirmation
status: candidate
kind: exoplanet-transit-candidate
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-16'
reported_to: not yet — full manuscript and Zenodo preprint in preparation
reproduce:
  repo: null
  files:
  - findings/code/toi-1692-b-c/folds.json
  - findings/code/toi-1692-b-c/verify.py
  command: python3 findings/code/toi-1692-b-c/verify.py --offline
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - unwise
coords:
  ra_deg: 279.464343
  dec_deg: 78.611108
  epoch_mjd: null
identifiers:
- TOI-1692 b
- TOI-1692 c
- TOI-1692.01
- TOI-1692.02
- TOI-1692
- TYC 4574-518-1
- TYC 4574-00518-1
- 2MASS J18375149+7836401
- WISE J183751.46+783640.0
- UCAC4 844-014237
- TIC 288636342
- Gaia DR4 2294040683899770752
- Gaia DR3 2294040679602868736
summary_rows:
- label: toi-1692 b (.01)
  value: P = 17.728742 d · 5.244 (+0.305/-0.291) R⊕
  dim: T14 = 6.56 hr · Teq = 954 K (A_B = 0) · Unboosted M = 1 FPP = 0.000877, NFPP = 0.0000
- label: toi-1692 c (.02)
  value: P = 32.207901 d · 7.637 (+0.448/-0.421) R⊕
  dim: T14 = 7.65 hr · Teq = 782 K (A_B = 0) · Unboosted M = 1 FPP = 1.9e-7 (< 1e-6), NFPP = 0.0000
- label: host star
  value: TYC 4574-518-1 · late-F · 337.76 pc · T = 10.74
  dim: Teff = 6210 ± 177 K · R★ = 1.468 R☉ · M★ = 1.283 M☉ · Gaia DR4 RUWE = 0.963
- label: architecture & stability
  value: P_c / P_b = 1.8167 · ΔH = 10.4 R_H · 100 kyr MEGNO = 2.0000–2.0002
  dim: AMD stable (β = 0.011 at e = 0.02); outer .03 (85.93/171.86 d) masked only, not validated
- label: jwst & rv prospects
  value: Near-CVZ (β_ecl = +77.7°) · TSM = 27.2 (b) / 36.3 (c)
  dim: 27/42 (b) & 15/23 (c) JWST windows in 2027–2028 (σ_t ≤ 6.9 / 4.9 min); K_RV ≈ 5.0–8.4 m/s
viewer_data:
  plot:
    mode: phase
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm; TOI-1692 c offset -2200 ppm)
    y_ref: 0
    series:
    - label: TOI-1692 b (SPOC PDCSAP)
      points:
      - - -10.0
        - 31.4
        - 86.8
      - - -9.5
        - -50.9
        - 86.2
      - - -9.0
        - -95.6
        - 85.3
      - - -8.5
        - -55.2
        - 85.4
      - - -8.0
        - 42.9
        - 85.5
      - - -7.5
        - 74.1
        - 84.3
      - - -7.0
        - -124.9
        - 83.7
      - - -6.5
        - -91.1
        - 84.0
      - - -6.0
        - 44.9
        - 83.7
      - - -5.5
        - 17.5
        - 83.8
      - - -5.0
        - 16.0
        - 83.8
      - - -4.5
        - -107.9
        - 84.0
      - - -4.0
        - 65.5
        - 83.8
      - - -3.5
        - -62.2
        - 83.8
      - - -3.0
        - -763.2
        - 83.8
      - - -2.5
        - -1111.3
        - 83.9
      - - -2.0
        - -1247.1
        - 83.9
      - - -1.5
        - -1123.5
        - 83.8
      - - -1.0
        - -1264.5
        - 83.9
      - - -0.5
        - -1148.6
        - 83.9
      - - 0.0
        - -1288.1
        - 84.0
      - - 0.5
        - -1216.5
        - 83.8
      - - 1.0
        - -1320.8
        - 83.8
      - - 1.5
        - -1374.5
        - 84.1
      - - 2.0
        - -1036.1
        - 83.9
      - - 2.5
        - -1053.6
        - 83.7
      - - 3.0
        - -567.8
        - 84.0
      - - 3.5
        - 15.5
        - 84.2
      - - 4.0
        - 21.5
        - 84.2
      - - 4.5
        - -20.6
        - 84.1
      - - 5.0
        - -2.2
        - 83.9
      - - 5.5
        - 76.8
        - 84.0
      - - 6.0
        - -41.5
        - 85.3
      - - 6.5
        - -124.1
        - 85.6
      - - 7.0
        - -7.9
        - 86.2
      - - 7.5
        - 84.7
        - 85.7
      - - 8.0
        - 139.8
        - 85.3
      - - 8.5
        - 104.5
        - 85.2
      - - 9.0
        - 145.1
        - 85.3
      - - 9.5
        - -19.7
        - 85.4
      - - 10.0
        - 45.6
        - 85.5
    - label: TOI-1692 b (SPOC SAP)
      points:
      - - -10.0
        - 43.0
        - 86.4
      - - -9.5
        - -18.8
        - 85.8
      - - -9.0
        - -79.3
        - 84.9
      - - -8.5
        - -51.0
        - 85.0
      - - -8.0
        - 58.6
        - 85.1
      - - -7.5
        - 107.1
        - 83.9
      - - -7.0
        - -99.5
        - 83.3
      - - -6.5
        - -68.2
        - 83.6
      - - -6.0
        - 28.2
        - 83.3
      - - -5.5
        - 19.0
        - 83.4
      - - -5.0
        - 45.6
        - 83.4
      - - -4.5
        - -103.6
        - 83.6
      - - -4.0
        - 68.7
        - 83.4
      - - -3.5
        - -97.7
        - 83.4
      - - -3.0
        - -738.3
        - 83.4
      - - -2.5
        - -1113.3
        - 83.5
      - - -2.0
        - -1239.5
        - 83.6
      - - -1.5
        - -1155.4
        - 83.4
      - - -1.0
        - -1287.2
        - 83.5
      - - -0.5
        - -1173.2
        - 83.5
      - - 0.0
        - -1295.6
        - 83.6
      - - 0.5
        - -1213.8
        - 83.4
      - - 1.0
        - -1307.6
        - 83.5
      - - 1.5
        - -1420.2
        - 83.7
      - - 2.0
        - -1079.1
        - 83.5
      - - 2.5
        - -1054.5
        - 83.3
      - - 3.0
        - -566.6
        - 83.6
      - - 3.5
        - 10.1
        - 83.8
      - - 4.0
        - 6.2
        - 83.8
      - - 4.5
        - -57.4
        - 83.8
      - - 5.0
        - -33.8
        - 83.5
      - - 5.5
        - 49.5
        - 83.6
      - - 6.0
        - -141.3
        - 85.0
      - - 6.5
        - -200.1
        - 85.3
      - - 7.0
        - -6.9
        - 85.8
      - - 7.5
        - 124.8
        - 85.3
      - - 8.0
        - 100.5
        - 84.9
      - - 8.5
        - 68.7
        - 84.8
      - - 9.0
        - 118.3
        - 85.0
      - - 9.5
        - -36.6
        - 85.0
      - - 10.0
        - 14.9
        - 85.1
    - label: TOI-1692 c (SPOC PDCSAP, -2200 ppm)
      points:
      - - -10.0
        - -2287.0
        - 123.4
      - - -9.5
        - -2176.2
        - 123.6
      - - -9.0
        - -2219.0
        - 123.3
      - - -8.5
        - -2174.4
        - 123.2
      - - -8.0
        - -2197.7
        - 123.4
      - - -7.5
        - -2300.6
        - 123.4
      - - -7.0
        - -2282.2
        - 123.1
      - - -6.5
        - -2131.2
        - 120.7
      - - -6.0
        - -2314.4
        - 118.8
      - - -5.5
        - -2074.7
        - 119.0
      - - -5.0
        - -2159.9
        - 118.8
      - - -4.5
        - -2076.0
        - 119.1
      - - -4.0
        - -2063.2
        - 119.0
      - - -3.5
        - -3487.7
        - 118.9
      - - -3.0
        - -4192.4
        - 118.7
      - - -2.5
        - -4623.6
        - 118.9
      - - -2.0
        - -4528.5
        - 118.7
      - - -1.5
        - -4695.4
        - 118.7
      - - -1.0
        - -4882.4
        - 118.9
      - - -0.5
        - -4788.1
        - 119.0
      - - 0.0
        - -4802.1
        - 118.9
      - - 0.5
        - -4958.9
        - 118.7
      - - 1.0
        - -4704.9
        - 118.9
      - - 1.5
        - -4600.4
        - 120.3
      - - 2.0
        - -4592.4
        - 118.6
      - - 2.5
        - -4500.2
        - 118.6
      - - 3.0
        - -4297.0
        - 118.6
      - - 3.5
        - -3454.7
        - 118.9
      - - 4.0
        - -2022.2
        - 118.7
      - - 4.5
        - -1990.6
        - 119.0
      - - 5.0
        - -2173.1
        - 118.8
      - - 5.5
        - -2123.1
        - 119.1
      - - 6.0
        - -2148.4
        - 118.9
      - - 6.5
        - -2236.9
        - 119.4
      - - 7.0
        - -2048.3
        - 118.9
      - - 7.5
        - -2110.3
        - 119.1
      - - 8.0
        - -2222.3
        - 120.6
      - - 8.5
        - -2209.1
        - 119.6
      - - 9.0
        - -2253.7
        - 120.0
      - - 9.5
        - -2259.3
        - 118.9
      - - 10.0
        - -2168.2
        - 118.9
    - label: TOI-1692 c (SPOC SAP, -2200 ppm)
      points:
      - - -10.0
        - -2300.2
        - 122.9
      - - -9.5
        - -2177.8
        - 123.1
      - - -9.0
        - -2294.1
        - 122.8
      - - -8.5
        - -2230.2
        - 122.8
      - - -8.0
        - -2268.6
        - 123.0
      - - -7.5
        - -2322.7
        - 122.9
      - - -7.0
        - -2304.4
        - 122.7
      - - -6.5
        - -2186.8
        - 120.3
      - - -6.0
        - -2365.3
        - 118.3
      - - -5.5
        - -2146.5
        - 118.5
      - - -5.0
        - -2193.3
        - 118.3
      - - -4.5
        - -2072.4
        - 118.6
      - - -4.0
        - -2114.5
        - 118.5
      - - -3.5
        - -3559.9
        - 118.5
      - - -3.0
        - -4200.9
        - 118.2
      - - -2.5
        - -4672.2
        - 118.5
      - - -2.0
        - -4572.5
        - 118.2
      - - -1.5
        - -4787.1
        - 118.2
      - - -1.0
        - -4935.5
        - 118.5
      - - -0.5
        - -4866.4
        - 118.5
      - - 0.0
        - -4864.9
        - 118.5
      - - 0.5
        - -5047.4
        - 118.2
      - - 1.0
        - -4786.1
        - 118.4
      - - 1.5
        - -4669.8
        - 119.8
      - - 2.0
        - -4669.4
        - 118.2
      - - 2.5
        - -4569.9
        - 118.2
      - - 3.0
        - -4415.4
        - 118.1
      - - 3.5
        - -3493.0
        - 118.4
      - - 4.0
        - -2083.5
        - 118.3
      - - 4.5
        - -2065.4
        - 118.5
      - - 5.0
        - -2212.9
        - 118.3
      - - 5.5
        - -2151.7
        - 118.6
      - - 6.0
        - -2231.1
        - 118.4
      - - 6.5
        - -2305.2
        - 118.9
      - - 7.0
        - -2140.7
        - 118.5
      - - 7.5
        - -2177.3
        - 118.7
      - - 8.0
        - -2284.3
        - 120.2
      - - 8.5
        - -2224.1
        - 119.1
      - - 9.0
        - -2249.6
        - 119.5
      - - 9.5
        - -2261.9
        - 118.5
      - - 10.0
        - -2133.5
        - 118.5
---
## Summary

I present the independent statistical validation of the two inner TESS Objects of Interest **TOI-1692.01** and **TOI-1692.02** as the warm Neptunian multi-planet system **TOI-1692 b & c**, orbiting the late-F star **TOI-1692** (TYC 4574-518-1, 2MASS J18375149+7836401, TIC 288636342, Gaia DR4 2294040683899770752; $T = 10.741$, $V = 11.056$, $K_s = 10.005$, $d = 337.76 \pm 0.63\,\mathrm{pc}$) near the northern ecliptic pole ($\beta_{\mathrm{ecl}} = +77.66^\circ$). Combining 29 sectors of TESS SPOC 120-s photometry (out of 36 total TESS sectors), Keck2 10 m NIRC2 $K$-band adaptive optics, Gemini-N 8 m `'Alopeke` speckle imaging, archival SAI-2.5m speckle imaging, four high-resolution reconnaissance spectra (NOT/FIES and FLWO/TRES), and live Gaia DR4 astrometry, each planet passes statistical validation independently at pure $M = 1$ without requiring any multiplicity boost:

- **TOI-1692 b (`TOI-1692.01`):** $P = 17.7287422^{+0.0000315}_{-0.0000332}\,\mathrm{d}$, $R_p = 5.244^{+0.305}_{-0.291}\,R_\oplus$, $T_{\mathrm{eq}} = 954 \pm 39\,\mathrm{K}$ ($A_B = 0$), unboosted $M = 1$ TRICERATOPS $\mathrm{FPP} = 0.000877 \pm 0.000561$ (SEM), $\mathrm{NFPP} = 0.000000$.
- **TOI-1692 c (`TOI-1692.02`):** $P = 32.2079012^{+0.0000480}_{-0.0000473}\,\mathrm{d}$, $R_p = 7.637^{+0.448}_{-0.421}\,R_\oplus$, $T_{\mathrm{eq}} = 782 \pm 32\,\mathrm{K}$ ($A_B = 0$), unboosted $M = 1$ TRICERATOPS $\mathrm{FPP} = 1.9 \times 10^{-7}$ ($< 10^{-6}$), $\mathrm{NFPP} = 0.000000$.

**Explicit scope boundary on `TOI-1692.03`:** Only the inner two planets **TOI-1692 b** ($17.73\,\mathrm{d}$) and **TOI-1692 c** ($32.21\,\mathrm{d}$) are statistically validated and claimed here. A third, outer transit candidate (`TOI-1692.03`, listed on ExoFOP-TESS at $171.8645\,\mathrm{d}$ since 2026-11-06; half-period $85.9319\,\mathrm{d}$ previously preregistered as an unvalidated transit candidate by **David H. Brown 2026**, [`10.5281/zenodo.23297362`](https://doi.org/10.5281/zenodo.23297362)) is masked from all out-of-transit baselines and included solely as an optional 3-planet dynamical sensitivity check; it is neither claimed nor validated in this finding.

I explicitly credit the TESS Science Processing Operations Center (SPOC) and TESS Science Office for alerting `TOI-1692.01` (2020-01-30) and `TOI-1692.02` (2020-09-11), **Ethan Kruse** for the initial Community TOI submission of `TIC 288636342.02` (2020-04-01, GI Program G022227), **Gonzales / D. Ciardi** for public Keck2 10 m NIRC2 $K$-band AO imaging (2020-05-28), **S. Howell** for public Gemini-N 8 m `'Alopeke` 562/832 nm speckle imaging (2025-06-12), **B. Safonov** for archival SAI-2.5m $I$-band speckle imaging (2021-07-15), **L. Buchhave**, **A. Bieryla**, and **D. Latham** for public NOT/FIES and FLWO/TRES spectra (2020–2021), and **R. Schwarz** and **K. Collins** for TFOP SG1 ground-based photometric notes.

**Author:** Anton Wilhelm Doos (`@dlab-anton`, ORCID `0009-0003-5639-9452`).

## Prior-art & Novelty Check

On 2026-12-16 UTC, I audited 10 stellar and planet aliases (`TIC 288636342`, `TOI-1692`, `TOI-1692 b`, `TOI-1692 c`, `TOI-1692.01`, `TOI-1692.02`, `TYC 4574-518-1`, `TYC 4574-00518-1`, `Gaia DR4 2294040683899770752`, and `Gaia DR3 2294040679602868736`) across 11 public astronomical databases, archives, literature catalogs, and code repositories. Because TOI-1692 lies at $\delta = +78.61^\circ$ (far north of the ESO observing horizon), southern ESO precision-RV archives were not queried. Every queried source confirms that neither `TOI-1692.01` nor `TOI-1692.02` had previously been statistically validated or dynamically confirmed:

1. **NASA Exoplanet Archive (`ps`, `pscomppars`, and `toi`):** 0 confirmed or validated planet entries for `TIC 288636342` / `TOI-1692` in `ps` and `pscomppars` (7 `ps` substring hits on `1692` belong to unrelated `Kepler-1692`, `TIC 158324044`); the `toi` table lists `TOI-1692.01`, `TOI-1692.02`, and `TOI-1692.03` strictly as unvalidated Planet Candidates (`PC`).
2. **Live ExoFOP-TESS (catalog, observing notes, and archival follow-up files):** Confirmed-planets field empty; TESS and TFOPWG dispositions set to `PC` ("Active planet candidate") for `.01`, `.02`, and `.03`; initial CTOI credit verified for Ethan Kruse (`TIC 288636342.02`, 2020-04-01); observing notes (D. Latham 2021-06-08 and 2021-06-19; M. Lund) and archival imaging, spectroscopy, and SG1 time-series notes inspected with 0 prior confirmations or validations.
3. **SIMBAD (CfA TAP) & Giacalone et al. (2021) primary-table inspection:** `TOI-1692` (`*`) and unvalidated planet candidates (`Pl?`) carry 7 bibliographic references, all triaged: Guerrero et al. (2021, `2021ApJS..254...39G`, TESS Prime Mission TOI catalog), Giacalone et al. (2021, `2021AJ....161...24G`, `arXiv:2002.00691`), Howard (2022, `2022MNRAS.512L..60H`, TESS TOI flare survey), Sha et al. (2023, `2023MNRAS.524.1113S`, TOI-2000 comparison), Frensch et al. (2025, `2025MNRAS.540.1144F`, warm sub-Saturn candidate eccentricity sample), Turtelboom et al. (2025, `2025AJ....170....3T`, TESS multi-planet search sample), and Nabbie et al. (2026, `2026ApJS..285...31N`, TESS TTV catalog). Direct inspection of Giacalone et al. (2021, `arXiv:2002.00691` Table 6, *TRICERATOPS Predictions for Undesignated TOIs*) confirms that `TOI-1692.01` received $\mathrm{FPP} = 0.03$ and $\mathrm{NFPP} = 7.77 \times 10^{-3}$ with a **blank (unclassified)** disposition—above both of their validation thresholds—while `TOI-1692.02` does not appear in that study at all. Zero prior validations or confirmations.
4. **Gaia DR4 and DR3 (live ESA TAP):** Source ID reassigned between releases from Gaia DR3 `2294040679602868736` to Gaia DR4 `2294040683899770752` (propagated J2017.5 astrometric residual $0.347\,\mathrm{mas}$); $\mathrm{RUWE} = 0.9631$, `astrometric_excess_noise = 0.000 mas`, and 0 hits across all 35 Gaia DR4 Non-Single Star (16) and Variability (19) tables.
5. **Live arXiv API:** 0 hits across exact quoted queries for `"TOI-1692"`, `"TOI 1692"`, `"288636342"`, `"1692.01"`, `"1692.02"`, `"TYC 4574-518-1"`, `"TYC 4574-00518-1"`, `"TOI-1692 b"`, and `"TOI-1692 c"`.
6. **Live Crossref API:** 0 relevant astronomy hits across `"TOI-1692"` (10 unrelated non-astronomy results) and `"288636342"` (0 results).
7. **Live OpenAlex API:** 5 queries completed cleanly (`0` API errors); 33 full-text string/alias hits manually triaged with 0 prior statistical validations or dynamical confirmations of `TOI-1692.01` or `TOI-1692.02`.
8. **Zenodo API & community TESS validation records:** 1 astronomy record (`10.5281/zenodo.23297362`, concept DOI `10.5281/zenodo.23285521`, David H. Brown, 2026-10-11) reporting an additional outer $85.93\,\mathrm{d}$ transit candidate (`TOI-1692.03` half-period) and explicitly stating that transit recovery *"does not validate a planet"*; 6 bare-number hits on `"1692.01"` are unrelated non-astronomy records. Zero Zenodo records validating `TOI-1692.01` or `TOI-1692.02`.
9. **Skydex (published repository tree & 500 pull requests):** 0 prior findings across 20,855 repository paths and 500 pull requests (`TOI-1692` appears only as a named known-TOI benchmark inside an unrelated duotransit method note, `tic-155657159-duotransit.md`, with 0 standalone or batch validations).
10. **Public GitHub repository & code search:** 0 matching repositories across `"TOI-1692"`, `"TOI 1692"`, `"288636342"`, and `"TYC 4574-518-1"`; 3 code file matches across 2 repositories (`pearsonkyle/Exoplanet-Science-Lab-data` automated TESS candidate ephemeris mirror marking `candidate_of_tess: true`, and `ethanli1337/Exoplanet-Challenge-2025` machine-learning label dictionaries), plus an unrelated $10.807\,\mathrm{d}$ ($136\,\mathrm{ppm}$) SPOC TCE candidate entry (`288636342-tce-10807.json`) in `colindm/exofinder` — 0 statistical validations or confirmations of `TOI-1692.01` ($17.73\,\mathrm{d}$) or `TOI-1692.02` ($32.21\,\mathrm{d}$).
11. **Recent 2026 TESS statistical-validation catalogs:** Full-text scans of RAVEN / Lafarga et al. (2026), Piccinini et al. (2026), and Escolà-Rodrigo et al. (2026) — 0 hits.

Accordingly, I submit this standalone multi-planet finding with `claim_type: confirmation` to establish a transparent public priority timestamp for the statistical validation of **TOI-1692 b & c** while the full manuscript and archival Zenodo reproducibility bundle are prepared.

## Host Star & Astrometry

Combining four archival high-resolution SPC spectroscopic epochs (NOT 2.6 m FIES $R = 67{,}000$ and three FLWO 1.5 m TRES $R = 44{,}000$ spectra; $T_{\mathrm{eff}} = 6210 \pm 177\,\mathrm{K}$ including the $2.4\%$ Tayar et al. 2022 systematic floor, $[\mathrm{m/H}] = +0.12 \pm 0.16\,\mathrm{dex}$, $v\sin i = 13.1\,\mathrm{km\,s}^{-1}$) with live ESA Gaia DR4 parallax ($\varpi = 2.9607 \pm 0.0055\,\mathrm{mas}$, $d = 337.76 \pm 0.63\,\mathrm{pc}$), 2MASS $K_s = 10.005 \pm 0.021$, low extinction ($A_V = 0.051\,\mathrm{mag}$ from Gaia DR4 GSP-Phot $A_G = 0.0429$), Pecaut & Mamajek (2013, v2022.04.16) bolometric correction, and Torres et al. (2010) mass calibration with Tayar et al. (2022) quadrature floors ($4.2\%$ in $R_\star$, $5.0\%$ in $M_\star$), I adopt:

| Parameter | Adopted Prior Value | Notes |
| --- | --- | --- |
| Catalog / Spectral regime | Late-F dwarf | TYC 4574-518-1 / TIC 288636342 / 2MASS J18375149+7836401 |
| ICRS (Gaia DR4, J2017.5) | $\alpha = 279.464343^\circ$, $\delta = +78.611108^\circ$ | $\mu_\alpha^* = -5.914$, $\mu_\delta = -4.778\,\mathrm{mas\,yr}^{-1}$; $\beta_{\mathrm{ecl}} = +77.66^\circ$ |
| Distance | $337.758 \pm 0.631\,\mathrm{pc}$ | Gaia DR4 $\varpi = 2.9607 \pm 0.0055\,\mathrm{mas}$ |
| $T_{\mathrm{eff}}$ | $6210 \pm 177\,\mathrm{K}$ | FIES + 3× TRES SPC + 2.4% systematic floor (DR4 GSP-Phot $6328\,\mathrm{K}$) |
| $R_\star$ | $1.4682 \pm 0.0825\,R_\odot$ | Stefan–Boltzmann ($K_s$) + 4.2% floor (DR4 FLAME $1.461\,R_\odot$) |
| $M_\star$ | $1.2825 \pm 0.0863\,M_\odot$ | Torres et al. (2010) + 5.0% floor (DR4 FLAME $1.203\,M_\odot$) |
| $\rho_\star$ | $0.5713 \pm 0.1037\,\mathrm{g\,cm}^{-3}$ | Joint 2-planet circular posterior $0.5675^{+0.0210}_{-0.0341}\,\mathrm{g\,cm}^{-3}$ |
| Astrometric quietness | $\mathrm{RUWE} = 0.9631$ (`AEN = 0.000 mas`) | 0 hits across all 35 Gaia DR4 NSS + Variability tables |

Local Gaia DR4–DR3 2D proper-motion-anomaly calibration against 199 magnitude-matched ($|\Delta G| \le 0.5\,\mathrm{mag}$) quiet field stars within $2.0^\circ$ yields a frame-corrected differential proper motion of $\Delta\mu = 0.0338\,\mathrm{mas\,yr}^{-1}$ ($\mathrm{SNR}_{2\mathrm{D,MAD}} = 1.11$, $p = 0.537$; consistent across $|\Delta G| \le 1.5$ and $\le 2.0\,\mathrm{mag}$ slices), confirming no detectable astrometric acceleration.

## Photometry, Transit Modeling & Vetting Evidence

TESS observed TOI-1692 across **36 total sectors**, of which **29 sectors** have public SPOC 120-s light curves (`19, 24–26, 40–41, 47–48, 50–55, 57–60, 73–75, 77–81, 84–86`; `445,837` cadences spanning `5.056 yr`, median `CROWDSAP = 0.9958`; Cycle 2 Sectors `14, 15, 17, 18, 20, 21, 23` are FFI/QLP-only and are not used in the 120-s fit, while 8 sectors `40–41, 50–55` also include 20-s cadence). Out-of-transit photometry shows quiet late-F variability ($P_{\mathrm{LS}} = 8.05\,\mathrm{d}$, amplitude $74.8\,\mathrm{ppm}$). Throughout all single-planet detrending, bootstrap null tests, and secondary-eclipse checks, both the sibling planet and the unvalidated outer candidate `TOI-1692.03` ($85.9319\,\mathrm{d}$ ephemeris) are strictly masked.

| Parameter | TOI-1692 b (`TOI-1692.01`) | TOI-1692 c (`TOI-1692.02`) |
| --- | --- | --- |
| Orbital period $P$ (d) | $17.7287422^{+0.0000315}_{-0.0000332}$ | $32.2079012^{+0.0000480}_{-0.0000473}$ |
| Mid-transit epoch $T_0$ ($\mathrm{BJD}_{\mathrm{TDB}}$) | $2459725.014130^{+0.000979}_{-0.000956}$ | $2459814.107133^{+0.000708}_{-0.000684}$ |
| Radius ratio $R_p/R_\star$ | $0.03279 \pm 0.00035$ | $0.04778^{+0.00038}_{-0.00039}$ |
| Geometric depth $(R_p/R_\star)^2$ (ppm) | $1075.1^{+23.0}_{-22.6}$ | $2283.3^{+36.7}_{-36.8}$ |
| Planet radius $R_p$ ($R_\oplus$) | $5.244^{+0.305}_{-0.291}$ | $7.637^{+0.448}_{-0.421}$ |
| Impact parameter $b$ | $0.128^{+0.116}_{-0.085}$ | $0.377^{+0.046}_{-0.032}$ |
| Transit duration $T_{14}$ (hr) | $6.557^{+0.053}_{-0.052}$ | $7.654 \pm 0.042$ |
| Scaled semi-major axis $a/R_\star$ | $21.13^{+0.26}_{-0.43}$ | $31.45^{+0.38}_{-0.64}$ |
| Inclination $i$ (deg) | $89.65^{+0.23}_{-0.33}$ | $89.31^{+0.07}_{-0.10}$ |
| Semi-major axis $a$ (AU) | $0.1445^{+0.0032}_{-0.0033}$ | $0.2152^{+0.0047}_{-0.0049}$ |
| Insolation $S_{\mathrm{inc}}$ ($S_\oplus$) | $137.9^{+24.1}_{-21.3}$ | $62.2^{+10.9}_{-9.6}$ |
| Equilibrium temp $T_{\mathrm{eq}}$ ($A_B = 0 / 0.3$, K) | $954 \pm 39$ / $872 \pm 36$ | $782 \pm 32$ / $715 \pm 29$ |
| Clean 120-s transits (full coverage) | 32 (30) | 16 (15) |
| Local-quad PDCSAP vs. SAP depth (ppm) | $1203.1 \pm 24.4$ vs. $1202.2 \pm 25.0$ | $2452.0 \pm 32.9$ vs. $2480.5 \pm 33.4$ |
| Unboosted $M = 1$ TRICERATOPS FPP / NFPP | $0.000877 \pm 0.000561$ / $0.000000$ | $1.9 \times 10^{-7}$ ($< 10^{-6}$) / $0.000000$ |

- **Joint 2-planet MCMC & density check:** A converged simultaneous 2-planet circular limb-darkened transit fit (48 walkers, 9,000 production steps, max $\hat{R} = 1.0075$, min $\mathrm{ESS} = 6{,}653$) recovers a shared stellar density $\rho_\star = 0.5675^{+0.0210}_{-0.0341}\,\mathrm{g\,cm}^{-3}$ (matching the spectroscopic+Gaia prior $0.5713 \pm 0.1037\,\mathrm{g\,cm}^{-3}$), quadratic limb darkening $u_1 = 0.298 \pm 0.055$, $u_2 = 0.319 \pm 0.074$, and jitter $12.4\,\mathrm{ppm}$. Independent unconstrained-density fits confirm non-grazing geometry for both planets ($P(b + R_p/R_\star \ge 1) = 0.0$; $\rho_{\mathrm{tr}} = 0.427^{+0.121}_{-0.206}\,\mathrm{g\,cm}^{-3}$ for `b` and $0.664^{+0.045}_{-0.103}\,\mathrm{g\,cm}^{-3}$ for `c`), consistent with low-to-moderate eccentricities around the late-F host.
- **Photometric vetting & detrender parity:**
  - *Detrender & pipeline parity:* Local-linear, local-quadratic, and masked Gaussian-process detrenders agree closely (`b`: $1183.0$, $1203.1$, and $1174.2\,\mathrm{ppm}$; `c`: $2436.0$, $2452.0$, and $2461.5\,\mathrm{ppm}$), with near-exact PDCSAP/SAP parity (`0.9993` for `b`, `1.0116` for `c`).
  - *Odd/even, chronological holdout, & bootstrap null:* Odd vs. even transit depths agree within $1.36\sigma$ (`b`) and $1.62\sigma$ (`c`); blind first-half vs. second-half chronological holdouts agree within $0.94\sigma$ (`b`, 16 vs. 16 transits) and $0.14\sigma$ (`c`, 8 vs. 8 transits); and 10,000-draw circular-shift out-of-transit bootstraps yield empirical $p \le 10^{-4}$ for both planets ($52.2\sigma$ for `b`, $80.8\sigma$ for `c`).
  - *Secondary eclipse:* Unsuppressed masked local-quadratic photometry at $\phi = 0.5$ shows no secondary eclipse, yielding conservative $3\sigma$ upper limits of **$121.2\,\mathrm{ppm}$** for `TOI-1692 b` ($-37.6 \pm 40.4\,\mathrm{ppm}$) and **$150.1\,\mathrm{ppm}$** for `TOI-1692 c` ($-22.0 \pm 50.0\,\mathrm{ppm}$).
  - *Transit timing:* Per-transit mid-times across 32 transits of `b` (weighted $\mathrm{RMS}\,O-C = 8.34\,\mathrm{min}$, exact-MLE likelihood-ratio $p = 0.278$) and 16 transits of `c` (weighted $\mathrm{RMS}\,O-C = 3.53\,\mathrm{min}$, LRT $p = 0.729$) show no statistically significant coherent TTVs, consistent with the non-resonant period ratio $P_c/P_b = 1.8167$.
  - *Quiet-sky background & Target Pixel File localization:* Restricting background checks to transits free of strong earthshine ramps ($|\Delta\mathrm{SAP\_BKG}| \le 0.5\times$ transit depth) yields zero in-transit background shift for `b` ($-12.5 \pm 20.2\,\mathrm{ppm}$, $0.62\sigma$ across 12 quiet-sky transits) with $28.1\sigma$ recovery in raw aperture flux, and $52.0\sigma$ raw-flux recovery across 7 quiet-sky transits of `c`. Across 10 SPOC TPF sectors (`24, 40, 47, 48, 53, 55, 75, 79, 84, 85`), both transits peak directly on the host star's brightest $1\times 1$ core pixel ($1186.6 \pm 62.3\,\mathrm{ppm}$, $19.0\sigma$, 10/10 exact peak-pixel matches for `b`; $2631.0 \pm 66.7\,\mathrm{ppm}$, $39.5\sigma$, 7/10 exact and 10/10 within 1 pixel for `c`). Unclipped $3\times 3$ WCS difference-image centroids measure **$0.144''$ ($0.32\sigma$, $r_{3\sigma} = 1.81''$)** for `b` and **$0.383''$ ($1.15\sigma$, $r_{3\sigma} = 1.39''$)** for `c`, excluding all 4 energetically capable Gaia DR4 neighbors within $60''$ (nearest is `Gaia DR4 2294040683898674560` at $7.40''$, $\Delta G = 6.37\,\mathrm{mag}$) at $13.3\text{–}99.7\sigma$ for `b` and $22.2\text{–}166.0\sigma$ for `c`.

## High-Resolution Imaging & Archival Spectroscopy

- **Keck2 10 m NIRC2 $K$-band AO (2020-05-28, PI Gonzales / D. Ciardi):** Detects 0 companions out to $3.89''$, reaching $\Delta K = 4.26\,\mathrm{mag}$ at $0.11''$, $5.75\,\mathrm{mag}$ at $0.16''$, and $7.52\,\mathrm{mag}$ at $0.5''$ ($7.38\,\mathrm{mag}$ outer plateau).
- **Gemini-N 8 m `'Alopeke` speckle imaging (2025-06-12, PI S. Howell):** Simultaneous 832 nm and 562 nm speckle observations detect 0 companions out to $1.18''$, reaching $\Delta m_{832} = 3.92\,\mathrm{mag}$ at $0.10''$, $5.91\,\mathrm{mag}$ at $0.5''$, and $6.45\,\mathrm{mag}$ at $1.18''$ (and $\Delta m_{562} = 4.06$, $4.71$, and $5.00\,\mathrm{mag}$ at the same separations).
- **Archival SAI-2.5m $I$-band speckle (2021-07-15, B. Safonov):** Corroborates 0 companions ($\Delta I = 5.5\,\mathrm{mag}$ at $1.0''$).
- **NOT/FIES & FLWO/TRES reconnaissance spectra (2020–2021, L. Buchhave, A. Bieryla, D. Latham):** Four spectra show single-lined CCFs (`0.88–0.96`) with radial velocities spanning $-19.63$ to $-19.99\,\mathrm{km\,s}^{-1}$ (consistent with Gaia DR4 RVS: 35 transits, $\mathrm{RV} = -20.07 \pm 0.43\,\mathrm{km\,s}^{-1}$, $p_{\chi^2} = 0.081$), ruling out stellar eclipsing binaries ($M_p\sin i < 54.1\,M_{\mathrm{Jup}}$ at $P_b$ and $< 66.1\,M_{\mathrm{Jup}}$ at $P_c$ at 95% confidence from Gaia DR4 RVS alone).

## Confidence & Caveats

**Statistical validation does not constitute dynamical mass confirmation.**

- **Independent pure $M = 1$ TRICERATOPS validation:** Running 25 independent realizations of $10^6$ draws each per planet in `TRICERATOPS` with no multiplicity boost ($M = 1$) and the Keck2 NIRC2 $K$-band AO contrast curve—with Galactic-safe TRILEGAL background star counts verified directly against live Gaia DR4 ($1{,}016$ vs. $879$ stars in $0.1\,\mathrm{deg}^2$, ratio $1.16\times$)—validates both inner planets independently:
  - **TOI-1692 b:** $\mathrm{FPP} = 0.000877 \pm 0.000561$ (SEM; max $0.01368 < 0.015$), $\mathrm{NFPP} = 0.000000$. Cross-checks confirm stability across imaging, binning, and host scales: Gemini-N 832 nm speckle gives $\mathrm{FPP} = 0.001515$, removing all imaging raises photometric-only FPP to $0.024824$ ($28.3\times$ AO suppression), 6-prior bound-secondary eccentricity and binary-dilution reweighting keeps $\mathrm{FPP} \le 0.000996$, and an independent first-principles analytic Bayesian check yields $\mathrm{FPP} = 0.002551$ (non-planet astrophysical FPs $2.6 \times 10^{-5}$).
  - **TOI-1692 c:** $\mathrm{FPP} = 1.9 \times 10^{-7}$ ($< 10^{-6}$; max $3 \times 10^{-6}$ across all 25 trials), $\mathrm{NFPP} = 0.000000$. Cross-checks give $\mathrm{FPP} = 7 \times 10^{-6}$ with Gemini-N 832 nm speckle, $0.002337$ without imaging, $< 10^{-6}$ across all 6 eccentricity/dilution priors and alternative host scales, and $0.000854$ under the independent analytic Bayesian check (non-planet astrophysical FPs $6.9 \times 10^{-5}$).
  - *Auxiliary multiplicity-boosted reference:* Applying a Lissauer et al. (2012) multiplicity factor ($M = 20$) yields joint $P(\text{both planets}) = 0.999956$ ($\mathrm{FPP}_b = 4.4 \times 10^{-5}$, $\mathrm{FPP}_c < 10^{-6}$); this is reported purely as supplementary context because both planets independently satisfy $\mathrm{FPP} < 0.015$ and $\mathrm{NFPP} < 0.001$ at $M = 1$.
- **Unresolved companion limits:** A 25,000-draw Wood et al. (2021)-style analytic Monte Carlo companion-injection simulation combining Keck2 $K$-band AO, Gaia DR4 RUWE/NSS, Gaia DR4–DR3 2D proper-motion anomaly, and RV constraints rules out $95.4\%$ of unresolved bound stellar companions inside $2''$ (survival fraction $0.0460$).
- **Long-term N-body stability & near-CVZ observability:** Separated by $10.4$ mutual Hill radii (well above the $3.46\,R_H$ Gladman criterion) with low angular-momentum deficit ($\beta_{\mathrm{AMD}} = 0.011$ at $e = 0.02$; $0.277$ at $e = 0.10$), `TOI-1692 b & c` remain strictly regular across 100 kyr `REBOUND` WHFast integrations ($> 2.06 \times 10^6$ inner orbits; $\langle Y \rangle_{\mathrm{MEGNO}} = 2.0000\text{–}2.0001$, $|\Delta a/a| \le 4.4 \times 10^{-4}$), with survival verified under 20 kyr 1PN general-relativistic precession (`REBOUNDx`) and optional 3-planet sensitivity runs including a hypothetical outer `TOI-1692.03` at $85.93\,\mathrm{d}$ or $171.86\,\mathrm{d}$ ($\langle Y \rangle_{\mathrm{MEGNO}} = 2.0000\text{–}2.0002$). Empirical mass–radius relations predict $M_b \approx 19.4\text{–}28.2\,M_\oplus$ ($K_{\mathrm{RV}} \approx 5.0\text{–}5.9\,\mathrm{m\,s}^{-1}$, $\mathrm{TSM} = 27.2$ CK17 / $26.6$ Otegi+20 / $23.1$ Müller+24, $\mathrm{ESM} = 3.18$) and $M_c \approx 33.9\text{–}49.4\,M_\oplus$ ($K_{\mathrm{RV}} \approx 7.6\text{–}8.4\,\mathrm{m\,s}^{-1}$, $\mathrm{TSM} = 36.3$ CK17 / $37.1$ Otegi+20 / $33.3$ Müller+24, $\mathrm{ESM} = 4.24$). High ecliptic latitude ($\beta_{\mathrm{ecl}} = +77.66^\circ$) places TOI-1692 near the northern JWST Continuous Viewing Zone, providing **27/42** JWST-observable transits for `b` ($\sigma_t \le 6.9\,\mathrm{min}$) and **15/23** for `c` ($\sigma_t \le 4.9\,\mathrm{min}$) across 2027–2028.
- **What remains unconfirmed:** Dynamical mass measurements will require northern precision-RV spectrographs (e.g., HARPS-N, NEID, KPF, MAROON-X) capable of handling $V = 11.06$ and $v\sin i \approx 13.1\,\mathrm{km\,s}^{-1}$, and the outer candidate `TOI-1692.03` ($85.93\,\mathrm{d}$ / $171.86\,\mathrm{d}$) remains unvalidated pending future TESS Cycle 9+ transit recoveries (starting May 2027).

## Reproducibility

The binned 29-sector SPOC 120-s PDCSAP and SAP phase-folded photometry shown in the plot (with sibling transits and outer `TOI-1692.03` masked, and `TOI-1692 c` offset vertically by $-2200\,\mathrm{ppm}$ for visual clarity) is bundled in [`findings/code/toi-1692-b-c/folds.json`](code/toi-1692-b-c/folds.json) alongside a standalone verification script [`findings/code/toi-1692-b-c/verify.py`](code/toi-1692-b-c/verify.py) that reproduces transit depths, PDCSAP/SAP parity, and odd/even consistency either offline (`--offline`) or directly from public NASA MAST SPOC light curves. A full manuscript and archival Zenodo reproducibility bundle are currently in preparation and will be linked in a subsequent update to this finding.
