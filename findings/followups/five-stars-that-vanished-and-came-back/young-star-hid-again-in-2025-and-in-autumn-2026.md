---
parent: five-stars-that-vanished-and-came-back
id: young-star-hid-again-in-2025-and-in-autumn-2026
title: "The young star in Vulpecula hid again in spring 2025, and its infrared light shows a new episode in autumn 2026"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The entry ends in 2024. Newer images show that Gaia DR4 2020753392332834816 lost about 90% of its red light again in May 2025 and glowed in the infrared. From September to November 2026 the same glow was back."
reproduce:
  command: cd findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/run.sh
      label: "Runs every test"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/stars.txt
      label: "Places of the five stars"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/cut.py
      label: "Which ZTF images are used"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/zphot.py
      label: "ZTF: star and neighbours fitted together"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/zana.py
      label: "ZTF: light in percent of normal"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/zana.txt
      label: "Its output"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/ztf_light.csv
      label: "ZTF light of the five stars, image by image"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/sph.py
      label: "Fetches SPHEREx cutouts"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/catwise.txt
      label: "Infrared neighbours (CatWISE)"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/sphot.py
      label: "SPHEREx: star and comparison stars"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/sana.py
      label: "SPHEREx: the visits compared"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/sana.txt
      label: "Its output"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/spec.csv
      label: "Light at each wavelength and visit"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/where.py
      label: "Place of the extra infrared light"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/where.txt
      label: "Its output"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/p25.csv
      label: "Plot: April and May 2025"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/p26.csv
      label: "Plot: September to November 2026"
    - path: findings/followups/five-stars-that-vanished-and-came-back/code/young-star-hid-again-in-2025-and-in-autumn-2026/pq.csv
      label: "Plot: quiet visits"
  data_inputs: "ZTF r images and light curves (IRSA), SPHEREx DR1 and QR3 spectral images (IRSA), CatWISE2020, NEOWISE, Gaia DR4"
plot:
  mode: scatter
  x_label: "Wavelength (micron)"
  y_label: "Light (mJy)"
  series:
    - label: "Quiet: autumn 2025 and spring 2026"
      color: "#6B7280"
      style: points
      points:
        - [1.2, 0.623]
        - [1.516, 0.997]
        - [1.804, 1.122]
        - [2.19, 0.867]
        - [2.692, 0.737]
        - [3.207, 0.664]
        - [3.654, 0.621]
        - [3.977, 0.619]
        - [4.331, 0.559]
        - [4.548, 0.445]
        - [4.847, 0.639]
    - label: "Episode of April and May 2025"
      color: "#2855A7"
      style: points
      points:
        - [1.2, 0.195]
        - [1.804, 0.533]
        - [2.19, 0.581]
        - [3.977, 0.953]
        - [4.548, 0.914]
        - [4.847, 1.149]
    - label: "Episode of September to November 2026"
      color: "#C2410C"
      style: points
      points:
        - [1.2, 0.347]
        - [1.516, 0.477]
        - [1.804, 0.9]
        - [2.19, 0.864]
        - [2.692, 0.795]
        - [3.207, 1.123]
        - [3.654, 1.036]
        - [3.977, 0.924]
        - [4.331, 1.145]
        - [4.548, 1.182]
        - [4.847, 1.156]
evidence:
  - label: "Red light from 1 to 16 May 2025 (ZTF)"
    value: "7 +- 8% of normal; ten field stars 99%"
  - label: "Infrared at 3.8 to 5 micron, April and May 2025"
    value: "+0.43 +- 0.04 mJy on top of 0.57"
  - label: "Infrared at 3.8 to 5 micron, September to November 2026"
    value: "+0.48 +- 0.04 mJy on top of 0.57"
  - label: "Light at 1.1 to 2.4 micron in the two episodes"
    value: "-0.45 +- 0.03 and -0.23 +- 0.05 mJy, from 0.84"
  - label: "Place of the extra infrared light"
    value: "on the star within 0.5 arcsec; the neighbour is excluded"
---

## Findings

**The young star of this entry (Gaia DR4 2020753392332834816, in Vulpecula) has vanished again since. It lost about 90% of its red light in early May 2025. Its infrared light shows that another episode was under way in autumn 2026.**

The entry uses ZTF data up to 2024 and NEOWISE data up to 2024. We looked at newer ZTF images and at SPHEREx, a space telescope that takes infrared spectra of the whole sky since 2025.

**1. The fade of 2025 in red light (ZTF r).** Light in percent of normal:

