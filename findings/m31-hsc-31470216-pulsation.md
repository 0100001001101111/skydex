---
id: m31-hsc-31470216-pulsation
name: The Andromeda star that kept coming back
short_description: Two Hubble images a decade apart caught the same star faint. In between, its red light rose almost tenfold.
claim: HSC 31470216 is a likely counterpart of POINT-AGAPE 38613. Its Hubble returns, ground-based timing and narrow-band colors favor a pulsating cool giant with a roughly 320-day cycle.
claim_type: link
kind: variable-star
uat:
- Long period variable stars
- Pulsating variable stars
- Asymptotic giant branch stars
moving: false
discoverer: Will DePue (@0hq)
discovered_date: '2026-12-25'
status: candidate
viewer: data-plot
images:
  figure: findings/assets/m31-hsc-31470216-pulsation/hubble.webp
  figure_caption: Hubble ACS F814W on a common scale. The circle marks HSC 31470216. Percentages give the median of three flux ratios to October 28, 2003.
  survey: auto
  fov_arcsec: 1.55
  crosshair: false
coords:
  ra_deg: 11.216437285
  dec_deg: 41.546820498
identifiers:
- HSC 31470216
- POINT-AGAPE 38613 (candidate association)
summary_rows:
- label: June to December 2012
  value: 19% to 180% of reference
- label: February 2022
  value: 20% of reference
- label: Pan-STARRS alone
  value: About 326 days
- label: ZTF alone
  value: About 316 days
reproduce:
  command: python3 findings/code/m31-hsc-31470216-pulsation/clock.py && python3 findings/code/m31-hsc-31470216-pulsation/atmosphere.py
  files:
  - path: findings/code/m31-hsc-31470216-pulsation/report.md
    label: Why the same star kept going dark · illustrated review
  - path: findings/code/m31-hsc-31470216-pulsation/timing.md
    label: Predicting the bright months and testing the annual cycle
  - path: findings/code/m31-hsc-31470216-pulsation/atmosphere.md
    label: Colors, source identification and alternatives to pulsation
  - path: findings/code/m31-hsc-31470216-pulsation/clock.py
    label: Check the timing with Python 3 or refit with NumPy
  - path: findings/code/m31-hsc-31470216-pulsation/atmosphere.py
    label: Check measured colors and model scores with Python 3
  - path: findings/code/m31-hsc-31470216-pulsation/hubble.csv
    label: Hubble observation IDs, profile fluxes and three flux ratios
  - path: findings/code/m31-hsc-31470216-pulsation/panstarrs.csv
    label: Pan-STARRS warp identifiers and residuals including the rejected fit
  - path: findings/code/m31-hsc-31470216-pulsation/ztf.csv
    label: 167 ZTF i exposures and measured differences
  - path: findings/code/m31-hsc-31470216-pulsation/positions.csv
    label: POINT-AGAPE position checks at 110 survey locations
  - path: findings/code/m31-hsc-31470216-pulsation/pairs.csv
    label: Pan-STARRS image differences with neighbors
  - path: findings/code/m31-hsc-31470216-pulsation/timing.csv
    label: Independent fits, competing peaks and annual controls
  - path: findings/code/m31-hsc-31470216-pulsation/atm-optical.csv
    label: Hubble color and position differences
  - path: findings/code/m31-hsc-31470216-pulsation/atm-zeropoints.csv
    label: Near-infrared aperture corrections
  - path: findings/code/m31-hsc-31470216-pulsation/atm-cn.csv
    label: Molecule-sensitive colors of comparison stars
  - path: findings/code/m31-hsc-31470216-pulsation/atm-rises.csv
    label: Sensitivity to aperture and reference choices
  - path: findings/code/m31-hsc-31470216-pulsation/atm-ztf.csv
    label: Hubble-registered ZTF difference fits
  - path: findings/code/m31-hsc-31470216-pulsation/atm-irac.csv
    label: Spitzer positions and changes
  - path: findings/code/m31-hsc-31470216-pulsation/atm-models.csv
    label: Passband predictions and diagnostic scores
  - path: findings/code/m31-hsc-31470216-pulsation/atm-patches.csv
    label: Partial dust coverage and possible blending
  data_inputs: HST ACS F814W programs 9767, 12111 and 16730 at MAST. Pan-STARRS1 i z y warps in skycell 2159.033. ZTF i science images and Spitzer IRAC from IRSA. CFHT MegaCam CN and TiO from CADC. See the tables and notes for image IDs, sampling and model assumptions.
