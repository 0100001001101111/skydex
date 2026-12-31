---
parent: wdj2010p2126-sudden-drops
id: two-fixed-levels-and-two-more-drops
title: "WDJ2010+2126 switches between two fixed levels, with two more drops in 2013 and 2022"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The 2015 Gaia fade is real: none of 118 neighbours shows it. The star falls within days or weeks and climbs back over months, always between the same two levels. We add drops in July 2013 and November 2022."
reproduce:
  command: cd findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/run.sh
      label: "Runs every test"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/tap.py
      label: "Gaia archive query"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/getep.py
      label: "Gaia light curves of star and neighbours"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/gaia.py
      label: "Star against neighbours in Gaia"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/gaia.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/scan.py
      label: "Scan directions"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/event.py
      label: "The 2015 event without the scan effect"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/event.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/ps1.py
      label: "Pan-STARRS levels"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/ps1.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/dates.py
      label: "Dates and check of the 2013 images"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/dates.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/ztf.py
      label: "Own green ZTF curve"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/ztf.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/star_g.csv
      label: "Nightly green values"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/levels.py
      label: "Levels and blind search"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/levels.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/winter.py
      label: "Low-altitude check"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/winter.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/colour.py
      label: "Depth in two colours"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/colour.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/ramps.py
      label: "Lengths of drops and recoveries"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/ramps.txt
      label: "Its output"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/p_ztf.csv
      label: "Plot: ZTF"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/p_gaia.csv
      label: "Plot: Gaia"
    - path: findings/followups/wdj2010p2126-sudden-drops/code/two-fixed-levels-and-two-more-drops/p_ps1.csv
      label: "Plot: Pan-STARRS"
  data_inputs: "Gaia DR4 light curves; ZTF light curves (IRSA) and the entry's table; Pan-STARRS DR2 detections"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Brighter than the faint level (0.01 mag)"
  series:
    - label: "ZTF green"
      color: "#16A34A"
      style: points
      points:
        - [2018.2423, -1.02]
        - [2018.3135, -0.11]
        - [2018.3696, 0.48]
        - [2018.4059, -3.05]
        - [2018.4481, 0.95]
        - [2018.4946, 1.28]
        - [2018.5366, -0.1]
        - [2018.5667, 2.18]
        - [2018.616, -0.72]
        - [2018.6571, 3.12]
        - [2018.6954, 0.46]
        - [2018.7283, 3.45]
        - [2018.7693, 0.71]
        - [2018.8323, 1.23]
        - [2018.8528, -2.37]
        - [2018.9582, 4.36]
        - [2019.2649, -6.05]
        - [2019.3169, -3.23]
        - [2019.399, -0.62]
        - [2019.4374, -1.59]
        - [2019.4726, -0.23]
        - [2019.5151, -2.08]
        - [2019.5614, 1.8]
        - [2019.5969, 0.11]
        - [2019.6413, -0.57]
        - [2019.6783, -1.47]
        - [2019.7139, -4.76]
        - [2019.7641, 1.35]
        - [2019.8042, -4.1]
        - [2019.8439, 2.09]
        - [2019.8864, -1.95]
        - [2020.2587, 7.06]
        - [2020.2998, 1.53]
        - [2020.3374, 3.16]
        - [2020.3737, 9.08]
        - [2020.4134, 11.3]
        - [2020.4531, 12.36]
        - [2020.5051, 13.54]
        - [2020.538, 15.59]
        - [2020.5804, 15.5]
        - [2020.6188, 13.64]
        - [2020.6588, 11.27]
        - [2020.7173, 12.9]
        - [2020.7397, 15.54]
        - [2020.789, 14.17]
        - [2020.8296, 15.27]
        - [2020.8747, 17.8]
        - [2020.9117, 12.47]
        - [2021.2453, 9.96]
        - [2021.2779, 12.08]
        - [2021.3256, 14.59]
        - [2021.3588, 14.72]
        - [2021.4059, 16.72]
        - [2021.442, 12.48]
        - [2021.4847, 14.03]
        - [2021.5258, 16.16]
        - [2021.5647, 18.59]
        - [2021.6085, 14.56]
        - [2021.6507, 16.45]
        - [2021.6883, 14.31]
        - [2021.729, 16.16]
        - [2021.7837, 15.81]
        - [2021.8166, 16.36]
        - [2021.8503, -0.18]
        - [2021.8987, -19.23]
        - [2022.2619, 9.78]
        - [2022.3057, 14.78]
        - [2022.3539, 13.74]
        - [2022.397, 18.43]
        - [2022.4326, 16.83]
        - [2022.475, 16.54]
        - [2022.5106, 17.5]
        - [2022.5613, 17.22]
        - [2022.5941, 18.97]
        - [2022.6352, 18.02]
        - [2022.6671, 16.62]
        - [2022.7233, 18.5]
        - [2022.7584, 17.86]
        - [2022.804, 11.99]
        - [2022.8364, 16.64]
        - [2022.8767, -0.55]
        - [2023.2115, 6.06]
        - [2023.2649, 12.79]
        - [2023.3012, 15.98]
        - [2023.3388, 14.76]
        - [2023.3762, 15.56]
        - [2023.4641, 15.36]
        - [2023.4894, 9.43]
        - [2023.5346, -0.86]
        - [2023.577, 0.96]
        - [2023.6181, -2.15]
        - [2023.6586, 0.32]
        - [2023.7035, -0.5]
        - [2023.7431, -1.7]
        - [2023.787, 3.42]
        - [2023.8284, 5.38]
        - [2023.8554, 6.72]
        - [2024.2177, 12.61]
        - [2024.2669, 16.51]
        - [2024.3053, 14.53]
        - [2024.371, 15.65]
        - [2024.4073, 17.36]
        - [2024.4476, 1.62]
        - [2024.4905, 2.87]
        - [2024.5243, -0.62]
        - [2024.5667, 0.85]
        - [2024.6064, 1.29]
        - [2024.6502, 0.95]
        - [2024.6831, 3.99]
        - [2024.7255, 3.98]
        - [2024.7775, 4.18]
        - [2024.8056, 0.38]
        - [2024.855, -1.1]
        - [2024.898, 2.05]
        - [2024.9336, -1.49]
        - [2024.9569, 1.6]
        - [2025.2225, -6.71]
        - [2025.2663, -3.05]
        - [2025.3155, -4.08]
        - [2025.3477, -2.72]
        - [2025.3885, 0.63]
        - [2025.4278, 2.35]
        - [2025.4667, 0.54]
        - [2025.5099, 7.88]
        - [2025.556, 8.13]
        - [2025.5948, 9.78]
        - [2025.6331, 13.99]
        - [2025.6742, 12.13]
        - [2025.7171, 13.86]
        - [2025.7563, 16.27]
        - [2025.7892, 14.73]
    - label: "Gaia G"
      color: "#2563EB"
      style: points
      points:
        - [2014.828, 2.956]
        - [2014.915, 7.703]
        - [2014.976, 10.196]
        - [2015.147, 13.991]
        - [2015.176, 12.191]
        - [2015.294, 2.055]
        - [2015.388, 2.403]
        - [2015.715, 0.425]
        - [2015.76, 1.438]
        - [2015.858, 0.998]
        - [2015.958, 0.625]
        - [2016.004, 0.452]
        - [2016.173, -0.916]
        - [2016.225, 2.326]
        - [2016.325, 4.32]
        - [2016.427, -0.017]
        - [2016.471, -0.057]
        - [2016.742, -0.955]
        - [2016.798, 4.159]
        - [2016.887, -1.073]
        - [2017.014, 0.481]
        - [2017.025, -0.28]
        - [2017.202, -0.159]
        - [2017.268, -0.02]
        - [2017.355, -0.442]
        - [2017.466, -0.874]
        - [2017.498, -2.67]
        - [2017.77, -1.306]
        - [2017.837, -5.542]
        - [2017.917, -0.935]
        - [2018.233, 0.157]
        - [2018.309, 0.27]
        - [2018.385, 0.337]
        - [2018.507, -0.843]
        - [2018.521, -0.643]
        - [2018.663, 1.844]
        - [2018.683, -1.587]
        - [2018.875, -1.513]
        - [2018.947, -2.406]
        - [2019.263, 3.138]
        - [2019.349, -0.203]
        - [2019.415, 0.351]
        - [2019.776, -0.324]
        - [2019.86, -0.703]
        - [2019.922, -0.918]
    - label: "Pan-STARRS green"
      color: "#C2410C"
      style: points
      points:
        - [2010.524, 1.9]
        - [2013.514, 16.3]
        - [2013.532, 17.0]
