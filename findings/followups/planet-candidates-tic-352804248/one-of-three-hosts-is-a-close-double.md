---
parent: planet-candidates-tic-352804248
id: one-of-three-hosts-is-a-close-double
title: "TIC 423270845 is very probably a close double star, so its planet is larger or not a planet"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "Gaia DR4 passes show that TIC 423270845 is very probably two stars less than about 0.1 arcsec apart. Its planet would be 1.2 to 1.5 Jupiters wide, or something larger around the fainter star. Two of the three dips are confirmed; the lead one is still seen only by TESS."
reproduce:
  command: cd findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/run.sh
      label: "Runs every test"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/tap.py
      label: "Gaia archive queries"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/ap.py
      label: "Path and parallax from single Gaia passes"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/fov.py
      label: "Telescope test"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/fov.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/getnb.py
      label: "Fetches comparison stars"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/ctl.py
      label: "Telescope test on comparison stars"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/ctl.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/ctl_out.csv
      label: "Comparison stars, all values"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/koi1.py
      label: "Kepler doubles: list and Gaia rows"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/koi2.py
      label: "Kepler doubles: Gaia flags"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/koi.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/koi_flags.csv
      label: "Kepler doubles, all values"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/indip.py
      label: "Light centre in the dips"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/indip.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/hosts.py
      label: "Sizes with a second star"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/hosts.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/light.py
      label: "TESS light"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/lens.py
      label: "Dip lengths"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/lens.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/aper.py
      label: "Lead star: other apertures"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/aper.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/ground.py
      label: "Dips in Gaia and ZTF"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/ground.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/asas.py
      label: "Dips in ASAS-SN"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/asas.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/speed.py
      label: "Speed limits"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/speed.txt
      label: "Its output"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/p_t1.csv
      label: "Plot: telescope 1"
    - path: findings/followups/planet-candidates-tic-352804248/code/one-of-three-hosts-is-a-close-double/p_t2.csv
      label: "Plot: telescope 2"
  data_inputs: "Gaia DR4 epoch astrometry, photometry and radial velocities (ESA), TESS full-frame images (MAST), ZTF (IRSA), ASAS-SN Sky Patrol V3, Furlan et al. 2017 (VizieR J/AJ/153/71)"
plot:
  mode: scatter
  x_label: "Scan direction (degrees)"
  y_label: "Position error left over (mas)"
  series:
    - label: "Gaia telescope 1"
      color: "#DC2626"
      style: points
      points:
        - [143.743, 0.085]
        - [18.063, -0.004]
        - [179.997, 0.328]
        - [167.867, 0.35]
        - [111.701, -0.325]
        - [174.727, 0.245]
        - [172.632, 0.216]
        - [115.56, 0.438]
        - [141.439, 0.264]
        - [9.75, -0.123]
        - [15.067, 0.381]
        - [135.384, 0.168]
        - [168.571, 0.053]
        - [138.314, 0.228]
        - [14.24, 0.229]
        - [110.938, 0.488]
        - [175.778, 0.307]
        - [139.323, 0.159]
        - [143.435, 0.693]
        - [2.106, 0.359]
        - [156.634, 0.442]
        - [3.157, 0.432]
        - [112.104, 0.447]
        - [176.832, 0.271]
        - [129.867, 0.117]
        - [4.206, 0.405]
        - [113.765, 0.412]
        - [119.755, 0.329]
        - [21.793, -0.152]
        - [177.887, 0.294]
        - [121.162, -0.042]
        - [166.864, 0.788]
        - [175.123, 0.332]
        - [6.521, 0.139]
        - [170.612, 0.246]
        - [178.942, 0.265]
        - [156.588, 0.669]
        - [1.232, 0.269]
        - [142.435, 0.317]
        - [156.68, 0.512]
        - [138.219, 0.489]
        - [1.052, 0.294]
        - [137.271, 0.483]
        - [179.562, 0.319]
        - [169.594, 0.202]
    - label: "Gaia telescope 2"
      color: "#2563EB"
      style: points
      points:
        - [6.905, -0.283]
        - [156.601, 0.111]
        - [141.732, -0.291]
        - [178.628, -0.228]
        - [138.611, -0.201]
        - [170.912, -0.287]
        - [143.494, -0.762]
        - [1.793, -0.189]
        - [176.519, -0.298]
        - [172.322, -0.253]
        - [156.648, 0.095]
        - [115.492, -0.019]
        - [110.585, 0.074]
        - [4.942, -0.074]
        - [179.684, -0.15]
        - [111.537, -0.438]
        - [22.733, 0.16]
        - [9.997, -0.347]
        - [110.701, -0.318]
        - [119.997, -0.038]
        - [113.954, -0.008]
        - [121.358, -0.5]
        - [20.595, -0.099]
        - [174.415, -0.288]
        - [177.573, -0.359]
        - [15.236, 0.088]
        - [19.028, -0.312]
        - [111.068, 0.14]
        - [156.555, 0.096]
        - [169.894, -0.346]
        - [9.157, -0.36]
        - [21.631, 0.181]
        - [20.851, 0.209]
        - [166.155, -0.039]
        - [3.895, 0.246]
        - [21.663, -0.378]
        - [165.147, 0.204]
        - [139.622, -0.515]
        - [179.831, -0.203]
        - [143.732, 0.115]
        - [142.729, 0.097]
        - [173.367, -0.217]
        - [0.739, -0.138]
        - [168.873, -0.2]
        - [129.676, -0.282]
        - [136.605, -0.153]
        - [2.845, -0.204]
        - [175.466, -0.195]
        - [137.55, -0.187]
        - [112.103, 0.154]
        - [167.161, -0.159]
        - [135.677, -0.12]
        - [174.904, 0.067]
        - [14.135, -0.269]