credit:
  observed_by: HST ACS and WFC3 teams including PHAT, Pan-STARRS1, ZTF, CFHT MegaCam and Spitzer IRAC
  measured_by: Will DePue with OpenAI Codex, using public archival data
  found_by: POINT-AGAPE (prior variable). Will DePue with OpenAI Codex (proposed Hubble association and timing tests).
data:
  survey: Hubble, Pan-STARRS1, ZTF, CFHT and Spitzer
  release: Public archival data accessed by 25 December 2026
  usage_rules: Derived measurements and figures. Original observations remain subject to each archive’s terms.
known_check:
  date: '2026-12-25'
  sources:
  - Hubble Source Catalog
  - POINT-AGAPE
  - Goldman et al. PHAT catalog
  - Skydex
  - arXiv
  - OpenAlex
  - Zenodo
  - NED
  - VSX via Skydex
  - ALeRCE
  result: Likely association with POINT-AGAPE 38613 (published in 2004). NED lists SSTSL2 J004451.95+413248.3 at 0.2″. An ALeRCE alert 8.2″ away is separate. The automated VSX search found no match within 20″. Direct VSX, TNS, SIMBAD and Gaia DR3 queries failed or were unavailable. ExoFOP yielded no usable ID. Literature searches by identifier and rounded coordinates are incomplete. No new-star claim.
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/m31-hsc-31470216-pulsation/ztf.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Flux"
    series:
    - label: "Measurements"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.5295, -5.50418], [2018.5489, -9.62185], [2018.5981, 4.2217], [2018.6253, -6.34388], [2018.6661, -18.9342], [2018.6771, -11.5003], [2018.7208, -10.3851], [2018.7619, -0.768798], [2018.844, -2.02045], [2018.8521, -10.3902], [2019.5153, 1.72168], [2019.5262, -3.70234], [2019.5426, -3.03886], [2019.5536, 0.0638522], [2019.567, -6.92356], [2019.5837, -9.61277], [2019.6165, 1.62411], [2019.6274, -0.86571], [2019.6382, -3.2233], [2019.652, -2.99234], [2019.6822, -11.5908], [2019.6822, -11.3463], [2019.6959, 4.1103], [2019.7204, 1.04789], [2019.7204, 4.37585], [2019.7313, -4.02733], [2019.7586, 5.18299], [2020.6675, 0.682167], [2020.7168, -6.05772], [2020.7252, 3.60956], [2020.744, 14.0981], [2020.7826, 10.0348], [2020.7852, 6.83621], [2020.7936, -3.81756], [2020.8043, -2.87528], [2020.8071, -3.69844], [2020.8645, 5.4554], [2020.8864, 4.48292], [2020.96, 13.9387], [2021.0149, -0.985207], [2021.0479, -10.4687], [2021.1051, -11.2714], [2021.1135, -5.2267], [2021.1462, 3.84263], [2021.4509, -21.4605], [2021.4674, 1.08976], [2021.4919, 5.34902], [2021.5057, -7.13733], [2021.5166, -2.40462], [2021.5275, -3.42578], [2021.5822, 10.2651], [2021.5905, 13.7112], [2021.6014, 5.51597], [2021.6124, 16.5649], [2021.6151, 7.95496], [2021.6534, 13.9123], [2021.6751, 11.774], [2021.7082, 12.3156], [2021.7163, 8.20069], [2021.7218, 11.164], [2021.7243, 15.0787], [2021.7243, 25.2412], [2021.7273, -1.06687], [2021.7353, 0.0537607], [2021.7462, -1.6972], [2021.7572, 2.50302], [2021.771, 18.4257], [2021.7873, -9.01455], [2021.7899, 2.74322], [2021.8064, -4.24692], [2021.8284, 3.31797], [2021.8366, -3.52079], [2021.8392, 4.26295], [2021.8444, 4.37095], [2021.8475, -1.9411], [2021.8529, 0.87558], [2021.8665, 8.05535], [2021.8692, 6.82273], [2022.4612, 14.534], [2022.4747, 25.0861], [2022.4968, 22.8867], [2022.505, 6.94989], [2022.557, 5.42174], [2022.5652, 12.3327], [2022.5734, 6.99186], [2022.5953, 22.859], [2022.6033, 2.95732], [2022.6228, 16.5789], [2022.6337, 11.4635], [2022.6365, 9.32895], [2022.6389, 6.09747], [2022.6417, 20.0192], [2022.6472, 13.5555], [2022.6553, 10.7132], [2022.6664, -2.5807], [2022.7183, 5.48319], [2022.7292, 8.32744], [2022.7375, 7.48222], [2022.7567, -3.6596], [2022.7649, -3.42376], [2022.7948, -0.692709], [2022.814, -3.68033], [2022.8192, 3.26336], [2022.8222, -5.86416], [2022.8303, -3.88461], [2022.8414, -5.17559], [2022.8631, -1.35501], [2022.8716, -5.50151], [2022.8959, -7.054], [2023.4522, 5.37018], [2023.4604, 11.2633], [2023.4797, 12.4603], [2023.5152, 2.36104], [2023.5262, 5.94753], [2023.5535, 11.1878], [2023.5753, 0.901211], [2023.5946, -7.57026], [2023.6137, -7.1655], [2023.6466, 5.91489], [2023.6466, 7.99866], [2023.6545, 2.45672], [2023.6767, 4.84559], [2023.6846, -4.42516], [2023.6929, -4.91111], [2023.7013, -13.7175], [2023.7094, 1.52084], [2023.7174, -1.22863], [2023.7286, -14.5527], [2023.7368, -6.8048], [2023.7369, 0.283526], [2023.7695, 3.83103], [2023.7805, -11.7731], [2023.7887, -7.33186], [2023.8132, -17.2574], [2023.8406, -14.372], [2023.8486, -3.16731], [2023.8622, -4.46395], [2023.8704, 5.14582], [2023.9307, -6.27428], [2023.958, -4.86748], [2024.4571, 9.15174], [2024.4763, -5.08736], [2024.4843, 10.5514], [2024.5554, -11.1416], [2024.5638, 0.424925], [2024.5939, -3.49453], [2024.6537, -16.1714], [2024.6621, -0.0907575], [2024.6703, -1.24514], [2024.6786, -19.0519], [2024.6869, 4.16124], [2024.6953, -8.28866], [2024.7143, -7.61369], [2024.7282, -0.421432], [2024.7304, 0.739349], [2024.7331, -16.6183], [2024.7417, -0.17041], [2024.769, -2.76374], [2024.788, -4.16326], [2024.8153, 1.61829], [2024.8315, 3.11379], [2024.8451, 8.47124], [2024.8537, -26.8873], [2024.889, 0.399464], [2024.9, -7.75136], [2024.9247, -5.20368], [2024.9683, 4.75205]]
