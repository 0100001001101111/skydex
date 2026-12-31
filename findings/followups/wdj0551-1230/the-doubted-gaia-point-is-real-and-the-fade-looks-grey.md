---
parent: wdj0551-1230
id: the-doubted-gaia-point-is-real-and-the-fade-looks-grey
title: "The doubted Gaia point is real: the fade lasted at least 182 days, and it did not turn the star bluer"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The Gaia pass of 17 September 2014, which the entry set aside as noisy, is good: 54 comparison stars show nothing wrong in it. The fade therefore lasted at least 182 days. Blue and red light fell by similar amounts, and the star is as steady as other stars outside the fade."
reproduce:
  command: cd findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/run.sh
      label: "Runs every test"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/gaia.py
      label: "Gaia DR4 single passes"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/cmp.csv
      label: "Comparison stars"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/ana_tools.py
      label: "Reads the Gaia files"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/ana.py
      label: "Every pass of the event, with comparison stars"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/ana.txt
      label: "Its output"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/col2.py
      label: "Colour from BP and RP"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/col2.txt
      label: "Its output"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/quiet.py
      label: "Flicker and cycles at normal light"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/quiet.txt
      label: "Its output"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/colour.py
      label: "Joint colour fit that failed its own check"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/colour.txt
      label: "Its output"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/p_gaia.csv
      label: "Plot: white dwarf, Gaia"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/p_cmp.csv
      label: "Plot: comparison stars, Gaia"
    - path: findings/followups/wdj0551-1230/code/the-doubted-gaia-point-is-real-and-the-fade-looks-grey/p_ps.csv
      label: "Plot: white dwarf, Pan-STARRS"
  data_inputs: "Gaia DR4 single-pass photometry; Pan-STARRS values from the table of the entry; Gentile Fusillo et al. 2021 white dwarf catalogue"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Change in brightness (mag, fainter is negative)"
  series:
    - label: "White dwarf, Gaia G"
      color: "#2563EB"
      style: points
      points:
        - [2014.7108, -0.562]
        - [2014.809, -0.878]
        - [2014.8092, -0.913]
        - [2015.13, -0.345]
        - [2015.1302, -0.494]
        - [2015.2087, -0.399]
        - [2015.2089, -0.344]
        - [2015.5526, 0.003]
        - [2015.5528, -0.007]
        - [2015.5533, -0.021]
        - [2015.5725, 0.017]
        - [2015.5727, -0.001]
        - [2015.5732, 0.006]
        - [2015.5734, -0.009]
        - [2015.6889, 0.013]
        - [2015.7729, 0.001]
        - [2015.7731, 0.033]
        - [2015.8381, -0.005]
        - [2015.8386, 0.019]
        - [2016.1596, 0.007]
        - [2016.1598, -0.072]
        - [2016.2473, 0.013]
        - [2016.5767, 0.019]
        - [2016.6143, -0.012]
        - [2016.6145, 0.011]
    - label: "White dwarf, Pan-STARRS g, r, i, z"
      color: "#15803D"
      style: points
      points:
        - [2013.7689, 0.015]
        - [2013.982, 0.013]
        - [2014.042, 0.001]
        - [2014.0475, -0.002]
        - [2014.2088, -0.093]
        - [2014.8231, -0.532]
        - [2014.8286, -0.602]
        - [2014.8418, -0.749]
        - [2015.0195, -0.544]
    - label: "Comparison stars, Gaia G (median)"
      color: "#9CA3AF"
      style: points
      points:
        - [2014.7108, 0.008]
        - [2014.809, 0.004]
        - [2014.8092, 0.012]
        - [2015.13, -0.005]
        - [2015.1302, -0.004]
        - [2015.2087, 0.001]
        - [2015.2089, -0.008]
        - [2015.5526, 0.002]
        - [2015.5528, -0.002]
        - [2015.5533, 0.005]
        - [2015.5725, -0.002]
        - [2015.5727, -0.0]
        - [2015.5732, 0.001]
        - [2015.5734, -0.0]
        - [2015.6889, -0.005]
        - [2015.7729, -0.006]
        - [2015.7731, -0.002]
        - [2015.8381, -0.0]
        - [2015.8386, 0.001]
        - [2016.1596, -0.002]
        - [2016.1598, -0.006]
        - [2016.2473, -0.002]
        - [2016.5767, -0.002]
        - [2016.6143, -0.001]
        - [2016.6145, -0.0]
