---
parent: gaia-dr4-hidden-pairs-black-hole-candidate
id: two-shining-stars-not-a-black-hole
title: "TIC 358318526 hides two shining stars, not a black hole: 22% deep blue eclipses and a second eclipse"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The 5.3 Sun black hole candidate loses 22% of its green light in each eclipse. A second eclipse, found in ZTF, TESS and Gaia, fixes the period at 8.36 days. The colours show a warm pair that gives 17% of the light in the Gaia band. Its mass agrees with the Gaia orbit."
reproduce:
  command: cd findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/dlt.py
      label: "Downloads the TESS images"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/dlm.py
      label: "Downloads model spectra and filters"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/bands.py
      label: "Helper: timetable, ZTF times"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/second.py
      label: "Eclipse depths in seven bands"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/second.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/sec2.py
      label: "Place of the second eclipse"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/sec2.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/tess.py
      label: "Both eclipses in the TESS images"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/tess.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/shape.py
      label: "Stacked TESS eclipses, lengths"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/shape.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/sed.py
      label: "Colours of the giant and the pair"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/sed.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/geo.py
      label: "Helper: two discs on a stretched orbit"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/mass.py
      label: "Mass from the eclipses and from the Gaia orbit"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/plot.py
      label: "Tables of the plot"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/p_main.csv
      label: "Stacked main eclipse, with errors"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/p_second.csv
      label: "Stacked second eclipse, with errors"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/pl_g.csv
      label: "Plot: ZTF g"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/pl_r.csv
      label: "Plot: ZTF r"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/pl_t.csv
      label: "Plot: TESS, main"
    - path: findings/followups/gaia-dr4-hidden-pairs-black-hole-candidate/code/two-shining-stars-not-a-black-hole/pl_s.csv
      label: "Plot: TESS, second"
  data_inputs: "ZTF (through SNAD); ASAS-SN Sky Patrol V3; TESS images; Gaia DR4 epoch photometry and orbit; IGAPS; Pan-STARRS; 2MASS; AllWISE; XMM optical monitor; Castelli and Kurucz models"
