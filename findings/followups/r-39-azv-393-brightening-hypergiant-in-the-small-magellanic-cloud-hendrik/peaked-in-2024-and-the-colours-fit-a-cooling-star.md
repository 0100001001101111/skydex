---
parent: r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik
id: peaked-in-2024-and-the-colours-fit-a-cooling-star
title: "R 39 peaked in late 2024 and is fading, and its colours fit a star that swelled and cooled"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "ASAS-SN confirms the rise and shows a peak in late 2024, 0.58 mag above 2014, then a fading of 0.19 mag. Five colours fit a star that swells and cools at the same total light, from about 16,000 K to 11,000 K. A spectrum from 2020 shows type B3."
reproduce:
  command: cd findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/run.sh
      label: "Runs every test"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/asas.py
      label: "ASAS-SN light against steady stars"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/asas.txt
      label: "Its output"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/comp.csv
      label: "Steady comparison stars"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/cool.py
      label: "Models for five colours, cameras, GIRAFFE check"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/cool.txt
      label: "Its output"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/neowise.csv
      label: "NEOWISE table of the entry"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/lines.py
      label: "Reads X-shooter spectra"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/startype.py
      label: "Line ratios against known supergiants"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/startype.txt
      label: "Its output"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/refs.txt
      label: "Comparison supergiants"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/rvs.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/change.py
      label: "Hydrogen lines in Gaia spectra by year"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/change.txt
      label: "Its output"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/p_blue.csv
      label: "Plot: blue light"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/p_w1.csv
      label: "Plot: 3.4 micron"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/p_mblue.csv
      label: "Plot: model, blue"
    - path: findings/followups/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/code/peaked-in-2024-and-the-colours-fit-a-cooling-star/p_mw1.csv
      label: "Plot: model, 3.4 micron"
  data_inputs: "ASAS-SN Sky Patrol V3, Gaia DR4 epoch photometry and spectra (ESA), X-shooter (ESO, XShootU), NEOWISE from the entry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Brighter than in 2014-2015 (mag)"
  series:
    - label: "Blue light, ASAS-SN"
      color: "#2563EB"
      style: points
      points:
        - [2014.25, -0.0164]
        - [2014.75, 0.0004]
        - [2015.25, 0.0116]
        - [2015.75, 0.0043]
        - [2016.25, 0.0206]
        - [2016.75, 0.077]
        - [2017.25, 0.1025]
        - [2017.75, 0.0586]
        - [2018.25, 0.0831]
        - [2018.75, 0.129]
        - [2019.25, 0.1007]
        - [2019.75, 0.2198]
        - [2020.25, 0.1869]
        - [2020.75, 0.2775]
        - [2021.25, 0.2532]
        - [2021.75, 0.2217]
        - [2022.25, 0.223]
        - [2022.75, 0.2047]
        - [2023.25, 0.2625]
        - [2023.75, 0.4316]
        - [2024.25, 0.5464]
        - [2024.75, 0.5826]
        - [2025.25, 0.5316]
        - [2025.75, 0.457]
        - [2026.25, 0.397]
        - [2026.75, 0.3916]
    - label: "3.4 micron, NEOWISE"
      color: "#DC2626"
      style: points
      points:
        - [2014.346, -0.065]
        - [2014.843, 0.049]
        - [2015.338, 0.023]
        - [2015.827, -0.007]
        - [2016.342, 0.036]
        - [2016.81, 0.048]
        - [2017.339, 0.073]
        - [2017.797, 0.11]
        - [2018.337, 0.023]
        - [2018.786, 0.195]
        - [2019.341, 0.275]
        - [2019.79, 0.348]
        - [2020.338, 0.289]
        - [2020.787, 0.441]
        - [2021.34, 0.342]
        - [2021.788, 0.417]
        - [2022.341, 0.427]
        - [2022.789, 0.401]
        - [2023.339, 0.527]
        - [2023.788, 0.777]
        - [2024.342, 1.044]
    - label: "Cooling model, blue"
      color: "#2563EB"
      style: line
      points:
        - [2016.342, 0.012]
        - [2016.81, 0.0663]
        - [2017.339, 0.0482]
        - [2017.797, 0.0482]
        - [2018.337, 0.0542]
        - [2018.786, 0.1207]
        - [2019.341, 0.1025]
        - [2019.79, 0.1933]
        - [2020.338, 0.1751]
        - [2020.787, 0.2597]
        - [2021.34, 0.2114]
        - [2021.788, 0.2416]
        - [2022.341, 0.2416]
        - [2022.789, 0.2295]
        - [2023.339, 0.3017]
        - [2023.788, 0.4318]
        - [2024.342, 0.5554]
    - label: "Cooling model, 3.4 micron"
      color: "#DC2626"
      style: line
      points:
        - [2016.342, 0.0195]
        - [2016.81, 0.1085]
        - [2017.339, 0.0786]
        - [2017.797, 0.0786]
        - [2018.337, 0.0885]
        - [2018.786, 0.2001]
        - [2019.341, 0.1693]
        - [2019.79, 0.3262]
        - [2020.338, 0.2942]
        - [2020.787, 0.4463]
        - [2021.34, 0.3585]
        - [2021.788, 0.4131]
        - [2022.341, 0.4131]
        - [2022.789, 0.3912]
        - [2023.339, 0.5251]
        - [2023.788, 0.7858]
        - [2024.342, 1.0689]