evidence:
  - label: "TIC 423270845, Gaia images unlike one star"
    value: "64% (2 of 230 similar stars are as high)"
  - label: "TIC 423270845, step between Gaia telescopes"
    value: "0.41 ± 0.05 mas (40 clean stars: at most 0.05)"
  - label: "TIC 423270845, dip in Gaia"
    value: "1.59 ± 0.09%"
  - label: "TIC 91027771, dip in Gaia"
    value: "0.78 ± 0.10%"
  - label: "TIC 352804248, dip in ASAS-SN"
    value: "0.13 ± 0.21% (cannot decide)"
---

## Findings

**The dips of TIC 423270845 and TIC 91027771 are real. But TIC 423270845 is very probably two stars, less than about 0.1 arcsec apart. So the size of its planet and its mass limit both need a second look. For the lead star, TIC 352804248, no other telescope that we tried can confirm or reject the dip.**

### TIC 423270845 is very probably a close double star

The entry already warned that another star may hide in the light, because Gaia's position fit is poor (RUWE 2.1). We tested this with the single passes in Gaia DR4. Three signs agree:

| Test | TIC 423270845 | Comparison |
|---|---|---|
| Passes in which the image does not look like one star | 64% | middle value 0% for 230 stars of like brightness within 1.2 degrees; 2 are as high |
| Position error left after a straight path and parallax | 0.30 mas | middle value 0.006 mas for 40 clean stars; highest 0.14 |
| Difference between Gaia's two telescopes | 0.41 ± 0.05 mas | highest 0.05 mas for the same 40 stars |

The last test is the clearest. Gaia looks through two telescopes with slightly different optics. For a single star they agree. For a blurred double image they do not, and the difference depends on the direction of the scan. Here the difference is largest along position angle 153 degrees. Gaia's own measure of the stretched image gives 157 degrees, from the shape of the image and not from its position.

**How close is the second star?** We looked at real doubles that were found with sharp images around Kepler stars (Furlan et al. 2017). Five of them look like this star to Gaia: 35 to 90% bad images, and never a second peak.

| Star | Separation | Brightness difference | Bad images | RUWE |
|---|---|---|---|---|
| KOI-5971 | 0.04" | 0.7 mag | 39% | 5.3 |
| KOI-2124 | 0.06" | 0.2 mag | 51% | 3.9 |
| KOI-307 | 0.08" | 0.3 mag | 45% | 10.9 |
| KOI-5545 | 0.08" | 0.5 mag | 75% | 9.2 |
| KOI-112 | 0.11" | 1.8 mag | 42% | 13.8 |

So the hidden star is probably 0.04 to 0.11 arcsec away and gives roughly 16 to 45% of the light. This is an estimate from five examples, not a measurement. All five have a higher RUWE than this star.

### What this means for the planet

| If the dip is on | Radius of the object | Gaia mass limit |
|---|---|---|
| the brighter star | about 1.2 to 1.5 Jupiters (1.1 without a second star) | mostly still useful, but the second star's light weakens it |
| the fainter star | about 1.6 to 2.0 Jupiters | does not apply |