---

## Plain-language summary

In June 2012, Hubble saw a star in Andromeda down to a fifth of its old red light. Ten years later it looked just as faint. Two snapshots could easily suggest the star had faded for good. **In December 2012 the same spot was nearly ten times as bright as it had been in June.**

We think Hubble caught a giant star near the bottom of two different cycles. We could even use the older pictures to predict which months it would look bright years later.

## Introduction

We picked this position from a [search for large optical declines](https://skydex.org/hst-f814w-faders-infrared-219). A [2004 survey of Andromeda](https://arxiv.org/abs/astro-ph/0401374) had already recorded a variable with a roughly 328-day cycle nearby. Correcting a systematic offset using surrounding stars brings [POINT-AGAPE 38613](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FMNRAS%2F351%2F1071%2Ftable23&Seq=38613) from 1.78″ to 0.25″ away.

## Methods

We fitted the timing using Hubble and 40 Pan-STARRS images through 2014. We carried it forward without adjusting the cycle length or timing of maximum light. We then compared it with 167 usable Zwicky Transient Facility images in 41 months from July 2018 through December 2024. This was a retrospective test. We already knew about the Hubble return.

## Results

The early fit favored 324 days. It placed the February 2022 Hubble visit near minimum. The median ground measurement was higher by 8.7 microjanskys in the predicted bright months than in the predicted faint months. Only 14 of 5,040 ways to rearrange seven observing seasons matched or beat the original correlation. A one-year cycle predicted poorly. Removing the Pan-STARRS i band also spoiled the prediction.

ZTF alone favored 316 days. The combined optical fit gave 322 days. A separate measurement of the change favored the Hubble star over its nearest competing infrared source, 0.79″ away.

## Discussion

A pulsating red giant is the best explanation we have. As its atmosphere cools, molecules can absorb much of the visible light. The colors measured through two molecule-sensitive filters resemble those of oxygen-rich giants. A patch of dust could contribute, and nearby stars complicate the infrared evidence. Spectra at high and low light could test for atmospheric motion and changes in absorption.

[Illustrated investigation](https://github.com/macrogrants/skydex/blob/main/findings/code/m31-hsc-31470216-pulsation/report.md) · [Timing and control tests](https://github.com/macrogrants/skydex/blob/main/findings/code/m31-hsc-31470216-pulsation/timing.md) · [Which star changed and could dust explain it?](https://github.com/macrogrants/skydex/blob/main/findings/code/m31-hsc-31470216-pulsation/atmosphere.md)
