---
id: supernovae-that-changed-late
name: "Three supernovae that changed late: SN 2004et brightened in radio at age 20, PTF10xfl faded, SN 2024pkt brightened again"
batch_count: 3
short_description: "VLASS and ASKAP independently detected supernova PTF10xfl 7 to 13 years on; VLASS alone saw SN 2004et brighten"
claim: "SN 2004et, a Type IIP supernova, brightened 2.5-fold at 3 GHz between ages 15 and 20 years, seen by one telescope, VLASS. VLASS and ASKAP independently detected the Type IIb supernova PTF10xfl 7 to 13 years after its explosion, and ZTF and SPHEREx show SN 2024pkt growing brighter again."
claim_type: characterization
kind: supernovae with late changes
uat:
  - Core-collapse supernovae
  - Type II supernovae
  - Radio transient sources
  - Circumstellar matter
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/supernovae-that-changed-late/figure.webp"
  figure_caption: "Top: radio brightness of SN 2004et and PTF10xfl against their age. Bottom left: SN 2024pkt in ZTF, red and green light; small dots are single red images, large marks are means (red: filled for ZTF field 598, open for field 1594), and the dashed line is the red light that the decay of radioactive cobalt would leave. Bottom right: change of the infrared light of SN 2024pkt with its galaxy in SPHEREx (purple) and of four other galaxies (grey). Bars are 1 standard error."
coords:
  ra_deg: 308.855667
  dec_deg: 60.121594
  epoch_mjd: null
identifiers:
  - "SN 2004et"
  - "PTF10xfl"
  - "PTF 10xfl"
  - "SN 2024pkt"
  - "ZTF24aawakwl"
  - "ATLAS24lex"
  - "RACS-DR1 J021949.2+151740"
  - "RACS-MID1 J021949.3+151741"
  - "NGC 6946"
  - "LEDA 1480729"
  - "WISEA J231839.07+155734.2"
summary_rows:
  - label: SN 2004et
    value: "1.10 to 2.80 mJy at 3 GHz"
    dim: "Type IIP, 7.7 Mpc; ages 15 to 20 years; VLASS alone"
  - label: PTF10xfl
    value: "1.2 to 0.3 mJy at 3 GHz"
    dim: "Type IIb, redshift 0.04 to 0.05; VLASS and ASKAP"
  - label: SN 2024pkt
    value: "r 19.76 to 19.42"
    dim: "Type II, redshift 0.025; ZTF and SPHEREx; days 315 to 690"
  - label: Cause
    value: "late collision with gas (possible)"
    dim: "SN 2004et: a compact source is as open; no late spectra of the other two known to us"
reproduce:
  command: "python3 findings/code/supernovae-that-changed-late/verify.py"
  files:
    - path: findings/code/supernovae-that-changed-late/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/supernovae-that-changed-late/objects.csv
      label: "The three supernovae: position, type, distance, date of the explosion"
    - path: findings/code/supernovae-that-changed-late/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/supernovae-that-changed-late/radio.csv
      label: "SN 2004et and PTF10xfl: VLASS, ASKAP and LOFAR measurements"
    - path: findings/code/supernovae-that-changed-late/vlass_inband.csv
      label: "SN 2004et: brightness and its slope with frequency inside the VLASS band"
    - path: findings/code/supernovae-that-changed-late/vlass_field_sources.csv
      label: "Five other sources in the VLASS images of SN 2004et"
    - path: findings/code/supernovae-that-changed-late/webb.csv
      label: "SN 2004et: change in three Webb filters, 2022 to 2023"
    - path: findings/code/supernovae-that-changed-late/ztf_images.csv
      label: "SN 2024pkt: brightness in each ZTF difference image"
    - path: findings/code/supernovae-that-changed-late/ztf_means.csv
      label: "SN 2024pkt: ZTF means, both fields together and apart"
    - path: findings/code/supernovae-that-changed-late/ztf_positions.csv
      label: "SN 2024pkt: place of the light in stacked ZTF images"
    - path: findings/code/supernovae-that-changed-late/galaxy_centre.csv
      label: "Middle of the galaxy of SN 2024pkt in five catalogues"
    - path: findings/code/supernovae-that-changed-late/spherex_exposures.csv
      label: "SN 2024pkt and four other galaxies: SPHEREx, 3.8 to 5 micrometres"
    - path: findings/code/supernovae-that-changed-late/host_level.csv
      label: "SPHEREx against WISE images from before the explosion"
    - path: findings/code/supernovae-that-changed-late/neowise_visits.csv
      label: "The galaxy of SN 2024pkt in NEOWISE, 2013 to 2024"
    - path: findings/code/supernovae-that-changed-late/vlass_photometry.py
      label: "From the VLASS images to the brightness"
    - path: findings/code/supernovae-that-changed-late/ztf_photometry.py
      label: "From the ZTF difference images to the brightness"
    - path: findings/code/supernovae-that-changed-late/ztf_lightcurve.py
      label: "Zero levels and means of the ZTF measurements"
    - path: findings/code/supernovae-that-changed-late/ztf_position.py
      label: "Place of the late light in stacked ZTF images"
    - path: findings/code/supernovae-that-changed-late/spherex_photometry.py
      label: "From the SPHEREx images to the brightness"
    - path: findings/code/supernovae-that-changed-late/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/supernovae-that-changed-late/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "VLASS images (CADC); RACS-low, RACS-mid and RACS-low3 catalogues (VizieR); LoTSS image; ZTF difference images (IRSA); SPHEREx images (IRSA); unWISE and NEOWISE; JWST MIRI images of programmes 2666 and 3772 (MAST)"
