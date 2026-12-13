---
id: spicy-104502-disk-bearing-eclipsing-binary
name: "SPICY 104502 (Gaia DR4 4323046800067480320)"
short_description: "Aquila dusty-disk YSO linked to Gaia DR4 9.10 d eclipsing binary and confirmed across 28 ZTF eclipse cycles"
claim: "Cross-matching the SPICY Aquila mid-IR young stellar object candidate SPICY 104502 (Kuhn et al. 2021; AllWISE W1-W2 = +1.103, W2-W3 = +4.247) with Gaia DR4 vari_eclipsing_binary / nss_two_body_orbit (P = 9.104734 d, credited to Gaia DR4) and 7.51 yr of clean ZTF photometry (1,762 catflags == 0 obs) resolves 28 distinct detached EA primary eclipse cycles (> 0.25 mag, Rucinski a4/a2 = +0.736 +/- 0.108) alongside 10-yr correlated NEOWISE mid-IR disk variability (21-visit epoch-median r(W1,W2) = +0.642)."
claim_type: link
status: candidate
kind: disk-bearing-eclipsing-binary
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: "findings/assets/spicy-104502-disk-bearing-eclipsing-binary/cutout.webp"
  cutout_label: "Pan-STARRS1 optical cutout centered on SPICY 104502 (isolated orange source; faint G=20.03 neighbour at 2.77 arcsec)"
  fov_arcsec: 36
  survey: ps1
  figure: "findings/assets/spicy-104502-disk-bearing-eclipsing-binary/figure.webp"
  figure_caption: "ZTF phase-folded detached eclipses at P = 9.104734 d, multi-year ZTF/NEOWISE light curves, and mid-IR color diagnostics for SPICY 104502 (left/top panels in the Aquila/Cygnus SPICY YSO sweep context)."
coords:
  ra_deg: 293.321065
  dec_deg: 17.862271
  epoch_mjd: null
identifiers:
  - "SPICY 104502"
  - "Gaia DR4 4323046800067480320"
summary_rows:
  - label: "orbital period (DR4 + ZTF)"
    value: "9.104734 d (detached EA)"
    dim: "28 ZTF eclipse cycles over 7.51 yr; a4/a2 = +0.736 +/- 0.108"
  - label: "dusty disk excess (AllWISE)"
    value: "W1-W2 = +1.103, W2-W3 = +4.247"
    dim: "SPICY class='uncertain' (no 8 um IRAC), var=3"
  - label: "10-yr NEOWISE variability"
    value: "W2 range = 0.503 mag"
    dim: "21-visit epoch-median r(W1,W2) = +0.642 (raw +0.157)"
  - label: "crowding (< 6 arcsec)"
    value: "1 faint neighbour (FR = 0.0825)"
    dim: "G = 20.03 at 2.77 arcsec; cannot supply 0.79 mag dip"
reproduce:
  command: "python3 findings/code/spicy-104502-disk-bearing-eclipsing-binary/reproduce.py"
  files:
    - path: findings/code/spicy-104502-disk-bearing-eclipsing-binary/reproduce.py
      label: "Verify Gaia DR4 vs blind ZTF period agreement and dusty-disk color diagnostics"
    - path: findings/code/spicy-104502-disk-bearing-eclipsing-binary/summary.json
      label: "Derived ZTF, Gaia DR4, AllWISE, NEOWISE, and neighbour metrics"
  data_inputs: "ESA Gaia DR4 TAP (vari_eclipsing_binary, nss_two_body_orbit, nss_multiplicity); SPICY catalog (Kuhn et al. 2021, VizieR J/ApJS/254/33); IRSA ZTF DR23 (catflags == 0); IRSA AllWISE & NEOWISE-R"
credit:
  observed_by: "ESA Gaia; Spitzer/GLIMPSE (SPICY); ZTF; WISE/NEOWISE"
  measured_by: "Kuhn et al. (2021, SPICY 104502 YSO catalog); Gaia DPAC (DR4 vari_eclipsing_binary & nss_two_body_orbit P = 9.104734 d, nss_multiplicity); IRSA ZTF & NEOWISE"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "Gaia; ZTF; Spitzer; WISE/NEOWISE"
  release: "Gaia DR4; SPICY (2021); ZTF DR23; AllWISE; NEOWISE-R"
  usage_rules: "Public archival data only; no proprietary pixels used"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP, AAVSO VSX, ZTF variable catalogs, ASAS-SN, OGLE, Gaia DR3 vari_eclipsing_binary"
    - "SPICY catalog (Kuhn et al. 2021, J/ApJS/254/33 — lists SPICY 104502 as class='uncertain', var=3; no eclipse period or binary classification)"
    - "arXiv, Zenodo, and live macrogrants/skydex main (checked 2026-12-13 under SPICY 104502 and Gaia DR4 4323046800067480320)"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429; SIMBAD + VSX + arXiv + Zenodo + Skydex were checked directly"
  result: "Catalogued separately as a SPICY mid-IR YSO candidate (no period) and a Gaia DR4 9.104734 d EB; uncatalogued as a disk-bearing eclipsing binary link with ZTF+NEOWISE confirmation."
reported_to: "not yet"
---

