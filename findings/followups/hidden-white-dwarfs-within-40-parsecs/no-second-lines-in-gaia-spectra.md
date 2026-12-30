---
parent: hidden-white-dwarfs-within-40-parsecs
id: no-second-lines-in-gaia-spectra
title: "No red dwarf pairs in the Gaia spectra: five of the seven probable white dwarfs hold, HD 23052 stays open"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The entry could not rule out close red dwarf pairs for seven companions. We searched the single Gaia spectra for their moving lines and found none. Planted pairs show that five cases are safe at 3.5 to 5.1 sigma, HD 110743 reaches 2.9, HD 23052 only 1.7."
reproduce:
  command: cd findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/run.sh
      label: "Runs every test"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/pick.py
      label: "Stars, controls and orbits from the Gaia archive"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/tap.py
      label: "Helper: Gaia archive queries"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/dls.py
      label: "Downloads the single spectra and speeds"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/rvs.py
      label: "Helper: reads the spectra"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/pair.py
      label: "Helper: fit of a second, moving set of lines"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/scan.py
      label: "Search in all stars and controls"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/scan.txt
      label: "Its output"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/plant.py
      label: "Planted pairs, expected light, pull on the speeds"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/plant.txt
      label: "Its output"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/plant_faint.txt
      label: "Its output for a pair 35% fainter"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/single.py
      label: "One normal star instead of a pair"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/single.txt
      label: "Its output"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/table.py
      label: "Summary table and plot points"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/table.txt
      label: "Its output"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/near.csv
      label: "Colours of nearby stars in the spectra band"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/grvs.csv
      label: "Brightness of the tested stars"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/pl_dark.csv
      label: "Plot: the ten stars"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/pl_ctl.csv
      label: "Plot: controls"
    - path: findings/followups/hidden-white-dwarfs-within-40-parsecs/code/no-second-lines-in-gaia-spectra/pl_line.csv
      label: "Plot: line"
  data_inputs: "Gaia DR4 epoch spectra and speeds (RVS), orbits and photometry; tables of the entry"
plot:
  mode: scatter
  x_label: "Light expected in the spectra (%)"
  y_label: "Light seen in moving second lines (%)"
  series:
    - label: "Ten stars, if a red dwarf pair"
      color: "#C2410C"
      style: points
      points:
        - [2.48, 0.78]
        - [3.09, -0.67]
        - [3.24, 0.28]
        - [3.34, -0.48]
        - [5.06, -0.03]
        - [5.16, 0.01]
        - [5.27, -0.01]
        - [12.79, -0.02]
        - [15.69, -1.24]
        - [17.94, 2.34]
    - label: "Controls with a shining companion"
      color: "#2855A7"
      style: points
      points:
        - [6.36, 5.68]
        - [6.7, 6.57]
        - [6.99, 5.29]
        - [8.8, 9.02]
        - [8.83, 4.99]
        - [8.93, 8.75]
    - label: "Seen = expected"
      color: "#6B7280"
      style: line
      points:
        - [0.0, 0.0]
        - [18.0, 18.0]
evidence:
  - label: "Stars tested"
    value: "10 (3 firm, 7 probable), 19 to 49 spectra each"
  - label: "Probable cases that exclude a red dwarf pair"
    value: "5 of 7, at 3.5 to 5.1 sigma in the least favourable case"
  - label: "Nearly settled"
    value: "HD 110743, 2.9 sigma"
  - label: "Still open"
    value: "HD 23052, 1.7 sigma"
  - label: "One single red dwarf"
    value: "excluded for all ten, 11 sigma or more"
  - label: "Controls"
    value: "second lines found in 18 of 18 systems with shining companions"
---

## Findings

**The entry calls eight companions firm white dwarfs and seven only probable, because Gaia's spectra could hide a close pair of red dwarfs. We looked for the lines of such pairs in the single Gaia spectra. We find none. This supports a white dwarf in five of the seven probable cases. HD 110743 is nearly settled, and HD 23052 stays open.**

A hidden pair of red dwarfs would leave a second, faint set of lines in the spectrum. These lines must move against those of the star, and the orbit says exactly how. Gaia DR4 publishes every single spectrum (846 to 870 nm), 19 to 49 for each of our stars. Red dwarfs are easier to see there than in Gaia's normal band, because they are red.

We tested the ten stars of the entry with good spectra: three firm and all seven probable.

