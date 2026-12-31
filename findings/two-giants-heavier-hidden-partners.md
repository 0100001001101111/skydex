---
id: two-giants-heavier-hidden-partners
name: Two red giants and the hot stars hiding beside them
batch_count: 2
short_description: Each giant circles an unseen partner that probably outweighs it. Ultraviolet light gives the hot stars away
claim: Gaia DR4 velocities and positions reveal unseen companions of about 8.6 (TYC 156-1747-1, 360 d) and 4 to 5.5 solar masses (TYC 7887-1122-1, 391 d). Both are bright in ultraviolet, so the companions are hot stars, not proven black holes. Candidates.
claim_type: new discovery
kind: dark-companion
uat:
- Binary stars
- Astrometric binary stars
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
summary_rows:
- label: orbits
  value: 360.0 and 391 days
  dim: both nearly circular
- label: unseen partners
  value: 8.6 and 4 to 5.5 Suns
  dim: 7.7 to 9.7 for the first
- label: ultraviolet
  value: 57 and 15 times brighter
  dim: than typical stars of the same colour
- label: two methods
  value: speeds and positions agree
  dim: Gaia DR4
- label: black holes?
  value: not shown
  dim: hot stars are present in both
images:
  cutouts:
  - src: findings/assets/two-giants-heavier-hidden-partners/giant_visible.webp
    label: Visible light (DSS2)
  - src: findings/assets/two-giants-heavier-hidden-partners/giant_galex.webp
    label: Ultraviolet (GALEX)
  - src: findings/assets/two-giants-heavier-hidden-partners/giant_swift.webp
    label: Ultraviolet (Swift, 2022)
  cutout_label: 'TYC 156-1747-1 in visible and ultraviolet light: DSS2 red, GALEX, Swift UVOT'
  crosshair: true
  fov_arcsec: 240
coords:
  ra_deg: 101.41522
  dec_deg: 3.860137
identifiers:
- TYC 156-1747-1
- Gaia DR4 3127620134419696896
- TYC 7887-1122-1
- Gaia DR4 5960331970193485824
reproduce:
  files:
  - path: findings/code/two-giants-heavier-hidden-partners/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/two-giants-heavier-hidden-partners/orbit_TYC156.csv
    label: Orbit tyc156
  - path: findings/code/two-giants-heavier-hidden-partners/orbit_TYC7887.csv
    label: Orbit tyc7887
  - path: findings/code/two-giants-heavier-hidden-partners/velocities_TYC156-1747-1.csv
    label: Velocities tyc156-1747-1
  - path: findings/code/two-giants-heavier-hidden-partners/velocities_TYC7887-1122-1.csv
    label: Velocities tyc7887-1122-1
credit:
  observed_by: Gaia; LAMOST
  measured_by: Gaia DR4 epoch velocities and astrometry; own orbit fits
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: Gaia DR4, LAMOST
  release: Epoch velocities and epoch astrometry
  usage_rules: Public ESA/Gaia/DPAC data, credit required.
