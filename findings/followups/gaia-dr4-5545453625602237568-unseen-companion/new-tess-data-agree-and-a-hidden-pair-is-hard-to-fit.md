---
parent: gaia-dr4-5545453625602237568-unseen-companion
id: new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit
title: "The orbit and the tidal signal hold up in new TESS data, and a hidden pair of stars is hard to fit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Our own fit gives the same orbit, and three newer TESS sectors show the same tidal stretch. Total light does not rule out a hidden pair of small stars. But such a pair should cause a fast rhythm of 0.7 to 15 parts per thousand, and nothing above 0.3 is seen."
reproduce:
  command: cd findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/rv.py
      label: "Own orbit from the Gaia speeds"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/rv.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/orbit.csv
      label: "The orbit"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/tess.py
      label: "Own TESS light curves, nine sectors"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/tess.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/wrong.py
      label: "Same fit at wrong periods"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/wrong.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/plant.py
      label: "Planted signals and fast rhythms"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/plant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/model.py
      label: "Total light, companion mass, hidden pair"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/model.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/p_old.csv
      label: "Plot: old sectors"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/p_new.csv
      label: "Plot: new sectors"
    - path: findings/followups/gaia-dr4-5545453625602237568-unseen-companion/code/new-tess-data-agree-and-a-hidden-pair-is-hard-to-fit/p_fit.csv
      label: "Plot: fit"
  data_inputs: "Gaia DR4 single-pass speeds; TESS full-frame images, sectors 7, 8, 34, 35, 61, 88, 109, 110, 111; Gaia, 2MASS and AllWISE brightness; main-sequence table of E. Mamajek"
plot:
  mode: scatter
  x_label: "Orbit phase (0 = star moving away fastest)"
  y_label: "Brightness change (parts per thousand)"
  series:
    - label: "Six sectors used in the entry"
      color: "#2563EB"
      style: points
      points:
        - [0.025, 0.582]
        - [0.075, 0.511]
        - [0.125, -0.418]
        - [0.175, -1.235]
        - [0.225, -1.784]
        - [0.275, -1.279]
        - [0.325, -0.264]
        - [0.375, 0.704]
        - [0.425, 1.195]
        - [0.475, 1.881]
        - [0.525, 1.832]
        - [0.575, 1.368]
        - [0.625, 0.764]
        - [0.675, -0.635]
        - [0.725, -1.194]
        - [0.775, -1.793]
        - [0.825, -1.141]
        - [0.875, -0.356]
        - [0.925, 0.277]
        - [0.975, 0.674]
    - label: "Three new sectors"
      color: "#C2410C"
      style: points
      points:
        - [0.025, 0.54]
        - [0.075, 0.265]
        - [0.125, -0.186]
        - [0.175, -0.891]
        - [0.225, -1.431]
        - [0.275, -0.831]
        - [0.325, -0.766]
        - [0.375, 0.774]
        - [0.425, 1.976]
        - [0.475, 2.465]
        - [0.525, 2.673]
        - [0.575, 1.5]
        - [0.625, 0.089]
        - [0.675, -0.935]
        - [0.725, -1.161]
        - [0.775, -1.116]
        - [0.825, -1.089]
        - [0.875, -0.487]
        - [0.925, 0.37]
        - [0.975, 0.528]
    - label: "Fit to all"
      color: "#6B7280"
      style: line
      points:
        - [0.0, 0.633]
        - [0.02, 0.595]
        - [0.04, 0.488]
        - [0.06, 0.319]
        - [0.08, 0.101]
        - [0.1, -0.151]
        - [0.12, -0.418]
        - [0.14, -0.682]
        - [0.16, -0.922]
        - [0.18, -1.12]
        - [0.2, -1.26]
        - [0.22, -1.33]
        - [0.24, -1.321]
        - [0.26, -1.23]
        - [0.28, -1.056]
        - [0.3, -0.808]
        - [0.32, -0.495]
        - [0.34, -0.134]
        - [0.36, 0.257]
        - [0.38, 0.657]
        - [0.4, 1.044]
        - [0.42, 1.394]
        - [0.44, 1.69]
        - [0.46, 1.912]
        - [0.48, 2.047]
        - [0.5, 2.087]
        - [0.52, 2.03]
        - [0.54, 1.876]
        - [0.56, 1.636]
        - [0.58, 1.322]
        - [0.6, 0.952]
        - [0.62, 0.548]
        - [0.64, 0.131]
        - [0.66, -0.274]
        - [0.68, -0.646]
        - [0.7, -0.965]
        - [0.72, -1.214]
        - [0.74, -1.383]
        - [0.76, -1.464]
        - [0.78, -1.458]
        - [0.8, -1.369]
        - [0.82, -1.207]
        - [0.84, -0.987]
        - [0.86, -0.726]
        - [0.88, -0.445]
        - [0.9, -0.163]
        - [0.92, 0.098]
        - [0.94, 0.322]
        - [0.96, 0.492]
        - [0.98, 0.598]
        - [1.0, 0.633]
