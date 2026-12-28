---
id: galaxy-centers-that-flared-in-infrared
name: "Six galaxy centres that flared in infrared light and left a second trace in iron lines or radio waves (WISEA J013922.54+015817.9, WISEA J224501.65+505607.1, WISEA J153239.62+443203.0 and three more)"
batch_count: 6
short_description: "NEOWISE and DESI independently detected flares in galaxy centres: infrared glow and iron lines; VLASS adds radio"
claim: "NEOWISE saw the infrared light of the galaxy centre WISEA J013922.54+015817.9 grow fourfold in 2021, DESI independently found strong iron lines at the top of that flare, and VLASS saw a radio source appear: most likely a black hole that suddenly got more gas. Five more galaxy centres flared in infrared light and left a second trace: radio waves in WISEA J224501.65+505607.1, iron lines in the other four."
claim_type: characterization
kind: flares in galaxy centres
uat:
  - Active galactic nuclei
  - Tidal disruption
  - Supermassive black holes
  - Infrared sources
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/galaxy-centers-that-flared-in-infrared/figure.webp"
  figure_caption: "Above: infrared light (NEOWISE; the open square is SPHEREx) and radio waves (VLASS) of three galaxy centres, both in millijansky; bars are 1 standard error. The infrared points include the steady light of the galaxy. Below: the places of two iron lines in spectra from before (grey) and during the flares (black), divided by the light beside the lines, smoothed by 3 to 6 ångström and shifted in height. For J0139 we know of no spectrum from before."
coords:
  ra_deg: 24.84395
  dec_deg: 1.97170
  epoch_mjd: null
identifiers:
  - "WISEA J013922.54+015817.9"
  - "Gaia DR4 2510719207001571200"
  - "Gaia DR3 2510719202705901056"
  - "WISEA J224501.65+505607.1"
  - "Gaia DR4 1989676830049114624"
  - "Gaia DR3 1989676830045347328"
  - "WISEA J153239.62+443203.0"
  - "SDSS J153239.61+443203.0"
  - "MaNGA 9870-1902"
  - "WTP19aalqow"
  - "Gaia DR4 1394576125826568320"
  - "Gaia DR3 1394576125825828736"
  - "WISEA J021640.95-033747.1"
  - "SDSS J021640.96-033747.0"
  - "2XLSSd J021641.0-033748"
  - "Gaia DR4 2492966973295312000"
  - "Gaia DR3 2492966973295312000"
  - "AT 2019thh"
  - "ZTF19accdntg"
  - "Gaia19etm"
  - "WTP19aanqhx"
  - "WISEA J222758.44+181918.5"
  - "2MASX J22275847+1819199"
  - "LEDA 1556344"
  - "Gaia DR4 2737968263094699136"
  - "Gaia DR3 2737968263094699136"
  - "WISEA J122651.90+403710.3"
  - "SDSS J122651.91+403710.3"
  - "Gaia DR4 1534624972008338048"
  - "Gaia DR3 1534624972008338048"
summary_rows:
  - label: WISEA J013922.54+015817.9
    value: "infrared, iron, radio"
    dim: "Fourfold in 2021; [Fe X] and [Fe XI] at the top; radio in 2023 and 2025"
  - label: WISEA J224501.65+505607.1
    value: "infrared, radio"
    dim: "Doubled in 2020; radio 2.15 ± 0.13 mJy; then 40 percent below its old level"
  - label: WISEA J153239.62+443203.0
    value: "iron lines appeared"
    dim: "Not seen in 2002 and 2017, [Fe X] and [Fe XI] in 2021; flare published"
  - label: WISEA J021640.95-033747.1
    value: "iron lines appeared"
    dim: "Known active nucleus; broad H alpha 2 to 4 times stronger than in 2014, depending on the line model"
  - label: AT 2019thh, WISEA J122651.90+403710.3
    value: "iron lines"
    dim: "Flares published; no spectrum from before known to us"
  - label: Cause
    value: "likely a fed black hole"
    dim: "Torn star or gas disc: not decided"
