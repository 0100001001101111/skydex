---
parent: red-giant-unseen-companion-j1808-2034-hendrik
id: orbit-confirmed-nature-still-open
title: "The 52-day orbit is confirmed, but the light curves cannot tell a black hole from two hidden stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We measured the orbit again from the raw Gaia spectra: 78.2 ± 2.0 km/s, in step with the brightness. The companion has about 3.4 to 7 solar masses. Whether it is dark cannot be settled with the light curves: the answer changes with the model of the giant."
reproduce:
  command: cd findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/run.sh
      label: "Runs every test"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/dl.py
      label: "Gaia visits of the star"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/hpx.py
      label: "Helper: sky pixels"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/ctl.py
      label: "Selects control giants from OGLE"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/ids.py
      label: "Finds them in Gaia DR4"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/controls.csv
      label: "The controls"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/gp.py
      label: "Their Gaia light curves"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/zt.py
      label: "ZTF light curves"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/rvs.py
      label: "Helper: Gaia spectra"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/orbit.py
      label: "Orbit from the raw spectra"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/orbit.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/joint.py
      label: "Speeds against brightness"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/joint.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/when.py
      label: "Period and dates for observers"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/when.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/waves.py
      label: "Strength of the wave by colour"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/waves.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/ctlsum.py
      label: "Star against controls"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/ctlsum.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/model.py
      label: "Helper: stretched giant and companion"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/weigh.py
      label: "Masses for three companions"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/w_dark_full.txt
      label: "Dark, point-like"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/w_one_full.txt
      label: "One normal star"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/w_two_full.txt
      label: "Two normal stars"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/w_dark_fullcool.txt
      label: "Dark, cooler giant"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/w_dark_fullhot.txt
      label: "Dark, hotter giant"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/w_two_fullcool.txt
      label: "Two stars, cooler giant"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/w_two_fullhot.txt
      label: "Two stars, hotter giant"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/sim.py
      label: "Artificial data"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/sim.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/light.py
      label: "Five settings of the surface"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/light.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/dip.py
      label: "Direct search for a dip"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/dip.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/blue.py
      label: "Colours against field stars"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/blue.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/xp.py
      label: "Wave in the low-resolution spectra"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/xp.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/img.py
      label: "Position by colour"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/img.txt
      label: "Its output"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/plot.py
      label: "Plot data"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/p_g.csv
      label: "Plot: ZTF"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/p_dark.csv
      label: "Plot: dark"
    - path: findings/followups/red-giant-unseen-companion-j1808-2034-hendrik/code/orbit-confirmed-nature-still-open/p_two.csv
      label: "Plot: pair"
  data_inputs: "Gaia DR4 epoch spectra, photometry and low-resolution spectra; ZTF; OGLE-IV ellipsoidal binaries; SkyMapper DR4; 2MASS and VVV images"