evidence:
  - label: "Orbit from Gaia speeds"
    value: "3.47175 ± 0.00006 days, 101.4 ± 1.6 km/s"
  - label: "Tidal stretch, nine sectors"
    value: "1.36 ± 0.10 parts per thousand; 1.42 in the three new ones"
  - label: "Highest of 50 wrong periods"
    value: "0.32 parts per thousand"
  - label: "Beaming-like signal"
    value: "0.72 ± 0.14 parts per thousand, at the right phase"
  - label: "Companion, from speeds and stretch"
    value: "1.44 solar masses (68%: 1.33 to 1.69)"
  - label: "One normal star of 1.2 or 1.36 Suns as companion"
    value: "excluded by the total light"
  - label: "Fast rhythm of a hidden pair"
    value: "below 0.3 parts per thousand"
---

## Findings

**The main results of the entry hold up. The orbit is the same in our own fit, and the tidal signal is there in three newer TESS sectors. A hidden pair of small stars, the main ordinary explanation, is hard to fit, but we cannot fully exclude it.**

**1. The orbit.** We searched all periods from 0.2 to 200 days in 50 single Gaia DR4 speeds.

| | Entry | Our fit |
|---|---|---|
| Period (days) | 3.4717 | 3.47175 ± 0.00006 |
| Speed swing (km/s) | 101 ± 2 | 101.4 ± 1.6 |
| Mass function (solar masses) | 0.375 | 0.375 ± 0.018 |

The next best period is far worse (chi-squared 2,506 against 49). The orbit is round: an oval shape does not improve the fit.

**2. The tidal signal is confirmed with new data.** We made our own light curves from the TESS images. Sectors 109, 110 and 111 were not used in the entry.

| Signal (parts per thousand) | Entry | Our nine sectors | New sectors only |
|---|---|---|---|
| Stretched star, twice per orbit | 1.2 | 1.36 ± 0.10 | 1.42 |
| Beaming-like, once per orbit | 0.8 ± 0.1 | 0.72 ± 0.14 | 0.74 |

Both are at the phase that the Gaia speeds predict. About 1.26 is expected for the stretch, for stars of 1.23 and 1.36 solar masses seen edge-on.

**3. The mass of the companion.** The speeds alone allow any tilt, and so any mass above about 1.3 Suns. The stretch adds a limit from above.

| Used | Companion (solar masses) | 68% range | 95% range |
|---|---|---|---|
| Speeds only | 1.66 | 1.37 to 3.35 | 1.26 to 10.8 |
| Speeds and stretch | 1.44 | 1.33 to 1.69 | 1.25 to 2.15 |

This is close to the upper mass limit of white dwarfs. The chance of being above 1.44 Suns is 50%, so the data do not choose between a white dwarf and a neutron star. A black hole is very unlikely.

**4. Could it be normal stars?**

- **One star: no.** A normal star of 1.2 or 1.36 Suns would change the total light too much (chi-squared worse by 56 and 651).
- **A close pair, by total light: possible.** We expected the infrared light to exclude this, but it does not. Two stars of 0.6 to 0.7 Suns fit the eight brightness values from blue to 4.6 microns about as well as no companion at all (chi-squared 5.7 to 8.8, against 5.9).
- **A close pair, by its rhythm: hard to fit.** Inside a 3.47-day orbit, a pair is only stable with a period below about 0.7 days. Two stars that close stretch each other, which gives a rhythm twice per pair orbit.

| Period of the pair | Expected rhythm, seen edge-on (parts per thousand) | Tilt needed to hide it |
|---|---|---|
| 0.15 d | 15 | below 8 degrees |
| 0.25 d | 5.4 | below 14 degrees |
| 0.35 d | 2.8 | below 19 degrees |
| 0.50 d | 1.4 | below 28 degrees |
| 0.69 d | 0.7 | below 40 degrees |

The strongest fast cycle in TESS has 0.27 parts per thousand, which is noise level. The 3.47-day orbit itself is seen at about 73 degrees (above 51 with 95% confidence). So a hidden pair would have to be almost face-on while its outer orbit is far from it. Such strongly tilted systems are usually not steady over a long time.

## Controls

- **Wrong periods.** At 50 wrong periods, the twice-per-orbit signal reaches at most 0.32, against 1.36 measured.
- **The beaming signal is less sure.** At wrong periods below 4.1 days the once-per-orbit signal stays under 0.5. At longer periods it can be larger than the measured 0.72, because our removal of slow trends no longer works well there. It is seen with the right sign in eight of nine sectors.
- **Planted signals.** Signals of 1.0 and 1.3 came back unchanged. Planted fast rhythms of 0.4 were found in 30 of 30 cases.

## Limits

- The mass from the stretch depends strongly on the radius of the star (1.31 ± 0.06 Suns assumed). Our own fit of the total light gives 1.36.
- Gaia DR3 gives a very low metal content for the star (-1.3), but such values are often wrong. If it is true, the star may be lighter. At 0.9 Suns, the companion would be at least 1.17.
- We take 8% as the share of a hidden pair in the TESS light. Neighbours of magnitude 16 and fainter add a few percent of other light.
- The limit of 0.7 days for a stable pair comes from a standard formula for round orbits in one plane.
- We did not search the Gaia spectra again for a second star.

## Next steps

- A few good spectra in one week. They would show faint lines of a pair and give the metal content and mass of the star.
- Ultraviolet images. A hot white dwarf would add light there.
