---
id: tic-230133616-planet-search-eclipsing-binary-candidate
name: "TIC 230133616: a planet-search transit that is likely an eclipsing binary"
short_description: "A planet-search signal on TIC 230133616 that is likely an eclipsing binary with a small star, not a planet"
claim: "TIC 230133616 shows a flat-bottomed transit of 6,218 ppm and 9.3 h every 23.75305 d in 23 TESS-SPOC FFI transits (2021 to 2024), on target and with no secondary eclipse. Gaia DR3 RV variability (robust amplitude 37.8 km/s, p = 2.8e-7) and RUWE 3.79 make it a candidate eclipsing binary with a low-mass star, not a planet."
claim_type: classification (candidate eclipsing binary)
kind: eclipsing binary candidate
uat:
  - Eclipsing binary stars
  - Transit photometry
  - Radial velocity
moving: false

discoverer: "Maxim Brochin (@brochin5671)"
discovered_date: "2026-12-17"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 126
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null

coords:
  ra_deg: 252.267302
  dec_deg: 69.606380
  epoch_mjd: null

identifiers: ["TIC 230133616", "Gaia DR3 1649273145380855936", "2MASS J16490415+6936228"]

summary_rows:
  - label: period
    value: "23.753045 d"
    dim: "±0.000046 d"
  - label: mid-transit
    value: "BJD 2460465.01326"
    dim: "±0.00106 d"
  - label: depth at mid-transit
    value: "6,218 ppm"
    dim: "±58 ppm"
  - label: duration (T14)
    value: "9.30 h"
    dim: "+0.12 / -0.08 h"
  - label: impact parameter
    value: "0.36"
    dim: "below 0.65 at 99.7%"
  - label: secondary eclipse, phase 0.5
    value: "-75 ± 58 ppm (8-h box)"
  - label: Gaia DR3 RV
    value: "robust amplitude 37.8 km/s over 19 transits, p = 2.8e-7"
  - label: Gaia DR3 RUWE
    value: "3.79"
  - label: radius if on the TIC star
    value: "1.81 RJ"
    dim: "TIC R = 2.53 R☉, no dilution"

viewer_data:
  plot:
    mode: phase
    x_label: Hours from mid-transit (P = 23.753045 d)
    y_label: Relative flux (ppm)
    series:
      - label: TESS-SPOC PDCSAP, 26 sectors, 30-minute bins
        points: [[-14.151,-378.2,212.3],[-13.653,-187.8,210.1],[-13.153,556.6,209.6],[-12.653,424.8,218.9],[-12.153,86.7,236.9],[-11.653,-305.0,215.1],[-11.153,118.5,210.3],[-10.653,-13.4,206.4],[-10.153,99.1,204.4],[-9.653,73.1,207.8],[-9.153,-108.3,225.3],[-8.653,110.8,197.2],[-8.153,-92.6,209.5],[-7.653,-60.7,249.7],[-7.153,-80.7,211.6],[-6.653,-227.0,220.0],[-6.154,48.9,191.2],[-5.653,144.9,205.0],[-5.153,9.8,204.1],[-4.653,97.2,206.4],[-4.15,-2970.3,233.2],[-3.652,-5345.0,210.3],[-3.153,-5480.4,206.4],[-2.652,-5687.8,220.6],[-2.148,-5791.8,222.5],[-1.651,-5984.0,190.6],[-1.151,-6299.7,207.1],[-0.651,-6378.2,197.1],[-0.151,-6390.9,220.5],[0.349,-6057.6,215.4],[0.849,-6277.3,195.9],[1.348,-5904.8,222.5],[1.849,-6035.5,205.7],[2.345,-5870.5,214.8],[2.849,-5397.0,215.3],[3.35,-5408.0,219.2],[3.846,-4454.7,236.7],[4.349,-1679.4,246.0],[4.85,-29.9,198.1],[5.348,98.3,230.5],[5.848,-87.7,248.7],[6.348,245.8,224.3],[6.848,169.4,207.7],[7.348,-109.6,198.6],[7.848,409.3,201.1],[8.348,65.3,196.5],[8.848,-366.9,221.5],[9.348,79.7,216.1],[9.846,-96.7,208.9],[10.348,245.7,188.7],[10.847,223.7,212.4],[11.35,-76.6,218.2],[11.848,25.4,210.5],[12.347,-226.5,224.6],[12.85,92.4,217.5],[13.35,105.9,178.2],[13.849,-40.6,222.5],[14.252,32.1,282.7]]

reproduce:
  command: null
  files: []
  repo: "https://github.com/Brochin5671/tess-transit-search-2026"
  data_inputs: "MAST HLSP tess-spoc light curves of TIC 230133616, sectors 40, 47 to 54, 56, 57, 59, 60, 73 to 84 and 86. TESS-SPOC FFI DV files s0056-s0069 and s0057 for the same star. Gaia DR3 gaia_source and astrophysical_parameters for source_id 1649273145380855936."