known_check:
  date: '2026-12-31'
  sources:
  - Skydex
  - Zenodo
  - arXiv
  - SIMBAD (mirror, data to 2026-10-14)
  result: No earlier report found, apart from the work credited in the text.
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-giants-heavier-hidden-partners/orbit_TYC156.csv", "x": "phase", "y": ["velocity_kms"], "line": ["orbit_kms"], "err": "error_kms"}
    mode: "scatter"
    x_label: "Fraction of the 360-day orbit"
    y_label: "Velocity (km/s)"
    series:
      - label: "Measured by Gaia"
        style: points
        points:
          [[0.7057, -43.25, 0.97], [0.6035, -27.31, 0.95], [0.6465, -36.37, 0.68], [0.7279, -44.93, 0.7], [0.7904, -43.81, 0.65], [0.2265, 43.33, 0.68], [0.2828, 44.42, 0.67], [0.7854, -43.68, 0.52],
           [0.7856, -43.91, 0.56], [0.8287, -40.01, 0.51], [0.8291, -39.89, 0.76], [0.2825, 44.41, 0.7], [0.2827, 44.78, 0.85], [0.5947, -25.82, 0.66], [0.6334, -33.14, 0.63], [0.734, -46.04, 0.88],
           [0.0881, 23.84, 0.69], [0.1307, 33.32, 0.58], [0.1312, 33.38, 0.65], [0.3464, 36.38, 0.73], [0.3471, 36.47, 0.72], [0.3476, 37.06, 0.63], [0.3478, 36.93, 0.66], [0.3483, 37.81, 0.76],
           [0.3485, 35.81, 0.71], [0.349, 37.16, 0.67], [0.3492, 36.41, 0.72], [0.3497, 36.69, 0.63], [0.3499, 37.19, 0.77], [0.3504, 37.36, 0.72], [0.3506, 36.05, 0.58], [0.3513, 37.31, 0.65],
           [0.6048, -27.81, 0.88], [0.6504, -36.48, 0.64]]
      - label: "Circular orbit"
        style: line
        points:
          [[0, 0], [0.03, 8.47], [0.05, 13.98], [0.07, 19.26], [0.09, 24.23], [0.1, 26.59], [0.11, 28.83], [0.12, 30.96],
           [0.13, 32.97], [0.14, 34.85], [0.15, 36.59], [0.16, 38.19], [0.17, 39.63], [0.18, 40.92], [0.19, 42.05], [0.2, 43.02],
           [0.21, 43.81], [0.22, 44.43], [0.23, 44.87], [0.24, 45.14], [0.25, 45.23], [0.26, 45.14], [0.27, 44.87], [0.28, 44.43],
           [0.29, 43.81], [0.3, 43.02], [0.31, 42.05], [0.32, 40.92], [0.33, 39.63], [0.34, 38.19], [0.35, 36.59], [0.36, 34.85],
           [0.37, 32.97], [0.38, 30.96], [0.39, 28.83], [0.4, 26.59], [0.41, 24.23], [0.42, 21.79], [0.44, 16.65], [0.45, 13.98],
           [0.47, 8.47], [0.52, -5.67], [0.54, -11.25], [0.56, -16.65], [0.57, -19.26], [0.59, -24.23], [0.6, -26.59], [0.61, -28.83],
           [0.62, -30.96], [0.63, -32.97], [0.64, -34.85], [0.65, -36.59], [0.66, -38.19], [0.67, -39.63], [0.68, -40.92], [0.69, -42.05],
           [0.7, -43.02], [0.71, -43.81], [0.72, -44.43], [0.73, -44.87], [0.74, -45.14], [0.75, -45.23], [0.76, -45.14], [0.77, -44.87],
           [0.78, -44.43], [0.79, -43.81], [0.8, -43.02], [0.81, -42.05], [0.82, -40.92], [0.83, -39.63], [0.84, -38.19], [0.85, -36.59],
           [0.86, -34.85], [0.87, -32.97], [0.88, -30.96], [0.89, -28.83], [0.9, -26.59], [0.91, -24.23], [0.92, -21.79], [0.93, -19.26],
           [0.95, -13.98], [0.97, -8.47], [1, 0]]
---

## Plain-language summary
Two red giant stars swing back and forth about once a year around partners that we cannot see directly and that probably weigh more than they do. Ultraviolet light shows that hot stars are present, and they probably took gas from the giants.

## Introduction
Giants with heavy unseen partners are searched for black holes, but many turn out to be stars that lost mass to a hot companion. Each well-measured case helps to tell the two apart.

## Methods
I searched 524,329 variable stars with Gaia DR4 epoch velocities for orbits missing from the Gaia binary tables, and the search recovered 98% of published orbits shorter than 100 days. I then tested the orbits against the separate Gaia position measurements. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
TYC 156-1747-1 has a period of 360.0 +/- 0.4 d and a velocity semi-amplitude of 45.2 km/s from 34 readings, and its companion has 8.6 (7.7 to 9.7) solar masses. TYC 7887-1122-1 has 391 d and 24 km/s from 16 readings, and its companion has 4 to 5.5 solar masses for a giant of 1 to 3. Gaia positions show the matching motion in both. GALEX and Swift images show both systems bright in ultraviolet: the first is 4.4 mag brighter there than the median of 31 stars of the same colour.

## Discussion
Both systems show hot light, so neither is evidence for a black hole. The masses depend on a model and could shift by about a third. The first period is close to one year, so its velocities cover only parts of the orbit, as the chart shows. Gaia already lists the 360-day velocity variation, without an orbit. A few blue spectra over one orbit would settle the nature of the companions.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