reproduce:
  command: "python3 findings/code/galaxy-centers-that-flared-in-infrared/verify.py"
  files:
    - path: findings/code/galaxy-centers-that-flared-in-infrared/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/objects.csv
      label: "The six galaxies: positions, redshifts, earlier publications"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/verify.py
      label: "Recomputes the quoted numbers in seconds (standard Python only)"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/refit_lines.py
      label: "Line fits (numpy, scipy); writes H alpha and [O III] to results.json"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/wise_exposures.csv
      label: "NEOWISE single exposures of the six"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/radio.csv
      label: "VLASS fluxes at 3 GHz, all epochs"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spherex_j2245.csv
      label: "SPHEREx fluxes of J2245 and four stars, 4.4 to 5.0 microns"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/ztf_half_years.csv
      label: "Visible light: ZTF half-year medians"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spectrum_j0139_desi.csv
      label: "DESI spectrum of J0139 near the lines"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spectrum_j1532_desi.csv
      label: "DESI spectrum of J1532 near the lines"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spectrum_j1532_sdss.csv
      label: "SDSS spectrum of J1532, 2002"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/j1532_desi_and_manga.csv
      label: "J1532: DESI 2021 and MaNGA 2017 at the same resolution"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spectrum_j0216_desi.csv
      label: "DESI spectrum of J0216 near the lines"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spectrum_j0216_sdss.csv
      label: "SDSS spectrum of J0216, 2014"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spectrum_at2019thh_desi.csv
      label: "DESI spectrum of AT 2019thh near the lines"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/spectrum_j1226_desi.csv
      label: "DESI spectrum of J1226 near the lines"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/results.json
      label: "Numbers that verify.py does not recompute"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/galaxy-centers-that-flared-in-infrared/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "NEOWISE single exposures (IRSA); DESI DR1 spectra; SDSS DR17 spectra; MaNGA cube 9870-1902; VLASS quick-look images (CADC); SPHEREx quick-release images (IRSA); ZTF light curves (SNAD)"
credit:
  observed_by: "NASA NEOWISE and SPHEREx; DESI; SDSS and MaNGA; NRAO VLASS; ZTF"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images, spectra and catalogues"
  found_by: "Infrared flares of J1532, J0216, J1226 and AT 2019thh: published (arXiv:2307.16667, arXiv:2407.05508, arXiv:2407.01039, arXiv:2111.09391). Iron lines of J0139, J0216, AT 2019thh and J1226: also measured in an automatic catalogue of DESI quasar spectra (arXiv:2610.31416). Flares of J0139 and J2245 with their radio sources, iron lines of J1532, and the link between lines and flares: Josh Ludan, with AI agents (Claude)"