credit:
  observed_by: "NRAO VLA Sky Survey (VLASS); ASKAP (RACS); LOFAR (LoTSS); ZTF; SPHEREx; WISE; JWST"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and catalogues"
  found_by: "The supernovae: S. Moretti (SN 2004et), PTF (PTF10xfl), ATLAS (SN 2024pkt). The late changes: Josh Ludan, with AI agents (Claude)"
data:
  survey: "VLASS; RACS; ZTF; SPHEREx; LoTSS"
  release: "VLASS epochs 1 to 4; RACS-low DR1; RACS-mid DR1; RACS-low3; ZTF images to June 2026; SPHEREx to November 2026"
  usage_rules: "Public data. Cite VLASS and NRAO, CSIRO ASKAP and RACS, LoTSS, ZTF and IRSA, SPHEREx, WISE, JWST and MAST"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS", "arXiv", "OpenAlex full text", "SIMBAD", "VizieR", "Transient name lists 2000 to 2026", "Skydex"]
  result: "Known: the three supernovae and their types. NASA ADS (25 December 2026) lists 13 texts on the radio light of SN 2004et, the newest from 2019, none by title on a late rise; one on PTF10xfl, a search for outbursts before the explosion; two on SN 2024pkt, both TNS reports. PTF10xfl is not among the 19 supernovae of arXiv:2106.09737. The transient lists hold no other report at the three places. None is on Skydex by position. Full log: findings/code/supernovae-that-changed-late/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/supernovae-that-changed-late/ztf_images.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Flux (µJy)"
    series:
    - label: "r"
      color: "#1d4ed8"
      style: "points"
      points: [[2019.6628, 5.22], [2019.7149, 1.3], [2019.7256, 8.66], [2019.7474, -2.31], [2019.7832, 3.1], [2019.8294, 1.74], [2019.8294, -1.62], [2019.8375, 0.35], [2019.9169, -10.38], [2019.9169, -1.62], [2022.6115, -81.76], [2022.6472, 18.3], [2022.6524, -14.78], [2022.7317, -22.88], [2022.7617, 0.82], [2022.7784, -8.03], [2022.8026, -12.82], [2022.8193, 1.32], [2022.8217, 5.7], [2022.8248, -12.72], [2022.844, -5.09], [2023.0626, -7.05], [2023.0626, -13.53], [2023.0626, -0.37], [2023.1091, -23.3], [2023.2909, 0.54], [2023.2991, -8.44], [2023.3073, -8.99], [2023.3073, -16.18], [2023.3292, -1.37], [2023.3292, 6.37], [2023.477, -5.46], [2023.5151, -11.7], [2023.5399, -12.84], [2023.5481, -4.17], [2023.5507, -12.49], [2023.5562, -14.72], [2023.6519, 10.17], [2023.6547, -23.77], [2023.6572, -8.92], [2023.6573, 0.28], [2023.6601, -5.07], [2023.6627, 2.85], [2023.6796, 3.15], [2023.6849, 0.2], [2023.693, -0.11], [2023.712, -0.2], [2023.7176, -9.6], [2023.7281, 2.22], [2023.7313, -1.51], [2023.761, -5.21], [2023.8131, -7.47], [2023.8648, -5.82], [2024.0701, -8.63], [2024.0701, 2.73], [2024.0728, -29.28], [2024.0729, -44.16], [2024.0838, -2.23], [2024.0838, -14.45], [2024.0838, -11.7], [2024.0838, -18.81], [2024.1112, -29.94], [2024.1112, 2.91], [2024.1112, -10.45], [2024.1194, -5.86], [2024.3012, 19.25], [2024.3012, 9.13], [2024.3012, 7.23], [2024.3039, 6.65], [2024.3039, 5.07], [2024.3039, 21.79], [2024.3066, 10.96], [2024.3066, 5.15], [2024.3066, -8.88], [2024.3285, -2.01], [2024.3285, 9.1], [2024.3285, -5.31], [2024.4623, -23.84], [2024.55, 678.57], [2024.5637, 524.91], [2024.5884, 365.55], [2024.5993, 320.23], [2024.6239, 260.55], [2024.6294, 260.24], [2024.6595, 214.54], [2024.6811, 209.24], [2024.6949, 194.08], [2024.725, 191.17], [2024.7767, 152.47], [2024.7821, 156.29], [2024.8533, 128.06], [2024.8615, 106.08], [2024.8999, 83.52], [2024.9109, 101.72], [2024.9162, 41.36], [2024.9217, 52.77], [2024.9274, 77.08], [2024.9381, 74.63], [2024.9655, 67.52], [2024.971, 77.45], [2024.9873, 57.04], [2024.9928, 62.61], [2024.9983, 65.95], [2025.0038, 57.55], [2025.0093, 64.9], [2025.0231, 34.93], [2025.0284, 53.3], [2025.0339, 68.98], [2025.0394, 63.5], [2025.0858, 61.85], [2025.0859, 45.86], [2025.0886, 53.2], [2025.0886, 63.12], [2025.0886, 71.19], [2025.094, 61.81], [2025.0941, 59.84], [2025.0941, 64.91], [2025.0968, 46.39], [2025.0968, 73.23], [2025.0968, 60.84], [2025.105, 71.1], [2025.1105, 84.26], [2025.2895, 37.67], [2025.2895, 29.78], [2025.2896, 28.02], [2025.3005, 50.52], [2025.3005, 59.23], [2025.3005, 74.45], [2025.3032, 142.93], [2025.3059, 87.52], [2025.3059, 18.16], [2025.306, 55.22], [2025.3087, 47.23], [2025.3087, 48.39], [2025.3087, 38.21], [2025.3114, 49.35], [2025.3114, 37.58], [2025.3278, 33.83], [2025.3278, 56.21], [2025.3797, 52.64], [2025.3798, 54.6], [2025.3798, 53.15], [2025.3853, 69.9], [2025.3853, 55.8], [2025.3853, 56.6], [2025.3879, 36.17], [2025.388, 52.87], [2025.3908, 60.58], [2025.3908, 48.7], [2025.3908, 65.3], [2025.3962, 52.8], [2025.4345, 37.05], [2025.4454, 28.82], [2025.4508, 38.58], [2025.4562, 43.15], [2025.4673, 44.53], [2025.4728, 27.36], [2025.4808, 33.26], [2025.4811, 28.1], [2025.4892, 34.1], [2025.4973, 43.48], [2025.5025, 33.46], [2025.5712, 32.69], [2025.5766, 29.75], [2025.5847, 37.43], [2025.5903, 48.65], [2025.5986, 36.04], [2025.6068, 34.29], [2025.6177, 43.12], [2025.623, 38.93], [2025.6286, 34.34], [2025.6396, 41.3], [2025.645, 35.94], [2025.6533, 33.37], [2025.6615, 32.82], [2025.6669, 41.33], [2025.6779, 42.61], [2025.6835, 40.75], [2025.6887, 30.22], [2025.6943, 45.31], [2025.7049, 33.88], [2025.7105, 40.76], [2025.7216, 42.43], [2025.7298, 39.14], [2025.7489, 40.2], [2025.7542, 44.73], [2025.7597, 24.98], [2025.7654, 35.86], [2025.7706, 45.59], [2025.7787, 24.96], [2025.7927, 35.89], [2025.7982, 48.11], [2025.8036, 54.98], [2025.8117, 39.16], [2025.8172, 31.73], [2025.8229, 42.76], [2025.828, 44.76], [2025.8338, 48.57], [2025.8499, 47.59], [2025.8556, 41.54], [2025.8607, 35.64], [2025.8663, 41.96], [2025.8991, 39.92], [2025.9047, 43.78], [2025.9099, 43.24], [2025.9238, 62.71], [2025.9292, 30.66], [2025.9348, 35.13], [2025.9455, 46.26], [2025.9512, 31.96], [2025.9592, 34.86], [2025.9647, 47.79], [2025.9705, 56.07], [2025.9757, 68.62], [2025.9921, 41.37], [2026.0221, 52.65], [2026.0332, 75.09], [2026.0386, 55.61], [2026.0497, 44.85], [2026.0551, 198.95], [2026.2861, 25.74], [2026.2861, 28.7], [2026.2916, 73.81], [2026.2944, 75.61], [2026.2998, 74.76], [2026.2998, 78.19], [2026.2998, 79.64], [2026.3025, 60.45], [2026.3026, 56.57], [2026.3026, 8.26], [2026.3107, 48.75], [2026.3107, 69.52], [2026.3108, 72.33], [2026.349, 61.59], [2026.3518, 74.83], [2026.3545, 51.66], [2026.3572, 39.72], [2026.3627, 63.52], [2026.3655, 79.16], [2026.3682, 66.99], [2026.3819, 63.16], [2026.3846, 75.1], [2026.3901, 69.28], [2026.3928, 66.85], [2026.3955, 63.42], [2026.412, 49.08], [2026.4175, 35.19]]
    - label: "g"
      color: "#c83232"
      style: "points"
      points: [[2022.6062, 2.43], [2022.7318, -1.31], [2022.7427, -6.19], [2022.7509, -5.14], [2022.7727, 11.19], [2022.8875, 6.91], [2022.967, 2.68], [2023.0352, -2.28], [2023.4331, -5.73], [2023.4905, -6.56], [2023.5153, -4.8], [2023.5673, 1.83], [2023.6163, -0.36], [2023.6577, -14.32], [2023.7314, 2.13], [2023.7612, -10.6], [2023.8593, 5.16], [2023.8593, 7.34], [2023.8648, -2.73], [2023.865, 2.93], [2023.9388, 1.53], [2024.4625, 1.11], [2024.9108, 53.43], [2024.9162, 178.14], [2024.9272, 43.42], [2024.9328, 65.4], [2024.9381, 46.94], [2024.9435, 36.42], [2024.952, 52.03], [2024.9571, 57.31], [2024.9654, 52.74], [2024.9708, 50.07], [2024.9763, 48.06], [2024.9874, 38.37], [2024.9927, 53.68], [2025.0092, 42.17], [2025.0148, 51.05], [2025.0229, 28.57], [2025.0283, 44.4], [2025.0393, 38.64], [2025.0503, 45.94], [2025.3798, 19.11], [2025.388, 15.79], [2025.4344, 13.3], [2025.4455, 20.7], [2025.451, 12.58], [2025.4564, 22.45], [2025.4618, 20.27], [2025.4674, 10.49], [2025.4728, 28.32], [2025.4893, 13.92], [2025.6178, 6.11], [2025.6832, 10.16], [2025.6888, 4.18], [2025.6942, 2.11], [2025.705, 9.81], [2025.7216, 17.27], [2025.7299, 3.95], [2025.7546, 16.43], [2025.7599, 11.6], [2025.7652, 11.09], [2025.7788, 16.97], [2025.8118, 5.36], [2025.8172, 16.15], [2025.8336, 15.51], [2025.8609, 9.1], [2025.9594, 13.62], [2025.9649, 8.03], [2026.0331, 8.52], [2026.0496, 17.4]]