| Star | Entry | Lines of a pair: expected light (%) | Seen (%) | Least favourable case (sigma) | Same, pair 35% fainter |
|---|---|---|---|---|---|
| TYC 455-2021-1 | firm | 12.8 | 0.0 ± 0.5 | 18.8 | 12.5 |
| HD 105065 | firm | 15.7 | -1.2 ± 0.6 | 19.8 | 14.0 |
| HIP 116936 | firm | 17.9 | 2.3 ± 0.8 | 8.1 | 5.0 |
| HD 34540 | probable | 3.1 | -0.7 ± 0.3 | 5.1 | 3.8 |
| HD 217135 | probable | 3.3 | -0.5 ± 0.6 | 4.7 | 3.5 |
| HIP 6339 | probable | 5.1 | 0.0 ± 0.9 | 4.0 | 3.0 |
| HD 193216 | probable | 3.2 | 0.3 ± 0.5 | 3.9 | 2.3 |
| HD 1815 | probable | 5.3 | 0.0 ± 0.6 | 3.5 | 2.5 |
| HD 110743 | probable | 5.2 | 0.0 ± 0.7 | 2.9 | 1.9 |
| HD 23052 | probable | 2.5 | 0.8 ± 0.4 | 1.7 | 0.8 |

"Seen" is for sharp lines. The two red dwarfs also circle each other, which smears their lines. So we planted fake pairs in the real spectra, with inner speeds from 0 to 90 km/s, and measured each time how clearly they would show. The "least favourable case" is the inner speed that hides the pair best. It combines the spectra with Gaia's own measure of the light.

**1. The entry's worry was justified.** A slow hidden pair does pull Gaia's speeds. In our simulation the speeds of the seven probable stars shrink by 2 to 8%, and Gaia would then report almost no light, or even less than none. For HD 1815 it would report -1.2% instead of 2.4%. So for slow pairs, "no light" in Gaia's orbit proves little.

**2. The spectra close that gap for most stars.** Slow pairs have sharp lines, which are easy to see. For inner speeds up to 10 km/s, the spectra alone exclude a pair at 4.7 to 9.0 sigma in six of the seven probable stars, and at 3.4 in HD 23052. Fast pairs have smeared lines but hardly pull the speeds, so there Gaia's light measurement does the work. The weak spot lies between, at 30 to 60 km/s.

**3. One single red dwarf is excluded everywhere.** It would give 8% (HD 23052) to 46% of the light in the spectra. All ten stars fall short by 11 sigma or more. For HD 23052 this confirms the entry's main point about this star: its companion is not one small normal star.

## Controls

- **Companions that do shine:** we ran the same search on 18 systems where the entry's table lists companion light of 2 to 11%. The second lines show up in all 18, at 3.6 sigma or more.
- **Is the expected light right?** Six controls have one companion below 0.8 solar masses. The light seen is 0.98, 0.76, 0.98, 0.57, 1.02 and 0.89 times what we expect. This is why the last column of the table assumes a fainter pair. One control is fainter still.
- **A known white dwarf:** G 203-47 has a companion that gives 3.9% of the light in the Gaia band. The spectra show no red dwarf lines (-0.1 ± 0.5%). That is right for a white dwarf.
- **Errors:** they come from shuffling the companion's speeds among the visits, or from the noise if that is larger.
- **Planted pairs** come back with the right strength, within 0.7 percentage points.
- **Speeds:** our fits to the single speeds give Gaia's amplitudes back within 0.1 km/s where Gaia lists one. For HIP 116936 it lists none; we fitted 8.3 km/s.

## Limits

- Our simulated pull is too strong. For the six controls it predicts a mean Gaia light of 1.7%, while Gaia gives 3.5% and the true value should be about 4.5%. So the real loophole is probably smaller than we assumed, but we cannot say by how much for each star.
- If red dwarf pairs are 35% fainter than expected, only HD 34540, HD 217135 and HIP 6339 stay at 3 sigma or more among the probable cases.
- HIP 116936 (1.6 to 3.1 sigma, depending on the line pattern) and HD 23052 (2.2 to 2.6) show a weak hint of second lines. HD 105065 is negative by 2 to 4 sigma, so small errors of about 1% of the light remain in the method. For HIP 116936 it is far below what a pair needs. For HD 23052 it is a third of it.
- We used seven real nearby red dwarfs as line patterns. Companions with few heavy elements would have weaker lines.
- We excluded normal stars. We did not see the white dwarfs themselves.
- The five faint firm cases have no useful single spectra and were not tested.

## Next steps

- HD 23052 and HD 110743 need a few sharper spectra (resolution 50,000 or more) near 850 nm, taken when the star moves fastest in each direction. A pair would give about 2.5% and 5% of the light there.
- An ultraviolet spectrum below 200 nm would show the white dwarfs directly, if they are still warm.
- The same test works for any bright Gaia DR4 orbit with a dark companion.