data:
  survey: "NEOWISE; DESI; VLASS"
  release: "NEOWISE to 2024; DESI DR1; VLASS epochs 1 to 4; SDSS DR17; SPHEREx 2025 and 2026"
  usage_rules: "Public data. Cite NEOWISE and IRSA, DESI DR1, SDSS DR17 and MaNGA, NRAO VLASS and CADC, SPHEREx, ZTF and SNAD"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "SIMBAD", "NED", "VizieR", "Gaia DR4", "Lists of transients 2000 to 2026", "Papers on infrared flares, iron-line galaxies and changing nuclei", "Skydex"]
  result: "Known: the infrared flares of J1532 (arXiv:2307.16667, 2407.05508, 2407.01039), J0216 (arXiv:2307.16667), AT 2019thh (arXiv:2111.09391, 2407.01039) and J1226 (arXiv:2407.01039); the stronger H alpha of J0216 in August 2022 (arXiv:2408.16183). None of these papers shows iron lines in the six. An automatic catalogue of 1.7 million DESI quasar spectra (arXiv:2610.31416) lists line fits, iron included, for J0139, J0216, AT 2019thh and J1226, without naming them or linking them to flares; J1532 is not in it. J0139 is in the automatic VarWISE list and in DESI DR1 with its redshift; J2245 has only survey entries and is a candidate active nucleus since 2012. NASA ADS, asked by short names, has no paper on J0139 or J2245. Not on Skydex. Not checked: the alert archive of arXiv:2611.38160 and the electronic list of arXiv:2408.16183. Full log: findings/code/galaxy-centers-that-flared-in-infrared/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/galaxy-centers-that-flared-in-infrared/wise_exposures.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "W1 magnitude (3.4 µm)"
    invert_y: true
    series:
    - label: "WISEA J013922.54+015817.9"
      color: "#1d4ed8"
      style: "points"
      points: [[2014.0312, 13.981], [2014.0312, 14.063], [2014.0316, 13.901], [2014.032, 14.07], [2014.0321, 13.922], [2014.0323, 14.018], [2014.0325, 13.964], [2014.0327, 13.997], [2014.0329, 13.969], [2014.0332, 14.185], [2014.0332, 14.013], [2014.0336, 13.981], [2014.5398, 13.879], [2014.5401, 13.995], [2014.5405, 13.877], [2014.5408, 14.016], [2014.5408, 13.985], [2014.541, 13.952], [2014.5412, 13.922], [2014.5414, 13.945], [2014.5416, 13.926], [2014.5417, 13.839], [2014.5421, 14.03], [2014.5425, 14.011], [2014.548, 13.966], [2014.5484, 14.034], [2014.5484, 13.863], [2014.5488, 13.942], [2014.5491, 14.016], [2014.5493, 13.893], [2014.5495, 13.826], [2014.5497, 13.994], [2014.5498, 13.979], [2014.5498, 13.91], [2014.55, 13.938], [2014.5504, 13.871], [2014.5507, 13.949], [2014.5507, 13.888], [2015.027, 14.065], [2015.0274, 13.975], [2015.0277, 13.951], [2015.0279, 13.99], [2015.0281, 14.056], [2015.0283, 14.007], [2015.0284, 13.96], [2015.0286, 14.036], [2015.029, 14.002], [2015.0293, 14.069], [2015.5388, 13.968], [2015.5392, 13.959], [2015.5395, 14.002], [2015.5397, 14.046], [2015.5399, 14.023], [2015.5401, 13.893], [2015.5402, 13.921], [2015.5404, 13.979], [2015.5408, 14.017], [2015.5411, 13.985], [2015.5415, 13.895], [2015.5415, 14.003], [2016.0119, 13.999], [2016.0122, 13.985], [2016.0126, 13.927], [2016.0128, 14.024], [2016.0129, 14.027], [2016.0131, 13.859], [2016.0133, 13.932], [2016.0135, 14.107], [2016.0138, 14.039], [2016.0142, 13.921], [2016.0146, 14.006], [2016.5357, 14.121], [2016.5361, 13.906], [2016.5364, 13.935], [2016.5368, 14.095], [2016.537, 14.13], [2016.5371, 13.918], [2016.5373, 13.937], [2016.5375, 14.058], [2016.5377, 13.951], [2016.538, 14.109], [2016.5384, 14.166], [2016.9953, 13.926], [2016.9956, 13.958], [2016.996, 13.94], [2016.9962, 13.877], [2016.9963, 13.93], [2016.9965, 13.858], [2016.9967, 13.955], [2016.9969, 13.855], [2016.9972, 13.994], [2016.9976, 13.846], [2016.9976, 13.871], [2016.998, 13.922], [2017.5327, 13.828], [2017.533, 13.926], [2017.5334, 13.981], [2017.5337, 13.973], [2017.5341, 14.024], [2017.5343, 13.96], [2017.5345, 13.839], [2017.5346, 13.875], [2017.535, 13.91], [2017.5354, 13.88], [2017.5357, 13.896], [2017.5409, 13.798], [2017.5413, 14.193], [2017.5416, 13.892], [2017.5416, 13.967], [2017.542, 13.79], [2017.5422, 13.929], [2017.5423, 13.912], [2017.5425, 13.998], [2017.5427, 13.963], [2017.5429, 14.151], [2017.5432, 13.995], [2017.5436, 13.898], [2017.544, 13.962], [2017.9826, 13.919], [2017.983, 13.894], [2017.983, 13.865], [2017.9833, 13.924], [2017.9837, 13.84], [2017.9839, 13.889], [2017.9841, 13.924], [2017.9842, 13.733], [2017.9844, 13.914], [2017.9846, 13.919], [2017.985, 13.891], [2017.9853, 14.004], [2017.9905, 13.728], [2017.9909, 13.891], [2017.9912, 13.947], [2017.9916, 13.838], [2017.9918, 13.866], [2017.9919, 13.849], [2017.9921, 13.929], [2017.9925, 13.854], [2017.9928, 13.844], [2017.9932, 13.957], [2018.5376, 13.976], [2018.538, 13.914], [2018.5384, 13.967], [2018.5387, 13.952], [2018.5389, 14.05], [2018.5391, 14.135], [2018.5393, 13.965], [2018.5394, 13.916], [2018.5396, 13.977], [2018.54, 14.001], [2018.5403, 13.977], [2018.9781, 14.021], [2018.9784, 13.934], [2018.9788, 13.918], [2018.979, 13.879], [2018.9792, 13.909], [2018.9793, 14.019], [2018.9795, 13.953], [2018.9797, 14.005], [2018.9801, 13.847], [2018.9804, 13.925], [2019.5347, 14.034], [2019.535, 13.959], [2019.5354, 14.084], [2019.5358, 14.065], [2019.5359, 14.143], [2019.5361, 13.95], [2019.5363, 14.062], [2019.5365, 14.077], [2019.5367, 13.964], [2019.537, 14.076], [2019.5374, 13.994], [2019.975, 14.087], [2019.9753, 13.936], [2019.9753, 14.092], [2019.9757, 13.849], [2019.9761, 13.978], [2019.9762, 13.971], [2019.9764, 14.037], [2019.9766, 14.003], [2019.977, 14.139], [2019.9773, 13.995], [2019.9777, 13.99], [2020.5404, 13.989], [2020.5404, 14.203], [2020.5407, 14.008], [2020.5411, 14.03], [2020.5413, 14.006], [2020.5414, 13.945], [2020.5416, 14.034], [2020.5418, 13.918], [2020.542, 14.058], [2020.542, 14.009], [2020.5423, 14.097], [2020.543, 14.053], [2020.9723, 13.901], [2020.9726, 14.102], [2020.973, 13.94], [2020.9732, 13.903], [2020.9733, 14.116], [2020.9735, 13.929], [2020.9737, 13.843], [2020.9739, 14.01], [2020.9742, 13.955], [2020.9746, 14.054], [2020.9798, 13.825], [2020.9801, 13.794], [2020.981, 14.078], [2020.9812, 13.911], [2020.9814, 13.943], [2020.9816, 13.841], [2020.9818, 13.939], [2020.9821, 14.105], [2020.9821, 14.093], [2020.9825, 13.925], [2020.9825, 13.976], [2021.5374, 12.753], [2021.5377, 12.766], [2021.5381, 12.778], [2021.5383, 12.767], [2021.5384, 12.77], [2021.5386, 12.817], [2021.5388, 12.761], [2021.539, 12.782], [2021.5393, 12.708], [2021.5397, 12.796], [2021.5397, 12.708], [2021.5401, 12.773], [2021.9772, 12.789], [2021.9776, 12.843], [2021.9779, 12.795], [2021.9781, 12.823], [2021.9783, 12.82], [2021.9785, 12.844], [2021.9787, 12.806], [2021.9788, 12.844], [2021.9792, 12.706], [2021.9792, 12.821], [2021.9796, 12.806], [2021.9799, 12.826], [2022.5341, 13.006], [2022.5345, 13.031], [2022.5348, 13.199], [2022.535, 13.083], [2022.5352, 13.07], [2022.5354, 13.065], [2022.5355, 13.075], [2022.5357, 13.105], [2022.5361, 13.063], [2022.5364, 13.021], [2022.5368, 13.001], [2022.5491, 13.148], [2022.5497, 13.053], [2022.5497, 13.031], [2022.9743, 13.289], [2022.9747, 13.186], [2022.9751, 13.313], [2022.9752, 13.304], [2022.9754, 13.381], [2022.9756, 13.349], [2022.9758, 13.349], [2022.976, 13.304], [2022.9763, 13.321], [2022.9767, 13.382], [2022.977, 13.357], [2022.9984, 13.263], [2023.5391, 13.516], [2023.5394, 13.533], [2023.5398, 13.587], [2023.5398, 13.515], [2023.5401, 13.569], [2023.5403, 13.474], [2023.5405, 13.492], [2023.5406, 13.591], [2023.5408, 13.521], [2023.541, 13.54], [2023.541, 13.52], [2023.5414, 13.456], [2023.5417, 13.539], [2023.5417, 13.547], [2023.5421, 13.53], [2023.9792, 14.011], [2023.9796, 13.684], [2023.98, 13.653], [2023.98, 13.658], [2023.9801, 13.642], [2023.9801, 13.809], [2023.9803, 13.776], [2023.9805, 13.741], [2023.9807, 13.67], [2023.9808, 13.671], [2023.9812, 13.697], [2023.9815, 13.638], [2024.5363, 13.79], [2024.5367, 13.67], [2024.537, 13.955], [2024.537, 13.785], [2024.5374, 13.823], [2024.5375, 13.752], [2024.5377, 13.926], [2024.5379, 13.714], [2024.5381, 13.829], [2024.5382, 13.731], [2024.5386, 13.972], [2024.5389, 13.849]]
