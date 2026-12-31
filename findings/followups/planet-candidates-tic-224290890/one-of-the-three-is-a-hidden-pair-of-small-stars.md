---
parent: planet-candidates-tic-224290890
id: one-of-the-three-is-a-hidden-pair-of-small-stars
title: "TIC 377390231 is probably a hidden pair of small stars, not a planet; TIC 82202335 passes two new tests"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The dips of TIC 377390231 are 38 mmag deep in TESS, but only 15 in red and 9 in green ZTF light. A planet cannot do this; a hidden red dwarf pair can. TIC 82202335 keeps its dips in ZTF, on the right star."
reproduce:
  command: cd findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/ztf.sh
      label: "ZTF light of the three stars"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/known.sh
      label: "ZTF light of eight real planets"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/run.sh
      label: "Runs every test"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/tap.py
      label: "Gaia archive query"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/shape.py
      label: "Dip shape"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/ground.py
      label: "Reads ZTF and Gaia light"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/colour.py
      label: "Depth in green, red and TESS light, with controls"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/colour.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/colour.csv
      label: "Its table"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/known.py
      label: "The same test on real planets"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/known.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/known_planets.csv
      label: "Its table"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/limb.py
      label: "Colour effect of a real transit"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/limb.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/hidden.py
      label: "Which hidden star fits"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/hidden.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/tess.py
      label: "Own TESS light from raw images"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/tess.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/clock.py
      label: "Dip times by TESS sector, shifts in ZTF and Gaia"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/clock.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/place.py
      label: "Place of the lost light"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/place.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/gaia_points.py
      label: "Gaia points near the dips"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/gaia_points.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/rv.py
      label: "Gaia speeds"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/rv.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/p_t.csv
      label: "Plot: TESS"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/p_r.csv
      label: "Plot: ZTF red"
    - path: findings/followups/planet-candidates-tic-224290890/code/one-of-the-three-is-a-hidden-pair-of-small-stars/p_g.csv
      label: "Plot: ZTF green"
  data_inputs: "ZTF light curves (IRSA), TESS full-frame images (TESScut), Gaia DR4 epoch photometry, speeds and orbit table, NASA Exoplanet Archive"
plot:
  mode: scatter
  x_label: "Hours from the middle of the dip"
  y_label: "Light change (mmag)"
  series:
    - label: "TESS"
      color: "#DC2626"
      style: points
      points:
        - [-3.0, 0.1]
        - [-2.5, 0.4]
        - [-2.0, 2.3]
        - [-1.5, -1.1]
        - [-1.0, -1.0]
        - [-0.5, -18.7]
        - [0.0, -38.4]
        - [0.5, -18.8]
        - [1.0, -0.5]
        - [1.5, 0.3]
        - [2.0, -1.8]
        - [2.5, -1.7]
        - [3.0, -0.0]
    - label: "ZTF red"
      color: "#F59E0B"
      style: points
      points:
        - [-3.0, -1.5]
        - [-2.5, 0.8]
        - [-2.0, -1.7]
        - [-1.5, -1.8]
        - [-1.0, -7.9]
        - [-0.5, -8.6]
        - [0.0, -29.7]
        - [0.5, 6.0]
        - [1.0, -5.9]
        - [1.5, -0.3]
        - [2.0, 4.6]
        - [2.5, 4.3]
        - [3.0, 1.0]
    - label: "ZTF green"
      color: "#16A34A"
      style: points
      points:
        - [-3.0, 5.1]
        - [-2.5, -2.8]
        - [-2.0, 0.1]
        - [-1.5, -5.8]
        - [-1.0, 1.8]
        - [-0.5, -2.6]
        - [0.0, -6.1]
        - [0.5, -12.0]
        - [1.0, 2.8]
        - [1.5, -8.9]
        - [2.0, 1.7]
        - [2.5, 8.7]
        - [3.0, -2.5]
evidence:
  - label: "TIC 377390231, depth in TESS, red and green"
    value: "38.2 ± 1.3, 14.8 ± 4.6 and 9.2 ± 6.6 mmag"
  - label: "Same test on eight real planets"
    value: "0.98 ± 0.04 (red) and 0.94 ± 0.06 (green) of the known depth"
  - label: "Planted dips of the TESS depth"
    value: "0 of 200 come out as shallow, in each colour"
  - label: "TIC 82202335 in ZTF"
    value: "23.9 ± 5.8 mmag (TESS 16.3)"
  - label: "TIC 82202335, place of the lost light"
    value: "within 1.0 ± 1.4 arcsec of the star in both sectors"
---

## Findings

**One of the three candidates, TIC 377390231, is probably not a planet. Its dips are much deeper in red light than in blue light. This points to a hidden pair of small red stars. TIC 82202335 passes two new tests. For TIC 224290890 we found nothing against the claim.**

| Star | Result |
|---|---|
| TIC 377390231 (1.68 days) | **Probably a hidden pair of stars** |
| TIC 82202335 (5.12 days) | Dips confirmed from the ground and on the right star; mass still open |
| TIC 224290890 (5.03 days) | On the right star in five of six sectors; no useful ground data |

