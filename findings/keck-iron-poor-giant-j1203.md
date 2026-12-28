---
id: keck-iron-poor-giant-j1203
name: J1203+1734
batch_count: 4
short_description: "A giant star 90,000 light years away: 1/27,000 of the Sun's iron, yet 40 times more magnesium than usual for it"
claim: "Public Keck/HIRES spectra taken by Adam Burgasser's team show that J120333.93+173401.7 (Gaia DR3 3925962298841977600, G = 17.5) is a red giant about 28 kpc away with [Fe/H] = -4.4 +/- 0.15, [C/Fe] about +2.3 and [Mg/Fe] = +1.6 (one-dimensional equilibrium models), and no strontium ([Sr/H] < -5.2) or barium ([Ba/H] < -4.7). The pattern matches the debris of a massive first star that kept most of its iron. Three more stars of the same programme are J1716+5700 ([Fe/H] = -4.1, moving at -485 km/s along our line of sight), J0743+6934 (-3.9) and J1502+5844 (-3.8, an orange dwarf). Their team chose and observed all four before us; we found no published results."
claim_type: first reported measurement, from public spectra that another team took
kind: ultra-metal-poor-star
uat:
- Population II stars
- Chemically peculiar stars
- Milky Way stellar halo
- Stellar abundances
moving: false
hunt: atypical-chemical-abundances
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: '2026-12-25'
viewer: data-plot
images:
  figure: findings/assets/keck-iron-poor-giant-j1203/four-stars.webp
  figure_caption: "Top: the Keck spectra drawn as light, in windows around five elements. Each dark bar is light taken out by that element. In J1203+1734 the magnesium and carbon bars are strong and iron is almost gone. The displaced sodium bars of J0743+6934 and J1502+5844 are gas between the stars. The Sun is a model. Bottom: the element pattern of J1203+1734 against the debris of the exploding first stars that fit it best."
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 180.89136
  dec_deg: 17.567147
  epoch_mjd: null
identifiers:
- Gaia DR3 3925962298841977600
- J1716+5700 = Gaia DR3 1432834251389329792 = DESI TARGETID 39633349744002951
- J0743+6934 = Gaia DR3 1098130473669689472
- J1502+5844 = Gaia DR3 1614192166040496512 = DESI TARGETID 2305843021238772505
summary_rows:
- label: iron
  value: "[Fe/H] = -4.4"
  dim: "+/- 0.15; 1/27,000 of the Sun"
- label: carbon
  value: "[C/H] = -2.15"
  dim: "+/- 0.2; 180 times more than iron calls for"
- label: magnesium
  value: "[Mg/H] = -2.8"
  dim: "+/- 0.15; 40 times more than iron calls for"
- label: strontium
  value: "[Sr/H] < -5.2"
  dim: "3 sigma"
- label: distance
  value: "90,000 light years"
  dim: "about 80,000 to 110,000, from its brightness"
- label: also measured
  value: "3 stars"
  dim: "J1716+5700, J0743+6934, J1502+5844"
