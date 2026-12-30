---
id: gaia-dr4-4202689889291874304-unseen-companion
name: "Gaia DR4 4202689889291874304"
batch_count: null
short_description: "A probable giant star pulled by something of at least 2.5 Suns every 3.8 years; its nature is unknown"
claim: "Gaia DR4 4202689889291874304 (G = 13.8) follows a 3.8 year orbit in Gaia DR4 speeds with a mass function of 1.5 to 2.7 solar masses (95% range), so its companion weighs at least about 2.5 solar masses for typical masses of the visible star; whether that companion is dark is not known."
claim_type: new discovery
status: candidate
kind: dark-companion-candidate
uat:
  - Spectroscopic binary stars
  - Compact objects
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-30"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-4202689889291874304-unseen-companion/figure.webp
  figure_caption: "The 36 speeds of the visible star published in Gaia DR4, with the best orbit from this fit."
coords:
  ra_deg: 285.9194
  dec_deg: -9.3382
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4202689889291874304"
summary_rows:
  - label: "Companion"
    value: "at least about 2.5 solar masses"
    dim: "even if the visible star is only 0.8"
  - label: "Mass function"
    value: "1.5 to 2.7 solar masses"
    dim: "95% range"
  - label: "Period"
    value: "about 1,394 d"
    dim: "the speeds cover only about 1.2 orbits"
  - label: "Eccentricity"
    value: "about 0.2"
    dim: ""
  - label: "Speed swing"
    value: "about 25 km/s each way"
    dim: ""
  - label: "Visible star"
    value: "G = 13.8, probably a red giant"
    dim: "type not confirmed by a spectrum"
reproduce:
  command: null
  files:
    - path: findings/code/gaia-dr4-4202689889291874304-unseen-companion/gaia_speeds.csv
      label: "The 36 Gaia speeds used"
  repo: null
  data_inputs: "Gaia DR4 epoch radial velocities and epoch astrometry"
credit:
  observed_by: "ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Gaia"
  release: "Gaia DR4"
  usage_rules: "Public data from MAST and the ESA Gaia archive"
known_check:
  date: "2026-12-30"
  sources:
    - "Gaia DR4 two-body orbits: not listed"
    - "Mathur 2026 list of Gaia DR4 unseen companions (doi:10.5281/zenodo.25344574): not listed"
    - "ESO archive, APOGEE DR17, DESI DR1 and CADC: no spectrum found"
    - "OpenAlex and DataCite by source number"
    - "Skydex findings and attached data tables"
  result: "No source checked lists this orbit or names the star as a dark-companion candidate. SIMBAD was down and is unchecked."
reported_to: "not yet"
---

## Plain-language summary
This star speeds up and slows down as something heavy pulls it around every 3.8 years. The hidden thing weighs at least about two and a half Suns. It could be a black hole, a neutron star near the top of the possible range, or two ordinary stars whose light has not been separated.

## Introduction
Gaia DR4 released single speed readings for many stars. Some stars show an orbit in those readings even though Gaia did not publish one.

## Methods
I fitted the 36 speeds with an orbit and scanned periods from 300 to 6,000 days to get the allowed range of the mass function. I also checked whether the direction of Gaia's scans could fake the signal, and tried to measure the star's wobble on the sky.

## Results
- **The speeds follow an orbit.** Chi-squared drops from 236 to 39 for 36 speeds.
- **Scan direction does not explain it.** Adding it instead of an orbit barely improves the fit.
- **The hidden mass is large.** For a visible star of 0.8 solar masses, the companion is at least about 2.5.

## Discussion
This is not proof of a black hole. Three things stand in the way:
- **The sky wobble is inconclusive.** Gaia saw a double image in 21 of 49 passes, only at certain scan angles. That suggests another star very close by, which spoils the test for a dark companion.
- **Two ordinary stars are still possible.** A close pair with the same total weight could be hiding in the light.
- **The orbit is short on data.** The speeds span about 1.2 laps, and one early reading, near 111 km/s, sits well above the fit.

A spectrum that looks for a second set of lines would be the best next test. The star is behind the Sun until about spring 2027.
