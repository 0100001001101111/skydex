---
parent: wdj0239p2656-fade-2024-2025
id: the-fade-is-a-camera-effect-a-neighbour-shares-it
title: "The fade is a camera effect: an unrelated star 50 arcseconds away dims by the same amount in the same months"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The white dwarf did not fade. In the same ZTF images a brighter neighbour drops by the same 0.10 mag, both stars are smeared out, and in wide circles that catch all the light the white dwarf stays constant."
reproduce:
  command: cd findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/run.sh
      label: "Runs every test"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/pairlc.py
      label: "White dwarf and two neighbours, ZTF light curves"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/pairlc.txt
      label: "Its output"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/cut.py
      label: "Downloads the image cutouts"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/phot.py
      label: "Brightness from the pixels"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/ana.py
      label: "Change by circle size"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/ana.txt
      label: "Its output"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/shape.py
      label: "Width of the stars"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/shape.txt
      label: "Its output"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/cats.py
      label: "Downloads the star lists of ZTF"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/spot.py
      label: "Every star of the chip quarter"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/spot.txt
      label: "Its output"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/blue.py
      label: "Other blue stars"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/blue.txt
      label: "Its output"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/place.py
      label: "Place on the chip"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/place.txt
      label: "Its output"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/p_W.csv
      label: "Plot: white dwarf"
    - path: findings/followups/wdj0239p2656-fade-2024-2025/code/the-fade-is-a-camera-effect-a-neighbour-shares-it/p_A.csv
      label: "Plot: neighbour"
  data_inputs: "ZTF light curves, science images and star lists from IRSA; Gaia DR4 source table"
plot:
  mode: scatter
  x_label: "Days since 31 October 2024"
  y_label: "Fainter by (hundredths of a magnitude, green light)"
  series:
    - label: "White dwarf"
      color: "#2855A7"
      style: points
      points:
        - [-99.0, -0.69]
        - [-89.0, 0.07]
        - [-69.0, -1.5]
        - [-59.0, -0.02]
        - [-49.0, -0.23]
        - [-39.0, 1.53]
        - [-19.0, 0.04]
        - [-9.0, 0.55]
        - [1.0, 7.53]
        - [11.0, 11.95]
        - [21.0, 11.12]
        - [31.0, 11.92]
        - [41.0, 12.37]
        - [51.0, 7.56]
        - [61.0, 10.37]
        - [111.0, 5.75]
        - [121.0, 7.7]
        - [291.0, 0.71]
        - [301.0, 0.35]
        - [311.0, 2.57]
        - [321.0, 0.8]
        - [331.0, 2.21]
        - [341.0, -0.01]
        - [351.0, 0.68]
    - label: "Neighbour 50 arcsec away"
      color: "#C2410C"
      style: points
      points:
        - [-99.0, -1.57]
        - [-89.0, -0.31]
        - [-69.0, 1.11]
        - [-59.0, 0.19]
        - [-49.0, -1.26]
        - [-39.0, 0.4]
        - [-19.0, 0.21]
        - [-9.0, -0.5]
        - [1.0, 4.99]
        - [11.0, 10.4]
        - [21.0, 11.98]
        - [31.0, 11.87]
        - [41.0, 10.73]
        - [51.0, 9.42]
        - [61.0, 10.78]
        - [111.0, 9.5]
        - [121.0, 6.62]
        - [291.0, 0.22]
        - [301.0, 0.16]
        - [311.0, 0.44]
        - [321.0, -0.28]
        - [331.0, 0.62]
        - [341.0, 1.06]
        - [351.0, 1.1]
evidence:
  - label: "White dwarf, green light"
    value: "0.097 mag fainter (ZTF catalogue, November 2024 to February 2025)"
  - label: "Neighbour, same images"
    value: "0.099 mag fainter; difference -0.001 +- 0.007 mag"
  - label: "Wide circle in the images"
    value: "white dwarf changes by -0.002 +- 0.013 mag in November and December 2024"
  - label: "Shape"
    value: "fit quality of ZTF gets 1.9 times worse for the white dwarf and 1.8 times for the neighbour"
  - label: "Why it was missed"
    value: "the neighbour is 2.5 mag brighter, outside the brightness range of the comparison stars"
