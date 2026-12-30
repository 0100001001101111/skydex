---
parent: gaia-dr4-four-uv-verified-detached-dark-companions
id: orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test
title: "All four orbits hold, but a hidden pair of ordinary dwarf stars would pass every darkness test"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "A separate fit confirms all four orbits and rules out a single ordinary star. But two K dwarfs of about equal mass add only 0.5 to 3% of the light and almost no ultraviolet, so the companions are not shown to be dark."
reproduce:
  command: cd findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/dl.py
      label: "Downloads the single Gaia visits"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/red.py
      label: "Helper: one position per visit"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/orbit.py
      label: "Helper: basic orbit functions"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/joint.py
      label: "Orbits from positions, speeds and both"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/joint.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/plant.py
      label: "Planted companion light"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/plant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/galex.py
      label: "Ultraviolet colours of nearby dwarfs"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/galex.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/dwnuv.csv
      label: "The matched dwarfs"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/pairs.py
      label: "Which hidden pairs pass the limits"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/pairs.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/plot.py
      label: "Plot data"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/p_meas.csv
      label: "Plot: measured"
    - path: findings/followups/gaia-dr4-four-uv-verified-detached-dark-companions/code/orbits-hold-but-hidden-pairs-of-dwarfs-pass-every-test/p_pair.csv
      label: "Plot: hidden pairs"
  data_inputs: "Gaia DR4 epoch astrometry, epoch radial velocities, orbit and source tables; GALEX (GUVcat); tables of the entry"
plot:
  mode: scatter
  x_label: "Light of the companion in G (% of the giant)"
  y_label: "Ultraviolet excess (mag)"
  series:
    - label: "Measured"
      color: "#C2410C"
      style: points
      points:
        - [1.409, -0.008]
        - [1.826, 0.009]
        - [1.416, -0.441]
        - [0.337, 0.336]
    - label: "Expected for a pair of equal dwarfs"
      color: "#2855A7"
      style: points
      points:
        - [0.775, 0.039]
        - [0.5, 0.11]
        - [2.891, 0.148]
        - [1.244, 0.069]
evidence:
  - label: "Orbits"
    value: "positions alone and speeds alone give the same orbit for all four giants"
  - label: "Companion masses"
    value: "1.59, 1.64, 1.86 and 1.67 Suns, each to about 0.2 (95%)"
  - label: "One ordinary star"
    value: "ruled out: 4 to 24 sigma too bright"
  - label: "Two equal dwarfs"
    value: "allowed for all four: light within 1.3 sigma, ultraviolet excess only 0.04 to 0.15 mag"
  - label: "Planted 2% companion light"
    value: "passes the entry selection limit in 25 of 40 trials"
---

## Findings

**The four orbits are real, and no single ordinary star can be the companion. But the tests in the entry cannot tell a neutron star from two ordinary K dwarfs that circle each other. For all four giants, such a pair passes. So "verified dark" is too strong: these are good candidates, not confirmed dark companions.**

The entry names this loophole itself, in its discussion. Here we put numbers on it.

**1. The orbits hold.** We fitted the single Gaia visits ourselves: positions alone, speeds alone, and both together. For each star the three agree.

| | Period, positions only | Period, speeds only | Companion (95% range) | Entry |
|---|---|---|---|---|
| TYC 5015-00637-1 | 1,442 ± 4 days | 1,450 ± 11 days | 1.59 (1.43 to 1.75) | 1.59 |
| TYC 3947-02558-1 | 389.9 ± 0.6 days | 390.5 ± 0.2 days | 1.64 (1.45 to 1.83) | 1.65 |
| TYC 3934-00312-1 | 2,058 ± 49 days | 1,968 ± 23 days | 1.86 (1.68 to 2.03) | 1.86 |
| TYC 2455-01033-1 | 1,212 ± 3 days | 1,224 ± 8 days | 1.67 (1.46 to 1.89) | 1.68 |

Masses are in solar masses. They use Gaia's mass for each giant, which is a model value. If the first giant had 1.1 instead of 1.46 solar masses, its companion would have 1.39.

