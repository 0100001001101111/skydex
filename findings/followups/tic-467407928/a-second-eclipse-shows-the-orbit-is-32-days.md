---
parent: tic-467407928
id: a-second-eclipse-shows-the-orbit-is-32-days
title: "A second, shallow eclipse shows that the orbit is 32.39 days, not 64.78"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "TESS shows a second eclipse of about 1.5%, 15.8 days after each main one, in 5 of 5 covered orbits. So the orbit is 32.39 days. It is strongly stretched (eccentricity about 0.55), with two similar stars. This also explains the steady speeds seen by Gaia."
reproduce:
  command: cd findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/tess.py
      label: "TESS light, search at all phases"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/tess.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/second.py
      label: "Each second eclipse, and its pixels"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/second.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/gaiac.py
      label: "Gaia light in the eclipses"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/gaiac.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/gaiadat.py
      label: "Gaia points used in the model"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/model.py
      label: "One orbit for both eclipses"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/model.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/range.py
      label: "Best fit for each size ratio"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/range.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/final.py
      label: "Position, blank times, foreign light, dates"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/final.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/near.csv
      label: "Neighbours in Gaia DR3"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/speeds.py
      label: "Gaia speeds against the orbit"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/speeds.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/velocities.csv
      label: "Speeds from the entry"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/spec.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/lines.py
      label: "Search for two sets of lines"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/lines.txt
      label: "Its output"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/p_dip.csv
      label: "Plot: TESS"
    - path: findings/followups/tic-467407928/code/a-second-eclipse-shows-the-orbit-is-32-days/p_fit.csv
      label: "Plot: model"
  data_inputs: "TESS full-frame images (MAST), Gaia DR4 epoch photometry, radial velocities and spectra (ESA)"
plot:
  mode: scatter
  x_label: "Hours from the second eclipse"
  y_label: "Light in TESS (percent)"
  series:
    - label: "TESS, five eclipses averaged"
      color: "#2563EB"
      style: points
      points:
        - [-14.0, 100.0855]
        - [-13.5, 100.0329]
        - [-13.0, 99.9979]
        - [-12.5, 99.9476]
        - [-12.0, 99.9822]
        - [-11.5, 100.0202]
        - [-11.0, 100.0211]
        - [-10.5, 100.0233]
        - [-10.0, 100.0141]
        - [-9.5, 100.027]
        - [-9.0, 100.0263]
        - [-8.5, 99.8627]
        - [-8.0, 99.8026]
        - [-7.5, 99.7167]
        - [-7.0, 99.5879]
        - [-6.5, 99.4867]
        - [-6.0, 99.3144]
        - [-5.5, 99.1233]
        - [-5.0, 98.9766]
        - [-4.5, 98.9385]
        - [-4.0, 98.8858]
        - [-3.5, 98.8063]
        - [-3.0, 98.6965]
        - [-2.5, 98.6317]
        - [-2.0, 98.5941]
        - [-1.5, 98.574]
        - [-1.0, 98.5057]
        - [-0.5, 98.497]
        - [0.0, 98.5162]
        - [0.5, 98.5487]
        - [1.0, 98.6048]
        - [1.5, 98.6855]
        - [2.0, 98.7677]
        - [2.5, 98.8538]
        - [3.0, 98.9871]
        - [3.5, 99.063]
        - [4.0, 99.19]
        - [4.5, 99.3209]
        - [5.0, 99.4298]
        - [5.5, 99.5642]
        - [6.0, 99.6918]
        - [6.5, 99.7947]
        - [7.0, 99.9054]
        - [7.5, 99.9778]
        - [8.0, 99.9887]
        - [8.5, 99.9546]
        - [9.0, 100.0125]
        - [9.5, 99.9701]
        - [10.0, 99.9924]
        - [10.5, 99.9879]
        - [11.0, 100.0024]
        - [11.5, 99.9855]
        - [12.0, 99.9815]
        - [12.5, 99.9955]
        - [13.0, 100.0034]
        - [13.5, 99.9845]
        - [14.0, 99.963]
    - label: "Model of the 32.39-day orbit"
      color: "#DC2626"
      style: line
      points:
        - [-14.0, 100.0]
        - [-13.5, 100.0]
        - [-13.0, 100.0]
        - [-12.5, 100.0]
        - [-12.0, 100.0]
        - [-11.5, 100.0]
        - [-11.0, 100.0]
        - [-10.5, 100.0]
        - [-10.0, 100.0]
        - [-9.5, 100.0]
        - [-9.0, 100.0]
        - [-8.5, 99.9297]
        - [-8.0, 99.8576]
        - [-7.5, 99.7436]
        - [-7.0, 99.6089]
        - [-6.5, 99.506]
        - [-6.0, 99.3484]
        - [-5.5, 99.2436]
        - [-5.0, 99.0889]
        - [-4.5, 98.9821]
        - [-4.0, 98.879]
        - [-3.5, 98.7546]
        - [-3.0, 98.6758]
        - [-2.5, 98.6176]
        - [-2.0, 98.5755]
        - [-1.5, 98.5096]
        - [-1.0, 98.4798]
        - [-0.5, 98.4745]
        - [0.0, 98.4917]
        - [0.5, 98.5418]
        - [1.0, 98.5955]
        - [1.5, 98.6456]
        - [2.0, 98.7136]
        - [2.5, 98.8082]
        - [3.0, 98.9407]
        - [3.5, 99.0331]
        - [4.0, 99.1698]
        - [4.5, 99.2938]
        - [5.0, 99.4263]
        - [5.5, 99.5541]
        - [6.0, 99.7098]
        - [6.5, 99.7891]
        - [7.0, 99.9028]
        - [7.5, 100.0]
        - [8.0, 100.0]
        - [8.5, 100.0]
        - [9.0, 100.0]
        - [9.5, 100.0]
        - [10.0, 100.0]
        - [10.5, 100.0]
        - [11.0, 100.0]
        - [11.5, 100.0]
        - [12.0, 100.0]
        - [12.5, 100.0]
        - [13.0, 100.0]
        - [13.5, 100.0]
        - [14.0, 100.0]
