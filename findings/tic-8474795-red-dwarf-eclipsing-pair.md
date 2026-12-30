---
id: tic-8474795-red-dwarf-eclipsing-pair
name: "TIC 8474795"
batch_count: null
short_description: "Two red dwarfs 229 light-years away that appear to pass in front of each other, dimming by about a third"
claim: "TIC 8474795 (Gaia DR4 4212158372343370112) is a candidate detached eclipsing binary of two similar red dwarfs, with eclipses every 2.287310 d in TESS and ZTF and a likely orbital period of 4.574620 d."
claim_type: new discovery
status: candidate
kind: eclipsing-binary-candidate
uat:
  - Eclipsing binary stars
  - M dwarf stars
  - Variable stars
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-28"
viewer: data-plot
viewer_data:
  plot:
    mode: phase
    x_label: "Phase of the likely 4.5746 d orbit (0 = deeper eclipse)"
    y_label: "Relative brightness (1 = normal)"
    y_ref: 1
    series:
      - label: "ZTF r band, 2018 to 2025, binned"
        color: "#1d4ed8"
        style: points
        points:
        - [-0.2439, 1.035, 0.012]
        - [-0.2202, 1.01, 0.012]
        - [-0.1984, 1.035, 0.012]
        - [-0.18, 1.015, 0.012]
        - [-0.162, 1.011, 0.012]
        - [-0.1431, 1.035, 0.012]
        - [-0.1183, 1.009, 0.012]
        - [-0.0955, 1.014, 0.012]
        - [-0.0836, 1.011, 0.012]
        - [-0.0609, 1.012, 0.012]
        - [-0.0412, 1.033, 0.012]
        - [-0.0255, 1.013, 0.014]
        - [-0.0186, 1.0, 0.012]
        - [-0.0164, 1.002, 0.024]
        - [-0.0141, 1.045, 0.04]
        - [-0.0108, 1.071, 0.018]
        - [-0.0087, 0.971, 0.028]
        - [-0.0062, 0.92, 0.022]
        - [-0.0008, 0.685, 0.028]
        - [0.0011, 0.701, 0.017]
        - [0.0035, 0.838, 0.018]
        - [0.0066, 0.992, 0.028]
        - [0.0087, 1.051, 0.012]
        - [0.0106, 1.019, 0.028]
        - [0.0133, 1.032, 0.016]
        - [0.0151, 1.028, 0.04]
        - [0.0183, 1.046, 0.028]
        - [0.0321, 0.995, 0.012]
        - [0.0517, 1.027, 0.012]
        - [0.0705, 0.956, 0.012]
        - [0.0901, 0.984, 0.012]
        - [0.1116, 1.012, 0.012]
        - [0.129, 0.995, 0.012]
        - [0.147, 1.013, 0.012]
        - [0.1707, 1.022, 0.012]
        - [0.1881, 1.013, 0.012]
        - [0.2111, 0.986, 0.012]
        - [0.2253, 0.994, 0.016]
        - [0.2514, 0.994, 0.012]
        - [0.2653, 0.992, 0.012]
        - [0.29, 1.04, 0.014]
        - [0.3112, 1.006, 0.012]
        - [0.3328, 1.023, 0.012]
        - [0.35, 1.017, 0.012]
        - [0.3715, 1.019, 0.012]
        - [0.3916, 1.025, 0.012]
        - [0.4096, 1.017, 0.014]
        - [0.4332, 1.014, 0.012]
        - [0.4472, 1.022, 0.012]
        - [0.4711, 0.96, 0.012]
        - [0.4811, 0.973, 0.012]
        - [0.4837, 0.967, 0.012]
        - [0.4862, 0.974, 0.012]
        - [0.4885, 1.013, 0.028]
        - [0.4916, 0.974, 0.023]
        - [0.4929, 0.95, 0.04]
        - [0.4969, 0.793, 0.028]
        - [0.5015, 0.778, 0.014]
        - [0.5029, 0.842, 0.04]
        - [0.5082, 1.025, 0.023]
        - [0.5115, 1.023, 0.04]
        - [0.5144, 1.009, 0.028]
        - [0.5161, 1.014, 0.012]
        - [0.5187, 1.021, 0.012]
        - [0.532, 0.976, 0.012]
        - [0.5524, 1.012, 0.012]
        - [0.5689, 1.034, 0.012]
        - [0.5902, 1.023, 0.012]
        - [0.6096, 1.029, 0.012]
        - [0.6266, 1.036, 0.012]
        - [0.6519, 1.03, 0.012]
        - [0.6667, 1.023, 0.012]
        - [0.6898, 1.018, 0.012]
        - [0.7107, 1.018, 0.012]
        - [0.7306, 1.016, 0.012]
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 288.8384
  dec_deg: -4.95688
  epoch_mjd: null