evidence:
  - label: "Gaia neighbours that do the same in 2015"
    value: "0 of 118"
  - label: "Two levels in green light"
    value: "about 18.22 and 18.38, each repeating within about 0.012 mag"
  - label: "New drops"
    value: "13 to 26 July 2013 (Pan-STARRS) and 7 to 14 November 2022 (ZTF)"
  - label: "Falls and recoveries"
    value: "falls up to 14 to 30 days; well-timed recoveries 60 to 160 days"
  - label: "Depth in red against green"
    value: "0.81 ± 0.03; blocking all colours equally (1.00) does not fit"
---

## Findings

**The drops are real, and they are one half of a pattern. The star moves between two fixed levels about 0.15 mag apart. It falls within days or a few weeks and climbs back over one to several months. We found two more drops, in July 2013 and November 2022. The 2015 fade in Gaia is also real: 118 neighbours stay flat.**

**1. The Gaia check that was missing.** The entry could not compare the 2015 fade with neighbours. We did this with 118 stars of similar brightness (G 17.9 to 18.9), on the same dates.

| Gaia visits | Star | Neighbours |
|---|---|---|
| Mean of the five visits from 30 Nov 2014 to 18 Apr 2015 | 0.113 mag brighter than later | spread 0.005, brightest 0.028 |
| Neighbours as bright as the star | | 0 of 118 |

