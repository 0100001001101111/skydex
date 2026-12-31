---
parent: hd-28495-quadruple-candidate
id: gaia-spectra-rule-out-the-near-twin-in-star-b
title: "Gaia spectra rule out the near-twin companion in HD 28495 B and favour a dark one"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "34 Gaia spectra of star B show one set of lines, not two. A near-twin red dwarf is excluded at about 10 sigma. The lines swing as expected for a dark companion of about 18 to 22 Jupiter masses. The high brightness of B stays unexplained."
reproduce:
  command: cd findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/tap.py
      label: "Gaia archive query"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/spec.py
      label: "Joint fit of the single spectra of B"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/spec.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/specA.py
      label: "Same for star A"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/ctlA.py
      label: "Control on star A"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/ctlA.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/two.py
      label: "Free swings and single speeds"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/two.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/plant.py
      label: "Planted spectra (helper)"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/share.py
      label: "Every light share of the companion"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/share.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/share_flip.py
      label: "Same, orbit turned by 180 degrees"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/share_flip.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/swing.py
      label: "Size and direction of the swing"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/swing.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/jack.py
      label: "Parts of the data, companion mass"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/jack.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/height.py
      label: "Brightness against nearby red dwarfs"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/height.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/tess.py
      label: "TESS rotation periods"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/tess.txt
      label: "Its output"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/plot.py
      label: "Makes the plot tables"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/p_real.csv
      label: "Plot: real spectra"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/p_shine.csv
      label: "Plot: planted shining companion"
    - path: findings/followups/hd-28495-quadruple-candidate/code/gaia-spectra-rule-out-the-near-twin-in-star-b/p_dark.csv
      label: "Plot: planted dark companion"
  data_inputs: "Gaia DR4 single spectra, speeds and orbits; Gaia DR3 and 2MASS for nearby red dwarfs; TESS sectors 59, 73 and 86"
plot:
  mode: scatter
  x_label: "Light from the companion (%)"
  y_label: "Score for a shining companion"
  series:
    - label: "Real spectra"
      color: "#2563EB"
      style: points
      points:
        - [2.0, 11.3]
        - [5.0, 28.1]
        - [10.0, 48.1]
        - [15.0, 53.3]
        - [20.0, 49.6]
        - [25.0, 43.5]
        - [30.0, 38.3]
        - [35.0, 28.7]
        - [40.0, 12.7]
        - [45.0, 3.7]
        - [47.8, 6.1]
    - label: "Planted shining companion"
      color: "#C2410C"
      style: line
      points:
        - [2.0, 15.7]
        - [5.0, 44.3]
        - [10.0, 93.1]
        - [15.0, 138.7]
        - [20.0, 184.0]
        - [25.0, 226.4]
        - [30.0, 257.3]
        - [35.0, 269.5]
        - [40.0, 263.9]
        - [45.0, 253.9]
        - [47.8, 253.0]
    - label: "Planted dark companion"
      color: "#6B7280"
      style: line
      points:
        - [2.0, 14.0]
        - [5.0, 34.6]
        - [10.0, 58.7]
        - [15.0, 67.2]
        - [20.0, 65.7]
        - [25.0, 58.9]
        - [30.0, 48.8]
        - [35.0, 33.6]
        - [40.0, 12.1]
        - [45.0, -6.5]
        - [47.8, -10.1]
evidence:
  - label: "Near-twin (48% of the light)"
    value: "score 6; planted twins 253 ± 24, planted dark companions −10 ± 22"
  - label: "Companion with 10% of the light"
    value: "4.5 sigma away"
  - label: "Swing of the lines"
    value: "0.56 ± 0.19 km/s; 0.74 expected for a dark companion"
  - label: "Dark companion"
    value: "18 to 22 Jupiter masses; about 38 to 46 if a third star gives half of the light"
  - label: "Brightness of B"
    value: "1.03 to 1.11 mag above similar red dwarfs; two equal stars give at most 0.75"
  - label: "Control on star A"
    value: "8.9 km/s found, 9.28 from Gaia speeds"
---

## Findings

**The entry prefers a near-twin red dwarf as the companion inside HD 28495 B. Gaia's own spectra speak clearly against that. They show one set of lines, moving a little in step with the orbit, as expected for a dark companion of about 18 to 22 Jupiter masses. But this leaves the high brightness of B unexplained.**

The entry asked for new sharp spectra to decide this. Gaia DR4 already holds 34 usable single spectra of B, spread over more than three orbits. They are noisy one by one, so we fitted all of them together.

**1. The test.** Two near-twins would move in opposite directions by about 8 km/s each. One star with a dark companion would move by only 0.74 km/s. We took the period, shape and phase of the orbit from Gaia. The fit has one free line pattern, carried by one star or by two. For each light share of the second star, the sky wobble fixes how fast each star moves.