We cannot tell which star is crossed. The dip lasts 2.65 to 2.71 ± 0.05 hours. The longest dip expected is about 2.8 hours on the brighter star and 2.6 to 2.9 hours on the fainter one. Four Gaia passes fall in a dip, and the light centre moves by only -0.24 ± 0.14 mas along the line of the double. If the second star were about 0.11 arcsec away and dimmed itself, the shift would be 0.9 to 1.5 mas, which we do not see. At 0.04 arcsec it would be 0.3 to 0.5 mas, which we cannot exclude.

A planet is still possible. A small star or brown dwarf around the fainter star is also possible.

### The dips in other telescopes

Our own fit, with the entry's clock. In every row with a detection, none of about 2,000 other start moments gave a dip as strong.

| Light | TIC 423270845 | TIC 91027771 | TIC 352804248 |
|---|---|---|---|
| Gaia, white | 1.59 ± 0.09% | 0.78 ± 0.10% | no visit in a dip |
| Gaia, blue | 1.89 ± 0.29% | 0.97 ± 0.29% | no visit in a dip |
| Gaia, red | 1.57 ± 0.23% | 0.82 ± 0.26% | no visit in a dip |
| ZTF, green | 1.73 ± 0.31% | 0.55 ± 0.22% | -0.21 ± 0.40% |
| ZTF, red | 1.44 ± 0.29% | 0.49 ± 0.15% | no visit in a dip |
| ASAS-SN | 2.26 ± 0.26% | 0.73 ± 0.22% | 0.13 ± 0.21% |

ASAS-SN is a new, independent detection for the first two. Its value for TIC 423270845 is about 2.4 sigma deeper than Gaia's; we do not know why.

### Smaller points

- **TIC 91027771:** the dip lasts about 5.8 to 6.0 hours in our fit, both in our light and in the entry's own light curve. The entry gives 7.4 hours. The shorter value fits the entry's star well.
- **TIC 352804248:** our own TESS light gives a dip of 0.27 ± 0.02%, against 0.33 ± 0.02% from the entry's light curve with the same dip model. The planet would then be about 1.1 instead of 1.3 Jupiters. Ten ways of making the light gave 0.24 to 0.27%. We used four of the five dips; the fifth has too little clean light next to it. We could not find the cause of the difference.
- **Mass limits:** we used the speeds that Gaia publishes for each visit, not the spectra. The 3-sigma limits are 36, 62 and 32 Jupiters for TIC 352804248, 423270845 and 91027771. The first and third agree with the entry. The second is looser than the entry's 34 to 46.

## Controls

- **Clean stars.** The 40 comparison stars have the same brightness and similar colour. We chose them because Gaia's summary flags call them clean, so they show how a single star behaves, not how common doubles are.
- **Other flagged stars.** We also ran the telescope test on 12 neighbours that Gaia flags. Our direction agrees with Gaia's to within 7 degrees in four of them and within 17 degrees in seven. In four it is off by more than 30 degrees. So the direction from this test is only a rough guide, and the good match for TIC 423270845 is weaker support than it looks.
- **Is Gaia's direction right?** For 13 close Kepler doubles, Gaia's angle agrees with the sharp images to within 5 degrees in 11 cases. Two are off by about 30 degrees.
- **Places without a dip.** For TIC 352804248, 82 places without a dip gave a mean depth of 0.00% with a scatter of about 0.05%.

## Tests that did not work

- The left-over positions first seemed to follow a rhythm of 89.9 minutes. That was false. The two telescopes look at a star 1.8 hours apart, which imitates a fast rhythm.
- Our first test of the dips in Gaia found nothing, because we had the wrong zero point for Gaia's clock and an outlier cut that removed the dips. The table shows the corrected test.
- We could not get SuperWASP data; the archive refused the search.

## Limits

- No sharp image of TIC 423270845 exists that we know of. We did not measure the second star's brightness, and we do not know whether it belongs to the first star or lies behind it. The sizes assume the same distance.
- After the telescope terms, 0.20 mas is still unexplained. Our simple model is not complete.
- The radii use the entry's star sizes. For the double, the star's own size would also change.

## Next steps

- **TIC 423270845:** a sharp image (speckle or adaptive optics) that can reach 0.05 arcsec, before anyone spends time on precise speeds.
- **TIC 352804248:** one dip watched from the ground with a precision of 0.1%, or the next TESS visit.
