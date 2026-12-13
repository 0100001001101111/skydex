---
id: sdss-j170059-hot-wd-reflection-binary
name: "SDSS J170059.04+614440.6 (Gaia DR4 1630481877482706304)"
short_description: "2.62 hr red-rising modulation on a 23 kK DA white dwarf in the Northern TESS CVZ"
claim: "SDSS J170059.04+614440.6 (Gaia DR4 1630481877482706304; G = 17.614, M_G = 10.647, Teff = 23.1 kK DA white dwarf) exhibits a coherent 2.62386 hr (0.1093276 d) sinusoidal modulation over 7.53 yr of unblended 2-arcsec ZTF photometry (4,337 clean observations) with steeply red-rising peak-to-peak (2A) amplitudes of 0.0136 / 0.0359 / 0.0693 mag across zg / zr / zi (2.63x and 5.08x), matched by Gaia DR4 std_rp/std_bp = 1.882 and stacked 12-sector TESSCut (A1_snr = 10.79), consistent with an irradiated hot WD + cool M-dwarf or brown-dwarf reflection binary candidate."
claim_type: new discovery
status: candidate
kind: white-dwarf-binary-candidate
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: "findings/assets/sdss-j170059-hot-wd-reflection-binary/cutout.webp"
  cutout_label: "Optical cutout centered on SDSS J170059.04+614440.6 (r < 6 arcsec clean; G = 15.50 star at 7.84 arcsec)"
  fov_arcsec: 36
  survey: ps1
  figure: "findings/assets/sdss-j170059-hot-wd-reflection-binary/figure.webp"
  figure_caption: "Multi-band ZTF (zg, zr, zi) and 12-sector TESSCut phase-folded light curves, red-rising peak-to-peak amplitude slope, and quiet control bounds (top row shows SDSS J170059.04+614440.6 alongside the companion Northern CVZ compact-locus sweep context)."
coords:
  ra_deg: 255.245959
  dec_deg: 61.744679
  epoch_mjd: null
identifiers:
  - "SDSS J170059.04+614440.6"
  - "Gaia DR4 1630481877482706304"
  - "WD 1700+618"
summary_rows:
  - label: "orbital period"
    value: "2.62386 hr (0.1093276 d)"
    dim: "7.529 yr clean ZTF (4,337 obs)"
  - label: "ZTF peak-to-peak (2A)"
    value: "0.0136 / 0.0359 / 0.0693 mag"
    dim: "zg / zr / zi (2.63x / 5.08x redward)"
  - label: "Gaia & TESS corroboration"
    value: "std_rp/std_bp = 1.882; TESS A1_snr = 10.79"
    dim: "12-sector TESSCut; ZTF 2-arcsec unblended (r6 = 0)"
  - label: "host white dwarf"
    value: "DA WD, Teff = 23,096 K, log g = 8.04"
    dim: "Gentile Fusillo+2021; G = 17.614, M_G = 10.647"
reproduce:
  command: "python3 findings/code/sdss-j170059-hot-wd-reflection-binary/reproduce.py"
  files:
    - path: findings/code/sdss-j170059-hot-wd-reflection-binary/reproduce.py
      label: "Verify redward amplitude ratios and Gaia BP/RP dispersion slope"
    - path: findings/code/sdss-j170059-hot-wd-reflection-binary/summary.json
      label: "Derived photometric, astrometric, neighbour, and funnel metrics"
  data_inputs: "ESA Gaia DR4 TAP (gaiadr4.gaia_source, vari_classifier_result, vari_summary); IRSA ZTF DR23 light curves (catflags == 0); NASA MAST TESSCut (Northern CVZ, b_ecl = +82.00 deg)"
credit:
  observed_by: "SDSS; ESA Gaia; Zwicky Transient Facility (ZTF); NASA TESS"
  measured_by: "Gentile Fusillo et al. (2021, DA WD Teff/log g); ESA Gaia DPAC (DR4 periodless vari_classifier_result = WD, vari_summary); IRSA ZTF; MAST TESSCut"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "Gaia; ZTF; TESS; SDSS"
  release: "Gaia DR4; ZTF DR23; TESS Cycles 2-7"
  usage_rules: "Public archival data only; no proprietary pixels used"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP (host listed as DA WD SDSS J170059.04+614440.6 with 6 non-variable WD catalog refs: Girven+2011, Jimenez-Esteban+2018, Gentile Fusillo+2019/2021; no variability or binary designation)"
    - "AAVSO VSX, ZTF variable catalogs, ASAS-SN, ATLAS, Gaia DR3/DR4 vari_eclipsing_binary & nss_*"
    - "arXiv, Zenodo, and live macrogrants/skydex main (checked 2026-12-13 under Gaia DR4 1630481877482706304 and SDSS J170059.04+614440.6)"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429 during bulk sweep; SIMBAD bibliography + arXiv + Zenodo + Skydex were checked directly"
  result: "Known non-variable DA white dwarf in SDSS/Gaia catalogs; uncatalogued as a periodic variable or binary."
reported_to: "not yet"
---

