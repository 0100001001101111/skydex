---
parent: four-stripped-star-orbits-hendrik
id: disc-lines-move-and-weigh-both-stars
title: "All four orbits are confirmed, and the disc of one companion moves: both stars of TYC 6558-2721-1 can be weighed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We measured the four orbits again and found the companion in the calcium lines of three stars. In TYC 6558-2721-1 its disc moves with 15 km/s against the star. The visible star is about five times lighter than its companion, as expected for a stripped star."
reproduce:
  command: cd findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/run.sh
      label: "Runs every test"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/dl.py
      label: "Downloads the Gaia visits"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/rvs.py
      label: "Helper: reads the spectra"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/two.py
      label: "One or two moving spectra"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/two.txt
      label: "Its output"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/boot.py
      label: "Errors, single lines, artificial data"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/boot.txt
      label: "Its output"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/vis.py
      label: "Second method, visit by visit"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/vis.txt
      label: "Its output"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/orbit1.py
      label: "Orbits and phase of the brightness"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/orbit1.txt
      label: "Its output"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/waves.py
      label: "Helper: brightness waves"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/phot.py
      label: "Periods in the brightness"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/phot.txt
      label: "Its output"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/s_SS406.csv
      label: "Speeds: SS 406"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/s_LS1324.csv
      label: "Speeds: LS 1324"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/s_TYC6558.csv
      label: "Speeds: TYC 6558-2721-1"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/s_TYC9028.csv
      label: "Speeds: TYC 9028-1282-1"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/v_SS406.csv
      label: "Companion lines: SS 406"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/v_LS1324.csv
      label: "Companion lines: LS 1324"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/v_TYC6558.csv
      label: "Companion lines: TYC 6558-2721-1"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/plot.py
      label: "Plot data"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/p_star.csv
      label: "Plot: star"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/p_comp.csv
      label: "Plot: companion"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/p_l1.csv
      label: "Plot: star, orbit"
    - path: findings/followups/four-stripped-star-orbits-hendrik/code/disc-lines-move-and-weigh-both-stars/p_l2.csv
      label: "Plot: companion, orbit"
  data_inputs: "Gaia DR4 epoch spectra and epoch photometry; velocities of the entry"
