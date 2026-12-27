---
parent: gaia-dr4-277802646532785920
id: weight-limit-and-speed-test
title: "Black hole candidate Gaia DR4 277802646532785920: the weight limit holds, but the planned 2027 speed cannot decide"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "My own fit of the entry's data gives an unseen side of at least 3.4 Suns (95%) or 2.1 (99.7%). A black hole is possible but not proven. The planned speed test for 2027 fails: 3 Suns fits any speed from -30.75 to -25 km/s. Gaia passes up to 2025 would decide."
reproduce:
  command: cd findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test && python3 fit.py && python3 runs.py speed && python3 more.py speed && python3 orbits.py && python3 future.py 3.0 && python3 future.py 10.5
  files:
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/fit.py
      label: "Orbit fit of the passes and speeds for each weight"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/fit.txt
      label: "Output of fit.py"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/runs.py
      label: "Assumptions, best orbits, simulations"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/assumptions.txt
      label: "Output of runs.py var a and b"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/best_orbits.txt
      label: "Output of runs.py speed"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/best.json
      label: "Best orbit for each weight"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/simulation.txt
      label: "Output of runs.py sim"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/more.py
      label: "APOGEE tests and allowed speeds in 2027"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/apogee.txt
      label: "Output of more.py apo a and b"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/speed.txt
      label: "Output of more.py speed"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/speed2.json
      label: "Allowed speeds, all numbers"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/orbits.py
      label: "Orbits that reach a chosen speed in 2027"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/orbits.txt
      label: "Output of orbits.py"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/future.py
      label: "Which future data would decide"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/future.txt
      label: "Output of future.py"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/uc4.csv
      label: "UCAC4 row of the star"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/plot.json
      label: "Plot data"
  data_inputs: "epoch_al.csv and epoch_rv.csv of the entry (55 Gaia DR4 passes, 31 speeds from Gaia, APOGEE and LAMOST); UCAC4 position"
plot:
  mode: scatter
  x_label: "Speed of the giant in 2027.0 (km/s)"
  y_label: "Cost of this speed in chi2 (0 = best fit of all)"
  series:
    - label: "Unseen side of 3.0 Suns"
      color: "#9ca3af"
      style: line
      points:
        - [-31.0, 12.78]
        - [-30.75, 8.08]
        - [-30.5, 6.53]
        - [-30.25, 5.8]
        - [-30.0, 5.29]
        - [-29.75, 4.94]
        - [-29.5, 4.71]
        - [-29.25, 4.56]
        - [-29.0, 4.48]
        - [-28.75, 4.45]
        - [-28.5, 4.45]
        - [-28.25, 4.48]
        - [-28.0, 4.53]
        - [-27.75, 4.6]
        - [-27.5, 4.67]
        - [-27.25, 4.76]
        - [-27.0, 4.85]
        - [-26.75, 4.94]
        - [-26.5, 5.04]
        - [-26.25, 5.14]
        - [-26.0, 5.24]
        - [-25.75, 5.34]
        - [-25.5, 5.44]
        - [-25.25, 5.53]
        - [-25.0, 5.63]
    - label: "Unseen side of 6.0 Suns"
      color: "#f59e0b"
      style: line
      points:
        - [-31.0, 17.23]
        - [-30.75, 12.61]
        - [-30.5, 8.76]
        - [-30.25, 5.69]
        - [-30.0, 3.16]
        - [-29.75, 1.35]
        - [-29.5, 0.97]
        - [-29.25, 0.86]
        - [-29.0, 0.82]
        - [-28.75, 0.82]
        - [-28.5, 0.85]
        - [-28.25, 0.91]
        - [-28.0, 0.98]
        - [-27.75, 1.06]
        - [-27.5, 1.15]
        - [-27.25, 1.25]
        - [-27.0, 1.35]
        - [-26.75, 1.46]
        - [-26.5, 1.56]
        - [-26.25, 1.66]
        - [-26.0, 1.77]
        - [-25.75, 1.87]
        - [-25.5, 1.97]
        - [-25.25, 2.06]
    - label: "Unseen side of 8.5 Suns"
      color: "#dc2626"
      style: line
      points:
        - [-31.0, 19.75]
        - [-30.75, 15.07]
        - [-30.5, 11.01]
        - [-30.25, 7.58]
        - [-30.0, 4.81]
        - [-29.75, 2.68]
        - [-29.5, 0.95]
        - [-29.25, 0.03]
        - [-29.0, 0.0]
        - [-28.75, 0.04]
        - [-28.5, 0.11]
        - [-28.25, 0.21]
        - [-28.0, 0.33]
        - [-27.75, 0.45]
        - [-27.5, 0.59]
        - [-27.25, 0.73]
        - [-27.0, 0.88]
        - [-26.75, 1.03]
        - [-26.5, 1.17]
        - [-26.25, 1.32]
        - [-26.0, 1.47]
        - [-25.75, 1.62]
        - [-25.5, 1.77]
        - [-25.25, 1.91]
evidence:
  - label: "Weight of the unseen side"
    value: "At least 3.4 Suns (95%), 2.1 (99.7%); entry: 3.14 (95%)"
  - label: "Cost of 3.0 Suns, in chi2"
    value: "4.8 (0 is the best fit, at 10 to 17 Suns)"
  - label: "2027.0 speed allowed for 3.0 Suns"
    value: "-30.75 to -25.0 km/s, chi2 changes by less than 4"
  - label: "Forecasts in the entry"
    value: "-26.4 km/s (black hole), -29.0 km/s (3.0 Suns)"
  - label: "Yearly speeds from 2027 to 2030"
    value: "3.0 Suns still costs only 4.6 to 7.7"
  - label: "Gaia passes up to 2025 instead"
    value: "The wrong weight costs 22 or more"