evidence:
  - label: "Rise in blue light, 2014 to late 2024"
    value: "0.58 mag; faded by 0.19 mag until late 2026"
  - label: "Steady comparison stars (nine in g)"
    value: "at most 0.014 mag"
  - label: "Cooling star at the same total light"
    value: "chi-square 55 for 67 values, 16,000 K to 11,300 K (May 2024)"
  - label: "Unchanged star plus gas light"
    value: "chi-square 1,589"
  - label: "Spectrum of 27 October 2020"
    value: "type B3 from silicon lines"
---

## Findings

**The brightening is real, and it has already peaked. In blue light R 39 was brightest in late 2024, 0.58 mag above its level of 2014 and 2015. It has faded by 0.19 mag since. Blue, red and infrared light together fit a star that swells and cools while its total light stays the same. That is what the entry's idea, an S Doradus phase, predicts.**

### New data: ASAS-SN, 2014 to 2026

The entry used Gaia, NEOWISE, TESS and SPHEREx. The ground-based survey ASAS-SN is independent, and it covers the time after the last NEOWISE point (May 2024).

| Half-year around | Blue light (g, mag) |
|---|---|
| 2014 to 2015 (V, shifted to g) | 11.49 |
| 2017.75 | 11.43 |
| 2020.75 | 11.21 |
| 2022.75 | 11.28 |
| 2023.75 | 11.06 |
| 2024.25 | 10.94 |
| **2024.75** | **10.91** |
| 2025.25 | 10.96 |
| 2025.75 | 11.03 |
| 2026.75 | 11.10 |

Three cameras see the peak and the fading separately: 10.91, 10.90 and 10.91 mag in late 2024, and 11.11, 11.10 and 11.08 in late 2026.

### One simple model explains five colours

We compared the changes in g, BP, RP and at 3.4 and 4.6 micron at 17 dates (67 values). The model star keeps its total light and only changes its temperature. It is treated as a black body.

| Model | chi-square, 67 values |
|---|---|
| **Swells and cools at the same total light** | **55** |
| Same change in every colour | 436 |
| Unchanged star plus light of a gas disk or wind | 1,589 |

The start temperature is free, and the best value is 16,000 K (15,000 to 17,000 K fit almost as well). This is normal for a star of type B2 to B3, although the fit knew nothing about the type. The steps of the best model:

