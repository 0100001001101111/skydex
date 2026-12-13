---
id: boscon-wd01
name: BOSCON WD01
short_description: "Faint (r = 24.2) cool white-dwarf candidate moving 57 mas/yr; probably a Galactic halo star about 1 kpc away"
claim: "Candidate cool white dwarf, BOSCON WD01 (WD J033016.19−525851.39), in Roman commissioning programme 1061 (Abell 3128), with a proper motion of 57.0 ± 1.5 mas/yr measured from eight dated epochs (2012.87 to 2026.82) on the Gaia frame; photometry fits a 5,700 to 6,100 K white dwarf at about 1.0 kpc (v_tan about 280 km/s for 0.6 M☉), a probable halo member. No spectrum yet."
claim_type: new discovery
kind: white-dwarf-candidate
moving: false

discoverer: "Aditya Shinde (@developerchunk), Shlok Khairnar (@shlok333), Parth Kairamkonda (@parthkk90)"
discovered_date: "2026-12-12"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 20
  survey: legacy
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null

coords:
  ra_deg: 52.568137
  dec_deg: -52.980761
  epoch_mjd: 61340.03

identifiers:
  - BOSCON WD01
  - WD J033016.19−525851.39
  - Euclid DR1 −525680823529807765
  - NSC DR2 176466_10384
  - DES DR2 1388685746
  - A3128-WD01

summary_rows:
  - label: proper motion
    value: "57.0 ± 1.5 mas/yr"
    dim: "(+51.6, +24.3) ± 1.5 mas/yr · 8 dated epochs 2012.87 to 2026.82 · χ² = 11.2 for 12 dof"
  - label: without space data
    value: "62.6 ± 5.4 mas/yr"
    dim: "ground-based epochs only (NSC DR2 2012 + five DECam date stacks)"
  - label: brightness
    value: "r = 24.19 AB"
    dim: "g 24.63 · F062 24.25 · F158 24.30 · F213 24.82"
  - label: shape
    value: "unresolved"
    dim: "FWHM equal to stars in all five Roman bands and Euclid VIS"
  - label: temperature
    value: "5,700 to 6,100 K"
    dim: "hydrogen-atmosphere white-dwarf models, two model families"
  - label: distance (inferred)
    value: "1.00 to 1.07 kpc"
    dim: "assumes 0.6 M☉, hydrogen atmosphere"
  - label: tangential velocity
    value: "270 to 290 km/s"
    dim: "0.6 M☉; 325 km/s at 0.5 M☉, 170 to 185 km/s at 1.0 M☉"
  - label: population
    value: "probable halo"
    dim: "P(halo) > 0.99 for 0.5 to 0.6 M☉ H atmosphere; 0.84 at 0.8 M☉; 0.15 at 1.0 M☉"
  - label: status
    value: "candidate"
    dim: "no spectrum, no parallax, no radial velocity"

viewer_data:
  export_pill: "BOSCON WD01 · halo white-dwarf candidate · 57.0 ± 1.5 mas/yr · r = 24.2 · ~1 kpc"
  plot:
    mode: timeseries
    title: "BOSCON WD01: position against time, relative to the Roman 2026.82 position (Gaia frame)"
    x_label: "Epoch (year)"
    y_label: "Offset from the Roman position (mas)"
    x_min: 2012.0
    x_max: 2027.5
    y_min: -850
    y_max: 60
    y_ref: 0
    legend_pos: bottom-right
    series:
      - label: "RA offset, Δα cos δ (NSC DR2 2012.87, DECam date stacks, Euclid 2024.53, Roman 2026.82; 1σ)"
        color: "#1d4ed8"
        style: points
        points:
          - [2012.87, -740, 28]
          - [2013.90, -595, 95]
          - [2016.74, -465, 55]
          - [2017.95, -482, 69]
          - [2020.16, -304, 35]
          - [2021.51, -268, 62]
          - [2024.53, -120, 6]
          - [2026.82, 0, 4]
      - label: "RA: fitted slope +51.6 mas/yr, drawn through the Roman point"
        color: "#1d4ed8"
        style: line
        points:
          - [2012.5, -738.9]
          - [2027.2, 19.6]
      - label: "Dec offset, Δδ (same epochs; 1σ)"
        color: "#ea580c"
        style: points
        points:
          - [2012.87, -350, 28]
          - [2013.90, -281, 95]
          - [2016.74, -154, 55]
          - [2017.95, -197, 69]
          - [2020.16, -123, 35]
          - [2021.51, -227, 62]
          - [2024.53, -62, 6]
          - [2026.82, 0, 4]
      - label: "Dec: fitted slope +24.3 mas/yr, drawn through the Roman point"
        color: "#ea580c"
        style: line
        points:
          - [2012.5, -348.0]
          - [2027.2, 9.2]

reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Full evidence package (FITS cutouts, per-epoch measurements, test results, Python scripts, evidence dossier): Zenodo, https://doi.org/10.5281/zenodo.25135856. Inputs: NASA Roman WFI commissioning programme 1061 (MAST, skycell 054m53x62y56, 48 exposures 2026-10-26/27; MAST dataset DOI https://doi.org/10.17909/2dkk-fe28); Euclid DR1 (ESA, https://doi.org/10.57780/esa-d079c51); DESI Legacy Imaging Surveys DR10 and individual DECam exposures; NOIRLab Source Catalog DR2; Gaia DR3."

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope WFI (Commissioning Program 1061, via MAST/STScI); ESA Euclid (DR1); DECam on the Blanco telescope (DESI Legacy Imaging Surveys DR10, NOIRLab Source Catalog DR2, Dark Energy Survey DR2); ESA Gaia (reference frame)"
  measured_by: "Aditya Shinde (ORCID 0009-0006-6958-8465), Shlok Khairnar (ORCID 0009-0005-8098-1412), Parth Kairamkonda (ORCID 0009-0004-9241-1962), Boscon Space, Pune, India; analysis carried out with an AI system (Claude, Anthropic) under the authors' direction"
  found_by: "Aditya Shinde, Shlok Khairnar, Parth Kairamkonda (Boscon Space, Pune, India)"

data:
  survey: "NASA Roman WFI (programme 1061), Euclid DR1, DESI Legacy Imaging Surveys DR10, NOIRLab Source Catalog DR2, Dark Energy Survey DR2, Gaia DR3"
  release: "Roman public commissioning data (released 2026-12-08); Euclid DR1; Legacy Surveys DR10; NSC DR2; DES DR2; Gaia DR3"
  usage_rules: "Public archive data. Euclid DR1 is CC BY-NC 3.0 IGO (credit ESA Euclid/Euclid Consortium/NASA/DR1-2026); other data public with the providers' acknowledgement texts, listed in the Zenodo record."

known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD (Harvard mirror; CDS Strasbourg offline), 30″: nothing"
    - "Gaia DR3 and DR4, 15″: nothing (3.5 mag below the Gaia limit)"
    - "Gaia white-dwarf catalogue (Gentile Fusillo et al. 2021): nearest entry 13′"
    - "VizieR, all catalogues, through the Harvard and South African mirrors with a control star: nothing"
    - "CatWISE2020, AllWISE, unWISE, 2MASS: nothing within 3″; VHS, VIKING, VST ATLAS, SkyMapper DR4: nothing within 3″; GALEX: nothing within 5″"
    - "X-ray (eROSITA DR1, XMM-Newton, Chandra, Swift, ROSAT): nothing within 60″; no HST or JWST observations"
    - "Euclid DR1, Legacy Surveys DR10, NSC DR2, DES DR2: anonymous entries only, none with a usable proper motion"
    - "Literature (arXiv to 2026-12-10, ADS-indexed papers): no report of this object"
    - "Skydex repository (macrogrants/skydex main at 2026-12-13 13:57 UTC, 845 entries, all 10,960 text files and 153,756 table rows, plus all 30 open pull requests): no match by name, designation, catalogue ID or position; nearest coordinate 102″; the same scan finds a known Skydex entry at 0.0″ (control)"
  result: "No prior report found as of 2026-12-13. Not checked: DELVE DR2 (service failing), CDS Strasbourg services (offline)."

reported_to: "Zenodo record (published 2026-12-12 21:24 UTC): https://doi.org/10.5281/zenodo.25135856. Research Note of the AAS: submitted 2026-12-13, with the editor. Roman data at MAST: https://doi.org/10.17909/2dkk-fe28."
---

