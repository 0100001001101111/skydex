---
id: galah-twelve-silicon-rich-giants
name: Twelve old stars stuffed with silicon
batch_count: 12
short_description: They hold two to three times the silicon of their twins, the mark of a rare class nobody can explain
claim: 'Twelve metal-poor GALAH giants have 1.9 to 3.1 times the silicon of their closest twins, with extra aluminium and heavy elements: candidates for the rare phosphorus-rich class. Phosphorus itself was not measured.'
claim_type: new discovery
kind: chemically-peculiar-star
uat:
- Chemically peculiar giant stars
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
coords:
  ra_deg: 240.45
  dec_deg: -16.63305
summary_rows:
- label: stars searched
  value: 617,081
- label: silicon
  value: 1.9 to 3.1 times normal
- label: VLT check of one
  value: silicon lines 2.6 times stronger
  dim: aluminium 5 times; 0 of 33 giants match
- label: blind recovery
  value: 4 of 8 known members
- label: still missing
  value: phosphorus itself
identifiers:
- 2MASS J16014799-1637590
- Gaia DR3 6250313181132530688
reproduce:
  files:
  - path: findings/code/galah-twelve-silicon-rich-giants/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/galah-twelve-silicon-rich-giants/catalog.csv
    label: Full table
  - path: findings/code/galah-twelve-silicon-rich-giants/uves_line_strengths.csv
    label: Uves line strengths
credit:
  observed_by: GALAH survey
  measured_by: GALAH DR4 abundances and spectra; own line measurements
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: GALAH
  release: Data Release 4
  usage_rules: Public data. Credit the GALAH survey.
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
    made_from: {"file": "findings/code/galah-twelve-silicon-rich-giants/uves_line_strengths.csv", "x": "iron_mA", "y": ["silicon_mA"], "by": "star"}
    mode: "scatter"
    x_label: "Strength of iron lines (milliangstrom)"
    y_label: "Strength of silicon lines (milliangstrom)"
    series:
      - label: "Other halo giants"
        style: points
        points:
          [[76.2, 22.5], [51.6, 18.3], [50, 9.3], [51.4, 15.1], [84.6, 33.4], [6, -0.1], [40.6, 7.7], [52.2, 15.5],
           [59.9, 15.6], [81.6, 35.3], [55.6, 13], [43.9, 10], [52.5, 22.8], [49.5, 17.3], [47, 6.3], [21.1, 2.5],
           [55.5, 22.5], [59.3, 19], [50.1, 22], [64.1, 21.8], [67.8, 38.1], [33.8, 9.9], [80.4, 43.8], [83.9, 41.9],
           [57.5, 22.2], [55.5, 14.9], [57.8, 17.1], [64.8, 28.8], [30.3, 7.8], [120.2, 65.8], [26.1, 3.6], [30.6, 4.9],
           [45.9, 17.1]]
      - label: "2MASS J23333921-0718061 (two nights)"
        style: points
        points:
          [[69.4, 69.4], [69.7, 69]]
---

## Plain-language summary
Twelve old giant stars carry far more silicon, aluminium and heavy metals than otherwise identical stars. The same pattern marks a rare class of phosphorus-rich stars whose origin nobody can explain.

## Introduction
The class was defined by Masseron et al. (arXiv:2008.01633) and Brauner et al. (arXiv:2303.12590), mostly from one infrared survey. An optical route would widen the search.

## Methods
I compared 617,081 GALAH stars with their closest twins in temperature, gravity and metallicity, then checked four silicon lines in the spectra of each candidate against seven twins. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
The silicon excess is 1.9 to 3.1 times. All ten giants with the largest excess also have extra aluminium and heavy elements, against 0.2% of ordinary giants. The search recovered four published phosphorus-rich stars blindly, out of eight that GALAH observed. Archival VLT/UVES spectra of 2MASS J23333921-0718061 confirm its excess: silicon lines 2.6 times and aluminium lines 5 times stronger than expected from 33 similar halo giants.

## Discussion
Phosphorus has no usable line in the GALAH range, so membership is inferred. SIMBAD already labels seven of the twelve as chemically peculiar, and six are in the list of Escorza et al. (arXiv:2604.15197), who attribute their heavy elements to mass transfer. The abundances assume local thermodynamic equilibrium. Infrared spectra of three of them would test the link.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