plot:
  mode: scatter
  x_label: "Hours from the middle of the eclipse"
  y_label: "Light (%)"
  series:
    - label: "ZTF g, main"
      color: "#2855A7"
      style: points
      points:
        - [-14.25, 98.96]
        - [-12.75, 97.77]
        - [-11.25, 99.16]
        - [-9.75, 97.0]
        - [-8.25, 98.26]
        - [-6.75, 97.79]
        - [-5.25, 95.45]
        - [-3.75, 89.56]
        - [-2.25, 83.95]
        - [-0.75, 76.97]
        - [0.75, 78.07]
        - [2.25, 81.05]
        - [3.75, 86.61]
        - [5.25, 96.7]
        - [6.75, 97.57]
        - [8.25, 98.85]
        - [9.75, 98.93]
        - [11.25, 98.5]
        - [12.75, 96.98]
        - [14.25, 98.6]
    - label: "ZTF r, main"
      color: "#C2410C"
      style: points
      points:
        - [-14.25, 99.55]
        - [-12.75, 99.34]
        - [-11.25, 99.55]
        - [-9.75, 98.42]
        - [-8.25, 99.73]
        - [-6.75, 98.82]
        - [-5.25, 97.61]
        - [-3.75, 95.41]
        - [-2.25, 92.48]
        - [-0.75, 90.11]
        - [0.75, 90.47]
        - [2.25, 91.73]
        - [3.75, 95.14]
        - [5.25, 98.25]
        - [6.75, 99.02]
        - [8.25, 99.41]
        - [9.75, 99.0]
        - [11.25, 99.26]
        - [12.75, 99.51]
        - [14.25, 99.72]
    - label: "TESS, main"
      color: "#6B7280"
      style: points
      points:
        - [-11.67, 99.975]
        - [-11.0, 99.977]
        - [-10.33, 99.974]
        - [-9.67, 99.99]
        - [-9.0, 99.939]
        - [-8.33, 99.953]
        - [-7.67, 99.894]
        - [-7.0, 99.94]
        - [-6.33, 99.956]
        - [-5.67, 99.657]
        - [-5.0, 99.302]
        - [-4.33, 98.78]
        - [-3.67, 98.237]
        - [-3.0, 97.531]
        - [-2.33, 97.018]
        - [-1.67, 96.439]
        - [-1.0, 96.07]
        - [-0.33, 95.85]
        - [0.33, 95.801]
        - [1.0, 96.03]
        - [1.67, 96.477]
        - [2.33, 96.84]
        - [3.0, 97.515]
        - [3.67, 98.253]
        - [4.33, 98.662]
        - [5.0, 99.314]
        - [5.67, 99.709]
        - [6.33, 99.936]
        - [7.0, 99.983]
        - [7.67, 100.039]
        - [8.33, 99.942]
        - [9.0, 99.988]
        - [9.67, 99.99]
        - [10.33, 99.972]
        - [11.0, 100.033]
        - [11.67, 100.013]
    - label: "TESS, second"
      color: "#047857"
      style: points
      points:
        - [-11.67, 99.993]
        - [-11.0, 99.985]
        - [-10.33, 99.951]
        - [-9.67, 99.989]
        - [-9.0, 100.016]
        - [-8.33, 100.024]
        - [-7.67, 99.928]
        - [-7.0, 99.945]
        - [-6.33, 99.784]
        - [-5.67, 99.759]
        - [-5.0, 99.718]
        - [-4.33, 99.609]
        - [-3.67, 99.552]
        - [-3.0, 99.559]
        - [-2.33, 99.501]
        - [-1.67, 99.513]
        - [-1.0, 99.491]
        - [-0.33, 99.498]
        - [0.33, 99.54]
        - [1.0, 99.539]
        - [1.67, 99.616]
        - [2.33, 99.698]
        - [3.0, 99.727]
        - [3.67, 99.82]
        - [4.33, 99.859]
        - [5.0, 99.948]
        - [5.67, 99.919]
        - [6.33, 100.025]
        - [7.0, 99.969]
        - [7.67, 100.053]
        - [8.33, 100.024]
        - [9.0, 99.986]
        - [9.67, 100.041]
        - [10.33, 100.052]
        - [11.0, 100.026]
        - [11.67, 100.028]
evidence:
  - label: "Main eclipse"
    value: "22.4% in ZTF g, 10.2% in ZTF r, 4.4% in TESS"
  - label: "Second eclipse (new)"
    value: "2.2% in g, 1.0% in r, 0.5% in TESS; at all 23 moments TESS covers"
  - label: "Light of the pair"
    value: "54% of the g light, 17% in Gaia G, over 90% in the ultraviolet"
  - label: "Hot star"
    value: "about 7,000 to 12,000 K, 3.4 to 5.5 solar radii"
  - label: "Mass of the pair from the eclipses"
    value: "7.5 solar masses (4.8 to 13)"
  - label: "Mass from the Gaia orbit, corrected for that light"
    value: "5.4 (4.4 to 6.8) beside a giant of 2 solar masses"
---

## Findings

**The entry is right: the "black hole candidate" TIC 358318526 (Gaia DR4 2165325668017028992) is a pair of ordinary stars. We can now see the light of the pair directly. It gives about half of the green light of the whole system and nearly all of its ultraviolet light.**

The entry called the companion "probably two hot ordinary stars" but did not model them. We used ZTF, ASAS-SN, new measurements on the TESS images, and catalogues from the ultraviolet to the infrared.

**1. The eclipses are very deep in blue light.** The bluer the light, the more is lost. A black hole or neutron star gives no such light.

| Band | Main eclipse | Second eclipse |
|---|---|---|
| ZTF g (green) | 22.4 ± 0.4% | 2.2 ± 0.4% |
| ASAS-SN g | 24.2 ± 0.9% | 1.9 ± 0.7% |
| Gaia BP | 14.8 ± 0.7% | |
| ASAS-SN V | 14.4 ± 1.6% | |
| ZTF r (red) | 10.2 ± 0.2% | 1.0 ± 0.2% |
| Gaia G | 7.5 ± 0.2% | |
| Gaia RP | 5.7 ± 0.4% | |
| TESS (far red) | 4.4% (4.6% at most in a sector) | 0.51 ± 0.03% |

