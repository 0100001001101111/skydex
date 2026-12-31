---
parent: six-published-orbit-tilts-against-gaia-dr4
id: ground-speeds-confirm-all-six-tilts
title: "Ground-based speeds confirm all six tilts, and DR3 motions explain several wrong ones"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Dividing the speed swing from ground telescopes by the orbit size from Gaia gives the same six tilts as the entry, without using the orbit shape. The DR3 motions behind the published tilts are off by 7 to 13 stated errors for four of seven stars."
reproduce:
  command: cd findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/run.sh
      label: "Runs every test"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/gaia_visits.csv
      label: "Gaia visits, table of the entry"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/load.py
      label: "Reads positions and speeds"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/joint.py
      label: "Tests A and B, Gaia speeds"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/joint.txt
      label: "Its output"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/why.py
      label: "DR3 and 25-year motions from the orbits"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/why.txt
      label: "Its output"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/dr3.csv
      label: "Gaia DR3 motions"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/planted.py
      label: "Planted stars with the published tilts"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/planted.txt
      label: "Its output"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/p_a.csv
      label: "Plot: test A"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/p_pub.csv
      label: "Plot: published"
    - path: findings/followups/six-published-orbit-tilts-against-gaia-dr4/code/ground-speeds-confirm-all-six-tilts/p_eq.csv
      label: "Plot: equal tilts"
  data_inputs: "Gaia DR4 epoch positions and speeds (ESA), CORALIE, SOPHIE and HIRES speeds (VizieR), HGCA and Gaia DR3 motions"
plot:
  mode: scatter
  x_label: "Tilt from all data together (degrees)"
  y_label: "Tilt (degrees)"
  series:
    - label: "Test A: size and speed"
      color: "#2563EB"
      style: points
      points:
        - [62.13, 62.2]
        - [62.93, 63.5]
        - [63.47, 63.4]
        - [71.36, 71.9]
        - [71.75, 74.3]
        - [126.72, 126.5]
        - [146.54, 146.6]
    - label: "Published before"
      color: "#DC2626"
      style: points
      points:
        - [62.13, 58.2]
        - [62.93, 77.7]
        - [63.47, 57.2]
        - [71.36, 89.32]
        - [71.75, 66.2]
        - [126.72, 110.3]
        - [146.54, 141.53]
    - label: "Equal tilts"
      color: "#6B7280"
      style: line
      points:
        - [55.0, 55.0]
        - [155.0, 155.0]
evidence:
  - label: "Tilts from size and speed"
    value: "71.9, 146.6, 126.5, 63.4, 63.5 and 62.2 degrees; entry 71.3, 145.7, 126.7, 63.7, 62.7 and 61.9"
  - label: "HD 154697 against the published tilt"
    value: "15 sigma with ground speeds (entry 6.6)"
  - label: "Planted stars with the published tilts"
    value: "found again for all seven stars"
  - label: "25-year Hipparcos-Gaia motion"
    value: "agrees within 0.3 mas per year for six of seven stars"
  - label: "Gaia DR3 motion"
    value: "off by 7 to 13 stated errors for four of seven stars"
---

## Findings

**All six tilts found in the entry are confirmed by a test that does not use the shape of the orbit on the sky. We also found a likely reason why several published tilts are off: the Gaia DR3 motions they rely on have much larger errors than stated.**

### Test A: size against speed

The entry measured the tilts from the shape of the orbit in Gaia's positions. There is a second way. Gaia's positions give the true size of the star's orbit. Speeds measured from the ground give only the size times the sine of the tilt. Dividing the two gives the tilt.

We used the original public speeds from SOPHIE, CORALIE, CORAVEL and HIRES, which the entry did not use.

| Star | Published tilt | Entry (shape) | Test A: size and speed | Published against test A |
|---|---|---|---|---|
| HD 87899 | 89.3° | 71.3° | 71.9° (70.1 to 74.0) | 4.6 sigma |
| HD 154697 | 141.5° | 145.7° | 146.6° (146.5 to 146.8) | **14.6 sigma** |
| HD 103459 | 110.3° | 126.7° | 126.5° (126.1 to 126.9) | 7.8 sigma |
| HIP 39064 | 57.2° | 63.7° | 63.4° (63.1 to 63.6) | 4.7 sigma |
| HD 225155 | 77.7° | 62.7° | 63.5° (63.1 to 63.9) | 4.8 sigma |
| HD 11131 | 58.2° | 61.9° | 62.2° (61.9 to 62.6) | 3.3 sigma |
| HD 17155 (test star) | 66.2° | 71.9° | 74.3° (72.4 to 76.5) | 3.6 sigma |

