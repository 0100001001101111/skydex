---
parent: hd-215532-inner-pair
id: masses-tilts-and-spots-of-the-three-stars
title: "The three stars of HD 215532 have about 1.27, 1.15 and 1.11 solar masses, and spots cause the brightness changes"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "All 60 Gaia spectra and the Gaia positions give masses of about 1.27, 1.15 and 1.11 Suns. The two orbits have the same tilt within the errors, so they may be aligned. TESS shows spots that turn with the close pair, and no eclipses."
reproduce:
  command: cd findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/joint.py
      label: "Reads the spectra; three-star model"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/run1.py
      label: "Joint fit of both orbits"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/start.txt
      label: "Start values"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/gaia_common.txt
      label: "Fit: Gaia, one common line pattern"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/gaia_free.txt
      label: "Fit: Gaia, three free patterns"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/both_common.txt
      label: "Fit: with HARPS, one common pattern"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/both_free.txt
      label: "Fit: with HARPS, three free patterns"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/red.py
      label: "Reads Gaia passes"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/sky.py
      label: "Sky orbit, masses and tilts"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/sky_common.txt
      label: "Its output, common pattern"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/sky_free.txt
      label: "Its output, free patterns"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/ctl.py
      label: "Controls"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/ctl.txt
      label: "Its output"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/tess.py
      label: "TESS light curves"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/tess.txt
      label: "Its output"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/fold.py
      label: "TESS light on the orbital clock"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/fold.txt
      label: "Its output"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/plot.py
      label: "Makes the plot tables"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/p_1.csv
      label: "Plot: sector 1"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/p_95.csv
      label: "Plot: sector 95"
    - path: findings/followups/hd-215532-inner-pair/code/masses-tilts-and-spots-of-the-three-stars/p_103.csv
      label: "Plot: sector 103"
  data_inputs: "Gaia DR4 single spectra and positions; HARPS iron peaks from the entry (ESO programme 109.2317.001); TESS sectors 1, 28, 68, 95, 103 and 105"
plot:
  mode: scatter
  x_label: "Phase of the 9.856-day orbit"
  y_label: "Brightness change (parts per thousand)"
  series:
    - label: "Sector 1 (2018)"
      color: "#2563EB"
      style: line
      points:
        - [0.02, -2.99]
        - [0.06, -2.73]
        - [0.1, -1.91]
        - [0.14, -0.51]
        - [0.18, 0.54]
        - [0.22, 1.23]
        - [0.26, 1.63]
        - [0.3, 1.34]
        - [0.34, 0.76]
        - [0.38, 0.17]
        - [0.42, -0.24]
        - [0.46, -0.54]
        - [0.5, -0.37]
        - [0.54, -0.05]
        - [0.58, 0.13]
        - [0.62, 0.69]
        - [0.66, 1.33]
        - [0.7, 1.85]
        - [0.74, 1.97]
        - [0.78, 1.09]
        - [0.82, 0.48]
        - [0.86, -0.12]
        - [0.9, -0.96]
        - [0.94, -1.79]
        - [0.98, -2.76]
    - label: "Sector 95"
      color: "#C2410C"
      style: line
      points:
        - [0.02, -0.57]
        - [0.06, -1.43]
        - [0.1, -0.75]
        - [0.14, -3.76]
        - [0.18, -0.87]
        - [0.22, -1.6]
        - [0.26, -0.29]
        - [0.3, 1.39]
        - [0.34, 3.46]
        - [0.38, 5.29]
        - [0.42, 6.67]
        - [0.46, 6.92]
        - [0.5, 7.8]
        - [0.54, 6.88]
        - [0.58, 5.51]
        - [0.62, 3.7]
        - [0.66, 3.17]
        - [0.7, 1.87]
        - [0.74, 0.66]
        - [0.78, -1.09]
        - [0.82, -0.73]
        - [0.86, -0.73]
        - [0.9, -0.44]
        - [0.94, -0.11]
        - [0.98, -0.08]
    - label: "Sector 103"
      color: "#6B7280"
      style: line
      points:
        - [0.02, 0.37]
        - [0.06, 1.87]
        - [0.1, 3.35]
        - [0.14, 4.72]
        - [0.18, 4.85]
        - [0.22, 4.54]
        - [0.26, 4.17]
        - [0.3, 3.23]
        - [0.34, 2.43]
        - [0.38, 1.6]
        - [0.42, 0.63]
        - [0.46, 0.28]
        - [0.5, 0.28]
        - [0.54, -0.01]
        - [0.58, -0.32]
        - [0.62, -1.18]
        - [0.66, -2.21]
        - [0.7, -3.61]
        - [0.74, -5.07]
        - [0.78, -5.52]
        - [0.82, -5.23]
        - [0.86, -5.3]
        - [0.9, -4.5]
        - [0.94, -3.05]
        - [0.98, -1.29]
evidence:
  - label: "Masses"
    value: "A 1.27 ± 0.10, B 1.15 ± 0.05, C 1.11 ± 0.05 Suns"
  - label: "Inner orbit"
    value: "9.8559 ± 0.0001 days; swings 61.9 and 63.8 km/s"
  - label: "Outer orbit"
    value: "921 ± 2 days; swings 21.3 and 11.9 km/s"
  - label: "Tilts"
    value: "outer 106.8 ± 1.3 degrees; inner 106 ± 3 (or 74)"
  - label: "Stretched stars as the cause"
    value: "no: the wave at half the period changes sign between sectors"
  - label: "Eclipses"
    value: "none: +39 and +122 ppm where dips would be"
  - label: "Three stars needed"
    value: "leaving out any one adds at least 12,172 to a chi-squared of 35,316"