evidence:
  - label: "Second eclipse"
    value: "1.39 to 1.53% deep, 5 of 5 orbits, at 0.488 of the orbit"
  - label: "Blank times"
    value: "largest dip 0.73% in 527 windows"
  - label: "Eccentricity"
    value: "0.54 to 0.56 for the best fits"
  - label: "Size ratio of the stars"
    value: "0.7 to 1.3"
  - label: "Speed swing in Gaia"
    value: "4 ± 4 km/s, as expected for two blended similar stars"
---

## Findings

**The orbit is 32.39 days, not 64.78. TESS shows a second, shallow eclipse 15.8 days after each main eclipse. The orbit is strongly stretched (eccentricity about 0.55), and the two stars are similar in size and surface brightness.**

The entry left one question open: if two similar stars take turns, the true period could be twice the eclipse interval. We expected to confirm that. The data show the opposite.

### The second eclipse

The dip is seen in all five orbits where TESS looked at the right time:

| Orbit number | TESS sector | Depth in the middle 3 hours |
|---|---|---|
| 0 | 10 | 1.45% |
| 45 | 64 | 1.41% |
| 67 | 90 | 1.39% |
| 76 | 99 | 1.46% |
| 77 | 100 | 1.53% |

It comes in odd and even orbits alike, always with the same depth. On a 64.78-day orbit there would be four eclipses per orbit: two deep and two shallow. Two stars can only make two. So 32.39 days is the orbit.

The second eclipse is not halfway but at 0.488 of the orbit, and it lasts much longer: about 16 hours from first to last contact in our model, against 9 for the main one.

### What the orbit looks like

One model fits both eclipses in TESS and the three Gaia points inside the main eclipse. It explains why the two are so different. The stars pass in front of each other close to their nearest point, and cover each other deeply. Half an orbit later they are about 3.5 times farther apart. The orbit is tilted by about 2.3 degrees, so there they only graze.

| Size ratio of the stars (fixed) | chi-square | Eccentricity | Light ratio |
|---|---|---|---|
| 0.55 | 509 | 0.43 | 0.08 |
| 0.65 | 347 | 0.49 | 0.18 |
| 0.70 | 329 | 0.53 | 0.33 |
| **0.75 to 1.20** | **322 to 325** | **0.54 to 0.56** | **0.44 to 1.41** |
| 1.35 | 343 | 0.56 | 1.65 |
| 1.50 | 408 | 0.54 | 1.78 |
| 2.0 | 955 | 0.39 | 1.76 |
| 3.5 | 1,403 | 0.08 | 0.68 |

So a small hot star with a big cool partner does not fit. Two similar stars do. If they have 4.2 Suns together (**assumed**, normal for this temperature), each is about 2.5 times as wide as the Sun.

### Why Gaia saw no motion

Gaia's 17 speeds hardly change: a swing of 4 ± 4 km/s on this orbit. A single bright star with a heavy partner would show much more. With two similar stars, both sets of lines move by about 65 km/s in opposite directions. Gaia's lines are 133 km/s wide, so the two sets melt into one line that stays in place. The steady speed is what two similar stars should give.

## Controls

- **Blank times.** The same measurement at 527 moments away from both eclipses scatters by 0.08%. The largest value is 0.73%. None reaches 1%.
- **Other phases.** TESS covers the whole orbit at least twice. The eight strongest repeating dips are all this one, between day 15.6 and 15.95.
- **Which star.** In the TESS pixels the second dip lies within 0.25 pixel of the star in four sectors and 0.5 pixel in sector 99, the noisiest one. A neighbour of G 11.5 stands only 14 arcsec (0.7 pixel) away. A chance dip on it would not keep the same 32.39-day clock.
- **Foreign light.** The model finds that 41% of the light in our TESS aperture comes from other stars. We did not tell it what to expect. Gaia's neighbours give about 40%, if most of their light falls in the aperture.
- **Colour.** In the main eclipse Gaia loses 35.9% in blue and 35.3% in red light. A partner of a very different temperature would give a bigger gap.

## Tests that did not settle anything

- **Two sets of lines.** We searched the 17 Gaia spectra for two line patterns that move in opposite directions. The best fits have speeds of 60 to 80 km/s for each star, as expected. But when we moved the clock of the orbit to wrong values, 4 of 19 fitted as well or better. So this is no proof.
- **Gaia light.** No Gaia visit falls within 9 hours of the second eclipse, so Gaia cannot confirm it.
- **Odd and even main eclipses** have the same depth within the spread between sectors (20.2 to 21.4%).

## Limits

- The sizes and light ratio are only ranges. A ratio of 0.7 to 1.3 is allowed.
- The errors in the fit are somewhat too large (chi-square 322 for 829 points), so compare the chi-squares only with each other.
- Masses are assumed, not measured.
- The model uses round stars and simple edge darkening. We left out TESS sector 38, where the star is off the detector.

## Next steps

Spectra can now be planned well. The two line sets should be farthest apart, by about 130 km/s, near 2.7 days before and after a main eclipse. That would give both masses. The next eclipses (UT):

| Main | Second |
|---|---|
| 20 January 2027, 14:14 | 5 February 2027, 09:55 |
| 21 February 2027, 23:38 | 9 March 2027, 19:18 |
| 26 March 2027, 09:01 | 11 April 2027, 04:42 |