plot:
  mode: scatter
  x_label: "Part of the orbit (0.5 = companion in front)"
  y_label: "ZTF g brightness (mag, up is fainter)"
  series:
    - label: "ZTF g, averaged"
      color: "#2855A7"
      style: points
      points:
        - [0.025, 0.0753]
        - [0.075, 0.0136]
        - [0.125, -0.0194]
        - [0.175, -0.0646]
        - [0.225, -0.0853]
        - [0.275, -0.0734]
        - [0.325, -0.047]
        - [0.375, -0.0102]
        - [0.425, 0.0324]
        - [0.475, 0.1109]
        - [0.525, 0.1258]
        - [0.575, 0.0437]
        - [0.625, -0.0231]
        - [0.675, -0.049]
        - [0.725, -0.0724]
        - [0.775, -0.0481]
        - [0.825, -0.0549]
        - [0.875, 0.0099]
        - [0.925, 0.046]
        - [0.975, 0.0693]
    - label: "Best model, dark companion"
      color: "#111827"
      style: line
      points:
        - [0.0, 0.0773]
        - [0.0167, 0.0757]
        - [0.0333, 0.0708]
        - [0.05, 0.0629]
        - [0.0667, 0.0522]
        - [0.0833, 0.039]
        - [0.1, 0.0239]
        - [0.1167, 0.0071]
        - [0.1333, -0.0103]
        - [0.15, -0.0279]
        - [0.1667, -0.0451]
        - [0.1833, -0.0614]
        - [0.2, -0.0753]
        - [0.2167, -0.0872]
        - [0.2333, -0.0961]
        - [0.25, -0.1005]
        - [0.2667, -0.1018]
        - [0.2833, -0.0981]
        - [0.3, -0.0894]
        - [0.3167, -0.0776]
        - [0.3333, -0.0604]
        - [0.35, -0.0398]
        - [0.3667, -0.0169]
        - [0.3833, 0.0087]
        - [0.4, 0.0348]
        - [0.4167, 0.0605]
        - [0.4333, 0.0842]
        - [0.45, 0.1045]
        - [0.4667, 0.122]
        - [0.4833, 0.1338]
        - [0.5, 0.1395]
        - [0.5167, 0.1338]
        - [0.5333, 0.122]
        - [0.55, 0.1045]
        - [0.5667, 0.0842]
        - [0.5833, 0.0605]
        - [0.6, 0.0348]
        - [0.6167, 0.0087]
        - [0.6333, -0.0169]
        - [0.65, -0.0398]
        - [0.6667, -0.0604]
        - [0.6833, -0.0776]
        - [0.7, -0.0894]
        - [0.7167, -0.0981]
        - [0.7333, -0.1018]
        - [0.75, -0.1005]
        - [0.7667, -0.0961]
        - [0.7833, -0.0872]
        - [0.8, -0.0753]
        - [0.8167, -0.0614]
        - [0.8333, -0.0451]
        - [0.85, -0.0279]
        - [0.8667, -0.0103]
        - [0.8833, 0.0071]
        - [0.9, 0.0239]
        - [0.9167, 0.039]
        - [0.9333, 0.0522]
        - [0.95, 0.0629]
        - [0.9667, 0.0708]
        - [0.9833, 0.0757]
        - [1.0, 0.0773]
    - label: "Best model, two hidden stars"
      color: "#C2410C"
      style: line
      points:
        - [0.0, 0.0804]
        - [0.0167, 0.0607]
        - [0.0333, 0.0562]
        - [0.05, 0.0501]
        - [0.0667, 0.0419]
        - [0.0833, 0.0317]
        - [0.1, 0.0199]
        - [0.1167, 0.0066]
        - [0.1333, -0.0072]
        - [0.15, -0.0214]
        - [0.1667, -0.0354]
        - [0.1833, -0.0489]
        - [0.2, -0.0605]
        - [0.2167, -0.0706]
        - [0.2333, -0.0782]
        - [0.25, -0.0821]
        - [0.2667, -0.0836]
        - [0.2833, -0.0808]
        - [0.3, -0.0739]
        - [0.3167, -0.0643]
        - [0.3333, -0.0502]
        - [0.35, -0.0332]
        - [0.3667, -0.0143]
        - [0.3833, 0.0069]
        - [0.4, 0.0284]
        - [0.4167, 0.0496]
        - [0.4333, 0.069]
        - [0.45, 0.0856]
        - [0.4667, 0.0983]
        - [0.4833, 0.1063]
        - [0.5, 0.1092]
        - [0.5167, 0.1063]
        - [0.5333, 0.0983]
        - [0.55, 0.0856]
        - [0.5667, 0.069]
        - [0.5833, 0.0496]
        - [0.6, 0.0284]
        - [0.6167, 0.0069]
        - [0.6333, -0.0143]
        - [0.65, -0.0332]
        - [0.6667, -0.0502]
        - [0.6833, -0.0643]
        - [0.7, -0.0739]
        - [0.7167, -0.0808]
        - [0.7333, -0.0836]
        - [0.75, -0.0821]
        - [0.7667, -0.0782]
        - [0.7833, -0.0706]
        - [0.8, -0.0605]
        - [0.8167, -0.0489]
        - [0.8333, -0.0354]
        - [0.85, -0.0214]
        - [0.8667, -0.0072]
        - [0.8833, 0.0066]
        - [0.9, 0.0199]
        - [0.9167, 0.0317]
        - [0.9333, 0.0419]
        - [0.95, 0.0501]
        - [0.9667, 0.0562]
        - [0.9833, 0.0607]
        - [1.0, 0.0804]
evidence:
  - label: "Speed swing from the raw spectra"
    value: "78.2 ± 2.0 km/s (entry: 78 ± 2)"
  - label: "Period from Gaia and ZTF brightness"
    value: "52.084 days (52.080 to 52.088)"
  - label: "Fastest recession after a minimum of light"
    value: "0.247 of an orbit (expected: 0.25)"
  - label: "Companion mass"
    value: "3.6 to 7.2 (dark) or 3.4 to 5.9 (two stars) solar masses"
  - label: "Two stars against a dark point, chi2"
    value: "from 66 better to 35 worse, depending on the model"
---

## Findings

**The orbit is real, and so is the heavy companion. But the light curves do not show what the companion is. A black hole and a close pair of normal stars both remain possible.**