---

## Plain-language summary

Most supernovae fade for good within a few years. Three did not: one grew brighter in radio waves between 15 and 20 years after it exploded, one shone strongly in radio 7 to 10 years after it exploded and has faded since, and one is growing brighter again in red and infrared light.

## Introduction

Massive stars can shed gas long before they explode. When the debris reaches that gas years later, the supernova brightens again. Others are known (Stroh et al. 2021, arXiv:2106.09737; Rose et al. 2024, arXiv:2410.01375), lately SN 2007it at age 18 (Acero et al. 2026, arXiv:2604.20076).

## Methods

We measured each supernova in public VLASS and ZTF images and SPHEREx maps, and other sources in the same way. ASKAP values come from the RACS catalogues.

## Results

| Supernova (RA, Dec) | Type, distance | Exploded | What changed | Seen by |
|---|---|---|---|---|
| SN 2004et (308.85567, +60.12159) | IIP, 7.7 Mpc | September 2004 | 3 GHz: 1.10 ± 0.13 (April 2019), 1.56 ± 0.15 (October 2021), 2.80 ± 0.14 mJy (July 2024) | VLASS alone |
| PTF10xfl (34.95592, +15.29495) | IIb, redshift 0.04 to 0.05 | September 2010 | 3 GHz: 1.19 ± 0.12 (October 2017), 1.11 ± 0.16 (August 2020), 0.55 ± 0.14 (February 2023), 0.29 ± 0.17 mJy (October 2025) | VLASS; ASKAP: 1.40 ± 0.24 (0.9 GHz, October 2019), 1.24 ± 0.17 (1.4 GHz, January 2021), 0.95 ± 0.20 mJy (0.9 GHz, January 2024) |
| SN 2024pkt (349.66291, +15.95920) | II, redshift 0.025 | July 2024 | r 19.76 ± 0.05 (days 315 to 450 after the top) to 19.42 ± 0.08 (days 630 to 690), ZTF field 598; 3.8 to 5 µm: up by 0.28 ± 0.08 mJy (days 330 to 700) | ZTF; SPHEREx |