evidence:
  - label: "17 September 2014, white dwarf"
    value: "0.56 mag fainter"
  - label: "17 September 2014, 54 comparison stars"
    value: "median 0.01 mag, scatter 0.02, largest 0.09"
  - label: "Length of the fade"
    value: "at least 182 days, at most 491"
  - label: "Light left in the fade: G, blue, red"
    value: "64%, 61%, 57% (average of 6 passes)"
  - label: "Blue minus red share"
    value: "0.04 ± 0.12 (grey 0.03, normal dust -0.14)"
  - label: "Scatter outside the fade"
    value: "0.013 mag; 21 similar stars 0.013"
---

## Findings

**The fade of this white dwarf started earlier than the entry could say for sure. The Gaia pass of 17 September 2014, which it set aside, is a good measurement. The fade also shows no change of colour, and the star is quiet at all other times.**

We used the single Gaia DR4 passes of the star and of 55 comparison stars within 0.2 degrees, with G between 18.4 and 19.5.

**1. The doubted point is real.** The entry left out the pass of 17 September 2014 because it falls in a noisy stretch of the mission. In that same pass Gaia also measured 54 of the comparison stars.

| Date | White dwarf (mag fainter) | Comparison stars: median, scatter, largest |
|---|---|---|
| 17 September 2014 | **0.56** | -0.01, 0.02, 0.09 |
| 23 October 2014 | 0.88 and 0.91 | 0.00 and -0.01, 0.02, 0.10 |
| 17 February 2015 | 0.35 and 0.49 | 0.01 and 0.00, 0.02, 0.16 |
| 18 March 2015 | 0.40 and 0.34 | 0.00 and 0.01, 0.03, 0.14 |

So the fade lasted at least 182 days (17 September 2014 to 18 March 2015), as the two earlier reports said, and not only 146. The upper limit of 491 days stays.

There is also a hint of an even earlier start. In the table of the entry, Pan-STARRS has the star 0.09 ± 0.02 mag faint in the i filter on 18 March 2014. The four earlier nights in that filter lie between 0.06 mag brighter and 0.01 mag fainter. The entry counts this night as normal. If it belongs to the fade, the fade lasted a full year. One night is not enough to say so.

**2. No sign that the star turned bluer.** An earlier report, quoted in the entry, set the star aside partly because it became bluer in the dip. We compared the blue (BP) and red (RP) light of the six passes that have both.

| | Light left, blue | Light left, red | Blue minus red |
|---|---|---|---|
| Measured | 61% | 57% | 0.04 |
| Expected if grey | 67% | 64% | 0.03 ± 0.12 |
| Expected for normal interstellar dust | 60% | 74% | -0.14 ± 0.11 |

A grey fade fits. Normal dust is 1.6 sigma away, so it is not excluded. Very small grains, which redden light more, are 2.9 sigma away.

**3. The star is quiet outside the fade.** Gaia DR4 lists it as a possible cataclysmic variable, a white dwarf that takes gas from a companion. Such stars usually flicker.

- From 2015 on, its brightness scatters by 0.013 mag. For 21 stars of the same brightness the value is also 0.013 (0.009 to 0.018).
- We find no convincing cycle between 0.8 and 480 hours. The best one, at 5.7 hours, is only just above the 95% level of shuffled data. We found 35 of 40 planted cycles of 0.012 mag.
- The white dwarf catalogue of 2021 fits it as a normal single white dwarf of about 17,000 K and 0.9 solar masses.

This speaks against gas flowing onto the star in those years. If the light comes from the white dwarf alone, then switching off such a flow cannot remove more than half of it. Something in front of the star fits better, for example a cloud of large grains.

## Controls

- **Comparison stars** were measured in the same passes, at the same place in the sky.
- **Colour test:** the errors come from 20,000 random draws of the star's own normal passes. The blue and red values of Gaia are very noisy at this brightness, and passes with a red value more than twice too high were left out of the draws.
- **A test that failed.** We also tried to join the Gaia and Pan-STARRS points in one colour fit with a smooth curve in time. Planted fades came back with the wrong colour (0.5 to 0.7 too high in the slope), and the two surveys disagreed. We do not use it.

## Limits

- Inside the visit of 17 February 2015 the star changed by 0.15 mag in 1.8 hours, but the first of the two readings has an error of 0.09 mag. This is only 1.6 sigma, so it does not show fast changes.
- The colour test covers mostly the shallower part of the fade. At the deepest point only one pass has blue and red values.
- Gaia has only 108 passes at normal light. Slow or rare flickering could be missed.
- The mass and temperature assume a normal atmosphere and have large errors (3,000 to 5,000 K).
- The cause of the fade stays open.

## Next steps

- A spectrum. Lines in emission would show a gas flow; metal lines would point to debris around the star.
- Continued monitoring in two colours, so that a second fade can be measured while it happens.
