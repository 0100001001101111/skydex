---
parent: koi-4501-neighbour-7d
id: the-faint-star-is-probably-like-the-sun
title: "The faint star beside KOI-4501 is probably like the Sun, so its companion is about as wide as Jupiter"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The main doubt was the unknown star. Its colour, its Gaia parallax and the shape of the dip together give 1.03 times the size of the Sun (0.93 to 1.49). Red dwarfs and red giants are ruled out. The object is about 0.95 Jupiters wide."
reproduce:
  command: cd findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/run.sh
      label: "Runs every test"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/tap.py
      label: "Gaia archive query"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/star.py
      label: "Colour of the faint star, check of the model"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/star.txt
      label: "Its output"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/star.csv
      label: "Colour from three pairs of filters"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/dip.py
      label: "Shape of the dip"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/dip.txt
      label: "Its output"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/size.py
      label: "Size of star and object, planted test"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/size.txt
      label: "Its output"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/size.csv
      label: "Result for every setting"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/p_before.csv
      label: "Plot: colour alone"
    - path: findings/followups/koi-4501-neighbour-7d/code/the-faint-star-is-probably-like-the-sun/p_after.csv
      label: "Plot: all tests"
  data_inputs: "Kepler light of the entry, Kepler-INT Survey colours, Gaia DR3 and DR4, Gaia Universe Model"
plot:
  mode: scatter
  x_label: "Radius of the star (suns)"
  y_label: "Chance (percent for each step of 0.1)"
  series:
    - label: "Colour and brightness only"
      color: "#9CA3AF"
      style: line
      points:
        - [0.35, 0.0]
        - [0.45, 0.01]
        - [0.55, 0.41]
        - [0.65, 1.17]
        - [0.75, 14.99]
        - [0.85, 31.44]
        - [0.95, 26.14]
        - [1.05, 10.6]
        - [1.15, 5.15]
        - [1.25, 3.03]
        - [1.35, 1.49]
        - [1.45, 0.94]
        - [1.55, 0.66]
        - [1.65, 0.83]
        - [1.75, 0.79]
        - [1.85, 0.77]
        - [1.95, 0.43]
        - [2.05, 0.12]
        - [2.15, 0.44]
        - [2.25, 0.02]
        - [2.35, 0.03]
        - [2.45, 0.0]
        - [2.55, 0.03]
        - [2.65, 0.13]
        - [2.75, 0.01]
        - [2.85, 0.0]
        - [2.95, 0.0]
        - [3.05, 0.11]
        - [3.15, 0.0]
        - [3.25, 0.08]
        - [3.35, 0.0]
        - [3.45, 0.01]
        - [3.55, 0.0]
        - [3.65, 0.0]
        - [3.75, 0.0]
        - [3.85, 0.0]
        - [3.95, 0.0]
    - label: "With parallax and shape of the dip"
      color: "#2563EB"
      style: line
      points:
        - [0.35, 0.0]
        - [0.45, 0.0]
        - [0.55, 0.0]
        - [0.65, 0.0]
        - [0.75, 0.2]
        - [0.85, 9.12]
        - [0.95, 32.97]
        - [1.05, 20.63]
        - [1.15, 10.37]
        - [1.25, 5.9]
        - [1.35, 2.98]
        - [1.45, 2.11]
        - [1.55, 1.52]
        - [1.65, 1.91]
        - [1.75, 2.37]
        - [1.85, 2.42]
        - [1.95, 1.52]
        - [2.05, 0.56]
        - [2.15, 3.21]
        - [2.25, 0.14]
        - [2.35, 0.22]
        - [2.45, 0.0]
        - [2.55, 0.37]
        - [2.65, 1.3]
        - [2.75, 0.07]
        - [2.85, 0.01]
        - [2.95, 0.0]
        - [3.05, 0.08]
        - [3.15, 0.0]
        - [3.25, 0.01]
        - [3.35, 0.0]
        - [3.45, 0.0]
        - [3.55, 0.0]
        - [3.65, 0.0]
        - [3.75, 0.0]
        - [3.85, 0.0]
        - [3.95, 0.0]
