---
id: at2024qor-nuclear-flare-xray-dust-echo
name: "AT 2024qor"
short_description: "Black hole may have torn a star apart: X-rays and a late infrared glow found. Awaiting a spectrum to confirm."
claim: >-
  CANDIDATE, awaiting an optical spectrum. The known, unclassified optical transient AT 2024qor (GOTO, Gaia) lies at the
  centre of a galaxy with photometric redshift 0.246 ± 0.022. It is also an X-ray source (Einstein Probe FXT, all seven
  public visits, July to October 2024, about 1.4e-13 erg/s/cm2 at 0.2-2.3 keV, absent from the eRASS:3 catalogue) and a
  delayed infrared flare that faded by 38 ± 6% from June 2025 to June 2026. The data favour a tidal disruption event,
  but an active nucleus switching on is not excluded.
claim_type: link
status: candidate
kind: tidal disruption event candidate (unclassified nuclear transient)
uat:
  - Tidal disruption
  - Galaxy nuclei
  - X-ray transient sources
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: "findings/assets/at2024qor-nuclear-flare-xray-dust-echo/figure.webp"
  figure_caption: "AT 2024qor in visible light, infrared and X-rays. SPHEREx bars show its 15% scale uncertainty against NEOWISE."
coords:
  ra_deg: 13.597208
  dec_deg: -37.356731
  epoch_mjd: null
identifiers: ["AT 2024qor", "GOTO24dvz", "Gaia24cbe", "BGEM J005423.33-372124.2", "WISEA J005423.32-372124.0"]
summary_rows:
  - {label: "status", value: "candidate, awaiting an optical spectrum", dim: "no spectroscopic redshift or class is public"}
  - {label: "visible peak", value: "July-August 2024", dim: "nucleus brighter by 1.20 mag in g, 0.51 mag in r (VST); then e-folding in about 190-200 days"}
  - {label: "X-ray flux, 0.2-2.3 keV", value: "about 1.4e-13 erg/s/cm2", dim: "0.9-2.5e-13 with calibration; 77 counts against 2 background"}
  - {label: "infrared, 3.4 µm", value: "1.66 ± 0.07 × quiet level", dim: "NEOWISE, June 2024; faded by 38 ± 6% between June 2025 and June 2026 (SPHEREx)"}
reproduce:
  command: "python3 findings/code/at2024qor-nuclear-flare-xray-dust-echo/analyze.py figure.png"
  files:
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/analyze.py, label: "All numbers and the figure, no network"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/results.txt, label: "Output of analyze.py"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/einstein_probe.csv, label: "Einstein Probe FXT counts per visit"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/vst.csv, label: "VST nightly brightness changes, 2023-2025"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/gaia_alert.csv, label: "Gaia alert light curve, usable points"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/neowise.csv, label: "NEOWISE single exposures"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/spherex.csv, label: "SPHEREx fluxes, target and two control sources"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/spherex_0p75_1p1um_positions.csv, label: "SPHEREx 0.75-1.1 micron fluxes, target and 82 control positions"}
  data_inputs: "ESA EPSA Einstein Probe FXT (obs 11908425473, 11908425474, 11908537601, 11908636935, 11908683015, 11908736265, 11908776714); ESO archive VST/OmegaCAM (113.26YU, 114.27U1 and 2023 NGC 300 frames); Gaia Photometric Science Alerts; IRSA NEOWISE-R and SPHEREx; eRASS:3; Legacy Surveys DR10; TNS"
credit:
  observed_by: "GOTO and Gaia (optical transient); Einstein Probe FXT; ESO VST; NEOWISE; SPHEREx; eROSITA"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks): X-ray source, infrared flare and visible fade. Optical transient: GOTO and Gaia Alerts"
data:
  survey: "Einstein Probe FXT, VST, Gaia Alerts, NEOWISE, SPHEREx, eRASS:3"
  release: "Public data on 2026-12-27"
  usage_rules: "Public archives"
