---
parent: gaia-dr4-dark-companions-third-stars
id: surplus-holds-in-new-systems
title: "The surplus of distant third stars holds in 1,150 new systems, but hidden pairs of normal stars show it too"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "Sorting the Gaia DR4 orbits without GAMS, 1,150 dark companions that the entry did not use have 123 distant third stars against 66 expected (1.86). Hidden close pairs of normal stars have a similar surplus beyond 1,000 au, so it is not special to dead stars."
reproduce:
  command: cd findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/plan.txt
      label: "Plan and predictions, written before counting"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/tap.py
      label: "Gaia archive query"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/orbits.py
      label: "Downloads the orbits"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/hpx.py
      label: "Helper: sky position to Gaia source ranges"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/nb.py
      label: "Downloads the neighbours"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/classes.py
      label: "Sorts orbits into dark, hidden pair and ordinary"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/classes.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/match.py
      label: "Picks dark stars and ordinary partners"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/match.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/count.py
      label: "Finds third stars, computes ratios"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/result.py
      label: "Main counts"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/result.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/systems.csv
      label: "All 3,789 dark systems and third stars"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/hidhosts.py
      label: "Picks hidden pairs of normal stars"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/extra.py
      label: "Hidden pairs, speed, heavy companions"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/extra.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/false.py
      label: "Check against refuted orbits"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/false.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/pl_seen.csv
      label: "Plot: seen"
    - path: findings/followups/gaia-dr4-dark-companions-third-stars/code/surplus-holds-in-new-systems/pl_exp.csv
      label: "Plot: expected"
  data_inputs: "Gaia DR4 nss_two_body_orbit and gaia_source; tables of the entry; list of refuted orbits by Wentao Li"
plot:
  mode: scatter
  x_label: "Mass of the dark companion (solar masses)"
  y_label: "Systems with a distant third star (%)"
  series:
    - label: "Dark companions"
      color: "#2855A7"
      style: points
      points:
        - [0.413, 11.17]
        - [0.521, 9.71]
        - [0.594, 9.47]
        - [0.694, 9.31]
        - [0.885, 7.14]
        - [1.169, 2.47]
        - [1.551, 1.37]
    - label: "Matched ordinary pairs"
      color: "#6B7280"
      style: points
      points:
        - [0.413, 5.97]
        - [0.521, 5.58]
        - [0.594, 5.77]
        - [0.694, 5.3]
        - [0.885, 5.0]
        - [1.169, 6.17]
        - [1.551, 5.07]
evidence:
  - label: "New systems below 0.8 solar masses"
    value: "123 third stars seen, 66 expected: ratio 1.86 (1.52 to 2.27)"
  - label: "Systems of the entry, our own count"
    value: "200 seen, 124 expected: ratio 1.61 (1.35 to 1.90)"
  - label: "Hidden pairs of normal stars, beyond 1,000 au"
    value: "215 seen, 129 expected: ratio 1.67 (1.43 to 1.93)"
  - label: "New systems of 0.85 to 2.5 solar masses"
    value: "11 seen, 5.7 expected: no shortage, our prediction failed"
  - label: "Above 1.0 solar mass, clear cases only"
    value: "1 seen, 10 expected (cut chosen afterwards)"
  - label: "Control: same search 0.3 degrees away"
    value: "1 chance match in 3,359 systems"
---

## Findings

**The surplus is real. It does not depend on the GAMS catalogue, and it is there in 1,150 systems that the entry did not use. But close pairs of normal stars show nearly the same surplus. So it does not tell us that something special happened to systems with a dead star.**

The entry relies on GAMS to sort the Gaia orbits. We sorted them ourselves, with a different source of star masses. We took 347,848 orbits of main sequence stars within 500 parsecs. A companion counts as dark if its pull is more than 3 sigma too strong for even two equal normal stars. Each dark system got 10 ordinary pairs of similar distance, brightness, colour, latitude and period. We wrote the plan and predictions down before we counted (`plan.txt`).

**1. Companions below 0.8 solar masses.** The brackets are 95% ranges.

| Systems | Number | Third star seen | Expected | Ratio |
|---|---|---|---|---|
| In the entry's lists | 2,209 | 200 | 124 | 1.61 (1.35 to 1.90) |
| New | 1,150 | 123 | 66 | 1.86 (1.52 to 2.27) |
| New, 1,000 to 20,000 au | 1,150 | 100 | 51 | 1.95 (1.53 to 2.41) |
| New, under 1,000 au | 1,150 | 23 | 15 | 1.55 (0.89 to 2.54) |

