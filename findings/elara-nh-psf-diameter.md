---
id: elara-nh-psf-diameter
name: Elara (Jupiter VII)
batch_count: null
short_description: "82 ± 12 km diameter of Jupiter's moon Elara from 2007 New Horizons LORRI PSF modeling"
claim: "Independent PSF forward-modeling of all 8 unbinned 2007 New Horizons LORRI images resolves Jupiter's moon Elara at D = 82 ± 12 km (consistent with NEOWISE 79.9 ± 1.7 km) and yields a preliminary steep 20.6°–90.7° phase curve (0.049 mag/deg)."
claim_type: confirmation
kind: irregular satellite
uat:
  - Irregular satellites
  - Jovian satellites
moving: true
discoverer: "@F2P-AIs-Only, Gemini (AI assistance)"
discovered_date: "2026-12-30"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/elara-nh-psf-diameter/epoch1.webp"
      label: "2007-02-27 · ph=20.6° · 58.6 km/px"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/elara-nh-psf-diameter/epoch2.webp"
      label: "2007-03-01 · ph=38.8° · 39.6 km/px"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/elara-nh-psf-diameter/epoch3.webp"
      label: "2007-03-03 · ph=60.1° · 30.9 km/px"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/elara-nh-psf-diameter/epoch4.webp"
      label: "2007-03-05 · ph=90.7° · 28.9 km/px"
      crosshair: [0.50, 0.50]
  fov_arcsec: 25.6
  survey: auto
  blink_surveys: []
  scale_label: '5" (~145 km on Mar 5)'
  figure: "findings/assets/elara-nh-psf-diameter/figure.webp"
  figure_caption: "Left: scaled Δχ² diameter curves across all 8 LORRI frames for corner-star PSF (63.8 km), uniform M7 center/corner ratio (84.4 km), and axis-specific (rx, ry) M7 correction (82.1 km), compared with NEOWISE (79.9 ± 1.7 km). Right: preliminary reduced-magnitude phase curve across 20.6°–90.7° showing the steep 0.049 mag/deg slope and unconstrained <20.6° region."

coords:
  ra_deg: 335.35042
  dec_deg: 3.78338
  epoch_mjd: 54164.45835

identifiers:
  - "Jupiter VII"
  - "J7"
  - "Elara"

summary_rows:
  - label: diameter (PSF)
    value: "82.1 km"
    dim: "±3.5 stat, ±11 sys"
  - label: resolved vs. star
    value: "Δχ² = 204.8"
    dim: ">14σ (all 8 frames)"
  - label: star null control
    value: "2.5–8.1 km"
    dim: "Δχ²(D=0) = 0.0 (all 3 pairs)"
  - label: phase slope
    value: "0.049 mag/deg"
    dim: "20.6°–90.7° (prelim.)"
  - label: NEOWISE benchmark
    value: "79.9 km"
    dim: "±1.7 km (Grav et al. 2015)"

viewer_data: {}

reproduce:
  command: "python3 findings/code/elara-nh-psf-diameter/analyze.py"
  files:
    - path: findings/code/elara-nh-psf-diameter/analyze.py
      label: End-to-end PDS download, M7 PSF check, null control, diameter fit & photometry
  repo: null
  data_inputs: "NASA PDS SBN: NH-J-LORRI-3-JUPITER-V3.0 (8 Elara frames, 2007-02-27 to 2007-03-05) and NH-X-LORRI-3-LAUNCH-V3.0 (M7 frame lor_0019139889, 2006-08-29)."

credit:
  observed_by: "NASA New Horizons / LORRI team (2006–2007)"
  measured_by: "@F2P-AIs-Only, with code and analysis assistance from Gemini"
  found_by: "Archival analysis of public NASA PDS LORRI Jupiter encounter data"

data:
  survey: "New Horizons LORRI"
  release: "PDS3 NH-J-LORRI-3-JUPITER-V3.0 & NH-X-LORRI-3-LAUNCH-V3.0 (Level 2 calibrated)"
  usage_rules: "Public NASA Planetary Data System archival data; no proprietary restrictions."

known_check:
  date: "2026-12-30"
  sources:
    - "NEOWISE thermal IR diameter (Grav et al. 2015, ApJ 809, 3)"
    - "Johnston's Archive / Luu (1991) H magnitude"
    - "NASA PDS LORRI SPICE header vectors (SPCTSCX/Y/Z, SPCTSOX/Y/Z)"
  result: "Known moon Jupiter VII (Elara); coordinates above are spacecraft-centric ICRS from New Horizons at 2007-03-05T11:00:01 UTC. No published New Horizons LORRI resolved-diameter estimate was located; result independently matches NEOWISE (79.9 ± 1.7 km) within 2.2 km."

reported_to: "not yet"
---

## Plain-language summary
By modeling the blurred camera profile (PSF) and lighting geometry in all eight 2007 New Horizons LORRI images of Jupiter's irregular moon Elara, this archival study measures an independent equivalent diameter of **82 ± 12 km**—matching NEOWISE's thermal-infrared value of **79.9 ± 1.7 km** even though Elara spans less than 3 pixels across. It also shows that Elara's apparent elongation in the images is dominated by LORRI's tilted ~1.6 × 2.4 pixel PSF and high solar phase angles (60°–91°), alongside a preliminary high-phase brightness curve.

## Introduction
Elara (Jupiter VII) is a dark C-type irregular satellite of Jupiter (albedo ~0.046) whose mean diameter is well measured from thermal infrared observations (79.9 ± 1.7 km), yet no resolved diameter estimate from New Horizons' 2007 Jupiter flyby images appears in common summaries. Because Elara reaches only ~2.76 pixels across at closest approach (5.83 × 10⁶ km, phase angle 90.7°), testing whether a reliable diameter can still be recovered requires careful empirical PSF calibration and phase-angle forward modeling.