plot:
  mode: scatter
  x_label: "Part of the orbit (0 = star recedes fastest)"
  y_label: "Speed (km/s)"
  series:
    - label: "TYC 6558-2721-1, visible star"
      color: "#2855A7"
      style: points
      points:
        - [0.06, 73.1]
        - [0.413, -63.2]
        - [0.964, 69.5]
        - [0.552, -71.7]
        - [0.84, 44.0]
        - [0.183, 35.0]
        - [0.214, 14.4]
        - [0.218, 21.9]
        - [0.223, 15.1]
        - [0.225, 12.1]
        - [0.228, 7.7]
        - [0.233, 6.5]
        - [0.239, -0.4]
        - [0.244, -10.6]
        - [0.249, -1.0]
        - [0.261, -4.1]
        - [0.266, -9.5]
        - [0.271, -11.9]
        - [0.365, -50.9]
        - [0.263, -23.5]
        - [0.27, -12.4]
        - [0.514, -74.5]
        - [0.519, -71.5]
        - [0.715, -17.9]
        - [0.996, 73.3]
        - [0.997, 78.0]
        - [0.18, 33.9]
        - [0.322, -28.0]
        - [0.329, -34.6]
        - [0.338, -37.9]
        - [0.343, -40.8]
        - [0.348, -38.7]
        - [0.522, -79.2]
        - [0.591, -64.1]
        - [0.767, 8.4]
        - [0.769, 7.4]
        - [0.012, 72.4]
        - [0.013, 64.5]
        - [0.853, 41.3]
        - [0.994, 79.1]
        - [0.161, 38.1]
        - [0.163, 42.3]
        - [0.167, 35.7]
        - [0.168, 34.3]
        - [0.172, 36.5]
        - [0.345, -41.7]
        - [0.35, -46.2]
        - [0.354, -52.5]
        - [0.355, -45.4]
        - [0.359, -43.8]
        - [0.341, -21.2]
        - [0.009, 78.5]
        - [0.498, -70.7]
        - [0.025, 73.8]
        - [0.029, 74.1]
        - [0.036, 68.5]
        - [0.221, 7.3]
        - [0.231, 4.6]
        - [0.885, 54.8]
        - [0.254, -5.1]
        - [0.255, -1.7]
        - [0.259, -0.3]
        - [0.338, -42.3]
        - [0.342, -37.8]
    - label: "Its companion, calcium emission"
      color: "#C2410C"
      style: points
      points:
        - [0.06, -21.2]
        - [0.413, 0.9]
        - [0.964, -13.5]
        - [0.552, 8.4]
        - [0.84, -0.3]
        - [0.183, -4.2]
        - [0.214, -11.2]
        - [0.218, -2.4]
        - [0.223, -12.8]
        - [0.225, -4.3]
        - [0.228, -5.6]
        - [0.233, 4.9]
        - [0.239, -6.7]
        - [0.244, 2.9]
        - [0.249, -4.6]
        - [0.261, -2.7]
        - [0.266, -30.5]
        - [0.271, 0.8]
        - [0.365, -1.7]
        - [0.263, 7.5]
        - [0.27, -7.8]
        - [0.514, 10.4]
        - [0.519, 13.3]
        - [0.715, -7.2]
        - [0.996, -4.8]
        - [0.997, -5.9]
        - [0.18, 5.3]
        - [0.322, 12.0]
        - [0.329, 4.2]
        - [0.338, 21.7]
        - [0.343, 13.8]
        - [0.348, 6.8]
        - [0.522, 4.4]
        - [0.591, 11.2]
        - [0.767, 9.9]
        - [0.769, 7.5]
        - [0.012, -6.4]
        - [0.013, -13.2]
        - [0.853, -3.0]
        - [0.994, -5.9]
        - [0.161, -10.6]
        - [0.163, -10.1]
        - [0.167, -3.2]
        - [0.168, -2.2]
        - [0.172, -13.9]
        - [0.345, -0.9]
        - [0.35, 16.3]
        - [0.354, 17.1]
        - [0.355, 10.5]
        - [0.359, 17.5]
        - [0.341, 16.1]
        - [0.009, -19.2]
        - [0.498, 10.6]
        - [0.025, -24.2]
        - [0.029, -23.2]
        - [0.036, -22.1]
        - [0.221, -3.2]
        - [0.231, -10.4]
        - [0.885, -26.5]
        - [0.254, 5.4]
        - [0.255, -8.9]
        - [0.259, 10.8]
        - [0.338, 18.4]
        - [0.342, 7.4]
    - label: "Orbit of the star"
      color: "#2855A7"
      style: line
      points:
        - [0.0, 74.5]
        - [0.025, 73.6]
        - [0.05, 70.9]
        - [0.075, 66.4]
        - [0.1, 60.3]
        - [0.125, 52.7]
        - [0.15, 43.8]
        - [0.175, 33.8]
        - [0.2, 23.0]
        - [0.225, 11.7]
        - [0.25, 0.0]
        - [0.275, -11.7]
        - [0.3, -23.0]
        - [0.325, -33.8]
        - [0.35, -43.8]
        - [0.375, -52.7]
        - [0.4, -60.3]
        - [0.425, -66.4]
        - [0.45, -70.9]
        - [0.475, -73.6]
        - [0.5, -74.5]
        - [0.525, -73.6]
        - [0.55, -70.9]
        - [0.575, -66.4]
        - [0.6, -60.3]
        - [0.625, -52.7]
        - [0.65, -43.8]
        - [0.675, -33.8]
        - [0.7, -23.0]
        - [0.725, -11.7]
        - [0.75, -0.0]
        - [0.775, 11.7]
        - [0.8, 23.0]
        - [0.825, 33.8]
        - [0.85, 43.8]
        - [0.875, 52.7]
        - [0.9, 60.3]
        - [0.925, 66.4]
        - [0.95, 70.9]
        - [0.975, 73.6]
        - [1.0, 74.5]
    - label: "Orbit of the companion"
      color: "#C2410C"
      style: line
      points:
        - [0.0, -15.1]
        - [0.025, -14.9]
        - [0.05, -14.4]
        - [0.075, -13.5]
        - [0.1, -12.2]
        - [0.125, -10.7]
        - [0.15, -8.9]
        - [0.175, -6.9]
        - [0.2, -4.7]
        - [0.225, -2.4]
        - [0.25, -0.0]
        - [0.275, 2.4]
        - [0.3, 4.7]
        - [0.325, 6.9]
        - [0.35, 8.9]
        - [0.375, 10.7]
        - [0.4, 12.2]
        - [0.425, 13.5]
        - [0.45, 14.4]
        - [0.475, 14.9]
        - [0.5, 15.1]
        - [0.525, 14.9]
        - [0.55, 14.4]
        - [0.575, 13.5]
        - [0.6, 12.2]
        - [0.625, 10.7]
        - [0.65, 8.9]
        - [0.675, 6.9]
        - [0.7, 4.7]
        - [0.725, 2.4]
        - [0.75, 0.0]
        - [0.775, -2.4]
        - [0.8, -4.7]
        - [0.825, -6.9]
        - [0.85, -8.9]
        - [0.875, -10.7]
        - [0.9, -12.2]
        - [0.925, -13.5]
        - [0.95, -14.4]
        - [0.975, -14.9]
        - [1.0, -15.1]
