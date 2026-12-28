---
id: tic-264875309-gaia-scan
name: TIC 264875309
short_description: "Gaia sees two peaks from one direction and one from another. The same geometry tracks dimming and velocity shifts."
claim: "A moving pair of images about 0.15 arcsec apart accounts for the scan-dependent G-band dips and the trend in apparent radial velocity in Gaia observations of TIC 264875309."
claim_type: measurement
kind: "Close stellar pair candidate"
moving: false
discoverer: "Eric Zhong (@zhongeric)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 117.63499033896719
  dec_deg: -57.27987542670515
identifiers: ["TIC 264875309", "Gaia DR3 5295355102972031616", "Gaia DR4 5295355102973449984", "2MASS J07503253-5716480", "AllWISE J075032.45-571647.6"]
images:
  cutouts:
    - src: "findings/assets/tic-264875309-gaia-scan/along.png"
      label: "Gaia AF5 · 2018.65 · along the pair · scan runs horizontally"
      crosshair: false
    - src: "findings/assets/tic-264875309-gaia-scan/across.png"
      label: "Gaia AF5 · 2016.13 · across the pair · scan runs horizontally"
      crosshair: false
  crosshair: false
  fov_arcsec: 1.06
  scale_label: "1.06″ across · detector coordinates"
  figure: "findings/assets/tic-264875309-gaia-scan/scan.png"
  figure_caption: "The widest projected gaps usually coincide with lost G light. Reversing the scan flips the apparent velocity shift. Colors mark the peak count in Gaia images. Bars show catalog velocity errors."
summary_rows:
  - {label: "Image spacing", value: "148.8 mas", dim: "Linear fit at 2017.5"}
  - {label: "Two peaks", value: "29/29 vs 0/17", dim: "Along vs across"}
  - {label: "G dimming", value: "0.565 mag", dim: "0.574 predicted"}
  - {label: "Apparent RV shift", value: "+5.66 km/s", dim: "Per 100 mas along scan"}
reproduce:
  command: "python3 findings/code/tic-264875309-gaia-scan/analyze.py"
  files:
    - {path: "findings/code/tic-264875309-gaia-scan/analyze.py", label: "Offline fit, holdouts, velocity slope and gravity trials"}
    - {path: "findings/code/tic-264875309-gaia-scan/visits.csv", label: "83 calibrated image profiles with matched photometry and velocities"}
    - {path: "findings/code/tic-264875309-gaia-scan/peaks.csv", label: "Target and comparison peak fractions"}
    - {path: "findings/code/tic-264875309-gaia-scan/figure.py", label: "Regenerate the diagnostic plot"}
    - {path: "findings/code/tic-264875309-gaia-scan/windows.py", label: "Check profiles against the public detector samples"}
    - {path: "findings/code/tic-264875309-gaia-scan/response.csv", label: "Fixed detector calibration per exposure"}
    - {path: "findings/code/tic-264875309-gaia-scan/field.py", label: "VizieR query and field counts"}
    - {path: "findings/code/tic-264875309-gaia-scan/README.md", label: "Inputs, assumptions and optional raw checks"}
  data_inputs: "ESA Gaia DR4 region 9023, EpochImageGoldenSample, EpochPhotometry and RvsEpochParametersSingle. Gaia DR3 I/355/gaiadr3 control field. File links and exact IDs in README."
credit:
  observed_by: "ESA Gaia mission and the Gaia Data Processing and Analysis Consortium (DPAC)."
  measured_by: "Gaia/DPAC produced the images, epoch magnitudes, velocities and catalog flags. Eric Zhong used Sophon and OpenAI Codex for the analysis."
  found_by: "Gaia already flagged multiple peaks and a scan-dependent velocity. Eric Zhong linked the changing image geometry to both effects and tested the limits on binding."
data:
  survey: "Gaia"
  release: "Gaia DR4 and DR3"
  usage_rules: "Public ESA Gaia data with attribution. Derived measurements and detector views credit Gaia/DPAC."