**SN 2004et.** The rise is 5.5 standard errors strong, calibration included; five other sources in the images stay within 5 percent. Only VLASS shows it. Its first radio peak reached 2.5 mJy at 5 GHz in 2004 (Argo et al. 2005, arXiv:astro-ph/0505487); the last published value we know is 1.23 ± 0.07 mJy at 8.4 GHz in February 2005 (Martí-Vidal et al. 2007, arXiv:0705.3853). Inside the VLASS band the light grows with frequency (index +1.9 ± 0.2; the other sources −1.2 to +0.2), so something absorbs the lower frequencies. LOFAR agrees: nothing at 144 MHz (below 0.7 mJy; an ordinary source would give 9). Webb saw no infrared brightening from September 2022 to August 2023. Broad lines at age 10 already pointed to a collision with gas (Long et al. 2019, arXiv:1903.01318).

**PTF10xfl.** With 5 to 7 × 10^28 erg/s/Hz at age 7 to 10 it outshone the median radio peak of supernovae (Bietenholz et al. 2021, arXiv:2011.11737) at least 1,500-fold. It has since lost 62 ± 10 percent at 3 GHz (4.4 standard errors, VLASS only; ASKAP cannot tell). It lies 8 arcsec from the centre of its galaxy. Type and redshift come from Strotjohann et al. (2015, arXiv:1508.04775).