---

## Plain-language summary

When the black hole in the heart of a galaxy suddenly gets more food, dust can hide the flash, but warmed dust glows in infrared light. Six galaxies flared this way, and each time a second telescope caught another trace: iron atoms that lost nine or more electrons, or radio waves.

## Introduction

Infrared flares in galaxy centres are known by the hundred (arXiv:2012.06806, arXiv:2407.01039), but the glow alone does not say why. [Fe X] needs extreme ultraviolet or X-ray light, so a hot source near the black hole (arXiv:1202.1064); new radio light points to gas thrown out.

## Methods

We took infrared flares from published lists, the VarWISE catalogue (arXiv:2605.19059) and changing VLASS sources, and checked DESI DR1 spectra and all VLASS epochs. Line errors include the scatter beside the lines. None of 90 ordinary DESI galaxies shows two iron lines above 4 sigma.

## Results

| Galaxy (RA, Dec) | z | NEOWISE, 4.6 µm: rise, top | Second telescope | Flare known? |
|---|---|---|---|---|
| J0139 = WISEA J013922.54+015817.9 (24.84395, +1.97170) | 0.120 | 1.55 mag, December 2021 | DESI, 20 December 2021: [Fe X] 41 ± 6, [Fe XI] 46 ± 6; VLASS | only a VarWISE entry |
| J2245 = WISEA J224501.65+505607.1 (341.25686, +50.93535) | unknown | 0.78 mag, December 2020 | VLASS, October 2021: 2.15 ± 0.13 mJy | no |
| J1532 = WISEA J153239.62+443203.0 (233.16508, +44.53419) | 0.0375 | 1.77 mag, January 2021 | DESI, 20 June 2021: [Fe X] 22.5 ± 3.2, [Fe XI] 23.3 ± 3.4 | arXiv:2307.16667, 2407.05508, 2407.01039 |
| J0216 = WISEA J021640.95-033747.1 (34.17065, −3.62971) | 0.161 | 1.19 mag, January 2022 | DESI, 28 January 2022: [Fe X] 18.9 ± 4.3, [Fe XI] 17.0 ± 2.7 | arXiv:2307.16667 |
| AT 2019thh (336.99357, +18.32207) | 0.067 | 1.63 mag, June 2020 | DESI, 18 November 2021: [Fe X] 33 ± 7, [Fe VII] 38 ± 12 and 29 ± 9 | arXiv:2111.09391, 2407.01039 |
| J1226 = WISEA J122651.90+403710.3 (186.71634, +40.61953) | 0.118 | 3.3 mag, December 2019 | DESI, 14 May 2022: [Fe X] 22 ± 5, [Fe XI] 17 ± 5 | arXiv:2407.01039 |

