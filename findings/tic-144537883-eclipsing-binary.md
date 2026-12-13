---
id: tic-144537883-eclipsing-binary
name: CD-27 1206 (TIC 144537883)
short_description: "New 4.81-day eclipsing binary with a shallow flat-bottomed eclipse and a faint secondary"
claim: "CD-27 1206 (TIC 144537883) is a previously uncatalogued detached eclipsing binary (EA) with P = 4.8072816 ± 0.0000018 d. TESS shows flat-bottomed primary eclipses of 1.35% in combined light (1.65% after the SPOC crowding correction) and a secondary of about 0.13% at phase 0.500, consistent with a low-mass stellar (M-dwarf) companion on a circular orbit. A 1.1″ companion, Gaia DR3 5060766291363683968 (G 12.37), has the same parallax, so the system is a physical pair; which component eclipses is not yet determined."
claim_type: new discovery
kind: eclipsing binary
moving: false
discoverer: "Lucas Policastro (@enzo2), with AI assistance"
discovered_date: "2026-10-08"
viewer: sky-cutout   # switch to data-plot and add viewer_data.plot.series with real phase-folded TESS points once a phase plot is regenerated
images:
  cutout: null      # Skydex fetches a live public cutout from coords
  cutout_label: Public survey cutout centred on CD-27 1206
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 51.085292
  dec_deg: -26.988667
identifiers:
- CD-27 1206
- TIC 144537883
- TYC 6449-1020-1
- CPD-27 338
- PPM 246195
- Gaia DR3 5060766291366909184
- 2MASS J03242048-2659190
- UCAC4 316-003502
summary_rows:
- label: type
  value: EA (detached)
- label: period
  value: 4.8072816 d
  dim: ±0.0000018 d
- label: epoch (min I)
  value: BJD(TDB) 2461269.2468
- label: primary depth
  value: 1.35% combined light
  dim: 1.65% after SPOC crowding correction (CROWDSAP 0.82)
- label: secondary
  value: ~0.13% at phase 0.500
- label: max
  value: 10.67 V (APASS, combined light)
viewer_data: {}
reproduce:
  command: null
  files: []        # optional: eclipse_timings.csv (16 timings), phase-binned light curve
  repo: null
  data_inputs: "TESS SPOC 2-min cadence, sectors 105-107; TESS QLP full-frame light curves, sectors 4 and 31 (MAST)"
credit:
  observed_by: NASA TESS mission and MAST; APASS; ESA Gaia mission and DPAC
  measured_by: Lucas Policastro
  found_by: Lucas Policastro
data:
  survey: TESS
  release: Public MAST TESS-SPOC 2-min (sectors 105-107) and QLP FFI (sectors 4, 31) light curves
  usage_rules: Public archival data
known_check:
  date: "2026-12-13"
  sources:
  - AAVSO VSX (live API by name; VizieR B/vsx within 120″)
  - SIMBAD (object type and references; cone 15″)
  - IJspeert et al. 2024 TESS OBAF EBs (VizieR J/A+A/691/A242)
  - IJspeert et al. 2021 OBA EBs (J/A+A/652/A120)
  - Prša et al. 2022 TESS EBs (J/ApJS/258/16)
  - Kostov et al. 2025 TESS Ten Thousand Catalog (J/ApJS/279/50)
  - Fetherolf et al. 2023 TESS variables (J/ApJS/268/4)
  - Gaia DR3 variability (phot_variable_flag), Gaia DR3 NSS orbits
  - ExoFOP-TESS TOI and CTOI lists
  - Skydex (main branch clone and 29 open PRs, by TIC and Gaia ID)
  - Zenodo (metadata search by TIC, Gaia ID and name)
  result: "Not listed as variable anywhere checked. SIMBAD lists CD-27 1206 as a plain star (*), with one reference (2018A&A...615A..49C, open clusters with TGAS). No VSX entry within 120″, no match in the TESS EB or variable lists, Gaia DR3 phot_variable_flag NOT_AVAILABLE, no Gaia DR3 orbit, not a TOI or CTOI, no Skydex or Zenodo mention. The author's own VSX submission (revision 853033, 2026-10-08) is still awaiting moderation. Zenodo was searched by metadata only, so tables inside Zenodo files were not searched."
reported_to: "AAVSO VSX, submitted 2026-10-08, revision 853033, pending moderation"
---

## Evidence
- TESS light curves from two pipelines and two eras show repeating eclipses: SPOC 2-min data from sectors 105–107 and QLP full-frame data from sectors 4 and 31.
- 16 eclipse timings from 2018 to 2026 fit one linear ephemeris, P = 4.8072816 ± 0.0000018 d.
- The primary eclipse is flat-bottomed, so it is total or annular: an eclipsing stellar companion, not a grazing event.
- A faint secondary eclipse of about 0.13% falls at phase 0.500, which fits a circular orbit.
- The 1.35% combined-light depth becomes 1.65% once the SPOC crowding correction is applied (CROWDSAP 0.82). This is consistent with the G 12.37 neighbour at 1.1″ contributing light to the TESS aperture.

## Measured
- Position (J2000): 03 24 20.47 −26 59 19.2 (Fornax).
- Type: EA.
- Period: 4.8072816 ± 0.0000018 d.
- Epoch of primary minimum: BJD(TDB) 2461269.2468.
- Maximum: 10.67 V (APASS, combined light).
- Primary amplitude: 0.015 mag in TESS combined light. Primary depth: 1.35% combined light, 1.65% crowding-corrected.
- Secondary amplitude: about 0.0013 mag (about 0.13%), at phase 0.500.
- Eclipse duration: 2.5% of the period, about 2.9 h.
- Companion: Gaia DR3 5060766291363683968, G 12.37, 1.1″ away. Parallax 5.90 mas, against 5.77 mas for CD-27 1206.

## Inferred
- The flat-bottomed primary and the very shallow secondary point to a low-mass stellar companion, probably an M dwarf, on a circular orbit. No masses or radii were fitted.
- The matching parallaxes make the 1.1″ neighbour a physical companion, so the system is at least triple if it is bound. The TESS pixels cannot tell which component carries the eclipses.

## Confidence
- High (judgment based on 16 timings in two pipelines over 2018–2026) that the eclipses are real and periodic.
- "New" depends on the catalogues listed in the known check, as of 2026-12-13.

## Left out
- No sectors or eclipse timings were excluded.

## Open questions
- Which component eclipses? Pixel-level centroiding or difference imaging, or high-resolution imaging of the 1.1″ pair, would decide.
- Radial velocities would give the companion mass and confirm the M-dwarf interpretation.
- Is the 1.1″ companion bound, and does it show orbital motion?

## Reproduce
Download the public TESS light curves listed under data_inputs from MAST and phase-fold on the ephemeris above. No custom code is attached.

## Corrections