## Evidence

- **Eight dated epochs over 14 years, from three telescopes, all on one straight track** (figure): 25 single-exposure NSC DR2
  detections of November 2012; five DECam stacks built from the individual exposures by observing date (2013.90, 2016.74, 2017.95,
  2020.16, 2021.51); Euclid DR1 (2024.53); Roman (2026.82). All on the Gaia frame. Every epoch is within 1.6σ of the fitted line.
- **Independent subsets agree:** Roman minus Euclid VIS measured on the images, 55.5 ± 1.8 mas/yr; ground-based epochs alone,
  62.6 ± 5.4 mas/yr (a 12σ detection without Roman or Euclid); all epochs without Euclid, 56.5 mas/yr.
- **Model comparison in the DECam data alone:** a point source at the position predicted from the space data beats one at the Roman
  position by Δχ² = 186 over the five date stacks, with no free parameters.
- **Controls:** eight random stars of similar brightness through the same pipeline give 0.9 to 7.7 mas/yr; 48 reference-frame variants
  (random halves, leave-one-out, quadrants, bright/faint, six-parameter transformation, four Roman bands) give 50 to 59 mas/yr.
- **Raw-image checks:** detected in all 48 individual Roman exposures, no drift during the 6.4 h visit; nothing at the old position
  in Roman (fainter than F062 = 27.5); unresolved in every Roman band and Euclid VIS; brightness constant to 2.7 % over the Roman
  visit and over 13 years (r 24.19, VIS 24.15, F062 24.25).

## Measured

- Position, Gaia frame, epoch 2026.82: RA 52.568137°, Dec −52.980761°. At epoch 2000.0: RA 52.567498°, Dec −52.980942° (designation
  WD J033016.19−525851.39).
- Proper motion: μα cos δ = +51.6 ± 1.5, μδ = +24.3 ± 1.5 mas/yr; total 57.0 ± 1.5 mas/yr.
- Photometry (AB): g 24.63, r 24.19, i 23.95, z 24.13; Euclid VIS 24.15; Roman F062 24.25, F106 24.06, F146 24.15, F158 24.30, F213 24.82.

## Inferred

- Not a normal star: a main-sequence star of these colours would need about 21,500 km/s, a subdwarf about 8,600 km/s.
- Hydrogen-atmosphere white-dwarf models give T_eff = 5,700 to 6,100 K. For 0.6 M☉ the distance is 1.00 to 1.07 kpc and v_tan is
  270 to 290 km/s; for 0.5 and 1.0 M☉, about 325 and 170 to 185 km/s. A helium atmosphere gives a shorter distance (about 750 pc).
- Membership (Bensby et al. 2003 ellipsoids, radial velocity integrated out): thin disc excluded in all cases; halo probability
  above 0.99 for 0.5 to 0.6 M☉ hydrogen atmospheres, 0.84 at 0.8 M☉, 0.15 at 1.0 M☉, about 0.4 to 0.6 for a helium atmosphere.

## Confidence

The motion is secure: the formal significance is 37σ, and independent subsets and controls agree. That it is a white dwarf is a
judgment from motion and colour (no spectrum). The halo membership probabilities are computed, but they depend on the assumed mass
and atmosphere; "probable halo member" is the fair summary.

## Left out

Four DECam exposures from 2018.72 (S/N 2.9) are not used in the fit; their position lies within 1.5σ of the track. Euclid's own
classifier labels the source a galaxy (photometric redshift 0.39); the image profile and the motion rule that out. The other fourteen
white-dwarf candidates from the same search are not part of this entry.

## Open questions

A low-resolution optical spectrum (about 3 to 8 hours on an 8-m telescope; the field is best placed August to January) would confirm
the white-dwarf nature and the atmosphere. A parallax would fix the distance. A further Roman or Euclid epoch would sharpen the motion.

## Reproduce

Everything is in the Zenodo record https://doi.org/10.5281/zenodo.25135856: the evidence dossier (start there), FITS cutouts,
per-epoch measurements, all test results and the Python scripts, numbered in run order. Large inputs are public and fetched by the
scripts. The analysis was carried out with an AI system (Claude, Anthropic) under the authors' direction.

## Corrections

None yet.