Lines in 10⁻¹⁷ erg/s/cm². An automatic catalogue (arXiv:2610.31416) also lists iron lines for J0139, J0216, AT 2019thh and J1226.

**J0139.** Steady until 2020, the infrared light is now fading. ZTF saw no such flare. DESI looked at the top: H alpha is broad (2570 ± 30 km/s), and [Fe XI] is almost as strong as [O III] (0.8 ± 0.1), which is extreme. VLASS saw nothing in 2017 and 2020, but 1.08 ± 0.15 mJy in January 2023 and 0.84 ± 0.17 mJy in September 2025.

**J2245.** Pan-STARRS shows an edge-on galaxy. Its infrared light doubled in 2020; the radio source rose from 0.24 ± 0.15 to 2.15 ± 0.13 mJy and fell to 0.82 ± 0.13 mJy by June 2024, when the glow was 40 % below its old level (SPHEREx: 29 % in 2025 and 2026). Its colours made it a candidate active nucleus before (2012ApJ...751...52E); its gas supply has probably dropped.

**J1532.** A weak active nucleus (LINER); only the iron lines are new. SDSS (2002; 2023ApJS..265...21R) and MaNGA (2017) do not show them. From MaNGA to DESI, [Fe X] rose by 17.7 ± 3.5, [Fe XI] by 22.1 ± 3.3 and narrow H alpha by 44.8 ± 2.7, while [N II] did not rise. AT 2018dyk, with published iron lines (arXiv:2502.04080), is 5 arcminutes (230 kpc) away.

**J0216.** Known: active nucleus, stronger H alpha in August 2022 (arXiv:2408.16183). DESI (January 2022) shows broad H alpha 2 to 4 times stronger than SDSS (2014), depending on the model, and both iron lines, not seen then (2.4 ± 2.7 and 0.6 ± 4.0).

**AT 2019thh and J1226.** AT 2019thh is a published candidate for a torn star; DESI corrects the listed redshift (0.0506). J1226 was still 2.5 mag above its old level in 2024.

## Discussion

Most likely massive black holes suddenly got more gas, from a torn star or from their own discs; the two are hard to tell apart. J0216 and probably J2245 were active before: the disc is likelier there.

**Limits.** J0139, AT 2019thh and J1226 have no known earlier spectrum: their iron lines may predate the flares. J2245 has no spectrum and no distance. The lines of J1226 are weak (3.5 and 4.2 sigma).

**What would settle it:** a new spectrum of J0139. After a torn star [Fe X] should fade within years while [O III] grows (arXiv:2606.04090); in an active nucleus the lines stay.