---

## Findings

**All three stars are confirmed, and now they have masses: about 1.27, 1.15 and 1.11 Suns. The two orbits may lie in the same plane: their tilts agree within 2 degrees. The TESS brightness changes come from spots that turn in step with the close pair, not from the shape of the stars and not from eclipses.**

The entry found the three sets of lines and the 9.856-day orbit. It did not give masses or tilts, and it made no claim about the brightness changes. We used public data to fill these gaps.

**1. The orbits.** We fitted all 60 Gaia spectra together with our own code. The line patterns are free, and both orbits are fitted at once.

| | Entry | Our fit |
|---|---|---|
| Inner period (days) | 9.85564 ± 0.00016 | 9.8559 ± 0.0001 |
| Outer period from the spectra (days) | 913 ± 9 | 921 ± 2 |
| Speed swing of A (km/s) | | 21.3 ± 0.2 |
| Speed swing of the centre of B and C (km/s) | | 11.9 ± 0.4 |
| Speed swing of B and C in the close pair (km/s) | | 61.9 ± 0.2 and 63.8 ± 0.2 |

The outer period now agrees with the 922.6 ± 7.6 days that Gaia finds from the positions alone.

**2. The masses.** The spectra give the period, shape and phase of the outer orbit. We put these into the 115 Gaia position passes and fitted only the size and tilt. Chi-squared falls from 1,470 to 93. With the distance and the speeds, this gives real masses.

| | Value |
|---|---|
| Mass of A | 1.27 ± 0.10 Suns |
| Mass of B | 1.15 ± 0.05 Suns |
| Mass of C | 1.11 ± 0.05 Suns |
| All three | 3.53 ± 0.19 Suns |
| Tilt of the outer orbit | 106.8 ± 1.3 degrees |
| Tilt of the inner orbit | 74 ± 3 or 106 ± 3 degrees |
| Distance between B and C | 25.4 ± 0.4 Sun radii |
| Share of the light from A | about 39.5% ± 1% |

**3. The two orbits may be aligned.** Speeds alone cannot tell 74 from 106 degrees. With 106, both orbits have the same tilt within the errors. This is not a proof. The direction of the inner orbit on the sky is unknown, and two random orbits would agree this well in tilt about one time in eight.

**4. The brightness changes are spots.** Earlier surveys saw changes near 4.9 and 9.6 days, and the entry left the cause open. If tides stretched the stars, the light would peak twice per orbit, always when B and C move fastest. We measured the part of the light that does this in six TESS sectors.

| Sector | Wave once per orbit (ppm) | Wave twice per orbit (ppm) | Part in step with stretched stars (ppm) |
|---|---|---|---|
| 1 | 900 | 1,553 | −1,548 |
| 28 | 1,619 | 985 | −847 |
| 68 | 1,854 | 807 | −699 |
| 95 | 4,233 | 1,896 | +1,823 |
| 103 | 4,461 | 1,607 | +62 |
| 105 | 3,346 | 953 | +259 |

For stretched stars, the last column would always be positive and the same. Instead it changes sign. The pattern changes from sector to sector but keeps a period close to that of the orbit. Spots on B or C do this, if that star turns once per orbit.

**5. No eclipses.** At both times when B and C line up, the folded light shows no dip (+39 and +122 ppm, scatter 55 ppm). That fits a tilt of 74 degrees at a distance of 25 Sun radii.

## Controls

- **Are three stars needed?** With our orbits, leaving out one star raises chi-squared from 35,316 by 87,937 (A), 37,056 (B) or 12,172 (C).
- **HARPS forecast.** Our fit to the Gaia spectra alone, with one common shift between the instruments, predicts the 24 HARPS peaks of 24 August 2022 within 1.1 km/s (three free patterns) or 1.7 km/s (one common pattern). The entry's forecast used only 35 early spectra, and star C was about 3 km/s off. That difference is gone with all 60.
- **Planted spectra.** We built 27 false data sets from our orbits and the real noise. The fit finds the planted values to within 0.2 km/s. The scatter is about twice the formal errors, so we doubled those.
- **Two kinds of fit.** One common line pattern or three free ones give 12.2 and 11.7 km/s for the centre of B and C. This is the largest uncertainty, and it is included in the masses.
- **Halves of the data.** Odd, even, early and late spectra give inner periods between 9.85584 and 9.85621 days.

## Tests that did not work

- Our first joint fit with HARPS had stars B and C exchanged at the start and ran to a wrong solution. We corrected the start and removed the second HARPS night, where the lines of B and C blend.
- The start values came from the entry's orbit. We did not search all other inner periods again.

## Limits

- The masses depend on the speed swings to the third power. An error of 1 km/s in the outer swings changes the total mass by about 9%.
- We cannot say which star carries the spots.
- The stars are a little too bright and too red for young stars of these masses. The total is 0.3 mag brighter than expected and the colour 0.15 to 0.25 mag redder. This suggests that at least one has started to age. We did not fit star models.
- We did not test whether the neighbour 56 arcseconds away belongs to the system.

## Next steps

- **A few sharp spectra** at different times of the 921-day orbit would settle the swing of the close pair's centre, and so the masses.
- **Interferometry.** A is about 20 milliarcseconds from the pair on average. That is wide enough for large telescope arrays. B and C are less than 1 milliarcsecond apart, but their direction on the sky would show whether the orbits are really aligned.