known_check:
  date: "2026-12-14"
  sources: ["Gaia DR3 and DR4", "TIC", "2MASS", "AllWISE", "SIMBAD", "VSX", "WDS", "INT4", "VizieR speckle catalogs", "ExoFOP", "arXiv", "OpenAlex", "Zenodo", "Skydex"]
  result: "Known Gaia source and scan signal. No prior match to this joint fit, independent resolved position or component velocity difference found in the material checked. Survey supplements and unindexed observations remain gaps."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/tic-264875309-gaia-scan/visits.csv
  plot:
    mode: "scatter"
    x_label: "Gaia scan angle (degrees)"
    y_label: "G brightness (mag)"
    invert_y: true
    series:
    - label: "Gaia"
      color: "#1d4ed8"
      style: "points"
      points: [[-179.97176, 13.0365], [-179.89327, 13.0327], [-167.26143, 13.0411], [-167.1567, 13.0363], [-164.23284, 13.0308], [-164.19285, 13.0286], [-153.98295, 12.5103], [-153.85074, 12.4957], [-140.28009, 12.5014], [-140.12523, 12.4836], [-139.71032, 12.4857], [-127.7113, 12.4843], [-127.70696, 12.4789], [-126.48838, 12.4946], [-126.31837, 12.482], [-118.77718, 12.4792], [-115.93955, 12.4669], [-112.51484, 12.4718], [-104.31284, 12.4709], [-104.26489, 12.4714], [-98.251875, 12.4692], [-92.909863, 12.4721], [-85.046264, 12.4692], [-84.863842, 12.475], [-71.592949, 12.4799], [-71.416082, 12.4776], [-70.123838, 12.4842], [-70.006616, 12.479], [-58.829692, 12.4846], [-58.462021, 12.5307], [-56.385884, 12.4918], [-46.708431, 12.5497], [-34.917311, 13.0153], [-34.638704, 12.5379], [-34.46874, 13.0304], [-23.663347, 12.532], [-21.84001, 13.0472], [-12.216751, 13.037], [-12.127728, 13.0413], [-8.6694724, 13.0414], [-0.89878046, 12.5557], [-0.83353171, 13.0437], [4.8785252, 13.0426], [5.0611511, 13.0428], [18.863052, 13.036], [19.038761, 12.4994], [22.251603, 12.5105], [32.828127, 12.4954], [34.073808, 12.5005], [46.10192, 12.4929], [46.665881, 12.484], [47.010103, 12.4864], [54.318032, 12.4812], [54.696148, 12.4844], [60.405418, 12.478], [73.499392, 12.4644], [86.20692, 12.4698], [86.376604, 12.4706], [95.281126, 12.4786], [95.329224, 12.4819], [107.54468, 12.481], [107.59067, 12.4859], [121.86368, 12.485], [122.02622, 12.4814], [122.77624, 12.493], [122.78472, 12.4819], [134.71459, 13.03], [143.58134, 13.0319], [146.71727, 13.035], [146.75245, 13.0356], [155.55915, 13.0316], [155.58343, 13.029], [158.87165, 13.0371], [167.73295, 13.0373], [171.05729, 13.0463], [171.10575, 13.0449], [172.28217, 12.5806], [172.45756, 13.0353]]
---

## Evidence

When Gaia scans **along** this candidate pair, its high-resolution direction separates the images. When it scans **across** them, they overlap. Losing the fainter image would dim the catalog source by **0.574 mag** in G. The observed change is **0.565 mag**. The blue and red measurements change by less than 0.002 mag each.

The velocity adds a test of direction. In a slitless spectrograph, a second image displaced along the scan can shift the apparent wavelengths. The shift should reverse when the scan reverses, even though the light loss can happen in either direction. That pattern appears in 32 matched transits. Gaia already reported a scan-dependent velocity and a 33% multi-peak fraction. The contribution here is the quantitative link between the images, light loss and apparent velocity.

## Measured

Gaia DR4 supplies 83 usable imaging visits on 56 days from 2014.85 to 2020.01. Using the catalog velocity axis of −9.636°, **29 of 29** aligned visits have two peaks in at least half the usable detectors. **Zero of 17** transverse visits do. A comparison star matched in G and velocity visit count gives 0/25 and 0/18 with the same axis. These counts use absolute scan-axis cosine above 0.90 and below 0.35. The detector views show the most aligned and most transverse visits, each scaled to its own maximum.

Fitting the images alone gives the following linear relative track. Ranges are the 2.5th and 97.5th percentiles of 240 whole-day resamples. They omit calibration and selection uncertainty.

| Quantity | Estimate | Internal range |
|---|---:|---:|
| Separation at 2017.5 | 148.775 mas | 148.427–149.078 |
| Position angle east of north | 348.24° | 348.00–348.45 |
| Eastward rate | +9.76 mas/yr | +9.27 to +10.20 |
| Northward rate | −1.88 mas/yr | −2.08 to −1.68 |
| Fainter image light fraction | 0.4104 | 0.4093–0.4119 |