**2. The 2015 event was a rise and then a fall.** The star was already faint in October 2014. It rose for four months, and then fell.

| Date | Brighter than the later level (mag) |
|---|---|
| 29 Oct 2014 | 0.03 |
| 30 Nov 2014 | 0.08 |
| 23 Dec 2014 | 0.10 |
| 23 Feb 2015 | 0.14 |
| 5 Mar 2015 | 0.12 |
| 18 Apr 2015 | 0.02 |
| 22 May 2015 | 0.02 |

**3. A small Gaia effect to remove.** A faint source (G 22.1) lies 0.39″ away in Gaia DR4. When Gaia scans across the line between the two, their light falls together and the star looks 0.05 mag brighter. This happens in 8 later visits. The full light of the faint source would give 0.04 mag. The table above has this removed for two visits (23 Feb and 18 Apr 2015). So part of the entry's change "from G 18.36 to 18.42 within 11 days" is this effect, and the true height of the event is about 0.14 mag, not 0.17.

**4. Two levels.** We made our own green ZTF light curve with 36 neighbours in the same images.

| Bright times | g | Faint times | g |
|---|---|---|---|
| Jul 2020 to Oct 2021 | 18.225 | 2018 to early 2020 | 18.374 |
| 2022 | 18.202 | Nov 2021 | 18.386 |
| spring 2023 | 18.220 | Nov 2022 | 18.386 |
| spring 2024 | 18.212 | Jul to Oct 2023 | 18.387 |
| autumn 2025 | 18.231 | Jun 2024 to May 2025 | 18.361 |

The five bright levels scatter by only 0.011 mag, and the five faint ones by 0.012 mag. Pan-STARRS shows the same two levels years earlier: g 18.33 to 18.38 in July 2010, and 18.20 to 18.21 in July 2013.

**5. Six drops, two of them not listed in the entry.**