The score says how much better a shining companion fits than a dark one. We then planted both cases in the real noise, 40 times each.

| Light from the companion | Real score | Planted dark companion | Planted shining companion | Real is below the shining case by |
|---|---|---|---|---|
| 5% | 28 | 35 ± 5 | 44 ± 5 | 3.0 sigma |
| 10% | 48 | 59 ± 10 | 93 ± 10 | 4.5 sigma |
| 20% | 50 | 66 ± 17 | 184 ± 16 | 8.3 sigma |
| 35% | 29 | 34 ± 21 | 270 ± 22 | 11.1 sigma |
| 48% (near-twin) | 6 | −10 ± 22 | 253 ± 24 | 10.3 sigma |

The real spectra agree with a dark companion in every row, within 1.2 sigma. A score above zero is normal even for a dark companion, because the noise can be fitted too. That is why the planted spectra are needed.

**2. The lines move as they should for a dark companion.** The swing is 0.56 ± 0.19 km/s. The sky wobble predicts 0.74 for a dark companion. No motion is 2.9 sigma away. The sky orbit alone cannot tell which of two opposite directions is right. The spectra pick the one Gaia lists: the other is 6.8 sigma away.

**3. The brightness puzzle is real.** We compared B with nearby red dwarfs that have a good single-star fit in Gaia.

| Compared at the same | Band | B is brighter by |
|---|---|---|
| Colour BP−RP | G | 1.11 mag |
| Colour BP−RP | K | 1.08 mag |
| Colour G−K | G and K | 1.03 mag |

Two equal stars give at most 0.75 mag, so a twin alone would not have explained this either. About 1% to 2.5% of the comparison stars are as bright.

**4. What could make B bright.**

- **Youth.** Young red dwarfs are larger and brighter. B has broad lines (17.6 km/s in Gaia), a sign of fast spin. Star A turns once in about 6.9 days in three TESS sectors (59, 73 and 86), faster than old stars of its type. But the 21 comparison stars with lines broader than 12 km/s are only 0.41 mag too bright in the middle, and 1 of the 21 reaches 1.0 mag. Youth may be part of the answer.
- **Another star further out.** A third star in B, on a much wider orbit, would add light without moving lines. We cannot exclude this.

**5. Mass of the dark companion.**

| | Bright star of 0.3 Suns | Bright star of 0.4 Suns |
|---|---|---|
| All light from the bright star | 18 Jupiter masses | 22 Jupiter masses |
| Half of the light from a third star | 38 Jupiter masses | 46 Jupiter masses |

All four values are in the range of brown dwarfs.

## Controls

- **Star A.** The same code on the 60 Gaia spectra of star A finds a swing of 8.9 km/s. Gaia's own speeds give 9.28. So the method finds real motion, about 4% too small here.
- **Direction of the orbit.** We repeated the whole table with the orbit turned by 180 degrees. The near-twin is still 10.5 sigma away.
- **Parts of the data.** In each half of the spectra (first, second, even, odd) the near-twin score is −36 to −22. Planted twins give 72 to 90 there, with a scatter of 16 to 18. Leaving out any one spectrum changes the full score of 6 to between −10 and 16.
- **Total mass.** With 0.45 or 0.65 instead of 0.55 Suns, a companion with 45% of the light is still 10.0 and 10.9 sigma away.
- **Extra still light.** If a third star gives 30% or 50% of the light, an equal moving pair is still 9.3 and 7.0 sigma away (8.5 and 5.7 with the orbit turned).

## Tests that did not work

- **Speed of each single spectrum.** Our single speeds scatter by 1.9 km/s, three times their formal error. Spectra taken within hours differ by up to 4 km/s. The formal errors are too small, so every significance here comes from planted spectra.
- **Spin of B in TESS.** Star A is 40 arcseconds away and more than 25 times brighter in red light. Its light covers B in the TESS images, and we found no safe period for B.
- **Shape of the Gaia image.** The image of B is as round as that of typical single stars of its brightness. That does not exclude a close third star.

## Limits

- We used the orbit from Gaia and did not fit the positions again. The entry's own fit gives nearly the same orbit (491.7 days, against 491.0).
- We assumed that both stars have the same line pattern. This is good for near-twins and less good for a faint, cool companion. We also took the light share to be the same in the spectra and in the positions. The rows for 5% and 10% are therefore less certain.
- A companion with less than about 5% of the light cannot be told from a dark one here.
- We did not test whether A and B belong together, or the orbit of A.

## Next steps

- **A sharp image of B.** Adaptive optics on a large telescope would show a third star further out than about 0.05 arcseconds.
- **A few precise speeds of B.** A swing of 0.74 km/s over 491 days would confirm the dark companion. A larger swing would point to extra still light and a heavier companion.
- **An age for the system.** Lithium in star A would show whether youth explains part of the brightness.