For photometry the axis follows this fit. The same cosine cuts yield 25 aligned and 13 transverse visits with magnitudes. Median differences are +0.56475 in G, +0.00149 in BP and +0.00061 in RP. An inverse-variance fit of catalog velocity to signed projected spacing gives **+5.66 km/s per 100 mas** (4.47–6.66 from 3,000 day resamples, 28 days). The rank correlation is 0.873.

## Inferred

A 41.04% light loss gives −2.5 log₁₀(1 − 0.4104) mag. If the brighter image sets the wavelength origin and line weights follow G light, a dispersion of 0.1451 km/s per mas gives **+5.95 km/s per 100 mas** for the blend. This agreement supports an instrumental contribution. The slope and intercept cannot recover the stars' individual velocities. See [Holl et al. 2023](https://doi.org/10.1051/0004-6361/202245353) and [Boubert et al. 2019](https://doi.org/10.1093/mnras/stz253) for the mechanisms.

The single-source parallax of 5.949 mas has a poor fit (RUWE 24.3). At that assumed distance the projected separation is 25.0 AU and projected speed is 7.92 km/s. With 1.4 solar masses and 15 AU of line-of-sight separation, two refitted gravity trials yield opposite conclusions.

| Assumed relative radial velocity | Total speed | Escape speed | Energy | Held-out profile RMS |
|---|---:|---:|---|---:|
| +4 km/s | 8.92 km/s | 9.22 km/s | Bound | 0.013922 |
| +6 km/s | 9.98 km/s | 9.22 km/s | Unbound | 0.013923 |

The two sky tracks differ by less than 0.01 mas at the visits. These are illustrative alternatives. **The observations leave binding unresolved.**

## Confidence

The images support relative motion. Evidence for curvature is weak. Fitting a constant inward acceleration gives 0.336 mas/yr² overall and 0.375 and 0.212 separately in Gaia’s two fields. Each test below refits on the remaining visits. Positive values mean lower held-out root mean square (RMS) profile error.

| Visits held out together | Linear vs fixed pair | Adding curvature vs linear |
|---|---:|---:|
| Five time blocks | +79.55% | +4.54% |
| Five interleaved day groups | +77.68% | +0.19% |
| Detector rows | +77.01% | −0.35% |
| Six scan sectors | +81.75% | −13.63% |

A chance overlap looks rare under local counts. Of 18,447 Gaia DR3 sources with G < 15.5 in a 0.05–2° annulus, two match broad brightness, motion and parallax cuts. For a uniform field the one-sided 95% Poisson upper limit inside 0.15″ is **2.73 × 10⁻⁹ per random sight line**. Counting all 66 missing astrometric solutions in the brightness range as matches raises it to 3.61 × 10⁻⁸. Allowing every source down to G = 15.5 gives 8.11 × 10⁻⁶. Close-pair incompleteness and selection on velocity behavior preclude assigning these probabilities to this candidate.

## Left out

This is a single-object follow-up from an exploratory extension of a scan-velocity screen. It inherits that selection. The velocity relation is a consistency check on this selected sample. Six of 89 image records fail the time or window requirements. The 37 intermediate directions enter the fit but neither extreme peak count. Of 80 photometric and 33 velocity records, 78 and 32 match usable image visits. The unmatched spectrum lacks a usable scan angle. No missing value was filled.

## Open questions

A separate resolved position accurate to a few mas would test the linear extrapolation. Spectra resolving both velocities, a better distance and constraints on depth and mass would help determine binding. The checked speckle, double-star and [ExoFOP](https://exofop.ipac.caltech.edu/tess/target.php?id=264875309) records gave no usable independent epoch. The [SOAR TESS III](https://arxiv.org/abs/2608.26250v2) electronic tables remain incompletely checked. The NED lookup was unavailable. Priority remains open.

## Reproduce

Run `python3 findings/code/tic-264875309-gaia-scan/analyze.py` from the repository root. The [input guide](code/tic-264875309-gaia-scan/README.md) describes the public data, image calibration, held-out tests and plot commands. Gaia DR3 and DR4 share observations.

This work uses data from the European Space Agency mission [Gaia](https://www.cosmos.esa.int/web/gaia), processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

## Corrections

Initial report, 14 December 2026.