credit:
  observed_by: "NASA TESS mission. TESS-SPOC FFI light curves and DV files (MAST HLSP). ESA Gaia DR3."
  measured_by: "Maxim Brochin (analysis with Claude via Claude Code)"
  found_by: "Maxim Brochin (signal first found by the SPOC FFI pipeline as a TCE in its sectors 56 to 69 search)"

data:
  survey: "TESS, Gaia"
  release: "TESS-SPOC HLSP v1, sectors 40 to 86. Gaia DR3."
  usage_rules: "Public archive data from MAST and the ESA Gaia archive."

known_check:
  date: "2026-12-17"
  sources: ["ExoFOP TOI list", "ExoFOP CTOI list", "NASA Exoplanet Archive pscomppars", "ExoFOP-TESS target page", "TESS EB catalogue v1.0 (Prša et al. 2022)", "Gaia DR3 vari_eclipsing_binary", "AAVSO VSX", "Gaia DR3 non-single-star tables", "El-Badry et al. 2021 wide binaries", "TESS EB live catalogue", "ZTF periodic variables (Chen et al. 2020)", "ASAS-SN variable stars", "Gaia DR3 gaia_source", "TIC 8.2", "SPOC DV difference image", "arXiv", "OpenAlex", "Zenodo"]
  result: "No TOI, CTOI or known planet within 150 arcsec, and no catalogued eclipsing binary within 42 arcsec. The ExoFOP page shows no notes, imaging or spectroscopy. A SPOC FFI TCE from the sectors 56 to 69 search (MES 41.9) matches the period and was not promoted to TOI. SIMBAD was unavailable on 2026-12-17. arXiv, OpenAlex and Zenodo searched 2026-12-17, with no match. Terms: \"TIC 230133616\", \"TIC230133616\", \"230133616\", \"1649273145380855936\" and \"J16490415+6936228\". Controls: arXiv and OpenAlex found TIC 271893367 (TOI-150) and TOI-216, and Zenodo found TIC 398268505. On 2026-12-18, no eclipsing binary or variable within 10 arcmin in the TESS EB catalogue (v1.0 and live), VSX, Gaia DR3, ZTF or ASAS-SN matched the ephemeris at period ratios 1, 2, 1/2, 3, 1/3, 3/2 or 2/3 (Coughlin et al. 2014). The nearest eclipsing binary, NSVS 1081835 at 8.2 arcmin, has P = 0.3757 d. The 6 Gaia DR3 stars within 2 arcmin bright enough to make the dip lie 53 to 116 arcsec away, 20 to 44 sigma from the SPOC difference-image source. ALeRCE lists ZTF18aamyddj on the star (0.08 arcsec), with 9 difference-image alerts in 2019 to 2026, all outside the transit and the nearest 10.5 hours from mid-transit. NED lists the star's WISE counterpart, WISEA J164904.15+693622.9, 0.06 arcsec away and with no object type. SIMBAD was queried on its IDIA mirror on 2026-12-18, since CDS was offline, and lists no object within 30 arcsec."

reported_to: "not yet"
---

## Plain-language summary
A search for new planets in TESS data found a star that dims by 0.6% for 9 hours every 23.75 days.
The dip looks like a planet passing in front of the star, but Gaia shows the star moving back and
forth far faster than any planet could make it, so the dimming body is most likely a small star.

## Introduction
TIC 230133616 (Tmag 12.2, Teff 6,162 K, R 2.53 R☉ in the TIC) gave the only signal in a 600-star
TESS search, with rules fixed before it ran, that passed every automatic planet test. Planet
searches must separate eclipsing binaries from planets, and this case shows where photometry alone
cannot.

## Methods
I detrended TESS-SPOC FFI light curves of 26 sectors (2021 to 2024) with a biweight filter, with the
transits masked, and fitted a limb-darkened transit model by MCMC, with and without dilution. I
searched for a secondary eclipse at every phase with boxes of 2 to 16 hours, compared SAP and PDCSAP
depths with each sector's CROWDSAP and FLFRCSAP, and read the SPOC DV centroid and ghost tests and
the Gaia DR3 astrometry and RV statistics.

## Results
The transit is flat-bottomed (b = 0.36, no grazing solution) and the source is on the star (SPOC
difference image 0.88 ± 2.64 arcsec from the target). No secondary appears at any phase, and the
3-sigma limit at phase 0.5 is 98 ppm. Gaia DR3 meets the Katz et al. (2023) rule for RV
variability, with a robust amplitude of 37.8 km/s. A planet at this period gives at most 0.82 km/s,
and a star of 0.15 to 0.2 M☉ gives 9 to 12 km/s. The transit density (0.26 ± 0.05 g/cm³) is 2.5
times the TIC density, and the radius is 1.81 RJ with the TIC stellar radius.

## Discussion
One picture fits all of this. A low-mass star orbits the F star on an eccentric orbit, so its
secondary eclipse can fall away from phase 0.5. RUWE 3.79 points to a further companion on a wider orbit.
The photometry does not exclude a planet diluted by that companion. Depths vary by about
10% between transits, but these differences follow the data reduction, not the dilution
corrections. Two or three spectra across the orbit would decide it, since a K of several km/s in
phase with the transit shows an eclipsing binary.
