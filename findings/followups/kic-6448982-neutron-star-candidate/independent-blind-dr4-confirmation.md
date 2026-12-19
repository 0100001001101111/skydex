---
parent: kic-6448982-neutron-star-candidate
id: independent-blind-dr4-confirmation
title: Independent Blind Gaia DR4 AL+RV Confirmation & Synthetic Scan-Law Stress Test
kind: follow-up
author: River Baig (@AlchemistChaos)
date: 2026-12-19
summary: Independent blind Gaia DR4 AL+RV MCMC fits across two codebases recover P~2500 d, M2=1.96-2.23 Msun (spectroscopic M1) with l95<=4.2% and 0% red-noise/scan-alias mimicry, confirming Mathur (2026).
repo: https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.0.0
evidence:
  - label: Independent blind orbit
    value: "P = 2500 d, edge-on, M2 = 1.96-2.23 Msun (non-seismic M1), l95 <= 4.2%"
  - label: Synthetic null & impostor stress test
    value: "0% scan-alias / red-noise mimicry; 6.7% inner-triple mimicry; APOGEE [C/N] = -0.38"
  - label: Archive & priority credit
    value: "Independent blind recovery archived at doi:10.5281/zenodo.25403308; full discovery credit to Varun Mathur (2026-12-13)"
---

## Findings
- During an independent multi-survey search of unmassed Gaia DR4 `OrbitalPeriodConstrained` orbits (2026-12-18/19), two separate blind MCMC pipelines independently recovered `Gaia DR4 2077614911039516928` (`KIC 6448982`) as our cleanest physical dark-companion outlier (`l95 <= 4.2%` under ZP-corrected astrometry, `APOGEE [C/N] = -0.38`) before our novelty audit identified Varun Mathur's prior 2026-12-13 Zenodo (`doi:10.5281/zenodo.25157482` / `25165491`) and Skydex disclosure.
- Using spectroscopic host masses prior to adopting APOKASC-3's asteroseismic `1.294 +/- 0.053 Msun`, our independent joint fits yield `M2 = 1.96-2.23 Msun`, fully consistent with Mathur's tighter asteroseismic `1.74 +/- 0.09 Msun` when rescaled along the mass function.
- Candidate-specific synthetic injection-recovery testing on the exact Gaia DR4 scan cadence finds `0%` scan-angle alias or red-noise false-positive mimicry and `6.7%` inner-triple mimicry, strengthening the case for spectroscopic follow-up through the 2028.5 RV maximum.