---

The entry says that a red giant circles an unseen side of 10.6 Suns: a black hole and a hidden A star of 1.6 Suns. It also says that a system of 3.0 Suns without a black hole is not excluded. One speed in 2027 should settle it. I fitted the entry's own data with my own program to test the weight and this plan.

## Findings

**The lower limit holds.** I fitted one orbit to the 55 Gaia passes and 31 speeds, for each weight from 0.6 to 45 Suns. I took 2.0 Suns for the giant, as the entry does.

| Weight of the unseen side (Suns) | Cost in chi2 |
|---|---|
| 1.75 | 11.3 |
| 2.5 | 6.5 |
| 3.0 | 4.8 |
| 4.5 | 2.3 |
| 6.0 | 1.2 |
| 8.5 | 0.3 |
| 12 | 0 |
| 28 | 1.4 |

The usual limits are a cost of 3.84 (95%) and 8.8 (99.7%). So the unseen side has at least 3.4 Suns (95%) or 2.1 Suns (99.7%). The entry has 3.14 (95%). The two agree.

**There is no measured value, only a lower limit.** From 6 to 28 Suns the cost changes by less than 1.5. The value of 10.6 comes from the data together with the starting assumptions of the entry's method. My fit has no upper limit in this range.

**The planned speed test cannot decide.** The entry compares its black hole orbit (-26.4 km/s in 2027.0) with one orbit of 3.0 Suns (-29.0 km/s). But many orbits of 3.0 Suns fit. I forced the fit to reach each speed in 2027.0:

| Speed in 2027.0 (km/s) | Cost with 3.0 Suns | Cost with 8.5 Suns | Difference |
|---|---|---|---|
| -29.0 | 4.5 | 0.0 | 4.5 |
| -28.0 | 4.5 | 0.3 | 4.2 |
| -27.0 | 4.8 | 0.9 | 3.9 |
| -26.5 | 5.0 | 1.2 | 3.8 |
| -25.5 | 5.4 | 1.8 | 3.6 |

The difference hardly changes. So a speed of -26.4 km/s would not prove a black hole, and -29.0 would not exclude one. An example with 3.0 Suns: a period of 27 years and an eccentricity of 0.09 give -26.5 km/s in 2027.0. This is an ordinary orbit, and its chi2 is 79.6 for 86 measurements.

**More Gaia passes would decide.** I added made-up future data to the real data. They came from an orbit of 3.0 Suns, then from one of 10.5 Suns. Then I fitted all weights again.

| Added data | True 3.0: cost of 8.5 Suns | True 3.0: cost of 3.0 | True 10.5: cost of 3.0 Suns |
|---|---|---|---|
| One speed in 2027 | 0.3 | 4.7 | 4.0 |
| Speeds in 2027 and 2028 | 0.3 | 4.7 | 4.4 |
| Four speeds, 2027 to 2030 | 0.3 | 4.6 | 7.7 |
| Gaia passes up to 2025 | 30 | 0 | 22 |
| Gaia passes up to 2025 and one speed in 2027 | 72 | 0 | 179 |

If the true weight is 3.0 Suns, four years of speeds would still slightly prefer a black hole. With Gaia passes up to 2025, the right answer comes out in both cases. Then one speed in 2027 helps a lot.

## Controls

- **Other assumptions.** The table shows the lower limits in Suns.

| Change | 95% | 99.7% |
|---|---|---|
| Giant of 1.2 Suns | 2.8 | 1.6 |
| Giant of 1.6 Suns | 3.1 | 1.9 |
| Giant of 2.4 Suns | 3.7 | 2.3 |
| Extra error of 0.02 mas for each pass | 3.0 | 1.7 |
| Free offset of the Gaia speeds | 3.3 | 2.0 |
| APOGEE releases may differ by 1 km/s | 3.5 | 2.1 |
| Period of 60 years at most | 3.0 | 1.9 |
| Without the LAMOST speed | 2.7 | 1.8 |
| Without the APOGEE speed of 2023 | 3.6 | 1.2 or less |
| Without the APOGEE speeds of 2012 | 2.9 | 1.2 or less |
| Without any APOGEE speed | 1.5 | 1.2 or less |

- **APOGEE matters.** Without all four APOGEE speeds my limit drops to 1.5 Suns, less than the A star alone. The entry gives 2.98 for Gaia alone. I do not find this. The two methods treat the limit differently, which may explain it.
- **Simulations.** I made 60 data sets with a true weight of 1.75 Suns, and 60 with 3.0. In each group, only one showed a cost as large as the real one. So the data do prefer more than 3 Suns, at a level of about 2%. That is a good hint and not a proof.

## Limits

- I used the calibrated passes and speeds as the entry gives them. I did not check them against the Gaia archive, because the server for single passes did not answer.
- I did not test the hidden A star. I take it as given.
- My costs are upper values, since a better orbit may exist that my search missed. This cannot weaken the result for 3.0 Suns in 2027. For 12 and 18 Suns the forced search did get stuck, so I do not use those rows of the file.
- The simulations start their search from a few orbits only. The share of 2% is rough.
- The future Gaia passes repeat the known ones five years later. They have no noise. The real ones will differ.
- The old UCAC4 position does not help. All weights miss it by 2 to 3 errors in declination.

## Next steps

- Do not read a speed near -26.4 km/s as proof of a black hole. Take the speed anyway, because it becomes strong together with later Gaia data.
- Repeat the fit when Gaia passes after 2019 are public.
- Take blue spectra over a few weeks, as the entry proposes. A fast change of the A star's speed would show the black hole directly, without the long orbit.