**1. TIC 377390231: the dip changes with colour.** The entry measured the dips with TESS only, which sees mostly red and infrared light. We measured them in ZTF green and red light with the same clock and the same shape.

| Light | Depth (mmag) | Points in the dip |
|---|---|---|
| TESS (light of the entry) | **38.2 ± 1.3** | |
| ZTF red | **14.8 ± 4.6** | 30 |
| ZTF green | **9.2 ± 6.6** | 37 |

The two ZTF colours together differ from TESS by 6.3 sigma.

A dark planet blocks all colours almost equally. The edge of a star is a little redder and darker than its middle, but for this star that changes the depth by less than 20%. Here it changes by a factor of 2.6 and 4.

**2. What fits.** The lost light must be very red. We tested a simple picture: a red dwarf hides in the light of the orange star, and something covers part of the red dwarf.

| Picture | Misfit (chi-squared, 3 depths) |
|---|---|
| Planet in front of the bright star | 22.7 |
| Hidden M2 dwarf that loses 20% of its light | 6.3 |
| Hidden M3 dwarf that loses 36% | 2.5 |
| Hidden M4 dwarf that loses 94% | 0.1 |

To cover 20% or more of such a star, the other body must be at least about twice as wide as Jupiter. That is too large for a normal old planet, so it is probably another small star.

Gaia DR4 lists an orbit of about 5 years for this star. The entry mentions it as poorly constrained. A hidden companion on a wide orbit would explain it, but this orbit is too uncertain to be a proof.

**3. TIC 82202335.** The entry had only two TESS sectors and did not measure which pixels dim.

| Test | Result |
|---|---|
| Place of the lost light, sector 21 | 0.9 ± 1.4 arcsec from the star |
| Place of the lost light, sector 48 | 1.0 ± 1.2 arcsec from the star |
| Depth in ZTF, red and green | 26.5 ± 7.3 and 19.4 ± 9.6 mmag (TESS 16.3) |
| Gaia speeds, 14 valid ones | swing of 4.5 ± 3.4 km/s |

The dips are real and do not get weaker in blue light. The entry saw a weak hint of a heavy companion (7.7 ± 2.4 km/s). We used only the speeds that Gaia marks as valid. At random other periods, 9% of the tests give a swing as large as ours. So there is no real sign of a heavy companion, but a small star (about 10 km/s) is not excluded either.

## Controls

- **Real planets.** We measured eight known planets in the same way. ZTF gives 0.98 ± 0.04 of the known depth in red and 0.94 ± 0.06 in green. TIC 377390231 gives 0.39 ± 0.12 and 0.24 ± 0.17.
- **Planted dips.** We planted dips of the TESS depth at 200 other phases of the same ZTF light. They come out at 38.2 ± 4.6 (red) and 39.3 ± 6.6 (green). None is as shallow as the real one.
- **The clock.** Our own TESS light from the raw images shows the dips of 2020, 2022 and 2024 within 4 minutes of the clock. Most ZTF points are from the same years. A shift of up to 0.2 hours does not make the ZTF dip deeper than 15.5 mmag.
- **TESS depth without cleaning.** The raw images give 22 to 30 mmag, still about twice the ZTF depth. No light of neighbours was removed there, so the true depth is larger.
- **Gaia lists.** None of the three stars is in the DR4 tables of eclipsing binaries, transits or planet candidates. The entry had not checked these.

## Tests that did not work

- **First try with real planets.** Two of the eight, Qatar-9 b and Wendelstein-2 b, first came out much too shallow. The default clocks in the NASA table no longer hold in the ZTF years, and the listed depth of Wendelstein-2 b does not fit its size. With newer times, made without ZTF, both agree. We changed only these two.
- **Gaia light.** Three Gaia points of TIC 377390231 fall inside the dip. Two show 20 and 26 mmag, and one shows 3. The star also has a few low points outside the dips, so we draw no conclusion.
- **Odd and even dips.** In green light, even dips show 24 ± 7 mmag and odd dips 0 ± 6. This could mean two unlike stars and a true period of 3.36 days. But red light and TESS show no clear difference, so it is only a hint.
- **TIC 224290890.** ZTF has only three points inside its dips. Sectors 41 and 49 also list the star, but it is just off the chip. In sector 22 the lost light lies 13 ± 3 arcsec away; in the five other sectors it lies within 4 arcsec.

## Limits

- The ZTF dip of TIC 377390231 is only seen at about 3 sigma. The strong statement is that it is much shallower than in TESS, not its exact depth.
- The star types come from broad colour tables and are rough.
- We did not see the hidden star directly.
- A planet around TIC 82202335 or TIC 224290890 is still not proven.

## Next steps

- Take TIC 377390231 off lists for speed measurements of planets, or observe one dip in two colours first. In green light, the dip should almost vanish.
- A sharp image or an infrared spectrum of TIC 377390231 could show the red companion.
- Two or three precise speeds would settle TIC 82202335.