| Quantity | Entry | This check |
|---|---|---|
| Speed swing K | 78 ± 2 km/s | 78.2 ± 2.0 km/s |
| Period | 52.06 days | 52.084 days (52.080 to 52.088) |
| Mass function | 2.6 (1.7 to 3.8) | 2.6 solar masses |
| Companion, if dark | 4 to 6 | 3.6 to 7.2 solar masses |
| Companion, if two equal stars | about 2 + 2 | 3.4 to 5.9 solar masses together |
| Giant | about 1.1 solar masses, 28 solar radii | 1.0 to 4.2 solar masses, 24 to 39 solar radii |

**1. The orbit.** We did not use the velocities of the entry or those of Gaia. We fitted one smooth spectrum to the untouched pixels of all 22 Gaia visits, each shifted by the orbit. Half and twice the period fit far worse.

**2. Speeds and brightness agree.** With the period of the light curve, the giant recedes fastest 0.247 of an orbit after a minimum. A stretched star should give 0.25. The deeper minimum comes when the companion is in front, also as expected.

**3. What is the companion?** Two hidden A stars would weaken the brightness wave in blue light, and the entry sees a weak hint of that. We fitted Gaia G, BP, RP and ZTF g, r together. The answer depends on how strongly the surface of the giant changes from colour to colour. Lower chi2 is better:

| Model of the giant's surface | Dark point | Two normal stars | Dark body with a size |
|---|---|---|---|
| Normal | 1654 | 1603 | 1589 |
| Weaker gravity darkening | 1641 | 1610 | 1578 |
| Stronger gravity darkening | 1670 | 1604 | 1602 |
| Half the colour effect | 1599 | 1624 | 1515 |
| No colour effect | 1595 | 1630 | 1486 |

With the normal surface the pair wins by 50. With half the colour effect the dark point wins by 24. So this test cannot decide.

**4. A dark body with a size?** In every row the best fit is a dark body of roughly 4 solar radii that crosses the giant. A disc could look like that. But we do not claim it. Gaia never looked at the right moment, and a direct search in ZTF finds a dip of 0.017 ± 0.005 mag there, while other parts of the orbit give up to 0.023. An error in the modelled shape of the giant is as likely.

**5. If it is a pair, the orbit is tilted.** Two such stars would give about 30% of the light in ZTF g. Seen edge-on, the giant would hide them once per orbit and the star would drop by about 0.4 mag. That does not happen, so the tilt would have to be below about 75°.

## Two things to know about this star

- **Do not use its K brightness.** A very red star lies 3.5 arcsec to the south-east. It is invisible in Z and Y, but bright in H and K. The centre of the 2MASS image moves from 0.3 arcsec (J) to 1.4 arcsec (K) away from the giant. 2MASS, DENIS and WISE magnitudes from H onwards mix both stars.
- **The distance.** The entry uses the raw Gaia parallax (0.314 mas, 3.2 kpc). With the correction in the Gaia DR4 table it is 0.363 mas, or about 2.75 kpc.

## Controls

- **Other giants.** We measured the wave in the same way in bulge giants from OGLE with periods of 25 to 120 days. The ratio of the wave in BP and RP is 0.99 ± 0.06 here; 4 of 58 giants are as low. In ZTF g and r it is 0.93 ± 0.03; 12 of 50 are as low. So the equal waves are a little unusual, but no proof of blue light.
- **Artificial data.** We put noise from the real data on a dark model and on a pair model, 26 and 9 times. With a dark companion the pair fits worse by 14 to 47. With a pair it fits better by 75 to 126. The real value, 50 better, lies between the two. Neither model is right in detail.
- **Colours.** In SkyMapper the star is 0.10 mag bluer in g−r than field stars with the same r−i. Its own error is about 0.06 mag, and with i−z the offset is only 0.04. This does not count as evidence.
- **Low-resolution spectra.** The wave in slices of the Gaia BP and RP spectra has errors of 0.006 mag or more. It is too noisy to help.

## Limits

- Our first fits used only the average strength of the ZTF waves and favoured two A stars clearly. That result did not survive the change of the surface model, so we dropped it.
- The mass ranges use circular orbits, a giant of 4000 to 4700 K, and a radius from its distance. One normal star fits worse than two in the normal model (1631 against 1604).
- The Gaia archive was slow. We used 203 of 300 selected control giants; the selection was random.
- The velocities scatter more than their errors, as the entry says. The error of K may be somewhat larger than 2 km/s.

## Next steps

A spectrum in blue light (below 4500 Å) is the best test: two A stars should give about a third of the light there, a black hole none. The lines of the giant are best separated from others when it moves fastest: around 9 February, 7 March and 3 April 2027. Brightness measurements every night around 27 January, 20 March and 12 May 2027, when the companion is in front, would test the possible dip.