## Methods
All eight calibrated unbinned (`0x630`, 1024×1024, 40 ms) LORRI frames of Elara were retrieved from NASA PDS (`NH-J-LORRI-3-JUPITER-V3.0`) spanning four dates: 2007-02-27 (11.80 × 10⁶ km, 58.6 km/px, α = 20.6°), 2007-03-01 (7.97 × 10⁶ km, 39.6 km/px, α = 38.8°), 2007-03-03 (6.22 × 10⁶ km, 30.9 km/px, α = 60.1°), and 2007-03-05 (5.83 × 10⁶ km, 28.9 km/px, α = 90.7°). Targets were verified with each header's SPICE target/Sun vectors and WCS, checked for quality flags (all 0), and checked against back-to-back 1-second exposures to reject cosmic rays. Six clean persistent field stars near the detector edges (r ≈ 515–580 px) defined the 2007 baseline tilted-Gaussian PSF (1.67 × 2.76 px, θ = +24.5°). Because Elara lay near the center (r ≈ 50–135 px), LORRI's Aug 29, 2006 M7 first-light frame (`lor_0019139889`, 37 isolated stars, θ locked in [−45°, +45°]) was used to measure the center/corner focus ratios (r_x = 0.9664 across 20 inner vs. 7 outer stars; r_y = 0.8745), giving a refined center PSF of 1.62 × 2.41 px. A 9× oversampled Lommel–Seeliger sphere illuminated at each frame's exact phase angle and Sun direction was convolved with the PSF and 1×1 pixel boxcar, then fitted jointly to all 8 cutouts using NASA's built-in per-pixel error maps and closed-form weighted least squares. As a null control, the same fitter was run leave-one-out on all three clean background-star pairs. As a secondary check, aperture fluxes were calibrated via header `PSOLAR`, `EXPTIME`, `SPCTRANG`, and `SPCTSORN` (`F_sun = 176 erg cm⁻² s⁻¹ Å⁻¹`) to measure the 20.6°–90.7° phase curve.

## Results
Elara is decisively resolved above a point source across the combined 8-frame fit (**Δχ² = 204.8**, >14σ), whereas all three leave-one-out background-star null controls returned unresolved sizes consistent with zero (**D = 7.5, 2.5, and 8.1 km**, all **Δχ²(D=0) = 0.0**). Using the uncorrected corner-star PSF biases the size low (**63.8 km**, Δχ² = 72.4); applying the uniform M7 ratio (0.904) yields **84.4 km** (Δχ² = 273.8); and applying axis-specific **(r_x, r_y)** gives **D = 82.1 km (−3.7 / +3.4 km stat, χ²/dof = 1.17)**—within 2.2 km of NEOWISE.

| Case / Date | Diameter (km) | Δχ²(D=0) | χ²/dof |
|---|---:|---:|---:|
| Combined, corner-star PSF (uncorrected) | 63.8 (−1.8 / +2.3) | 72.4 | 1.15 |
| Combined, uniform M7 ratio (0.904) | 84.4 (−1.1 / +1.7) | 273.8 | 1.15 |
| **Combined, refined (r_x, r_y) PSF** | **82.1 (−3.7 / +3.4)** | **204.8** | **1.17** |
| 2007-02-27 (pair, α = 20.6°, 58.6 km/px) | 87.0 (−4.2 / +4.7) | 34.8 | 1.25 |
| 2007-03-01 (pair, α = 38.8°, 39.6 km/px) | 85.4 (−2.7 / +2.8) | 129.1 | 1.21 |
| 2007-03-03 (pair, α = 60.1°, 30.9 km/px) | 65.7 (−5.7 / +6.3) | 34.7 | 1.08 |
| 2007-03-05 (pair, α = 90.7°, 28.9 km/px) | 95.7 (−14.7 / +14.8) | 13.9 | 1.14 |

Combining statistical error (±3.5 km), scattering-law variation (Flat 62.6, Lommel–Seeliger 63.8, Lambert 66.9 km on the uncorrected PSF; ~±2.5 km), and the dominant PSF calibration systematic (~±11 km from star-to-star scatter in the M7 center/corner ratio) in quadrature yields **D = 82 ± 12 km**. Separately, the preliminary high-phase photometry shows a steep linear slope of **0.0493 mag/deg** across 20.6°–90.7°; an uncapped Bowell `HG` fit yields `G = −0.202 ± 0.008` and `H = 9.44 ± 0.04 mag` (literature `H ≈ 9.45`), which corresponds to `D_phot = 79.4 km` when assuming NEOWISE's `p_V = 0.046` (not independent of NEOWISE).

## Discussion
The dominant limitation is the PSF center-to-corner correction: only one short unbinned Aug 29, 2006 M7 frame (`lor_0019139889`, drift = 0.587 px) yielded enough isolated unsaturated stars (three sibling frames returned only 0–1 clean stars), and a ±7% shift in PSF width shifts the fitted diameter by ~±19 km. Exploratory 2D ellipsoid grids on Mar 1 and Mar 3 favored extreme vertical elongation (D_y/D_x ≈ 1.77 and 2.43), which likely reflects residual unmodeled vertical jitter/aberration in the 2007 encounter rather than true shape, so only the equivalent mean diameter is claimed here. Likewise, the phase-curve `G` value is preliminary because there are only four epochs, no observations below 20.6° to constrain the opposition surge, and potential 0.1–0.5 mag rotational variation between dates. The single decisive improvement would be calibrating LORRI's position-dependent PSF using additional 2006–2007 dense star-field frames matched to the Jupiter encounter's thermal focus and drift rate.