identifiers:
  - "TIC 8474795"
  - "Gaia DR4 4212158372343370112"
  - "ZTFJ191521.22-045724.7"
summary_rows:
  - label: "Time between eclipses"
    value: "2.287310 d"
    dim: "formal error 0.000003 d"
  - label: "Likely orbit"
    value: "4.574620 d"
    dim: "assumes two similar stars; not proven"
  - label: "Deeper eclipse"
    value: "BJD(TDB) 2459769.3119 + N x 4.574620"
    dim: "formal error 0.0046 d"
  - label: "Eclipse depths, ZTF fit"
    value: "34% and 27%, each with a 2% error"
    dim: "TESS sees almost equal depths"
  - label: "Star"
    value: "G = 14.15, BP-RP = 2.71, 70.2 pc"
    dim: "0.75 mag brighter than the typical nearby star of its colour"
reproduce:
  command: null
  files:
    - path: findings/code/tic-8474795-red-dwarf-eclipsing-pair/ztf_folded.csv
      label: "ZTF g and r readings with orbital phase"
    - path: findings/code/tic-8474795-red-dwarf-eclipsing-pair/tess_eclipses.csv
      label: "Twelve measured TESS eclipses"
  repo: null
  data_inputs: "TESS full-frame images, sectors 54 and 80; ZTF public light curves; Gaia DR4"
credit:
  observed_by: "NASA TESS mission; Zwicky Transient Facility; ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "TESS, ZTF"
  release: "TESS sectors 54 and 80; ZTF public light curves"
  usage_rules: "Public data from MAST and IRSA"
known_check:
  date: "2026-12-28"
  sources:
    - "AAVSO VSX (VizieR copy)"
    - "Gaia DR4 eclipsing binary and two-body orbit tables"
    - "TESS Ten Thousand Catalog (Kostov+ 2025), all tables"
    - "M&M eclipsing binaries (Oddo+ 2026, 1,292 pairs)"
    - "TESS eclipsing binary compilation (Liu+ 2026, 20,196 pairs)"
    - "ZTF low-mass eclipsing binaries (El-Badry+ 2022, 3,879 pairs)"
    - "TESS eclipsing binaries (Prsa+ 2022), ATLAS variables, ZTF variables, TEQUILA"
    - "SDSS DR20 spectra, arXiv, OpenAlex, DataCite descriptions, GitHub, Skydex"
  result: "No earlier eclipse period found. Kostov+ 2025 lists the star, without a period, among about 900,000 unvetted software detections, together with three neighbours. ATLAS calls it a dubious variable. A ZTF list has it as a suspected variable with periods of 0.45 and 0.82 d. ALeRCE holds 24 ZTF alerts from it (ZTF18abnqitq) and labels it only as variable, not as eclipsing. SIMBAD (US mirror, checked 2026-12-31) lists it only as a star, with one paper that has not been identified or read yet. The files inside recent Zenodo records were not opened."
reported_to: "not yet"
---

## Plain-language summary
Every 2.29 days this nearby red star dims by about a third for a couple of hours. The best explanation is two similar red dwarfs circling each other every 4.57 days, with a dip each time either one passes in front.

## Introduction
Red dwarf pairs that eclipse are useful because they allow star sizes and masses to be measured directly. This one is 70 parsecs (229 light-years) away. Software behind the TESS Ten Thousand Catalog had already flagged the star and three neighbours as showing something eclipse-like, but gave no period and did not vet them.

## Methods
I found the dips in TESS and measured them again from the raw pixels of sectors 54 and 80. I then folded 1,541 ZTF readings, taken over 7.5 years, on the TESS period. ZTF separates this star from its neighbours, which TESS cannot do.

## Results
ZTF shows the dips at the position of this star, across 25 separate eclipses, at the TESS period. In TESS the dips look only 4 to 5% deep because brighter neighbours share the pixels. The star supplies about a quarter of that light, so the real depth there is about 23%.

The star is 0.75 mag brighter than the median nearby star of the same colour in the Gaia nearby star catalogue. That is what two equal stars seen as one would give.

## Discussion
The orbital period is the main open point. In ZTF, alternate eclipses differ by about 2.8 times the measurement error, but a model with equal eclipses fits almost as well, and in TESS they differ by only a few percent. The brightness favours two similar stars and so 4.57 days. A single brighter star with a dim companion every 2.29 days is not ruled out. A few spectra showing two sets of moving lines would settle it and give the masses.
