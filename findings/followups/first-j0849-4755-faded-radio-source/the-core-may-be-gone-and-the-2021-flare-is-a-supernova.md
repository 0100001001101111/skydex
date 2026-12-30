---
parent: first-j0849-4755-faded-radio-source
id: the-core-may-be-gone-and-the-2021-flare-is-a-supernova
title: "The radio core may have faded completely, and the 2021 flare next to it was a supernova"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "New star formation in the galaxy can give 0.4 to 0.6 mJy at 1.4 GHz, so the faint radio light seen today needs no leftover core. After 2021 a core is below 0.6 mJy at 3 GHz. The optical flare AT 2021abje lies 6.5 kpc from the center and fits a normal Type Ia supernova."
reproduce:
  command: cd findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/run.sh
      label: "Runs every test"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/vlass.py
      label: "Fluxes in all VLASS images"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/vlass.txt
      label: "Its output"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/sn.py
      label: "Supernova fits to AT 2021abje"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/sn.txt
      label: "Its output"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/wise.py
      label: "Infrared history with comparison objects"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/wise.txt
      label: "Its output"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/cmp.txt
      label: "Positions of the infrared comparison objects"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/budget.py
      label: "Radio light expected from star formation"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/budget.txt
      label: "Its output"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/pt.csv
      label: "Dates of the LoTSS observations"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/p_vla.csv
      label: "Plot: NVSS and FIRST"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/p_lofar.csv
      label: "Plot: LoTSS"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/p_racs.csv
      label: "Plot: RACS-mid"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/p_vlass.csv
      label: "Plot: VLASS"
    - path: findings/followups/first-j0849-4755-faded-radio-source/code/the-core-may-be-gone-and-the-2021-flare-is-a-supernova/p_sf.csv
      label: "Plot: star formation level"
  data_inputs: "VLASS images from CADC; LoTSS tables from ASTRON; ZTF alerts from ALeRCE; WISE and NEOWISE from IRSA; FIRST, NVSS and AllWISE from VizieR; SDSS spectrum values"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Radio flux (mJy)"
  series:
    - label: "NVSS and FIRST, 1.4 GHz"
      color: "#C2410C"
      style: points
      points:
        - [1995.6, 5.2]
        - [1997.258, 5.54]
    - label: "LoTSS peak, 144 MHz"
      color: "#7C3AED"
      style: points
      points:
        - [2018.3, 1.08]
    - label: "RACS-mid, 1.37 GHz"
      color: "#15803D"
      style: points
      points:
        - [2021.11, 1.143]
    - label: "VLASS, 3 GHz"
      color: "#2563EB"
      style: points
      points:
        - [2019.39, 0.703]
        - [2021.82, 0.137]
        - [2024.44, 0.312]
    - label: "Star formation, 1.4 GHz (upper estimate)"
      color: "#9CA3AF"
      style: line
      points:
        - [1994.0, 0.63]
        - [2026.0, 0.63]
evidence:
  - label: "Core at 3 GHz, 2021 and 2024 together"
    value: "0.22 ± 0.12 mJy (below 0.6 at 3 sigma)"
  - label: "Radio light expected from star formation"
    value: "0.4 to 0.6 mJy at 1.4 GHz (uncertain by about 2x)"
  - label: "RACS-mid in 2021"
    value: "1.14 ± 0.35 mJy, 1.5 to 2.1 sigma above that"
  - label: "LoTSS peak at 144 MHz, observed 2016 to 2019"
    value: "1.08 mJy; a source with a flat spectrum would give 5.5"
  - label: "AT 2021abje"
    value: "3.8 arcsec (6.5 kpc) off center; Type Ia fit, peak magnitude -19.0"
  - label: "Infrared, 2014 to 2024"
    value: "steady within 0.02 mag (as comparison objects)"
---

## Findings

**The fade is real in our check too, and it may be complete: the faint radio light seen today can come from young stars in the galaxy. The optical flare seen beside it in 2021 has nothing to do with it. It was very likely a normal supernova.**

**1. The 2021 flare is a supernova away from the center.** The entry mentions AT 2021abje, 3.9 arcsec from the radio source, without an explanation. We used its 13 measurements from the ZTF telescope.

