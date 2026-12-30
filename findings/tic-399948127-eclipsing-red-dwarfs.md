---
id: tic-399948127-eclipsing-red-dwarfs
name: "TIC 399948127"
batch_count: null
short_description: "A close group of at least three red dwarfs 140 light-years away; two of them eclipse every 3.10 days"
claim: "TIC 399948127, two red dwarfs 0.47 arcsec apart at 43 pc in Gaia DR4, contains an eclipsing binary with a period of 3.10156 d and alternating eclipses 5.2% and 3.8% deep in the combined TESS light, so it has at least three stars."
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
  figure: findings/assets/tic-399948127-eclipsing-red-dwarfs/figure.webp
  figure_caption: "The two alternating eclipses in 2-minute TESS data from sectors 31, 42 and 44, with binned values joined up. The light of all the stars is combined."
coords:
  ra_deg: 51.89938
  dec_deg: 9.91194
  epoch_mjd: null
identifiers:
  - "TIC 399948127"
  - "Gaia DR4 12828418774723456"
  - "Gaia DR4 12828418774723328"
  - "Gaia DR3 12828418773816832"
  - "2MASS J03273576+0954434"
summary_rows:
  - label: "Orbital period"
    value: "3.10156 d"
    dim: "from TESS sectors 31, 42, 44, 70 and 71"
  - label: "Deeper eclipse"
    value: "BJD(TDB) 2457001.6042 + N x 3.10156"
    dim: "fitted time of mid-eclipse"
  - label: "Eclipse depths"
    value: "5.2% and 3.8%"
    dim: "combined light; the real eclipses are deeper"
  - label: "Eclipse length"
    value: "about 1.2 hours"
    dim: "start to end"
  - label: "Visible pair"
    value: "0.47 arcsec, about 20 au apart"
    dim: "G = 13.44 and 13.61, Gaia DR4"
  - label: "Distance"
    value: "about 43 pc"
    dim: "Gaia DR4 parallaxes 23.37 and 23.25 mas"
reproduce:
  command: null
  files:
    - path: findings/code/tic-399948127-eclipsing-red-dwarfs/tess_folded.csv
      label: "2-minute TESS readings within 2 hours of an eclipse, with orbital phase"
  repo: null
  data_inputs: "TESS sectors 31, 42, 44, 70 and 71; Gaia DR4"
credit:
  observed_by: "NASA TESS mission; ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal (eclipses); the 0.47 arcsec double was published by Gaia DR4"
data:
  survey: "TESS, Gaia"
  release: "TESS sectors 31, 42, 44, 70, 71; Gaia DR4"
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
  result: "The star is in the unvetted table 2 of Kostov+ 2025 (possible eclipsing stars picked by software, with no period). It was also on a TESS observing programme (G04039), whose results I could not see. No earlier source with a period or eclipses was found. TESS first observed this star in sector 31. SIMBAD (US mirror, checked 2026-12-31) lists it only as a high proper motion star; its one paper is the general Gaia Catalogue of Nearby Stars (2021)."
reported_to: "not yet"
---

## Plain-language summary
What looks like one red star is really two, very close together. One of those two is itself a pair that eclipses, dimming the light a little every day and a half. That makes at least three small red stars, about 140 light-years away.

## Introduction
Red dwarfs that eclipse each other are used to test how small stars are built. Ones this near, with another star so close by, are useful for studying how tight pairs form.

## Methods
I measured each dip in five TESS sectors and compared the odd dips with the even ones. I then looked at what Gaia DR4 says about the star.

## Results
- **The dips alternate.** They are 5.2% and 3.8% deep, and the deeper kind stays deeper in sectors 31, 42 and 44. The true period is therefore 3.10 days, not the 1.55 days between dips.
- **The rhythm is steady.** The eclipse times fit one period to within about a minute.
- **The dips come from this spot.** In four sectors the missing light is within about 4 arcsec of the measured star position. The only other Gaia source nearby in my search is far too faint to cause them.
- **At least three stars.** Gaia DR4 shows two stars of similar brightness and the same distance, 0.47 arcsec apart. They are too far apart for a 3.1 day orbit, so one of them must be the eclipsing pair.

## Discussion
I cannot tell which of the two visible stars is the eclipsing one. Each gives roughly half the light, so its real eclipses are probably close to twice as deep as listed. There are no speeds for the pair, so the weights are unknown. The depths also shift by a few tenths of a percent between sectors, which could come from starspots or from how TESS collects the light.
