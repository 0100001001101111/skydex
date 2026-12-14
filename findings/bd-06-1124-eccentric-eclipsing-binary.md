---
id: bd-06-1124-eccentric-eclipsing-binary
name: BD-06 1124 (TIC 249030605)
short_description: "Eccentric 6.52-day eclipsing binary confirms a 2024 TESS candidate and matches its Gaia orbit"
claim: "BD-06 1124 (TIC 249030605), listed as an eclipsing-binary candidate by IJspeert et al. (2024, A&A 691, A242), is confirmed as an eccentric detached eclipsing binary (EA) from TESS sectors 5, 32 and 98: P = 6.516486 d, primary 19% deep, and a flat-bottomed (total) secondary 10.9% deep at phase 0.461. The secondary phase implies e ≈ 0.34, consistent with the Gaia DR3 SB1 orbit (P 6.51638 d, e 0.347, K1 61 km/s). The secondary phase drifts between 2018 and 2026, which suggests apsidal motion."
claim_type: confirmation
kind: eclipsing binary
moving: false
discoverer: "Lucas Policastro (@enzo2), with AI assistance"
discovered_date: "2026-10-09"
viewer: sky-cutout   # switch to data-plot and add viewer_data.plot.series with real phase-folded TESS points once a phase plot is regenerated
images:
  cutout: null
  cutout_label: Public survey cutout centred on BD-06 1124
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 78.956333
  dec_deg: -5.874194
identifiers:
- BD-06 1124
- TIC 249030605
- TYC 4764-1117-1
- Gaia DR3 3208488866742992000
- 2MASS J05154952-0552270
- UCAC4 421-008816
- PPM 702082
summary_rows:
- label: type
  value: EA, eccentric
- label: period
  value: 6.516486 d
  dim: Gaia DR3 SB1 6.51638 d
- label: epoch (min I)
  value: BJD(TDB) 2461028.2809
- label: range
  value: 10.22–10.45 TESS
  dim: min II 10.35 TESS at phase 0.461
- label: depths
  value: 19% primary · 10.9% secondary
- label: eccentricity
  value: e ≈ 0.34
  dim: Gaia DR3 SB1 e 0.347
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "TESS light curves, sectors 5, 32 and 98 (MAST); Gaia DR3 nss_two_body_orbit"
credit:
  observed_by: NASA TESS mission and MAST; ESA Gaia mission and DPAC
  measured_by: Lucas Policastro
  found_by: "EB candidate first listed by IJspeert et al. (2024, A&A 691, A242); Gaia DR3 SB1 orbit from Gaia Collaboration (2023, A&A 674, A34). TESS confirmation and eclipse characterization by Lucas Policastro."
data:
  survey: TESS; Gaia DR3
  release: Public MAST TESS light curves, sectors 5, 32, 98; Gaia DR3
  usage_rules: Public archival data
known_check:
  date: "2026-12-13"
  sources:
  - IJspeert et al. 2024 TESS OBAF EBs (VizieR J/A+A/691/A242, 15″ cone)
  - AAVSO VSX (live API; VizieR B/vsx within 120″)
  - SIMBAD (object type and references)
  - Prša et al. 2022 TESS EBs; Kostov et al. 2025 TTC; Fetherolf et al. 2023; IJspeert et al. 2021
  - Gaia DR3 NSS, Gaia DR3 variability flag
  - ExoFOP-TESS TOI and CTOI lists
  - Skydex (main and 29 open PRs); Zenodo metadata search
  result: "Listed as an EB candidate in IJspeert et al. 2024 (score 4.0). SIMBAD types it SB* and cites Gaia DR3 multiplicity (2023A&A...674A..34G). Gaia DR3 has an SB1 orbit (P 6.516384 d, e 0.3474, K1 61.04 km/s). Not in VSX, and no match in the other TESS EB lists, TOI/CTOI, Skydex or Zenodo metadata. The author's VSX entry is an unsubmitted draft."
reported_to: "not yet (AAVSO VSX draft not submitted)"
---

## Evidence
- **Prior listing.** IJspeert et al. (2024) list TIC 249030605 among TESS OBAF-type eclipsing-binary candidates. This entry does not claim discovery. It confirms the candidate and characterizes its eclipses.
- TESS sectors 5, 32 and 98 show two eclipses per orbit. The primary is 19% deep and lasts 7.7 h. The secondary is 10.9% deep, lasts 4.1 h and is flat-bottomed, so it is a total eclipse.
- The secondary falls at phase 0.461, not 0.5, so the orbit is eccentric.
- The Gaia DR3 SB1 orbit is independent spectroscopic evidence of a binary with the same period and eccentricity.

## Measured
- Position (J2000): 05 15 49.52 −05 52 27.1 (Orion).
- Type: EA.
- Period: 6.516486 d.
- Epoch of primary minimum: BJD(TDB) 2461028.2809.
- Maximum 10.22 TESS; primary minimum 10.45 TESS; secondary minimum 10.35 TESS at phase 0.461.
- Depths: 19% (primary), 10.9% (secondary). Durations: 7.7 h (primary), 4.1 h (secondary).
- Gaia DR3 SB1: P 6.51638 d, e 0.347, K1 61 km/s.

## Inferred
- Eccentricity e ≈ 0.34 from the eclipse phases and widths, consistent with the Gaia DR3 value of 0.347.
- The secondary-eclipse phase drifts across 2018–2026, which suggests apsidal motion.

## Confidence
- High (judgment) that this is an eccentric eclipsing binary. The photometry and the Gaia orbit agree.
- Apsidal motion is a suggestion, not a measured rate.

## Left out
- No sectors were excluded.

## Open questions
- Measure the apsidal-motion rate from timings of both eclipses over 2018–2026 and later sectors.
- Radial velocities of the secondary would give masses and radii for both stars.

## Reproduce
Download the public TESS light curves listed under data_inputs from MAST and phase-fold on the ephemeris above. No custom code is attached.

## Corrections