| Time | Images | Star | Ten field stars (median) |
|---|---|---|---|
| September to November 2024 | 17 | 99 ± 4 | 100 |
| 21 March to 10 April 2025 | 4 | 32 ± 9 | 99 |
| **1 to 16 May 2025** | 4 | **7 ± 8** | 99 |
| 22 to 28 May 2025 | 3 | 30 ± 8 | 100 |
| June 2025 | 13 | 31 ± 4 | 98 |
| July 2025 | 15 | 62 ± 4 | 99 |
| August 2025 | 9 | 74 ± 5 | 99 |
| September 2025 | 9 | 77 ± 5 | 102 |
| October and November 2025 | 12 | 92 ± 5 | 100 |

The return took about half a year. For comparison, in the same fit the star had 11 ± 7% in April 2019 and 14 ± 5% in May 2019.

**2. The infrared glow.** SPHEREx saw the star from 27 April to 14 May 2025, when it was darkest, and in three later seasons. "Quiet" means autumn 2025 and spring 2026.

| Wavelength | Quiet | April and May 2025 | September to November 2026 |
|---|---|---|---|
| 1.2 micron | 0.62 ± 0.03 | 0.19 ± 0.04 | 0.35 ± 0.07 |
| 1.5 micron | 1.00 ± 0.04 | no data | 0.48 ± 0.09 |
| 1.8 micron | 1.12 ± 0.05 | 0.53 ± 0.04 | 0.90 ± 0.14 |
| 2.2 micron | 0.87 ± 0.05 | 0.58 ± 0.04 | 0.86 ± 0.06 |
| 3.2 micron | 0.66 ± 0.05 | no data | 1.12 ± 0.12 |
| 4.0 micron | 0.62 ± 0.03 | 0.95 ± 0.06 | 0.92 ± 0.04 |
| 4.5 micron | 0.44 ± 0.06 | 0.91 ± 0.05 | 1.18 ± 0.06 |
| 4.9 micron | 0.64 ± 0.08 | 1.15 ± 0.03 | 1.16 ± 0.07 |

(Light in mJy.) The short waves lose light and the long waves gain it. This is what fresh, warm dust in front of and around a star does. It supports the entry, which saw the same at 4.6 micron in April 2019 and concluded that the star hides behind its own dust. NEOWISE lists the star at 13.1 to 13.5 mag at that time, about 0.9 mJy, close to the values of 2025 and 2026.

**3. A new episode in autumn 2026.** From 22 September to 3 November 2026 the star had the same pattern: +0.48 ± 0.04 mJy at 3.8 to 5 micron and -0.23 ± 0.05 mJy at 1.1 to 2.4 micron. In April and May 2026 it was still quiet. We found no public red image after December 2025, so nobody can say yet how faint it became in visible light.

With the glow of October 2016 in the entry there are now four episodes: 2016, 2019, 2025 and 2026. The gaps between them are about 2.5, 6 and 1.4 years, so there is no fixed period.

**4. The other four stars.** In our own fit of the ZTF images the light left inside the gap is:

| Star | Light left | Field stars (median) |
|---|---|---|
| Vulpecula giant | 16 ± 1% | 100% |
| Perseus | 5 ± 2% | 100% |
| Canis Major | 7 ± 3% | 99% |
| Andromeda | 2 ± 2% | 100% |

The gaps are real. The giant keeps 16% in our fit and 2 ± 2% in the entry. Our fit cannot tell the giant from a faint star right next to it that Gaia does not list. The difference images of the entry can, so its number is the better one. None of the four shows a second gap in the ZTF light curves from January to October 2025.

## Controls

- **Eight infrared comparison stars** within 45 arcsec changed by 0.04 mJy (2025) and 0.03 mJy (2026) at long waves and by 0.07 and 0.06 mJy at short waves (scatter from star to star).
- **Shuffled visits.** In 1,000 copies with mixed visits the long waves gained at most 0.35 mJy (2025) and 0.26 mJy (2026). The real gains are 0.43 and 0.48.
- **Place.** One star of similar red brightness lies 4.4 arcsec away, less than one SPHEREx pixel (6.15 arcsec). The extra light lies on our star within 0.5 arcsec in both episodes. The place of the neighbour fits much worse (chi2 higher by 106 and 488).

## Limits

- The infrared values contain the light of that neighbour. It is the same at all times, so the changes are not affected, but the star itself is fainter than the table says and its relative change is larger.
- The deepest point in May 2025 rests on only four ZTF images. The groups before and after it show the same fade.
- The start of the 2025 fade is not covered well: a single image of 26 February gives 71 ± 26%, and none lies between December and that day.
- The 2026 episode is seen in the infrared only.
- We did not repeat the search of the 5 billion light curves.

## Next steps

- **Red images are wanted soon.** The star (19:46:19.5 +24:30:47) is low in the west in the evening at the end of December and easy again in the morning sky from about March 2027. It is normally at r = 20.3.
- A spectrum during an episode and one outside would show whether gas falls onto the star when the dust appears.
- SPHEREx should pass again in about April and May 2027.