## Evidence
- **Cross-facility link & ZTF eclipse confirmation:** Crediting Gaia DR4 `vari_eclipsing_binary` and `nss_two_body_orbit` (`EclipsingBinary`, `P = 9.104734 d`, `global_ranking = 0.589`), we independently verify `28` distinct primary eclipse cycles (`> 0.25 mag` depth, reaching `0.788 mag`) across `1,762` clean (`catflags == 0`) IRSA ZTF observations (`1,161 zr`, `548 zg`, `53 zi`) spanning `7.509 yr`. A blind ZTF `zr` Lomb-Scargle search peaks at `4.55266 d = P_orb / 2` (`0.0064%` match, `0/200` permutation nulls).
- **Detached EA geometry & chromaticity:** Independent harmonic decomposition at `P = 9.104734 d` gives well-conditioned Rucinski **`a4/a2 = +0.736 ± 0.108`** (`cond = 1.59`, `phase_span = 0.9925`), confirming narrow detached EA eclipses rather than quasi-periodic dust dips. In-eclipse (`|phase| < 0.025`) colour shifts slightly bluer (`Delta r = +0.369 mag`, `Delta g = +0.180 mag`), consistent with a stellar eclipse of a cooler companion rather than reddening dust occultation.
- **Dusty disk & 10-yr mid-IR variability:** Although Kuhn et al. (2021) assign `SPICY class = 'uncertain'` solely due to missing IRAC `8.0 um` photometry (with Spitzer variability flag `var = 3`), AllWISE (`0.65"` match) strongly confirms a dusty infrared excess (**`W1 - W2 = +1.103`**, **`W2 - W3 = +4.247`**). Across `9.99 yr` (`268` obs, `21` epochs) of NEOWISE-R, `W2` varies over `0.503 mag` with correlated `W1`/`W2` variability (**epoch-averaged 21-visit `r(W1, W2) = +0.642`**; single-exposure `r = +0.157`).
- **Blend check & sweep funnel:** Gaia DR4 `nss_multiplicity` flags one faint resolved neighbour (`4323046800044549248`, `2.771"`, `G = 20.03`, `r < 6"` `FR_sum = 0.0825`), which is too faint (`< 8.3%` flux) to produce the `0.788 mag` eclipses. Within `r < 20"`, unfiltered Gaia DR4 finds `9` stars with `G <= 21` (`10` total, `FR_sum = 1.721`), cleanly separated from ZTF's `2"` aperture. In the same SPICY YSO variability sweep, `3` other SPICY triggers (`SPICY 107841`, `63033`, `5048`) were killed as blends/artefacts, leaving `SPICY 104502` (`CANDIDATE_STRONG`) and one caveated dipper.

## Measured
- **Position & Gaia DR4:** `RA = 293.321065 deg`, `Dec = +17.862271 deg` (`b = -0.8 deg`, Aquila), `G = 17.321`, `BP-RP = +3.294`, `RUWE = 1.030`.
- **Gaia DR4 credited orbit:** `P = 9.104734 d` (`vari_eclipsing_binary`, `nss_two_body_orbit`).
- **ZTF clean photometry (`catflags == 0`):** `1,762` obs over `7.509 yr`, `28` primary eclipse cycles, `a4/a2 = +0.736 ± 0.108`.
- **Infrared photometry:** AllWISE `W1 - W2 = +1.103`, `W2 - W3 = +4.247`; NEOWISE-R `268` obs (`21` visits, `9.99 yr`), `W2 range = 0.503 mag`, epoch-median `r(W1, W2) = +0.642` (raw single-exposure `r = +0.157`).
- **Unfiltered Gaia DR4 neighbours:** `r < 6"`: `1/1` (`FR_sum = 0.0825`); `r < 20"`: `9/10` (`FR_sum = 1.721`).

## Inferred
- The coincidence of detached `9.105 d` stellar eclipses with a `W2 - W3 = +4.25` mid-IR excess and `0.50 mag` 10-yr NEOWISE variability makes `SPICY 104502` a strong candidate pre-main-sequence (circumbinary disk-bearing) eclipsing binary.
- Because the target lies in the Galactic plane (`b = -0.8 deg`), spectroscopic youth indicators are still required to exclude a heavily reddened background EB projected onto unrelated nebular emission (though the `0.503 mag` correlated NEOWISE variability strongly favors a local variable disk).

## Confidence
- **Computed:** Exact period agreement (`0.0064%`) between Gaia DR4 and blind 7.51 yr ZTF photometry, `28` resolved eclipse cycles, `a4/a2 = +0.736 ± 0.108`, AllWISE excess, and 10-yr NEOWISE variability.
- **Judgment call:** Pre-main-sequence YSO youth classification remains candidate-level pending optical/NIR spectroscopy. Independently AI-refereed (`HOLDS`; not human peer-reviewed).

## Left out
- Single-exposure NEOWISE scatter yields a lower correlation (`r = +0.157`) than the 21-visit epoch-averaged curve (`r = +0.642`); both are reported transparently above.

## Open questions
- Optical/NIR spectroscopy is needed to test for youth diagnostics (`Li I 6708 A`, `H-alpha` / `Br-gamma` emission) and check for SB2 lines at orbital quadrature (`P = 9.1047 d`) to measure pre-main-sequence dynamical masses.

## Reproduce
- Run `python3 findings/code/spicy-104502-disk-bearing-eclipsing-binary/reproduce.py` to verify the bundled summary metrics.
- Public archive inputs are retrievable under `Gaia DR4 4323046800067480320` / `SPICY 104502` from ESA Gaia DR4 TAP, VizieR (`J/ApJS/254/33`), and IRSA (`ZTF`, `AllWISE`, `NEOWISE-R`).

## Corrections
- None yet.