viewer_data:
  # graph drawn from findings/code/keck-iron-poor-giant-j1203/lines_j1203.csv
  plot:
    mode: "scatter"
    x_label: "Velocity from line centre (km/s)"
    y_label: "Relative flux"
    series:
    - label: "Iron 5269.54 Å"
      color: "#1d4ed8"
      style: "line"
      points: [[-57.8, 0.887], [-55.3, 1.033], [-52.8, 0.966], [-50.3, 1.074], [-47.8, 1.037], [-45.4, 1.01], [-42.9, 1.017], [-40.4, 0.938], [-35.5, 1.054], [-33.0, 0.954], [-30.5, 1.139], [-25.6, 0.958], [-23.1, 0.949], [-20.6, 1.073], [-18.2, 1.039], [-15.7, 1.008], [-13.2, 0.952], [-10.7, 0.918], [-8.3, 0.955], [-5.8, 0.918], [-3.3, 0.965], [-0.9, 0.646], [1.6, 0.743], [4.1, 0.849], [6.6, 1.008], [9.0, 0.935], [11.5, 1.036], [14.0, 1.027], [16.4, 0.99], [18.9, 1.013], [21.4, 1.023], [23.8, 1.017], [26.3, 1.029], [28.8, 1.012], [31.2, 0.998], [33.7, 0.942], [36.2, 1.072], [38.6, 0.999], [41.1, 1.013], [43.6, 1.023], [46.0, 0.942], [48.5, 0.91], [51.0, 0.94], [55.9, 0.97], [58.3, 1.044]]
    - label: "Magnesium 5183.60 Å"
      color: "#c83232"
      style: "line"
      points: [[-59.1, 1.021], [-56.6, 1.011], [-54.1, 0.988], [-51.5, 1.014], [-49.0, 1.01], [-46.4, 1.052], [-43.9, 1.014], [-41.4, 0.948], [-38.8, 1.057], [-36.3, 0.999], [-33.8, 1.032], [-28.7, 1.013], [-26.1, 1.045], [-23.6, 0.958], [-18.5, 0.981], [-16.0, 1.009], [-13.5, 0.902], [-10.9, 0.868], [-8.4, 0.908], [-3.3, 0.48], [-0.8, 0.355], [1.7, 0.295], [4.3, 0.489], [6.8, 0.699], [11.9, 0.927], [14.4, 1.006], [16.9, 1.006], [19.5, 0.978], [22.0, 1.072], [29.6, 0.99], [32.1, 1.015], [34.6, 1.003], [37.2, 1.018], [39.7, 0.97], [42.2, 0.983], [44.8, 1.0], [47.3, 1.123], [49.8, 0.985], [52.3, 0.994], [54.9, 1.015]]
reproduce:
  command: python3 findings/code/keck-iron-poor-giant-j1203/measure.py
  files:
  - path: findings/code/keck-iron-poor-giant-j1203/README.md
    label: Exposures, models, columns and acknowledgements
  - path: findings/code/keck-iron-poor-giant-j1203/measure.py
    label: Repeats the line fits in seconds (numpy only)
  - path: findings/code/keck-iron-poor-giant-j1203/lines_j1203.csv
    label: Keck spectrum of J1203+1734 around every measured line
  - path: findings/code/keck-iron-poor-giant-j1203/lines_other_stars.csv
    label: The same for the other three stars
  - path: findings/code/keck-iron-poor-giant-j1203/profiles_j1203.csv
    label: Model line shapes for J1203+1734
  - path: findings/code/keck-iron-poor-giant-j1203/profiles_other_stars.csv
    label: Model line shapes for the other three stars
  - path: findings/code/keck-iron-poor-giant-j1203/model_profiles.jl
    label: How the models were computed
  repo: null
  data_inputs: "Keck Observatory Archive, HIRES programmes U277 and U278, https://koa.ipac.caltech.edu"
credit:
  observed_by: "Keck/HIRES: Adam Burgasser and team (programmes U277 and U278), who chose and observed all four stars first"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Selected as metal-poor by the Keck team; element pattern measured by Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: Keck/HIRES, Gaia
  release: Keck Observatory Archive
  usage_rules: "Public data. The KOA, Keck and Gaia acknowledgements are in the README."
known_check:
  date: '2026-12-25'
  sources:
  - Published lists of metal-poor stars on VizieR that answered, among them Li+ 2018, Aoki+ 2013 and 2022, Li+ 2022, Christlieb+ 2008, Venn+ 2020, Aguado+ 2019 and Arentsen+ 2023
  - List of the most iron-poor stars in Limberg+ 2026 (arXiv:2609.13373)
  - arXiv and web searches by name, position, Gaia number and for the Keck programme
  - All Skydex entries
  result: "No published abundances found for the four stars. Adam Burgasser's team selected them and observed them with Keck on 2 November 2024 and on 2, 3 and 19 May 2025 (programme title: Chemical Compositions of Ultra Metal-Poor Stars from DESI). The team may publish its own results. SIMBAD was offline and several VizieR lists did not answer, so the check is not complete."