evidence:
  - label: "Size of the star"
    value: "1.03 suns (68%: 0.93 to 1.49; 95%: 0.85 to 2.18)"
  - label: "Size of the object"
    value: "0.95 Jupiters (68%: 0.83 to 1.48)"
  - label: "Chance that the object is over 2 Jupiters wide"
    value: "about 9% (3 to 15% for other settings)"
  - label: "Density of the star from the dip"
    value: "about 0.03 to 1.6 times the Sun"
  - label: "Distance"
    value: "about 6,000 parsecs"
---

## Findings

**The main doubt of the entry was the star: nobody knew its size. We tested it in three ways. The star is probably much like the Sun. So the object is about as wide as Jupiter, as the entry guessed.**

The entry took a star like the Sun as an assumption, because Gaia gives no distance. We asked which kinds of stars are still possible.

**1. Colour.** Gaia's colour of this star is not safe, because a star about 40 times brighter stands 3.8 arcsec away. The Kepler-INT Survey saw both stars apart, in images with a sharpness of 0.96 arcsec. We turned its colours into Gaia's colour with 561 to 1,582 real stars of the same field.

| Colour | Value | Gaia colour (BP-RP) |
|---|---|---|
| g - r | 0.822 | 1.12 |
| r - i | 0.544 | 1.13 |
| g - i | 1.366 | 1.13 |

With the dust in this direction, this fits a star of about 5,700 K. The Sun has 5,772 K.

**2. Parallax.** Gaia DR4 gives -0.19 ± 0.12 milliarcseconds. This is no distance, but it is a limit: a nearby small star would show a clear positive value.

**3. Shape of the dip.** A dip of this length on a 6.67-day orbit limits the density of the star.

| Density (suns) | Fit worse by (chi-squared) | Kind of star |
|---|---|---|
| 0.006 | 51 | Red giant |
| 0.016 | 22 | Small red giant |
| 0.10 | 0 | Subgiant |
| 0.63 | 0.8 | Like the Sun |
| 1.6 | 3.9 | Orange dwarf |
| 4.0 | 32 | Red dwarf |

**4. Together.** We used the Gaia Universe Model, a model of all stars in the Milky Way. We took its stars in this patch of sky and weighted each one by the three tests.

| | Middle | 68% range | 95% range |
|---|---|---|---|
| Star (suns) | **1.03** | 0.93 to 1.49 | 0.85 to 2.18 |
| Object (Jupiters) | **0.95** | 0.83 to 1.48 | 0.76 to 4.19 |

The entry gave 9 to 13 Earth radii, or 0.8 to 1.2 Jupiters. Our middle value agrees, but the range to larger sizes is wider. There is a 16% chance that the star has already begun to swell and is over 1.5 times as wide as the Sun. In about 9% of the cases, the object is more than 2 Jupiters wide and cannot be a planet.

## Controls

- **Other settings.** We changed the dust, the colour error, the parallax error and the shape of the orbit, used the raw light, and left out one test at a time. The star stays between 0.97 and 1.12 suns, and the object between 0.88 and 1.03 Jupiters. The chance of more than 2 Jupiters stays between 3 and 15%.
- **Planted stars.** We took 400 model stars of known size, added noise and ran the same steps. The true size was inside the 68% range in 259 cases (65%). It was inside the 95% range in 356 cases (89%). So our 95% ranges are a little too narrow. The middle value also comes out about 8% too small on average.
- **The model against the real sky.** The model has too little dust: its stars are 0.09 to 0.13 magnitudes bluer than real stars of this field. We corrected for this with 0.12. It also has about a quarter more stars than the real field.
- **Not a pair with KOI-4501.** The two stars move in opposite directions on the sky, so the faint star does not belong to the bright one.

## Limits

- The three tests are not all equally strong. Most of the information comes from the colour and from the way stars are spread in the Milky Way model.
- We used the light around the dips that the entry published, and its result that the faint star loses 0.95% of its light. We did not measure the Kepler pixels again.
- Brown dwarfs and the smallest stars are as wide as Jupiter. Our test gives a size, not a mass.
- We did not test two equal stars that graze each other every 13.35 days, or a hidden third star.

## Next steps

- One spectrum of the faint star would settle its type. At magnitude 19, a large telescope can do this in a short time, but the bright neighbour must stay out of the slit.
- A few speeds with a precision of 1 to 2 km/s could rule out a small star as the companion.
