---
parent: phl-1494
id: second-fade-is-real-and-copies-the-first
title: "The second fade is real, and so far it is a copy of the first one, about seven years later"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The fade that began in 2025 passes every camera test and is still there at the end of October 2026. At the same time after the drop, both fades are equally deep within 0.01 mag, so this white dwarf may repeat about every seven years."
reproduce:
  command: cd findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/run.sh
      label: "Runs every test"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/cut.py
      label: "Downloads the image cutouts"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/phot.py
      label: "Brightness from the pixels"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/ana.py
      label: "Change by season, colour and circle size"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/ana.txt
      label: "Its output"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/season.csv
      label: "The same as a table"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/look.py
      label: "ZTF light curve and fit quality"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/look.txt
      label: "Its output"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/blue.py
      label: "Other blue stars and nearest neighbours"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/blue.txt
      label: "Its output"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/two.py
      label: "The two fades side by side"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/two.txt
      label: "Its output"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/ps1get.py
      label: "Downloads the Pan-STARRS measurements"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/early.py
      label: "Search for an earlier fade"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/early.txt
      label: "Its output"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/p_first.csv
      label: "Plot: first fade"
    - path: findings/followups/phl-1494/code/second-fade-is-real-and-copies-the-first/p_second.csv
      label: "Plot: second fade"
  data_inputs: "ZTF images and light curves (IRSA); Gaia DR4 source table and epoch photometry; Pan-STARRS DR2 detections"
plot:
  mode: scatter
  x_label: "Days since the drop"
  y_label: "Fainter by (hundredths of a magnitude, green light)"
  series:
    - label: "First fade (2018)"
      color: "#2855A7"
      style: points
      points:
        - [67.0, 7.0]
        - [112.0, 7.04]
        - [157.0, 5.43]
        - [202.0, 7.11]
        - [247.0, 6.1]
        - [292.0, 6.52]
        - [472.0, 5.21]
        - [517.0, 3.09]
        - [562.0, 4.98]
        - [607.0, 4.92]
        - [652.0, 0.76]
        - [832.0, 3.45]
        - [877.0, 3.14]
        - [922.0, 2.89]
        - [967.0, 2.28]
        - [1012.0, 3.87]
        - [1192.0, 1.43]
        - [1237.0, 2.01]
        - [1282.0, 1.9]
        - [1372.0, 1.08]
        - [1552.0, 1.75]
        - [1597.0, 1.43]
        - [1642.0, 1.18]
        - [1687.0, -0.14]
        - [1732.0, 0.31]
        - [1912.0, 0.74]
        - [1957.0, 0.27]
        - [2002.0, 0.13]
        - [2047.0, 1.59]
        - [2092.0, -0.51]
    - label: "Second fade (2025)"
      color: "#C2410C"
      style: points
      points:
        - [112.0, 6.4]
        - [157.0, 7.13]
        - [202.0, 6.51]
        - [247.0, 5.94]
        - [472.0, 5.57]
        - [517.0, 4.6]
evidence:
  - label: "Second fade, green"
    value: "+0.064, +0.068 and +0.051 mag in three periods from August 2025 to October 2026 (each +- 0.006)"
  - label: "Camera effect"
    value: "excluded: same drop in circles of four sizes, normal star shape, 9 neighbours and 18 blue stars steady"
  - label: "Near-infrared (i), not used before"
    value: "+0.044 +- 0.015 mag"
  - label: "First against second fade, green"
    value: "0.067 / 0.068, 0.063 / 0.065 and 0.047 / 0.051 mag at the same time after the drop"
  - label: "Time between the drops"
    value: "7.0 years (6.6 to 7.4)"
---

## Findings

**The second fade of PHL 1494 is real. The entry calls it less certain because it rests mostly on one part of the ZTF camera. We tried to explain it as a camera effect and could not. New: so far it follows the first fade almost exactly, about seven years later.**

