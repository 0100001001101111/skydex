---
id: tic-337134552-eclipsing-red-dwarfs
name: "TIC 337134552"
batch_count: null
short_description: "Two red dwarfs 160 light-years away that eclipse each other every 23.6 hours, with a third star beside them"
claim: "TIC 337134552 (Gaia DR4 72113570347479424), a red dwarf at 49 pc, is an eclipsing binary with a period of 0.983124 d and eclipses 14.0% and 10.3% deep in TESS. Gaia DR4 already lists the orbit from speeds; the eclipses are the new part."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - M dwarf stars
  - Multiple stars
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-30"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/tic-337134552-eclipsing-red-dwarfs/figure.webp
  figure_caption: "Left and middle: the two eclipses in 2-minute TESS data from sector 42, with binned values joined up. Right: Gaia DR4 speeds of the brighter star, placed using only the eclipse timing."
coords:
  ra_deg: 34.06707
  dec_deg: 10.21801
  epoch_mjd: null
identifiers:
  - "TIC 337134552"
  - "G 4-8"
  - "Gaia DR4 72113570347479424"
  - "2MASS J02161627+1013110"
summary_rows:
  - label: "Orbital period"
    value: "0.983124 d"
    dim: "about 23.6 hours, from TESS sectors 42, 43, 70 and 71"
  - label: "Deeper eclipse"
    value: "BJD(TDB) 2457000.9519 + N x 0.983124"
    dim: "fitted time of mid-eclipse"
  - label: "Eclipse depths"
    value: "14.0% and 10.3%"
    dim: "TESS band, 2-minute data, corrected for neighbours' light by the TESS pipeline"
  - label: "Eclipse length"
    value: "about 1.0 hour"
    dim: "start to end"
  - label: "Speed swing"
    value: "56 km/s each way"
    dim: "this fit to 22 Gaia speeds; Gaia DR4 gives 55.8 +- 3.5"
  - label: "Second star"
    value: "about 0.2 solar masses"
    dim: "if the brighter one is 0.42 to 0.52"
  - label: "Distance"
    value: "49 pc"
    dim: "Gaia DR4 parallax 20.41 +- 0.01 mas"
  - label: "Third star"
    value: "3.2 arcsec away"
    dim: "WDS 02163+1013 (SKF 481), already known"
reproduce:
  command: null
  files:
    - path: findings/code/tic-337134552-eclipsing-red-dwarfs/tess_folded.csv
      label: "2-minute TESS readings within 2 hours of an eclipse, with orbital phase"
    - path: findings/code/tic-337134552-eclipsing-red-dwarfs/gaia_speeds.csv
      label: "Gaia speeds with phase set by the eclipses"
  repo: null
  data_inputs: "TESS sectors 42, 43, 70 and 71; Gaia DR4 epoch radial velocities"
credit:
  observed_by: "NASA TESS mission; ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal (eclipses); the orbit was first published by Gaia DR4"
data:
  survey: "TESS, Gaia"
  release: "TESS sectors 42, 43, 70, 71; Gaia DR4"
  usage_rules: "Public data from MAST and the ESA Gaia archive"
known_check:
  date: "2026-12-30"
  sources:
    - "AAVSO VSX, ASAS-SN variables, WDS (VizieR copies)"
    - "Gaia DR3 and DR4 eclipsing binary tables; Gaia DR4 two-body orbits"
    - "TESS Ten Thousand Catalog (Kostov+ 2025), all tables"
    - "TESS eclipsing binaries (Prsa+ 2022)"
    - "ExoFOP, DataCite, OpenAlex, Skydex"
    - "Catalog of M and M eclipsing binaries (arXiv:2508.13941) and its follow-up (arXiv:2610.22625): their candidates come from TESS sectors 1 to 26"
  result: "Gaia DR4 lists the 0.9831 d orbit from speeds alone, with no eclipses. The star is also in the unvetted table 2 of Kostov+ 2025 (possible eclipsing stars picked by software, with no period). No earlier source with the eclipses measured was found. TESS first observed this star in sector 42. SIMBAD (US mirror, checked 2026-12-31) lists the star as G 4-8, a high proper motion star with 11 papers, which have not been read yet. The third star beside it was already known (WDS 02163+1013). The WDS and Skiff spectral type entries do not mention eclipses."
reported_to: "not yet"
---

## Plain-language summary
Two small red stars circle each other in less than a day. Seen from here, each one passes in front of the other, so the light drops by about a seventh, then by about a tenth half a lap later. A third red star sits close beside them.

## Introduction
Pairs like this let astronomers measure the weights and sizes of small stars directly. Gaia DR4 had already found this pair from its changing speed. It did not say that the pair eclipses.

## Methods
I measured each eclipse in TESS data from four sectors and fitted one steady rhythm. I then took the 22 usable Gaia speeds and placed them on the eclipse clock, without letting the timing move.

## Results
- **Two different eclipses.** They are 14.0% and 10.3% deep in sector 42, half a lap apart.
- **The speeds agree with the eclipses.** With the timing left free, the speeds cross their average within about 0.0003 of a lap of the deeper eclipse. None of 20,000 random rhythms between 0.5 and 1.6 days matched the speeds as well.
- **The dips come from this star system.** In sectors 42, 43 and 70 the missing light sits on the target.
- **The second star is small.** For a brighter star of 0.42 to 0.52 solar masses, the speeds give about 0.19 to 0.21 for the second one, assuming a nearly edge-on orbit.

## Discussion
The mass of the brighter star is an estimate from its light. Gaia only gives speeds for that star, so the weights are not independent measurements. A few spectra that show both stars would fix that. TESS cannot separate the third star 3.2 arcsec away. The matching Gaia speeds are what tie the eclipses to the brighter star. The speeds scatter about twice as much as their listed errors.
