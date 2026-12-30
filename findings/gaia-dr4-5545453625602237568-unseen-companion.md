---
id: gaia-dr4-5545453625602237568-unseen-companion
name: "Gaia DR4 5545453625602237568"
batch_count: null
short_description: "An F star swung every 3.47 days by something unseen, probably a heavy white dwarf or neutron star"
claim: "Gaia DR4 5545453625602237568 (TIC 151713393, G = 13.2) follows a circular 3.4717 day orbit in Gaia DR4 speeds with a mass function of about 0.375 solar masses, and TESS shows tidal stretching and a beaming-like signal in phase with it; the unseen companion weighs at least about 1.36 solar masses for a 1.23 solar mass star, which suggests a massive white dwarf or a neutron star."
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
  figure: findings/assets/gaia-dr4-5545453625602237568-unseen-companion/figure.webp
  figure_caption: "Left: 49 Gaia DR4 speeds folded on the orbit. Right: TESS brightness from six sectors folded on the same orbit, with slow trends removed. Two laps are shown."
coords:
  ra_deg: 119.0647
  dec_deg: -35.4076
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5545453625602237568"
  - "TIC 151713393"
summary_rows:
  - label: "Companion"
    value: "at least about 1.36 solar masses"
    dim: "95% range of this minimum: 1.25 to 1.47, for a 1.23 solar mass star"
  - label: "Period"
    value: "3.4717 d"
    dim: "circular orbit"
  - label: "Speed swing"
    value: "101 +- 2 km/s each way"
    dim: "49 Gaia speeds"
  - label: "Mass function"
    value: "about 0.375 solar masses"
    dim: ""
  - label: "Tidal signal"
    value: "1.2 parts per thousand"
    dim: "TESS, same phase in all six sectors"
  - label: "Beaming-like signal"
    value: "0.8 +- 0.1 parts per thousand"
    dim: "brighter when approaching"
  - label: "Visible star"
    value: "F star, G = 13.2, about 650 pc away"
    dim: "mass 1.23 and radius 1.31 from Gaia DR3"
reproduce:
  command: null
  files:
    - path: findings/code/gaia-dr4-5545453625602237568-unseen-companion/gaia_speeds.csv
      label: "The 49 Gaia speeds used"
  repo: null
  data_inputs: "Gaia DR4 epoch radial velocities and epoch RVS spectra; TESS QLP light curves, sectors 7, 8, 34, 35, 61 and 88"
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Gaia"
  release: "Gaia DR4"
  usage_rules: "Public data from MAST and the ESA Gaia archive"
known_check:
  date: "2026-12-30"
  sources:
    - "Gaia DR3 and DR4 two-body orbits, Gaia DR4 eclipsing binaries and Gaia DR4 compact companions: not listed"
    - "Mathur 2026 list of Gaia DR4 unseen companions (doi:10.5281/zenodo.25344574): not listed"
    - "SIMBAD (US mirror): no object within 30 arcsec"
    - "AAVSO VSX, ExoFOP, DataCite and a web search by identifier"
    - "Skydex findings and attached data tables"
  result: "No source checked lists this orbit or names the star as a compact-object candidate. The OpenAlex paper search did not answer."
reported_to: "not yet"
---

## Plain-language summary
This star is swung around every 3.47 days by something that cannot be seen. The hidden object weighs at least about 1.36 Suns. A normal star that heavy should be bright enough to notice, so it is probably a dead star: a very heavy white dwarf or a neutron star.

## Introduction
Gaia DR4 released single speed readings for many stars. This star shows a clear short orbit in those readings, but Gaia did not publish one for it.

## Methods
I fitted the 49 speeds with a circular orbit, adding 3 km/s to the errors in quadrature. I then took the raw TESS light curves from six sectors, removed slow trends, and fitted brightness changes at the orbital period and at half of it. I also searched the Gaia spectra for a second star and the TESS light for the fast rhythm of a hidden close pair.

## Results
- **The orbit is clear.** The fit gives chi-squared 46 for 49 speeds, with a swing of 101 km/s each way.
- **The star is stretched by its partner.** TESS shows 1.2 parts per thousand at half the period. That is about what a 1.36 solar mass partner should cause if the orbit is seen nearly edge-on.
- **The star brightens when it approaches.** The signal is 0.8 +- 0.1 parts per thousand, close to the roughly 1.0 to 1.15 expected if only the visible star shines.
- **No bright second star was found** in the Gaia spectra, and no eclipses are seen in the TESS light.

## Discussion
The type of the hidden object is not known. These limits matter:
- **White dwarf or neutron star.** The weight allows both, and nothing here separates them.
- **A hidden pair of small stars is unlikely, not excluded.** It would have to fit inside a 3.47 day orbit. TESS shows no fast rhythm above about 0.3 parts per thousand.
- **The spectra leave a small unexplained signal** after the visible star is removed. It does not match a sensible second star.
- **The weight depends on the visible star.** If that star is only 1.0 solar mass, the companion is at least about 1.23.

Sharper spectra would test for faint second lines and give a better weight for the visible star. The star is well placed in the night sky in early 2027.