| Drop | Last bright | First faint | Source |
|---|---|---|---|
| **July 2013 (new)** | 13 July | 26 July | Pan-STARRS |
| Spring 2015 | 5 March | 18 April | Gaia |
| Nov 2021 | 30 Oct | 4 Nov | ZTF |
| **Nov 2022 (new)** | 7 Nov | 12 to 14 Nov | ZTF |
| July 2023 | 30 June | 10 July | ZTF |
| June 2024 | 2 June | 8 to 11 June | ZTF |

The November 2022 drop was as deep as the others (0.18 mag in g), but short. The red light was already on its way back in the middle of December.

**6. Fast down, slow up.** Straight ramps fitted to green and red light together give these lengths.

| | Best lengths (days) | Allowed |
|---|---|---|
| Four ZTF drops | 5, 20, 14, 10 | up to 14 to 30 |
| Recoveries of 2020, 2022 and 2025 | 90, 110, 110 | 60 to 160 |

The recoveries after the drops of November 2022 and July 2023 are poorly timed (10 to 190 and 50 to 290 days).

**7. The faint state can last for years.** Gaia sees no other change of more than 0.05 mag from April 2015 to December 2019, and ZTF is faint until spring 2020. So the star probably stayed faint for about five years. Gaps of up to four months remain. The other faint times lasted from weeks to about a year.

**8. Colour.** The drops are 0.161 ± 0.005 mag deep in g and 0.130 ± 0.006 in r, a ratio of 0.81 ± 0.03.

| Cause | Expected r/g |
|---|---|
| Something that blocks all colours equally | 1.00 |
| Cooling of a 37,000 K surface | about 0.91 |
| Measured | 0.81 ± 0.03 |
| Dust like that between the stars | about 0.73 |

Blocking all colours equally does not fit. The measured value lies between cooling and dust. The faint source nearby, if it is red, moves the true value towards cooling. In Pan-STARRS the step from 2010 to 2013 was 0.17 mag in i and 0.15 in g, which does not look like dust. But these are only a few images. We cannot name the cause.

A return to the same two levels, again and again, is a real limit for any model. Random clumps of rubble would not easily give the same depth each time.

## Controls

- **Blind search.** We searched the green curve for falls of 0.09 mag or more between 40-day blocks. In our star it finds exactly the four ZTF drops. Of 38 neighbours brighter than g 19, 36 show none. One of the other two varies all the time (25″ away, also noted in the entry), and one has a single jump in April 2022.
- **The entry's table.** Its ZTF values are identical to the raw IRSA archive.
- **Low altitude.** Winter images are taken low in the sky. In the long faint state this shifts red values by only 0.016 mag per unit of air mass, so it does not make the early return in December 2022.
- **July 2013.** Two i images from 26 July show the star faint (19.09 and 19.25, against 18.90 on 3 July). In each, only 1 of 105 and 1 of 75 similar stars is fainter by more than 0.15 mag. In the second image, only 54% of the star's light fell on good pixels.
- **Scan effect.** We shuffled the labels of the 32 later visits 20,000 times. Only 2 gave an effect as large.
- **Planted ramps.** We planted changes in the real dates with noise of 0.03 mag. A 100-day recovery came back as 80 to 120 days, and a 60-day fall as 40 to 80. A 3-day fall came back as 2 to 20 days, so the short lengths are only upper limits.

## Tests that did not work

- **Our own red ZTF curve.** The archive did not deliver the red neighbours in time. For red light we used the entry's table.
- **Gaia colours.** The event is 0.140 ± 0.017 mag high in BP and 0.127 ± 0.027 in RP. This is too rough to tell dust from cooling.

## Limits

- The July 2013 drop rests on one night in one colour.
- The colour test uses simple black-body light, not a real white dwarf model.
- There is no spectrum, so the temperature is uncertain.
- The ZTF data end on 19 October 2025, with the star at its bright level.

## Next steps

- One spectrum in each state would show whether the surface changes or something moves in front.
- The star has dropped again about 2 to 16 months after each return since 2020. A look now would show whether it has dropped since October 2025.
- Any search for similar stars should look for slow rises between fixed levels, not only for drops.