The entry finds 1.53 and 1.63 in its two sets. We predicted 1.3 to 1.9 for the new systems, and this was met. We cannot say if the new systems also have a surplus under 1,000 au.

**2. Hidden pairs of normal stars show it too.** Some unseen companions are too heavy to be one normal star but fit two faint ones. We took 2,500 at random, at least 3 sigma away from both limits.

| Systems, third star beyond 1,000 au | Seen | Expected | Ratio |
|---|---|---|---|
| Hidden pairs of normal stars | 215 | 129 | 1.67 (1.43 to 1.93) |
| Dark, below 0.8 solar masses, all | 260 | 143 | 1.82 (1.58 to 2.10) |

At all distances, hidden pairs have a ratio of 1.45 (1.26 to 1.65). The entry's own table has 295 against 239 for such systems, a ratio of 1.24. The two kinds of system have one thing in common: more mass at birth than the ordinary pairs next to them. Heavier systems are known to have more distant companions. This fits the simple explanation that the entry mentions. It is not a proof, because close pairs of stars may also have more third stars for reasons of their own.

**3. Heavy companions.** The entry's two sets disagree at 0.85 to 2.5 solar masses. Our new systems do not show a shortage.

| Systems | Number | Seen | Expected | Ratio |
|---|---|---|---|---|
| In the entry's lists, 0.85 to 2.5 | 208 | 4 | 14.6 | 0.27 (0.06 to 0.61) |
| New, 0.85 to 2.5 | 152 | 11 | 5.7 | 1.93 (0.87 to 3.67) |
| All, above 1.0, more than 5 sigma from the limit | 139 | 1 | 10.2 | 0.10 (0.00 to 0.34) |
| All, above 1.0, 3 to 5 sigma from the limit | 96 | 4 | 3.5 | 1.14 (0.20 to 3.33) |

We had predicted a ratio below 0.6 for the new heavy systems, and this failed. The last two rows suggest why. The shortage is strong where the companion is clearly dark, and absent close to the limit, where a hidden pair can slip in more easily. Hidden pairs have a surplus of third stars, so a few of them can hide a shortage. This supports the entry's own idea. But we chose the cuts at 1.0 solar mass and 5 sigma after looking, so this needs a test on new stars. Our new systems cannot do it: 112 of the 139 clear cases are already in the entry's lists, and the new ones have only 0.7 third stars expected and none seen.

## Controls

- **Same third stars:** in 2,445 systems that we share with the entry, both find a third star in 204, always the same one. Only four cases differ.
- **Chance:** the same search 0.3 degrees away finds 1 third star in 3,359 systems below 0.8 solar masses.
- **Stricter limits:** with limits for distance and motion one third tighter, the ratio stays: 1.57 (entry) and 1.89 (new).
- **Age and mass:** we also matched the speed across the sky and the mass of the visible star. The ratios stay at 1.69 (entry) and 1.87 (new).
- **Clear cases only:** new systems more than 5 sigma above the limit give 2.44 (1.78 to 3.35). So hidden pairs near the limit do not cause the surplus.
- **False orbits:** the list of [refuted orbits by Wentao Li](https://skydex.org/gaia-dr4-substellar-orbits-velocity-test) holds only 1 of the 4,008 strict orbits and 4 of the 3,759 looser ones. None has a third star. Most orbits on both lists were never tested with velocities, so this is a weak check.
- **Our sorting:** no orbit in the entry's strict list falls below our limit for one normal star. Our companion masses differ from the entry's by a few hundredths of a solar mass.

## Limits

- We use the same Gaia orbits as the entry, only sorted in another way. An error in the orbits themselves would affect both.
- We copied the entry's definition of a third star, so the ratios can be compared. The definition itself was not tested.
- Star masses come from brightness alone. A star with an unusual composition gets a wrong mass, and some of the 1,150 new companions may not be dark. The systems are candidates, not confirmed white dwarfs.
- We do not know why the entry's lists leave out each of the new systems. GAMS has more filters than we do.
- The ordinary partners are used more than once: 26,434 different pairs serve 3,789 systems. The ranges include this only in part.
- We only looked within 500 parsecs. The entry goes to 3,000.

## Next steps

- Compare with ordinary pairs of the same mass at birth. This would show if dead stars add anything at all.
- Test the shortage above 1.0 solar mass beyond 500 parsecs, with the 5 sigma cut fixed in advance.