Test A cannot tell a tilt from its mirror image, so we took the side of the published value.

### Test B: everything in one orbit

One orbit for positions and ground speeds together gives sharper tilts:

| Star | Tilt | Distance to the published value (entry) |
|---|---|---|
| HD 87899 | 71.36 ± 0.13° | 42 sigma (41) |
| HD 154697 | 146.54 ± 0.11° | **15 sigma (6.6)** |
| HD 103459 | 126.72 ± 0.20° | 6.3 sigma (6.1) |
| HIP 39064 | 63.47 ± 0.17° | 5.2 sigma (4.6) |
| HD 225155 | 62.93 ± 0.08° | 3.8 sigma (3.8) |
| HD 11131 | 62.13 ± 0.09° | 3.6 sigma (3.3) |
| HD 17155 (test star) | 71.75 ± 0.12° | 4.3 sigma (4.3) |

### Why are the published tilts off?

The entry left this open. All three papers used a catalogue (HGCA) that compares two motions: the slow motion over 25 years between Hipparcos and Gaia, and the short-term motion in Gaia DR3. We calculated both from our orbits. For the short-term motion we used the real Gaia visits inside the DR3 time window.

| Star | 25-year motion: largest difference (mas per year) | DR3 motion: difference in catalogue errors |
|---|---|---|
| HD 87899 | 0.2 | **10** |
| HD 154697 | 0.1 | 3 |
| HD 103459 | 0.1 | **7** |
| HIP 39064 | 0.3 | **7** |
| HD 225155 | 0.03 | 1 |
| HD 11131 | 0.5 | 3 |
| HD 17155 | 0.03 | **13** |

The 25-year motion agrees well. This also checks our orbits with Hipparcos. The DR3 motion does not agree for four of the seven stars. DR3 fitted a straight line to stars that move on a curve. The result then depends on how each visit is weighted, and the stated error does not include this. So a tilt calculated from these motions can look much more precise than it is.

This does not explain every case. For HD 154697 and HD 225155 the motions agree with our orbits, and in our simple calculation they even speak against the published tilts (chi-square higher by 26 and 33 than for the best tilt). The cause there must be something else in the published fits.

## Controls

- **Planted stars.** We made artificial stars with the same visits and nights and with the published tilts, 20 per star. Both tests give the planted tilt back. For HD 87899, for example, test B finds 89.34 ± 0.16° for a planted 89.32°. So the methods would have found the published values if they were right.
- **Known answer.** GRAVITY measured 71.5 ± 0.4° for HD 17155 (quoted in the entry). Test B gives 71.75 ± 0.12°. Test A is 1.5 sigma higher.
- **Another instrument.** Gaia also measured the speeds. Its swings agree with ours for six stars. For HD 87899 Gaia finds 4,865 ± 150 m/s, 2.3 sigma below the 5,204 m/s of our orbit. The published tilt would need 5,491.

## Limits

- **HD 11131 is the weakest case.** Positions and speeds do not fit together perfectly: the chi-square of 43 speeds goes from 20 to 133 in the joint fit. The 25-year motion is also off by 0.5 mas per year. Its orbit is longer than the Gaia data. The small error in test B is too optimistic for this star.
- Test A is not fully independent. It uses the same Gaia positions for the size, but not their shape.
- We assume that the companions give no light. For the heaviest ones this may change the size by up to about 1%, which is up to about 1.5° in test A.
- For HD 87899 the 20 ground speeds cover less than one orbit. This is why test A is less sharp there.
- Our calculation of the DR3 motion uses equal rules for all visits. We cannot repeat the exact DR3 processing. We did not run the authors' software.

## Next steps

- Tilts from the HGCA should be checked with Gaia DR4 when the orbit is about as long as the DR3 data (1,038 days) or a few times longer, and when DR3 shows a bad fit for the star.
- The published fits of HD 154697 and HD 225155 should be run again to find out what went wrong.