| Date | Temperature | Size compared with the start |
|---|---|---|
| 2014 to 2015 | 16,000 K | 1 |
| Oct 2020 | 13,900 K | 1.3 |
| Oct 2023 | 12,400 K | 1.7 |
| May 2024 | 11,300 K | 2.0 |
| Late 2024 (blue light only) | about 11,000 K | 2.1 |
| Late 2026 (blue light only) | about 12,800 K | 1.6 |

So a gas disk alone, which the entry names as another possibility, does not explain the rise in blue light.

### There is a spectrum from the rise

The entry says that a spectrum from the bright phase is missing. For the peak that is still true. But the X-shooter instrument observed the star on 27 October 2020 (target "Sk 124"), when it was already 0.28 mag brighter in blue and 0.44 mag at 3.4 micron. We measured silicon lines, which react to temperature, and compared them with 13 supergiants from the same programme.

| Star | Known type | Si II / Si III |
|---|---|---|
| AzV 18 | B2 Ia | 0.30 ± 0.03 |
| AzV 234 | B3 Iab | 1.3 ± 0.1 |
| AzV 362 | B3 Ia | 2.3 ± 0.2 |
| **R 39, Oct 2020** | | **2.6 ± 0.2** |
| AzV 314 | B3 Iab | 2.9 ± 0.3 |
| Sk 179 | B6 I (older types) | 3.2 ± 0.5 |
| AzV 22 | B5 Ia | 3.9 ± 0.4 |
| AzV 445 | B5 Iab | 3.9 ± 0.4 |
| AzV 324 | B4 Iab | 12.5 ± 4.5 |
| AzV 343, AzV 200 | B6 Iab, B8 Ia | above 10, Si III almost gone |

So R 39 was most likely a B3 star at that time. The scale is not perfect: Sk 179 is listed as B6 but looks earlier in all our lines. Three stars of type B1 to B2 are only in the output file, all with ratios below 0.3. This is consistent with the 13,900 K of the model. It does not prove cooling, because older papers give types from B1.5 to B3 (1960 to 2010).

## Controls

- **Steady stars.** We used ten stars of similar brightness. Nine have g data, and treated in the same way they change by at most 0.014 mag in g between their first value and 2024. R 39 changes by 0.49 mag.
- **Cameras.** After the correction with these stars, the three g cameras agree within 0.015 mag.
- **Overlap.** The V and g data overlap in three half-years. The shift between them (0.025 mag) comes from there.

## Tests that did not settle anything

- **Gaia spectra.** We used 38 single Gaia spectra from 2014 to 2019. The strength of three hydrogen lines changes by -0.11 ± 0.18 Å per year, which is no change. The spectra are noisy, and the expected cooling until 2019 is small.
- **Magnesium against helium.** This ratio would suggest a later type for R 39 (0.54, against 0.27 for B3 Ia, 0.32 for B5 Ia and 0.62 for B4 Iab). Its helium line at 4471 Å is unusually weak. Wind light may fill it in, so we trust silicon more.
- **GIRAFFE.** ESO lists many GIRAFFE fields centred on this place from 2023 to 2025. The 54 public spectra we found belong to two other stars, the nearer one 67 arcsec away.

## Limits

- A black body is a rough model for a hot supergiant with a strong wind. The temperatures are estimates. We chose the errors of 0.02 to 0.04 mag ourselves, so compare the chi-squares only with each other.
- The entry gives a red brightness of about 11.0 mag for 2023 to 2025, a rise of about 0.5 mag. Our model expects 0.4 to 0.8 mag. We did not check these data. They may show that the model is too simple near the peak.
- The infrared data end in May 2024, before the blue peak. We took them from the entry's table and did not reduce them again.
- We tested one simple kind of gas light, not a full disk model. Gas may still add some infrared light.

## Next steps

**A spectrum should be taken soon.** The model expects about 12,800 K now and rising. At such a temperature the Si III line at 4553 Å should be almost gone. If the star still looks like B3 with strong Si III, our picture is wrong. We could also not find a public spectrum from the peak in 2024, and one would decide the question.