**2. There is a second, shallow eclipse. The entry does not mention it.** It comes 4.29 days after the main one, slightly past the middle of the period. TESS shows it at all 23 moments that it covers. ZTF finds it at the same place in both colours. The Gaia light also dips there. So 8.36010 days is the true period, and the pair has two shining stars. The second eclipse is not exactly halfway and lasts longer (8.5 against 6.5 hours at half depth), so the orbit is stretched.

**3. How bright and how hot.** We fitted a giant and a hot pair behind the same dust to 12 magnitudes and seven eclipse depths.

| | Result (95%) |
|---|---|
| Giant | about 3,770 K, 76 solar radii |
| Hot star of the pair | 8,600 K (7,500 to 10,000); up to 12,000 K for another dust law |
| Light of the pair | 54% in g, 24% in r, 17% in Gaia G, 11% in TESS |
| Ultraviolet (291 nm, seen by XMM) | 97% from the pair |

**4. Two weights that agree.** The colours and the distance (4.25 kiloparsecs) give the sizes of the stars. The eclipse shape gives their size compared to their orbit. Together this weighs the pair without the Gaia orbit: 7.5 solar masses (4.8 to 13).

The entry assumed that the pair gives little light. In the Gaia band it gives 17%, which makes the wobble of the giant look smaller than it is. We corrected the orbit for this:

| Mass of the giant | Pair, if dark | Pair, with its light (95%) |
|---|---|---|
| 1 | 2.6 | 4.1 (3.3 to 5.3) |
| 2 | 3.4 | 5.4 (4.4 to 6.8) |
| 3 | 4.0 | 6.5 (5.4 to 8.0) |

The corrected orbit also predicts the speed of the giant better: 10.7 ± 1.6 km/s, against 10.0 ± 1.5 measured by Gaia. Without the light it would be 8.3 ± 1.2. The entry gives 4.5 to 5.5 solar masses. That is close to our result, because it left out two effects that nearly cancel: the light of the pair, and the known offset in Gaia's parallaxes.

**So the pair that eclipses has the mass that Gaia needs. No black hole is left to look for.** The star should be removed from lists of black hole candidates.

## Controls

- **Other phases:** in ZTF, the best other place for a dip reaches 1.4 sigma in g and 1.9 in r. The second eclipse has 6.2 and 5.2. In TESS, other phases away from both eclipses stay below 0.1%, against 0.47% when each eclipse is measured alone.
- **Even and odd eclipses:** both have the same depth in ZTF, so the period is not twice as long.
- **One star:** in TESS sector 75, where the main eclipse looks too shallow (2.9%), the second is also too shallow (0.2%). This is what extra light from neighbours in the pixels would do. It explains part of the changing depth that puzzled the entry.
- **Without the ultraviolet:** leaving out the XMM point changes nothing. Leaving out both ultraviolet points still gives the same share of light (57% in g), but a much less certain temperature (11,000 to 30,000 K).
- **Dust:** three dust laws give the same light shares within a few per cent.

## Limits

- The shape of the orbit is uncertain (eccentricity 0.10 to 0.30). This is why the mass from the eclipses has a wide range.
- We used one temperature for both stars in the colour fit. The eclipses suggest that the second star is cooler, at 0.5 to 0.8 of the temperature of the first.
- We used round stars. Close to the main eclipse the light in g is already 1 to 2% lower, so the stars may be a little deformed.
- The model misses the i band by 0.16 magnitudes and J and H by 0.1. The giant varies, and the surveys saw it at different times.
- That the pair and the unseen body are the same rests on the matching mass, distance and dust. A chance alignment is very unlikely but not strictly excluded.

## Next steps

- One blue spectrum (380 to 450 nm) would show the lines of the pair directly. Half of the light there belongs to it. Spectra at two phases would weigh both stars.
- Main eclipses come at BJD 2458718.574 + n × 8.36010 days, the second ones 4.29 days later. A small telescope with a g filter can see the main one.
- Other giants on lists of black hole candidates can be tested the same way. ZTF g data are public, and a hidden warm pair shows up best in blue.