---

## Findings

**The white dwarf did not fade. For about four months, ZTF smeared out the stars at this one place on its camera, and the catalogue then missed part of their light. An unrelated star 50 arcseconds away "fades" by the same amount at the same time.**

**1. A neighbour does the same.** We looked at the two brighter stars closest to the white dwarf, in the same ZTF images (green light).

| Period | White dwarf | Star A, 50″ away | Star B, 48″ away |
|---|---|---|---|
| 1 to 16 November 2024 | +0.118 ± 0.022 | +0.099 ± 0.025 | +0.040 ± 0.011 |
| to 16 December | +0.111 ± 0.018 | +0.119 ± 0.011 | +0.047 ± 0.006 |
| to 25 January 2025 | +0.090 ± 0.008 | +0.104 ± 0.005 | +0.041 ± 0.014 |
| to 6 March | +0.058 ± 0.022 | +0.085 ± 0.013 | +0.050 ± 0.034 |
| From mid-July 2025 | +0.007 ± 0.004 | +0.005 ± 0.002 | +0.008 ± 0.004 |

Plus means fainter, in magnitudes, against July to October 2024. Star A is Gaia DR4 126967655701524096 (G 14.2). Before the event it was steady to about 0.001 mag for six years. The Gaia distances show that the stars are not related.

Over the whole event the white dwarf is 0.097 mag fainter and star A 0.099. The difference in the same images is −0.001 ± 0.007 mag. In red light the two drop by 0.054 and 0.065. Even the ups and downs from one image to the next agree during the event (correlation 0.75 in green), but not before it (0.04).

**2. The light is smeared, not lost.** We measured the stars in the images ourselves, with circles of different size.

| Circle radius | Change of the white dwarf, November and December 2024, green |
|---|---|
| 1.5 pixels | +0.052 ± 0.010 mag |
| 4 pixels | −0.002 ± 0.013 mag |
| 6 pixels | −0.016 ± 0.014 mag |

A real fade of 0.10 mag would be the same in every circle. In the wide ones it is excluded at more than 7 sigma. ZTF's catalogue fits a fixed star shape to each image, so it loses light when the shape at one spot differs from the shape elsewhere.

**3. ZTF's own quality number shows it.** The number "chi" says how badly the shape fits. For the white dwarf it rises from about 0.6 to 1.3. In the full star lists it gets 1.9 times worse for the white dwarf and 1.8 times worse for star A.

**4. The spot is small.** We checked about 1,300 stars in the same quarter of the chip. Most change by less than 0.01 mag, also beyond about 60 arcseconds from the white dwarf. Only 5 look fainter by more than 0.05 mag in November and December, and two of these five are the white dwarf and star A, side by side.

**5. Why the entry missed it.** Its method compares only with stars within 1.5 mag of the target and within 5 arcminutes. Star A is 2.5 mag brighter, so it was left out. The other comparison stars lie outside the spot. The check was sensible, but the flaw was smaller than its grid of stars. The entry's own table holds a hint: a star 118 arcseconds away gets brighter by 0.098 mag in green and 0.074 in red in the same months. The entry only says that no neighbour changes as much as 0.015 mag.

## Controls

- **Colour.** The white dwarf is much bluer than its neighbours. That is not the reason: 28 other blue stars in the field, with two on the same quarter of the chip, stay constant to about 0.02 mag.
- **Other field.** ZTF also saw the star in field 1650, on another chip. There are no useful measurements from there during the event, so this test is missing.
- **After the event.** The white dwarf, star A and their shapes are all back to normal by mid-July 2025.

## Limits

- We do not know what caused the smearing. The place on the chip stayed nearly the same through these months, but we did not check other fields at that place.
- In red light the wide circles are too noisy to decide alone (−0.002 ± 0.032 mag). There the case rests on star A.
- A fade of less than about 0.03 mag cannot be excluded.

## Next steps

- The entry should be marked as a camera effect. The same event should be removed from the two automatic lists that flagged this star.
- Searches for shallow fades in ZTF should check "chi", and should compare with the nearest stars even if they are much brighter.