evidence:
  - label: "TYC 6558-2721-1, speed of the companion"
    value: "15.1 km/s (12.0 to 19.1); second method 14.1 (11.7 to 15.9)"
  - label: "TYC 6558-2721-1, minimum masses"
    value: "star 0.60 (0.45 to 0.83), companion 3.0 (2.8 to 3.3) solar masses"
  - label: "SS 406, speed of the companion"
    value: "14.3 km/s (9.0 to 27.5)"
  - label: "LS 1324, speed of the companion"
    value: "35.8 km/s (27 to 68), not secure"
  - label: "Orbits of the entry"
    value: "all four confirmed, 74 to 84 km/s"
---

## Findings

**All four orbits are right. In three of the stars we also see the companion: a double calcium emission line that moves the opposite way. For TYC 6558-2721-1 this is clear enough to weigh both stars. The visible star is about five times lighter than its companion.**

**1. The orbits.** We measured the speed of each star in each Gaia visit again, straight from the pixels.

| Star | Period (days) | K here (km/s) | K in the entry | Visits |
|---|---|---|---|---|
| SS 406 | 111.6 ± 0.8 | 83.5 ± 1.9 | 84.5 ± 2.5 | 20 |
| LS 1324 | 57.49 ± 0.02 | 80.7 ± 1.3 | 80 ± 3 | 20 |
| TYC 6558-2721-1 | 48.161 ± 0.008 | 74.3 ± 0.5 | 73 ± 2 | 64 |
| TYC 9028-1282-1 | 14.834 ± 0.001 | 79.6 ± 0.7 | 77 ± 2 | 69 |

We count single passes; the entry joins passes within two days. All orbits are round within the errors. For LS 1324 the entry gives 57.59 ± 0.03 days. Our value is 0.1 day shorter.

**2. The companions.** We split the spectra into two parts: one moves with the star, the other against it. The second part shows double-peaked emission in all three calcium lines of SS 406, LS 1324 and TYC 6558-2721-1. That is the mark of a spinning disc around the companion.

