---
parent: tyc-3549-277-1-mass-mismatch
id: one-bad-spectrum-explains-the-mismatch
title: "One bad Gaia spectrum can explain the mass mismatch of TYC 3549-277-1"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "We measured the speeds again from the 29 Gaia spectra. One of them is 20 km/s away from a spectrum taken 1.8 hours earlier. Without it the speed swing is 3.87 +- 0.87 km/s, and a dark companion of about 0.25 suns needs 3.21. The two masses then agree."
reproduce:
  command: cd findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/run.sh
      label: "Runs every test"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/quad.py
      label: "Helper"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/getsp.py
      label: "Helper: Gaia spectra"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/both.py
      label: "Helper: joint fit of positions and speeds"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/spec.py
      label: "Helper: reads the spectra, speed of each visit"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/swing.py
      label: "Helper: orbit shape from the sky"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/swing2.py
      label: "Speed swing from all spectra at once"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/all_visits.txt
      label: "Its output, all visits"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/no_bad_visit.txt
      label: "Its output, without the bad visit"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/no_pair.txt
      label: "Its output, without both visits of that day"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/badvisit.py
      label: "What one bad visit does"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/bad.txt
      label: "Its output"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/theirs.py
      label: "The shift method of the entry, tested"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/theirs.txt
      label: "Its output"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/light.py
      label: "Mass and light for each swing"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/light.txt
      label: "Its output"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/pts_all.csv
      label: "Points of the plot, all visits"
    - path: findings/followups/tyc-3549-277-1-mass-mismatch/code/one-bad-spectrum-explains-the-mismatch/pts_no.csv
      label: "Points of the plot, without the bad visit"
  data_inputs: "Gaia DR4 epoch spectra, epoch speeds, epoch astrometry and orbit tables"
plot:
  mode: scatter
  x_label: "Size of the speed swing (km/s)"
  y_label: "Chi2 above the best fit"
  series:
    - label: "All 29 spectra"
      color: "#CC6633"
      style: line
      points:
        - [0.0, 39.0]
        - [1.5, 19.8]
        - [3.0, 7.1]
        - [4.5, 0.5]
        - [6.0, 0.0]
        - [7.5, 5.9]
        - [9.0, 18.4]
    - label: "Without the bad spectrum"
      color: "#2855A7"
      style: line
      points:
        - [0.0, 19.3]
        - [1.5, 6.8]
        - [3.0, 0.4]
        - [4.5, 0.0]
        - [6.0, 5.3]
        - [7.5, 16.8]
        - [9.0, 34.6]
evidence:
  - label: "Swing expected for a dark companion"
    value: "3.21 km/s"
  - label: "Swing in the Gaia speed orbit"
    value: "5.43 +- 0.38 km/s"
  - label: "All 29 spectra"
    value: "5.34 +- 0.84 km/s"
  - label: "Without the bad spectrum"
    value: "3.87 +- 0.87 km/s; redrawn visits scatter by 1.3"
  - label: "Planted 3.21 with one bad visit"
    value: "Found 6.73"
  - label: "Planted 3.21 and 5.43, no bad visit"
    value: "Found 3.25 and 5.48"
  - label: "Companion"
    value: "About 0.25 suns, dark or very faint"
---

The entry says that two ways of weighing the companion of this pulsing star disagree. The wobble on the sky gives 0.25 suns if the companion is dark. The speed swing gives about 0.45 suns. We measured the speeds again from Gaia's 29 spectra.

## Findings

**One bad spectrum can explain the mismatch.** Without it, the two ways agree.

| Speed swing | km/s |
| --- | ---: |
| Expected from the sky orbit, dark companion | 3.21 |
| Gaia's speed orbit, used by the entry | 5.43 ± 0.38 |
| Our fit, all 29 spectra | 5.34 ± 0.84 |
| Our fit, without the bad spectrum | 3.87 ± 0.87 |

- **The bad spectrum.** Visit 26 of 29 shows a speed of 23.6 ± 4.8 km/s. Another visit 1.8 hours earlier shows 3.0 ± 3.2. An orbit of 920 days cannot change the speed that fast.
- **Its effect.** We planted a dark companion with a swing of 3.21 km/s and one visit that is wrong by the same amount. The fit then gave 6.73 instead of 3.21.
- **Without it, the dark companion fits.** It is only 0.4 worse in chi2 than the best swing.
- **The error of 0.38 is too small.** When we redraw the visits, the swing scatters by 1.9 km/s with the bad spectrum and by 1.3 without it.

**So the simplest reading is a dark or very faint companion of about 0.25 suns.** That can be a small red dwarf or a light white dwarf. A heavier companion is not ruled out: a swing of 5.43 is still allowed at about 2 sigma.

**The mass in Gaia's table is not a second vote.** The table gives 0.41 to 0.49 suns, but it assumes that the companion gives 11.5% of the light. We get nearly the same numbers, 0.45 suns and 10.4% of the light, by putting the swing of 5.43 against the sky orbit. So the table seems to repeat the same mismatch. A normal star of 0.45 suns is far too faint for 10% of the light.

**The entry's check of the spectra could not see this.** It says that the spectra agree to 1.16 km/s, apart from one. We ran its code and got the same 1.16. But the real speeds scatter by 5 km/s. When we planted known speeds, its method gave back only 0.65 of them, with a sign flip and a large scatter.

## How we did it

- We took the shape of the orbit from the 68 raw Gaia passes. Only the size of the speed swing was free.
- We fitted one smooth spectrum to the pixels of all visits at once, each visit moved by its own speed. We did not resample the pixels.

## Controls

- **Planted swings.** Swings of 3.21 and 5.43 came back as 3.25 and 5.48, with a scatter of 0.7.
- **Shuffled dates.** With the dates mixed, the swing is 0.2 on average with a scatter of 1.7.
- **Each visit left out.** Only the bad visit changes the answer much. Without it the swing is 3.87. Without any other single visit it is 4.72 to 6.21.
- **Both visits of that day left out.** The swing is 3.93 ± 0.91.
- **Gaia's own speed table.** We used the speeds that Gaia lists for each visit. With all visits the swing is 4.95 ± 0.94. Without the bad visit it is 4.38 ± 0.95.

## Limits

- We do not know why the spectrum is bad. We also do not know if Gaia used it for its speed orbit. Our fit with all visits gives nearly Gaia's number, which suggests that it did.
- The lines are very broad, about 86 km/s. The pulsations can change their shape. Even and odd visits give 2.0 and 5.8 km/s, so the true error is nearer to 1.3 than to 0.87.
- A first version of our fit moved the pixels and gave wrong answers for planted swings. We replaced it.
- Kepler has no light curve of this star, and GALEX has no ultraviolet data at this position. We did not repeat the pulse timing. The entry's value, 0.61 ± 0.35 of the larger orbit, fits our result: 3.21 is 0.59 of 5.43.

## Next steps

- Two good spectra from the ground, at the fastest and the slowest point of the orbit, would settle the swing. The difference should be about 6 km/s for a dark companion and 11 km/s for the larger swing.
- Other Gaia speed orbits of stars with broad lines should be checked for single bad visits.