**2. One ordinary star is ruled out.** It would give 8 to 29% of the giant's light. The orbits allow about 1 to 2%, so it is too bright by 4 to 24 sigma.

**3. Two ordinary stars are not.** Light drops steeply with mass. Two dwarfs of 0.8 solar masses weigh as much as the companion but are very faint next to a giant. We took their ultraviolet light from 472 real dwarfs within 200 parsecs that GALEX has seen.

| Pair of equal dwarfs | Light in G, expected | Light in G, measured from the orbit | Ultraviolet excess, expected | Entry |
|---|---|---|---|---|
| TYC 5015-00637-1: 0.80 + 0.80 | 0.8% | 1.4 ± 0.7% | 0.04 mag | −0.01 |
| TYC 3947-02558-1: 0.82 + 0.82 | 0.5% | 1.8 ± 1.3% | 0.11 mag | +0.01 |
| TYC 3934-00312-1: 0.93 + 0.93 | 2.9% | 1.4 ± 1.1% | 0.15 mag | −0.44 |
| TYC 2455-01033-1: 0.83 + 0.83 | 1.2% | 0.3 ± 1.6% | 0.07 mag | +0.34 |

Normal giants in the entry's own comparison table scatter by about 0.15 to 0.2 mag in this excess. An excess of 0.04 to 0.15 mag cannot be seen.

**4. What the ultraviolet does exclude.** It catches unequal pairs, because their heavier star is hot. For the first giant, a pair of 1.06 + 0.53 would give 0.70 mag; only 2% of normal giants reach that. So the test is useful, but only against pairs with one star of about 1 solar mass or more.

**5. A white dwarf with a K dwarf passes too.** For example 0.8 + 0.8 solar masses gives 0.4% of the light and an excess of 0.02 mag at the first giant.

**6. Two of the ultraviolet values say less than they seem.**

- TYC 3934-00312-1 has −0.44 mag: it is fainter in the ultraviolet than almost all normal giants. The entry notes that it lies at the edge of the GALEX image. The value is then probably too faint, and the test is not passed but missing.
- TYC 2455-01033-1 has +0.34 mag. That is what a pair of about 0.98 + 0.69 would give. About 8% of normal giants show as much, so it is no detection either.

**7. The spectra cannot decide.** The entry's calibration returns 1.0 ± 4.2% for no added light and 4.0 ± 4.1% for 3% added light. That cannot see the 0.5 to 3% that matter here.

## Controls

- **Planted light.** We rebuilt all four orbits with a companion that gives 0% or 2% of the light, with fresh noise, ten times each. The fit returned −0.3 to +0.2% and 1.9 to 2.7% on average, so it is not biased. With 2% planted, 25 of 40 trials still pass the entry's limit of 2.5%.
- **Parallax correction.** The light share depends on Gaia's own small parallax correction. Without it, all four values would drop below zero (−0.2 to −4%), which is impossible. Gaia's published values include it, and we get the same numbers with it (within 1%).
- **Ultraviolet script.** The entry's script runs and gives its quoted values.

## Limits

- The brightness of dwarfs for a given mass comes from a standard table (Pecaut and Mamajek), rounded. Real stars scatter around it by a few tenths of a magnitude.
- The share of light uses the giant's mass from Gaia, with an error of 0.14 solar masses.
- We show that hidden pairs are possible, not that they are there. We did not work out how common they are. The entry reports that 6 of 13 similar low-dust giants failed its ultraviolet test, so hidden ordinary stars are not rare in this sample.
- We did not search TESS images for eclipses of a hidden pair.

## Next steps

- Sharp spectra of high quality could show the lines of two K dwarfs at the 1% level. Near-infrared light does not help much, because the giants are red.
- TESS could be searched for small eclipses that repeat within days. In a pair of equal dwarfs with 1% of the light they would be at most about 0.5% deep.
- The best target is TYC 5015-00637-1: it is the brightest, and its light share is the best measured.
