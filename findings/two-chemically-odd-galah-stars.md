---
id: two-chemically-odd-galah-stars
name: "Two chemically odd stars: TIC 95086143 and TIC 391305679"
batch_count: 2
short_description: "One star is rich in neodymium and europium; the other is short of calcium and loaded with yttrium"
claim: "GALAH DR4 spectra show two chemically peculiar star candidates. TIC 95086143 has seven Nd III lines and Eu II 6645 stronger than in every ordinary star compared, with iron that isn't weak: a likely magnetic Ap star. TIC 391305679 has the lowest calcium and scandium and the highest nickel, zinc and yttrium of about 700 similar stars: a likely metallic-line (Am) star."
claim_type: "new candidate classification"
kind: "chemically peculiar star"
uat: ["Chemically peculiar stars", "Ap stars", "Am stars", "Stellar abundances"]
hunt: "atypical-chemical-abundances"
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-28"
status: candidate
viewer: figure
images:
  figure: findings/assets/two-chemically-odd-galah-stars/figure.png
  figure_caption: "Top: lines of TIC 95086143 over 25 ordinary stars. Bottom: TIC 391305679 against about 700 similar stars."
coords: {"ra_deg": 250.53084, "dec_deg": -33.84351}
identifiers: ["TIC 95086143", "Gaia DR3 6021184574330536832", "TIC 391305679", "Gaia DR3 6736950529300275968", "TYC 7407-48-1"]
summary_rows:
  - label: TIC 95086143
    value: "neodymium and europium"
    dim: "G 13.1, about 7,500 K"
  - label: TIC 391305679
    value: "low calcium, high yttrium"
    dim: "G 10.3, about 6,600 K"
  - label: Spin and pulses
    value: "none found in either"
    dim: "three TESS sectors each"
reproduce:
  command: null
  files:
    - path: findings/code/two-chemically-odd-galah-stars/tic_95086143_lines.csv
      label: Every line measured in TIC 95086143, with the ordinary stars
    - path: findings/code/two-chemically-odd-galah-stars/tic_391305679_abundances.csv
      label: Abundances of TIC 391305679 against similar stars
  data_inputs: "GALAH DR4 spectra 230503003501233 and 210921001601326 and the main star table; TESS sectors 39, 66, 93 and 13, 92, 94; Gaia DR3 and DR4"
credit:
  observed_by: "GALAH; NASA TESS; ESA Gaia"
  measured_by: "Claude (Anthropic AI agent), directed by Naelis"
  found_by: "Claude (Anthropic AI agent), directed by Naelis"
data:
  survey: "GALAH, TESS, Gaia"
  release: "GALAH DR4; public TESS data; Gaia DR3 and DR4"
  usage_rules: "public"
known_check:
  date: "2026-12-28"
  sources:
    - "Renson and Manfroid (Ap and Am stars) and Skiff (spectral types), through VizieR"
    - "SIMBAD (TIC 95086143 only)"
    - "Skydex posts on GALAH peculiar and barium stars, and the star lists behind them"
    - "DataCite and GitHub, by name"
    - "arXiv papers on barium-rich stars in GALAH"
  result: "Neither star was found listed as peculiar. TIC 95086143 appears without comment in a data table behind the GALAH post linked below. SIMBAD was down when we checked TIC 391305679. We did not open the full tables of the GALAH barium-star papers."
reported_to: "not yet"
---

## Plain-language summary
We found two stars whose light shows an unusual mix of elements. One is rich in rare metals such as neodymium and europium; the other is short of calcium but loaded with yttrium.

## Introduction
In some warm, calm stars, elements slowly sink or float up, so the surface no longer shows what the star is made of. Others have already found many such stars in the GALAH survey, including [twelve rich in rare earths](https://skydex.org/galah-dr4-twelve-extreme-ree-ap-candidates).

## Methods
We measured lines in TIC 95086143 and in ordinary stars from the same survey: 25 for red and blue lines, 8 for green ones. For TIC 391305679 we compared GALAH's own abundances with about 700 stars of similar temperature, gravity and iron. We also searched TESS data for spin and pulses.

## Results
| | TIC 95086143 | TIC 391305679 |
|---|---|---|
| Stronger than in all comparison stars | neodymium, europium | nickel, zinc, yttrium, neodymium |
| Weaker | barium (one line below all) | calcium, scandium (below all) |
| Iron | not weak | near the Sun's |
| Likely type | magnetic Ap star | metallic-line (Am) star |

In TIC 95086143 the europium line at 6645 Å measures 117 mÅ, against 22 mÅ in a typical ordinary star. About 2% of GALAH's warm stars with good data share the calcium, scandium and nickel pattern of TIC 391305679; of those, only one has more yttrium.

Neither star shows a spin period or pulse that repeats between TESS sectors.

## Discussion
Both are candidates, each from GALAH spectra alone, and we haven't measured a magnetic field. TIC 95086143 is no close relative of Przybylski's Star: in the two stretches of spectrum we compared, it matches that star no better than ordinary stars do. TIC 391305679 is cool for its type, and Gaia DR4 gives it a rough, poorly constrained orbit of about six years. We found both during a technosignature search.

A sharper spectrum would settle both types, and one in polarized light could show whether TIC 95086143 is magnetic.