**SN 2024pkt.** Radioactive decay alone would have left r 24 by day 660. Instead the red light stopped fading and rose: 1.4-fold in ZTF field 598 (3.9 standard errors), 1.2-fold in field 1594 from day 305 to 665 (3.6). Green light fell from g 19.7 to 21.2: a red hydrogen line would do that. SPHEREx shows the infrared rise (3.3 standard errors; four other galaxies stay within 0.04 mJy) and, at 4.6 µm, 1.2 ± 0.2 mJy more than the galaxy gave before.

## Discussion

**Interpretation.** Late collisions with shed gas may explain all three. In SN 2004et a compact source in the middle, as in SN 1986J (Bietenholz & Bartel 2017, arXiv:1707.06596), is as open: absorption is shown, its cause is not. In SN 2024pkt a flare of the galaxy's nucleus is unlikely, not excluded: the late light lies 0.1 arcsec from the supernova and 0.4 from the galaxy's middle.

**Known before.** The supernovae and their types. NASA ADS (25 December 2026) shows no title about a late change.

**What would settle it.** For SN 2004et, a second radio telescope to confirm the rise, and intercontinental baselines: a ring 5 to 11 milliarcseconds wide means a collision, a point a compact source. For SN 2024pkt, a spectrum: a broad hydrogen line means a collision.
