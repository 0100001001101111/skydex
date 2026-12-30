---
id: euclid-j095207-684339-nearby-dwarf-galaxy
name: "Euclid J095207.7+684339"
batch_count: null
short_description: "A small blue galaxy whose public spectrum shows it is nearby, probably behind the M81 group"
claim: "The catalogued source WISEA J095207.94+684338.1 is a nearby low-luminosity dwarf galaxy candidate: a public DESI DR1 spectrum gives z = 0.001846 (553 km/s), which our own line fits confirm (H-alpha at 555 +/- 2 km/s), and Euclid shows a blue, irregular, low-surface-brightness body. If its speed traces distance it is roughly 9.5 Mpc away with M_r near -11.5; we found no earlier report that identifies it as a nearby dwarf."
claim_type: "identification of a nearby dwarf from public imaging and an existing public spectrum"
status: candidate
kind: nearby-dwarf-galaxy-candidate
uat:
  - Dwarf galaxies
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-30"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/euclid-j095207-684339-nearby-dwarf-galaxy/figure.webp
  figure_caption: "Left: Euclid VIS, Y and H in colour, 60 arcsec wide, north up. Right: the public DESI DR1 spectrum, lightly smoothed, with expected line positions at z = 0.001846 dotted."
coords:
  ra_deg: 148.0322
  dec_deg: 68.7276
  epoch_mjd: null
identifiers:
  - "WISEA J095207.94+684338.1"
  - "SDSS DR17 objID 1237663788501565771"
  - "DESI DR1 TARGETID 39633478773375989"
summary_rows:
  - label: "Speed away from us"
    value: "553 km/s (DESI), 555 +/- 2 km/s (our H-alpha fit)"
    dim: "heliocentric; M81 is at about -38 km/s"
  - label: "Distance"
    value: "about 9.5 Mpc, rough"
    dim: "from speed alone (693 km/s in the Local Group frame, H0 = 73); not a direct measurement"
  - label: "Brightness"
    value: "VIS 18.6; SDSS g 18.79, r 18.58"
    dim: "M_r near -11.5 at 9.5 Mpc, after dust correction"
  - label: "Size"
    value: "half-light radius 8.3 arcsec along the long axis"
    dim: "about 0.4 kpc at 9.5 Mpc; axis ratio 0.50; Sersic index 0.73"
  - label: "Gas lines"
    value: "H-alpha 21 sigma, H-beta 6 sigma, [O III] 5007 3.6 sigma"
    dim: "all three agree on the speed"
reproduce:
  command: null
  files:
    - path: findings/code/euclid-j095207-684339-nearby-dwarf-galaxy/line_measurements.csv
      label: "Line centres and speeds measured from the DESI spectrum"
  repo: null
  data_inputs: "Euclid DR1 VIS, Y and H mosaics; DESI DR1 spectrum; SDSS DR17 photometry"
credit:
  observed_by: "ESA Euclid; DESI; SDSS"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Euclid Wide Survey"
  release: "Euclid DR1"
  usage_rules: "Public ESA archive data; public DESI DR1 data"
known_check:
  date: "2026-12-30"
  sources:
    - "NED (listed only as an automatic infrared and optical source; NED gives no redshift)"
    - "DESI DR1 Extragalactic Dwarf Galaxy Catalog v1.0, 647,241 entries (not included, but it holds only 7 galaxies below z = 0.0025, so this says little)"
    - "Text of the M81 dwarf survey papers arXiv:0805.1250 and arXiv:1309.4130, and of arXiv:2611.16025 (Euclid DR1 dwarfs)"
    - "Text of the nearby-dwarf papers arXiv:2210.11070, 2411.15603, 2607.11659 and 2612.15057"
    - "Dwarf and low-surface-brightness galaxy catalogues in VizieR"
    - "OpenAlex full-text search on four names"
    - "Skydex findings and attached data tables"
  result: "Catalogued as a source, and its redshift is public in DESI DR1, but no report found that identifies it as a nearby dwarf. SIMBAD (US mirror, checked 2026-12-31) lists no object within 30 arcsec. HyperLeda could not be checked."
reported_to: "not yet"
---

## Plain-language summary
This faint blue smudge near the bright galaxy M81 is a real, small galaxy. Automatic surveys had already logged it, and the DESI project had already recorded its light. That light shows it moving away at only about 555 km/s, which means it is close by cosmic standards. It is probably two or three times farther than M81, not one of M81's companions.

## Introduction
Small galaxies near the Milky Way are still being picked out, because faint ones look much like distant ones in photos. A speed is the quickest way to tell them apart.

## Methods
A neural network trained on known dwarfs searched Euclid DR1 images and ranked this source highly. I removed objects already in dwarf galaxy catalogues, then looked at what was left. I fitted a smooth galaxy profile to the Euclid VIS image, and fitted single Gaussian lines to the public DESI DR1 spectrum.

## Results
| Line | Speed (km/s) | Strength |
|---|---|---|
| H-alpha | 555 +/- 2 | 21 sigma |
| H-beta | 556 +/- 10 | 6 sigma |
| [O III] 5007 | 549 +/- 14 | 3.6 sigma |

DESI's own fit gives z = 0.001846 with no warning flags. The fibre sat 0.5 arcsec from the galaxy's position. The hydrogen lines mean stars formed there recently.

## Discussion
- **M81 membership is unlikely.** M81 is only 0.46 degrees away on the sky, but the speeds differ by about 590 km/s.
- **The distance is rough.** Nearby galaxies have motions of their own, so 30% either way is easily possible. That range is 6.6 to 12.3 Mpc, or M_r from -10.7 to -12.0.
- **What was already known.** The source and its redshift were public. What this adds is the identification and the Euclid measurements.
- **What would settle it.** Hubble imaging deep enough to measure its brightest red giants would give a direct distance.