| Star | Speed of the companion (km/s) | Companion / star | Star, minimum mass | Companion, minimum mass |
|---|---|---|---|---|
| TYC 6558-2721-1 | 15.1 (12.0 to 19.1) | 4.9 (3.9 to 6.2) | 0.60 (0.45 to 0.83) | 3.0 (2.8 to 3.3) |
| SS 406 | 14.3 (9.0 to 27.5) | 5.8 (3.0 to 9.3) | 1.6 (0.9 to 3.9) | 9.2 (8.3 to 11.9) |
| LS 1324 | 35.8 (27 to 68) | 2.3 (1.2 to 3.0) | 2.9 (1.9 to 9.0) | 6.5 (5.6 to 10.7) |

Masses are in solar masses, for an orbit seen edge-on. If it is tilted, both are larger by the same factor: 1.5 at 60°, 2.8 at 45°. Ranges hold 68% of the redrawn data sets.

**3. TYC 6558-2721-1 fits a stripped star well.** An ordinary hot giant should have at least about 3 solar masses. For that, the orbit would have to be tilted to 36° or less, and the companion would have 15 solar masses or more. A light, stripped star is the simpler answer.

**4. Two new brightness waves.** The Gaia photometry shows that two of the stars are stretched by their companions, which the entry does not mention:

| Star | Wave at half the orbit (Gaia G) | Faintest after fastest recession |
|---|---|---|
| TYC 6558-2721-1 | 0.0209 ± 0.0009 mag | 0.248 of an orbit |
| TYC 9028-1282-1 | 0.0018 ± 0.0002 mag | 0.248 of an orbit |

A stretched star should give 0.25. This confirms both periods with other data. SS 406 has a wave of 0.024 ± 0.004 mag too, but at 0.29, and it also varies in other ways. LS 1324 has no clear wave.

**5. TYC 9028-1282-1 shows no companion lines.** A second spectrum improves the fit there by about the same amount at every speed, even in the wrong direction, so no moving companion is found. The entry says the same: its companion is not seen.

## Controls

- **Second method.** We removed the star's own lines from each visit and measured the speed of the rest, with an average made from the other visits only. TYC 6558-2721-1 gives 14.1 km/s (11.7 to 15.9), SS 406 16.0 (11.6 to 20.8), LS 1324 47.5 (22 to 64).
- **Does the template decide the answer?** Partly. The second method pulls towards the speed that we assume for the average. For TYC 6558-2721-1 we tried 0, 15 and 30 km/s and found 7, 14 and 20. Only values near 15 agree with themselves. Even with 0 the lines still move, by 7.2 ± 2 km/s.
- **Single lines.** The three calcium lines of TYC 6558-2721-1 give 16, 13 and 12 km/s. The two halves of the visits give 14 and 16.
- **Artificial data.** With a companion that stands still we find 2.1 ± 1.0 km/s for TYC 6558-2721-1, 0.4 ± 1.0 for SS 406 and −0.7 ± 1.5 for LS 1324. With the measured speed put in, we get it back within 2 km/s.
- **Dust between the stars.** It makes lines that stand still. We left out the known bands at 8621 and 8648 Å.
- **Without calcium** the second spectrum improves the fit by about the same amount at every speed, in all four stars. So the result rests on the calcium emission alone.

## Limits

- The emission comes from a disc, not from the companion itself. An uneven disc can shift its speed. This problem is known from LB-1. The masses assume that the disc follows the companion.
- **LS 1324 is not secure.** Its line changes a lot between visits. The two halves of the data give −9 and 54 km/s, and 2 of 40 redrawn sets give no motion.
- **SS 406** has few visits spread over the orbit: the first half of the data alone gives 75 km/s, the second 18.
- A disc can surround a normal star or a black hole. Our test weighs the companion but does not say what it is. A normal star with a disc is enough for all three.

## Next steps

Spectra in blue light would show the companion's own lines and replace the disc speed. TYC 6558-2721-1 is the best target: it is bright (G = 11.2), and its two stars move apart by up to 90 km/s.