We chose this test because the fade of another white dwarf, [SDSS J0239+2656](https://skydex.org/wdj0239p2656-fade-2024-2025), turned out to be a camera effect. There a neighbour dimmed too, the stars were smeared, and wide circles showed no change. None of this happens here.

**1. The fade is in the pixels.** We measured the star in 332 ZTF images against 9 comparison stars, relative to autumn 2024 to early 2025. Plus means fainter, in magnitudes.

| | Aug to Oct 2025 | Oct 2025 to Feb 2026 | Jul to Oct 2026 |
|---|---|---|---|
| Green, circle of 1.5 pixels | +0.061 ± 0.005 | +0.079 ± 0.007 | +0.058 ± 0.006 |
| Green, 2.5 pixels | +0.064 ± 0.005 | +0.068 ± 0.006 | +0.051 ± 0.005 |
| Green, 4 pixels | +0.078 ± 0.006 | +0.063 ± 0.006 | +0.059 ± 0.006 |
| Red, 2.5 pixels | +0.063 ± 0.007 | +0.068 ± 0.007 | +0.048 ± 0.007 |
| Red, 4 pixels | +0.065 ± 0.006 | +0.070 ± 0.007 | +0.045 ± 0.007 |

Ten other stars, measured the same way in circles of up to 4 pixels, are never fainter by more than 0.016 mag. The last images are from 27 and 28 October 2026, three weeks later than those of the entry. The star is still faint in them.

**2. The star's shape is normal.** The number with which ZTF rates the fit of the star's shape hardly changes (factor 1.0 in green, 1.1 in red). In the false case it went up by a factor of about two.

**3. Neighbours and other blue stars stay constant.** The nine nearest stars on the same part of the chip do not follow. Neither do 18 other blue stars within 4 degrees: the largest drop among them is 0.02 mag.

**4. A third colour.** The entry did not use ZTF's near-infrared images (i band). The star is 0.044 ± 0.015 mag fainter there than before the drop. This is weaker than in the other colours, but it points the same way.

**5. New: the second fade copies the first.** We set the drop to the middle of each gap in the data (10 May 2018 and 16 May 2025) and compared the two at the same number of days after it. Both are measured against the level of 2024-25.

| Days after the drop | First, green | Second, green | First, red | Second, red |
|---|---|---|---|---|
| 60 to 200 | +0.067 ± 0.006 | +0.068 ± 0.003 | +0.067 ± 0.005 | +0.067 ± 0.005 |
| 200 to 330 | +0.063 ± 0.006 | +0.065 ± 0.004 | +0.052 ± 0.006 | +0.063 ± 0.009 |
| 440 to 560 | +0.047 ± 0.007 | +0.051 ± 0.005 | +0.046 ± 0.006 | +0.048 ± 0.006 |

So both have the same depth, about the same depth in green and red, and the same slow return. The drops are 7.0 years apart (6.6 to 7.4, because of the gaps). Two events do not prove a cycle, but they make one worth testing.

**6. What the third year should look like.** If the copy continues, the star should be fainter than in 2024-25 by:

| Period | Green |
|---|---|
| December 2026 to early 2027 | about 0.03 mag |
| July 2027 to March 2028 | about 0.03 mag |
| Autumn 2028 | about 0.02 mag |

A third drop would then come between late 2031 and the end of 2032.

## Controls

- **An earlier fade?** A cycle of seven years would put a drop at about 2011. Pan-STARRS has only a few images from then, and they disagree. In red the star is 0.08 mag fainter in November 2010, and in z 0.06 mag fainter in January 2011. In green it is not fainter in November 2011. Each value rests on two images. This test is inconclusive.
- **Early Gaia data.** Gaia has the star 0.026 ± 0.005 mag fainter in 2014.6 to 2015.3 than in 2016.5 to 2018.2. That could be the end of an earlier fade, but Gaia's early calibration is less reliable. The entry makes no claim about it, and neither do we.

## Limits

- All images of the second fade come from one part of the ZTF camera. Our tests exclude blur and errors that affect other stars too. The ASAS-SN data in the entry support the fade independently; we did not repeat them.
- The first fade is taken from ZTF's own light curve, the second from our pixel measurement. ZTF's light curve gives 0.062 ± 0.006 for the first months of the second fade, in both colours.
- The comparison in time depends on where in the gaps the drops happened (up to 60 days for the first and 90 for the second).
- In red light, circles of 4 pixels and more scatter strongly from image to image. The errors are robust ones that ignore single outliers.
- An error in our first version (reference season not set to zero) was found and corrected before publication.

## Next steps

- Follow the star through 2027 and compare it with the table above.
- Look at photographic plates or other archives for drops around 2011 and 2004.
- The other hot white dwarfs with slow fades should be checked for repeats of the same shape.