known_check:
  date: "2026-12-27"
  sources: [TNS, "ATel (titles only)", GCN, arXiv, OpenAlex, "VizieR (cone search)", NED, Skydex, "text of 37 related papers"]
  result: "The optical transient is known: reported to TNS by GOTO (2024-07-30), Gaia Alerts (2024-07-31) and BlackGEM (2026-05-27), with no class, redshift or spectrum. No report of its X-rays or infrared flare was found. Not checked: ADS full text, SIMBAD (service down) and unpublished work by the Einstein Probe team."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/at2024qor-nuclear-flare-xray-dust-echo/gaia_alert.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Brightness, Gaia G (mag)"
    invert_y: true
    series:
    - label: "Gaia G"
      color: "#1d4ed8"
      style: "points"
      points: [[2014.583, 20.1], [2014.5835, 20.17], [2014.5837, 20.08], [2014.5842, 20.13], [2014.5844, 20.32], [2014.5849, 20.24], [2014.5851, 20.15], [2014.5856, 20.18], [2014.8544, 20.25], [2014.8546, 20.15], [2015.089, 20.16], [2015.409, 19.99], [2015.502, 20.16], [2015.5022, 20.14], [2015.6416, 20.16], [2015.6423, 20.2], [2015.643, 20.22], [2015.6437, 20.25], [2015.9799, 20.16], [2016.113, 20.25], [2016.1133, 20.11], [2017.1249, 19.99], [2017.1258, 19.96], [2017.1345, 20.04], [2017.2904, 20.05], [2017.2906, 20.03], [2017.2913, 19.96], [2017.4096, 20.05], [2017.5654, 20.0], [2017.8921, 19.96], [2017.9742, 20.0], [2018.0362, 20.03], [2018.298, 20.03], [2018.2982, 20.0], [2018.3309, 19.98], [2018.3311, 20.01], [2018.5315, 20.16], [2018.7791, 20.18], [2018.7798, 20.02], [2018.8019, 19.93], [2018.8037, 20.11], [2019.0632, 20.09], [2019.8356, 20.19], [2019.8801, 19.99], [2020.1201, 20.05], [2020.2956, 19.99], [2020.2958, 20.0], [2020.2962, 20.1], [2020.5986, 19.89], [2020.5991, 19.86], [2020.7811, 19.96], [2020.7818, 19.85], [2020.7827, 19.84], [2020.8085, 20.11], [2020.8092, 20.12], [2021.0146, 19.97], [2021.3269, 20.19], [2021.3734, 20.01], [2021.3736, 20.02], [2021.4735, 19.96], [2021.6282, 20.0], [2021.8066, 19.99], [2021.8068, 19.95], [2021.8586, 20.24], [2021.8588, 20.14], [2021.9539, 19.96], [2022.0517, 19.9], [2022.4125, 20.05], [2022.4128, 20.06], [2022.5049, 20.09], [2022.8355, 20.02], [2022.8357, 19.97], [2022.9828, 20.03], [2023.0888, 20.02], [2023.0892, 19.97], [2023.4524, 20.0], [2023.5365, 20.08], [2023.865, 20.09], [2023.8652, 20.1], [2023.9398, 20.01], [2024.1297, 19.51], [2024.1304, 19.58], [2024.1306, 19.58], [2024.1311, 19.58], [2024.1313, 19.6], [2024.132, 19.57], [2024.1325, 19.59], [2024.1327, 19.5], [2024.1332, 19.52], [2024.1338, 19.65], [2024.134, 19.59], [2024.1345, 19.59], [2024.1347, 19.56], [2024.1352, 19.53], [2024.1354, 19.6], [2024.1359, 19.5], [2024.1361, 19.59], [2024.1366, 19.47], [2024.1368, 19.63], [2024.2762, 19.25], [2024.2767, 19.18], [2024.2769, 19.26], [2024.2774, 19.25], [2024.2945, 19.14], [2024.2947, 19.21], [2024.4123, 19.03], [2024.4929, 19.06], [2024.4931, 19.04], [2024.5677, 19.02], [2024.5681, 18.96]]
---

## Plain-language summary
In 2024 the centre of a quiet galaxy flared, and archive data show that it also shone in X-rays and later glowed in infrared, as if dust around a giant black hole had been heated. A star torn apart by the black hole is the leading explanation, but **this is a candidate: we are waiting for a spectrum to confirm it, and none is scheduled yet.**

## Introduction
GOTO and Gaia reported AT 2024qor in July 2024, and it was never classified. We found it again as an X-ray source missing from earlier catalogues, in a search of 762 public Einstein Probe observations.

## Methods
We measured X-ray counts in seven Einstein Probe visits, nightly changes of the nucleus in VST images tied to field stars, and infrared fluxes from NEOWISE and SPHEREx with control sources in the same images. The X-ray flux scale is empirical, from 51 eROSITA sources at similar off-axis angles, not a spectral fit.

## Results
The nucleus was steady in Gaia from 2014 to December 2023, peaked in July-August 2024, and then faded smoothly.

| Quantity | Value |
|---|---|
| Added visible light, e-folding time | 188 ± 12 d (g), 198 ± 10 d (r) |
| Added visible light, June 2025 / June 2024 | about 0.26 (interpolated) |
| 3.4 µm flux, June 2024 | 1.66 ± 0.07 × quiet level |
| 3.4 µm flux, June 2025 | about 1.8-2.1 × quiet level |
| 3.0-3.8 µm flux, June 2026 / June 2025 | 0.62 ± 0.06 |
| Light lost June 2025 to June 2026 | blackbody of 1,340 K (1,260-1,430 K) |

The added infrared had not dropped by June 2025, when the added visible light was down to about a quarter, so the infrared lagged. At the photometric redshift the X-ray luminosity is about 3e43 erg/s, uncertain by a factor of about 1.6 from the flux scale and 20% from the redshift.

## Discussion
The blue flare, smooth fade and delayed infrared favour a tidal disruption. The slow rise (at least five months), an exponential rather than t^(-5/3) fade, and X-rays that are not unusually soft leave room for an active nucleus switching on.

**No spectrum exists that can classify it, and the distance is photometric only.** SPHEREx shows a bump near 0.82 µm that would be H-alpha at redshift about 0.25 (5.3 sigma in the fit; 3.1 at most in 82 controls), but aperture photometry gives only 1.2 sigma, so we do not claim it. Five public VLT/GIRAFFE spectra (September 2025) cover only 8482-8993 Å and show no significant line.

BlackGEM lists a detection on 2023-07-24 at q = 19.84. VST frames two days later show no brightening, so we left it out. An optical spectrum of the nucleus is the decisive test; this entry will be updated with the result, whichever way it goes.