reported_to: not yet
---

## Plain-language summary

J1203+1734 is a giant star in the far outskirts of the Milky Way with only 1/27,000 of the Sun's iron, but far more magnesium and carbon than that would suggest. That lopsided mix is what you expect if one of the first stars exploded weakly, threw out its lighter layers and swallowed most of its iron.

## Introduction

The first stars are gone, but the oldest stars still carry the elements they threw out, so an unusual mix of elements is a record of a single early explosion. Adam Burgasser's team has been taking sharp Keck spectra of iron-poor stars found by DESI, and those from November 2024 and May 2025 are now public. We had already used four of them for [DESI J1502+3505](https://skydex.org/desi-j1502-hydrogen-only-star-candidate); here are four more.

## Methods

We reduced 13 exposures (7.7 hours) from the Keck archive with PypeIt and fitted the shapes of all lines of each element at once with Korg model spectra. The temperature comes from the Gaia colour, and for J1203+1734 also from its hydrogen lines. For J1203+1734 a second analysis with separate code, spectrum normalisation and models was run separately; the values below are the mean of the two, and the errors include their difference. The same method gave published values within 0.3 for two known stars, G64-12 and J0815+4729, observed with the same instrument.

## Results

| | J1203+1734 | J1716+5700 | J0743+6934 | J1502+5844 |
|---|---:|---:|---:|---:|
| Temperature (K) | 5,100 | 6,570 | 6,470 | 4,700 |
| Speed along our line of sight (km/s) | +139.0 | -484.6 | +108.9 | -70 |
| [Fe/H] | **-4.4** | -4.1 | -3.9 | -3.8 |
| [C/H] | -2.15 | | | |
| [Na/H] | -2.85 | < -3.7 | -3.9 | |
| [Mg/H] | -2.8 | -3.7 | -3.6 | -3.5 |
| [Al/H] | -4.3 | | | |
| [Si/H] | -3.2 | | -3.8 | |
| [Ca/H] | -4.1 | -3.4 | -3.2 | |
| [Sr/H] | < -5.2 | -3.6 | -4.3 | |

Errors are 0.15 to 0.3 for J1203+1734, 0.1 to 0.2 for the two hot stars and 0.2 for J1502+5844.

- **J1203+1734.** Compared with iron, magnesium is 40 times and carbon 180 times as plentiful as in the Sun, while calcium is close to normal and strontium and barium are missing. A few stars with the same signature are known, such as CS 29498-043 and HE 1012-1540, with somewhat more iron. We compared it with about 100,000 predicted explosions of first stars. After approximate corrections for realistic models the best ones fit well: stars of roughly 14 to 65 Suns that exploded with 2 to 3 times the usual energy and let only a few percent of the iron core escape.
- **J1716+5700** rushes towards us at 485 km/s because it circles the Milky Way backwards, against the Sun's own motion. It is still bound to the galaxy. It has three times as much strontium for its iron as the Sun, uncommon at such low iron.
- **J0743+6934** has ordinary old-star proportions and falls almost through the centre of the Milky Way.
- **J1502+5844** is an orange dwarf only 3,000 light years away. Cool dwarfs this poor in iron are rarely found because they are faint.

## Discussion

All values in the table use one-dimensional models in equilibrium, the usual scale for such stars. Realistic models would raise the iron of J1203+1734 to about -4.1 and lower its carbon and sodium, so the comparison with explosions rests on corrections made for other, similar stars. The mass of the first star is therefore only loosely fixed. The distance assumes a normal old giant; Gaia's parallax is too small to measure. Models computed for this star, and a spectrum that shows oxygen, would settle which explosion made it.