- It lies 3.8 arcsec from the radio source, or 6.5 kpc at the distance of the galaxy. The radio source is at the center.
- A Type Ia supernova at the distance of the galaxy fits well (chi-squared 0.7 for 9 degrees of freedom). It peaked on 22 October 2021 at absolute magnitude -19.0, which is normal for this type.
- Other types fit worse: 10.3 (II-P), 14.9 (Ib/c) and 16.2 (II-L), each for 11 degrees of freedom. That is not bad enough to exclude them. There is no spectrum.
- VLASS observed the field four days after the peak. It shows no radio source at the supernova: 0.06 ± 0.16 mJy.

**2. The core at 3 GHz.** We measured the VLASS images again. This includes the newer, better processed images of 2021 and 2024, which the entry did not list.

| Date | Entry (mJy) | Our value, quick image | Our value, better image |
|---|---|---|---|
| May 2019 | 0.76 ± 0.19 | 0.70 ± 0.18 | none |
| October 2021 | 0.19 ± 0.16 | 0.14 ± 0.16 | 0.14 ± 0.17 |
| June 2024 | 0.25 ± 0.17 | 0.31 ± 0.17 | 0.26 ± 0.17 |

The values of 2021 and 2024 together give 0.22 ± 0.12 mJy, so a core is now below 0.6 mJy (3 sigma). A steady source would give 3.2 to 5.5 mJy, depending on its spectrum. The core is therefore at least 6 to 10 times fainter than in 1997. The drop from 2019 to later (0.48 ± 0.22 mJy) is only a hint.

**3. Young stars can explain what is left.** The entry says this may be so. Two estimates support it:

| Method | Expected at 1.4 GHz |
|---|---|
| LoTSS total at 144 MHz, carried up with normal slopes (-0.7 to -0.5) | 0.40 to 0.63 mJy |
| Warm dust in the WISE 12 micron band (about 9 Suns of new stars per year) | 0.6 mJy, uncertain by about 2x |

RACS-mid measured 1.14 ± 0.35 mJy in 2021, with a beam that covers the whole galaxy. This is only 1.5 to 2.1 sigma more. So the "about 5x" of the entry is best read as a lower limit for the core.

**4. The fade was probably under way before 2019.** The four LoTSS pointings nearest to the source were observed in July 2016, May 2017 and January 2019. Together they show a peak of only 1.08 mJy at 144 MHz, including the stars.

| Spectrum of the 1997 source | Expected at 144 MHz if it had not faded |
|---|---|
| Normal, slope -0.7 | 27 mJy |
| Flat | 5.5 mJy |
| Rising, slope +0.5 | 1.8 mJy |

A source as bright as in 1997 could hide from LoTSS only if its flux rises with a slope of +0.7 or more. Such spectra exist in young, compact sources, so this is strong evidence but not proof.

**5. No sign of an active nucleus in the infrared.** From 2014 to 2024 the galaxy stayed steady within 0.019 mag at 3.4 microns and 0.024 mag at 4.6 microns. Comparison objects gave 0.013 and 0.027.

## Controls

- **VLASS errors** are the scatter of 4,000 measurements at random places within 4 arcmin.
- **Infrared:** 13 objects of similar brightness within 12 arcmin, with the same visits and the same steps.
- **Supernova:** six templates, all at the redshift of the galaxy. The nights on which ZTF saw nothing agree with the four that we checked (Ia, Ib/c, II-P, II-L), so they do not help to choose.

## Limits

- In 2010 the galaxy was 0.06 mag brighter at 3.4 microns than later, but not at 4.6 microns. WISE changed its operation and processing in between, and hot dust would show more at 4.6 microns. We do not count it as a change.
- Dust heated by an active nucleus would also add to the 12 micron light. Then the star formation is lower.
- The SDSS table gives fewer new stars: 0.3 Suns per year, with a range of 0.015 to 1.3. The strong reddening in the spectrum (H-alpha to H-beta 6.2 ± 1.0, against 2.9 without dust) suggests that dust hides many of them.
- We did not repeat the entry's comparison with 39 neighbours.
- None of this shows what the source was in 1997. A stellar disruption and a fading active nucleus both remain possible.

## Next steps

- A deep, sharp radio image at 1.4 GHz. If the light is spread over the galaxy, the core is gone.
- LoTSS images split by date could show if the source was still fading between 2016 and 2019.