## Evidence
- **Primary unblended detection (ZTF 2-arcsec PSF/aperture):** Across 4,337 clean (`catflags == 0`) IRSA ZTF observations spanning 7.529 yr, SDSS J170059.04+614440.6 shows a sharp, monoperiodic sinusoidal modulation at `P = 0.1093276 d` (`2.62386 hr`). Harmonic pre-whitening leaves no secondary independent pulsation modes.
- **Four-band monotonic red-rising slope:** Measured ZTF **peak-to-peak (`2A`)** amplitudes rise steeply with wavelength: `0.0136 mag` (`zg`), `0.0359 mag` (`zr`, `2.63x` `zg`), and `0.0693 mag` (`zi`, `5.08x` `zg`). Independently, Gaia DR4 `vari_summary` shows `std_rp / std_bp = 0.10025 / 0.05326 = 1.882`. This monotonic red-rising amplitude is the hallmark of irradiation/reflection of a cool companion by a hot (`23.1 kK`) white dwarf, whereas hot-WD pulsations or spots are blue-peaked or achromatic.
- **TESS corroboration & dilution disclosure:** Stacked 12-sector Northern CVZ TESSCut photometry independently recovers the same `2.62386 hr` modulation (`A1_snr = 10.79`). Because a brighter `G = 15.502` star sits `7.84"` away (`r < 20"` unfiltered Gaia DR4 neighbours: `3/3`, `FR_sum = 10.27`), TESS pixels are diluted; the discovery and amplitude measurements therefore rest on unblended `2"` ZTF (`r < 6"` unfiltered Gaia DR4 neighbours: **`0/0`**, `FR_sum = 0.000`) plus Gaia DR4 `BP/RP`.
- **Selection funnel & controls:** Selected from `143` disjoint Northern CVZ Gaia DR4 compact-locus targets (`used_in_training = False`, periodless `vari_classifier_result = WD` credited to Gaia DR4) -> `116` offline-clean -> `20` preflight-clean -> `5` deep-vetted (`2` high-SNR targets killed as multi-mode pulsators via pre-whitening, leaving `3` surviving candidates). Matched quiet negative controls (`8` stars in ZTF), `10/10` synthetic injections, and blind positive control `Gaia DR4 2208250945549692672` (`LS SNR = 160.39`) validated the pipeline.

## Measured
- **Position (ICRS, Gaia DR4):** `RA = 255.245959 deg`, `Dec = +61.744679 deg` (`b_ecl = +82.00 deg`, Northern TESS CVZ).
- **Gaia DR4 photometry & astrometry:** `G = 17.614`, `BP-RP = -0.269`, `parallax = 4.0434 ± 0.0538 mas` (`M_G = 10.647`), `RUWE = 0.982`, `std_bp = 0.05326`, `std_rp = 0.10025`.
- **Published host spectroscopy (credited):** `SDSS J170059.04+614440.6`, DA white dwarf, `Teff = 23,096 K`, `log g = 8.04` (Gentile Fusillo et al. 2021; Girven et al. 2011).
- **Period & ZTF peak-to-peak (`2A`) amplitudes:** `P = 0.1093276 d` (`2.62386 hr`), `2A(zg) = 0.0136 mag`, `2A(zr) = 0.0359 mag`, `2A(zi) = 0.0693 mag`.
- **Unfiltered Gaia DR4 neighbours:** `r < 6"`: `0/0` (`FR_sum = 0.000`); `r < 20"`: `3/3` (`FR_sum = 10.27`, dominated by `G = 15.502` star at `7.84"`).

## Inferred
- The combination of a spectroscopically confirmed `23.1 kK` DA white dwarf, a `2.624 hr` coherent period, and a `5.1x` rise in peak-to-peak amplitude from `zg` to `zi` strongly favors an irradiated post-common-envelope binary (`WD + dM` or `WD + brown dwarf`) viewed at non-eclipsing inclination.
- Companion mass (`dM` vs substellar `BD`) is **not** determined from optical photometry alone.

## Confidence
- **Computed:** Period coherence over 7.53 yr of ZTF (`4,337` points), 4-band red-rising amplitudes (`zg/zr/zi` + Gaia `BP/RP`), `r < 6"` isolation (`0/0`), and 12-sector TESS recovery (`A1_snr = 10.79`).
- **Judgment call:** Classification as a `WD + dM/BD` reflection binary candidate pending spectroscopic confirmation. This entry underwent an automated AI referee audit (`HOLDS`) and has not been human peer-reviewed.

## Left out
- TESSCut frames are used only for independent phase corroboration (`A1_snr = 10.79`) and excluded from amplitude measurements because of the `7.84"` `G = 15.502` neighbour (`r20 FR_sum = 10.27`).
- Two multi-mode pulsators from the same 5-star deep-vet sweep (`Gaia DR4 2187630597102355968` and one companion trigger) were killed by the pre-registered pre-whitening cut.

## Open questions
- Phase-resolved optical/NIR spectroscopy across the `2.624 hr` orbit is needed to detect irradiated H-alpha / Ca II emission lines and measure the white dwarf radial-velocity semi-amplitude `K_1` to distinguish a low-mass M dwarf from a brown dwarf companion.

## Reproduce
- Run `python3 findings/code/sdss-j170059-hot-wd-reflection-binary/reproduce.py` to verify the bundled summary table and redward ratios from `findings/code/sdss-j170059-hot-wd-reflection-binary/summary.json`.
- Raw archival inputs are publicly retrievable by ICRS coordinates (`255.245959, +61.744679`) from ESA Gaia DR4 TAP, IRSA ZTF (`catflags == 0`), and MAST TESSCut.

## Corrections
- None yet.
