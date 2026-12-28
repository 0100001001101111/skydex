---
parent: gaia-dr4-4044526172423743488
id: speeds-rule-out-the-63-day-orbit
title: "The Gaia speeds of TYC 7401-2235-1 rule out the 63-day orbit with a dark companion of 3.4 suns"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "On the 62.9-day orbit with a dark companion the speed of the star must swing by about 130 km/s. Nine of ten Gaia speeds are constant within their errors. None of 500 planted orbits looks like this. The 181-day orbit with a normal star is still possible."
reproduce:
  command: cd findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/rv.py
      label: "Gaia speed of each visit"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/orbit.py
      label: "Helper: Gaia passes and orbits"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/jf.py
      label: "Helper: reads the data"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/hot.py
      label: "Sky orbits and the speeds they need"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/hot.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/joint.py
      label: "Best compromise between sky and speeds"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/joint.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/calib.py
      label: "Planted orbits at the real times"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/calib.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/ctl.py
      label: "Other hot stars"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/ctl.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/obs.csv
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-4044526172423743488/code/speeds-rule-out-the-63-day-orbit/mod.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, visit speeds, source and orbit tables"
plot:
  mode: scatter
  x_label: "Phase of the 62.9-day orbit"
  y_label: "Speed (km/s)"
  series:
    - label: "Needed on the 62.9-day orbit"
      color: "#54a0ff"
      style: line
      points:
        - [0.0, -107.6]
        - [0.025, -115.3]
        - [0.05, -114.3]
        - [0.075, -106.9]
        - [0.1, -96.4]
        - [0.125, -85.0]
        - [0.15, -73.8]
        - [0.175, -63.5]
        - [0.2, -54.1]
        - [0.225, -45.6]
        - [0.25, -38.1]
        - [0.275, -31.3]
        - [0.3, -25.3]
        - [0.325, -19.8]
        - [0.35, -14.9]
        - [0.375, -10.5]
        - [0.4, -6.5]
        - [0.425, -2.9]
        - [0.45, 0.3]
        - [0.475, 3.2]
        - [0.5, 5.8]
        - [0.525, 8.0]
        - [0.55, 9.9]
        - [0.575, 11.5]
        - [0.6, 12.7]
        - [0.625, 13.5]
        - [0.65, 13.9]
        - [0.675, 13.9]
        - [0.7, 13.3]
        - [0.725, 12.0]
        - [0.75, 10.0]
        - [0.775, 6.9]
        - [0.8, 2.6]
        - [0.825, -3.3]
        - [0.85, -11.2]
        - [0.875, -21.7]
        - [0.9, -35.3]
        - [0.925, -52.3]
        - [0.95, -72.0]
        - [0.975, -91.9]
        - [1.0, -107.6]
    - label: "Gaia speeds"
      color: "#e84393"
      style: points
      points:
        - [0.271, -42.3]
        - [0.421, -19.8]
        - [0.865, -25.3]
        - [0.381, -63.1]
        - [0.168, -29.1]
        - [0.949, -48.9]
        - [0.519, -21.3]
        - [0.321, -21.5]
        - [0.296, -39.2]
evidence:
  - label: "Speed needed on the 62.9-day orbit"
    value: "64 (57 to 115) km/s, for any mass of the star"
  - label: "Nine of ten speeds"
    value: "Constant: chi2 10.2 for 8 degrees of freedom"
  - label: "Constant speed against the 62.9-day orbit"
    value: "Better by 10.2"
  - label: "Planted 62.9-day orbits"
    value: "0 of 500 look like the real data"
  - label: "Planted constant speeds"
    value: "70% look like the real data"
  - label: "181-day orbit"
    value: "Still possible: 17% of planted orbits look like the real data"
---

The entry gives two possible orbits for this hot star. On the 62.9-day orbit, which Gaia published, the companion is dark and has 3.4 suns. On a 181-day orbit it can be a normal star of 0.8 suns. The entry says that the ten Gaia speeds "do not support" the 62.9-day orbit but "do not exclude it either". We made a sharper test. **The speeds do exclude the 62.9-day orbit with a dark companion.**

## Findings

**The sky orbit fixes the speed.** Gaia sees how large the path of the light is, and it knows the distance. If the companion is dark, the light is the star. Then the size of the path, the period and the tilt give the speed of the star directly. We do not need to know any mass.

| | 62.9-day orbit |
|---|---|
| Speed of the star needed (half of the swing) | 64 km/s (57 to 115) |
| Full swing | about 130 km/s |

**The star does not do this.** Nine of the ten Gaia speeds are constant within their errors of about 11 km/s (chi2 of 10.2 for 8 degrees of freedom). The tenth, at -192 km/s, does not fit any of the orbits, and is probably a bad measurement.

**The comparison uses the real dates.** We took all 62.9-day orbits that the sky data allow, and looked for the one that fits the speeds best. We allowed bad speeds in the test. A constant speed is still better by 10.2. Then we planted speeds with the same dates and errors:

| Planted data | Share that looks like the real data |
|---|---|
| Star on the 62.9-day orbit | 0 of 500 |
| Star with constant speed | 70% |

**A lighter star does not help.** The entry says that a stripped star of 0.3 suns would lower the companion to about 2.2 suns. But the speed is the same for any mass of the star, so this case is ruled out too. A companion that shines makes it worse: then the star moves more than the light.

**The 181-day orbit is still possible.** It needs a speed of about 15 km/s if it is round. In the same test 17% of planted 181-day orbits look like the real data. But we did not confirm this orbit. A star with no orbit at all fits the speeds as well.

**What is the 62.9-day signal then?** The entry already says that Gaia repeats its scanning pattern every 63.0 days, and that false orbits gather there. Our result supports this explanation, but does not prove it.

## How we did it

- We fitted 47 Gaia passes with our own code. We find the same orbit: 62.93 days, eccentricity 0.39, size 0.291 mas.
- We used the parallax with the correction that Gaia DR4 gives for this star (0.053 mas).
- The direction of the speed on a sky orbit is open, so we tried both signs.
- In the test each speed has a 5% chance to be a bad one. The planted data also have bad speeds.

## Controls

- **Larger errors.** Hot stars have few lines, so their Gaia speeds can be worse than they look. With 10 or 20 km/s of extra error in every speed, 0% and 0.8% of the planted orbits look like the real data.
- **Do Gaia speeds show such orbits in hot stars?** We took 18 known binaries with the same colour and brightness and swings like this one. We picked ten speeds of each at random, many times, and removed the worst one. They look as calm as this star in only 0.4% of the cases.
- **A weaker test.** If we ignore the dates and only ask how calm the speeds are, 1 to 3% of planted orbits are as calm as the real star. So most of the strength comes from the dates.

## Limits

- The 18 control stars were found by their speeds, so they are easy cases. We also looked for hot stars with orbits from the sky alone, but only three had enough speeds and a needed speed above 25 km/s. Two of them have small expected swings or large errors, and they do not test much.
- If the light is a mix of two hot stars, the speed can be a mean of both and look calm. Then the companion is not dark.
- The sky data alone still prefer 62.9 days over 181 days (chi2 of 28 against 39 for orbits that are not round).

## Next steps

- Change the entry: the dark companion of 3.4 suns is ruled out by the Gaia speeds.
- Three or four spectra with errors of 2 km/s, spread over three months, would test the 181-day orbit.
- Other Gaia orbits close to 63 days can be tested in the same way, because the test needs no masses.
