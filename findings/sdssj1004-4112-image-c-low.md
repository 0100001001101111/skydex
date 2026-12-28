---
id: sdssj1004-4112-image-c-low
name: 'SDSS J1004+4112: a lensed quasar''s leading image lost two thirds of its light in 2025; test from 24 November 2027'
short_description: A lensed quasar's leading image lost two thirds of its light in 2025; by late 2027 image B should show if the quasar did
claim: 'Image C, the leading image of the lensed quasar SDSS J1004+4112, lost about 1.25 mag in r between January and October 2025, to 0.2 to 0.5 mag below its faintest earlier month observed since 2003; ZTF and ATLAS both saw it. If the quasar itself faded, which is not proven, image B is low, at g 20.3 to 21.1, by 24 November 2027 at the latest and until about the end of June 2028. As a check of the method, ZTF data of 2018 to 2025 agree, to within about 30 days, with the 2458-day delay of image D that Muñoz et al. (2022) measured from earlier data.'
claim_type: new behaviour of a known object, with a dated forecast and a test of a published time delay on later data
kind: gravitationally lensed quasar
uat:
- Strong gravitational lensing
- Quasars
- Time domain astronomy
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sdssj1004-4112-image-c-low/figure.webp
  figure_caption: 'From the top. (1) Image C since 2003; the black point comes from a different method, forced photometry instead of catalogue magnitudes, and its bar covers a 5% error of the reference brightness. (2) Image B, the curve of image C moved to its dates (pale band: typical error), and the box where B should be if the quasar itself faded. (3) Image D (orange) against the prediction from image C (blue), made only from data up to June 2018. (4) ATLAS: image C, and images A and B together, with what image C led us to expect for them (line; straight where image C was not observed).'
coords:
  ra_deg: 151.140929
  dec_deg: 41.209672
  epoch_mjd: null
identifiers:
- SDSS J1004+4112
- Gaia DR3 806853174702355072
- ZTF19aanfixr
summary_rows:
- label: Test of image B
  value: by 24 November 2027 at the latest, until about the end of June 2028
  dim: 30-day averages of B in g between these dates; the last date is good to about 3 weeks
- label: How the test will be read
  value: 'fainter than g 20.3: the quasar faded; brighter than g 20.0: mostly image C alone'
  dim: in between, undecided; g 20.9 (20.7 to 21.1) if the quasar did all of it
- label: Image C, October 2025 to January 2026
  value: r 20.77 ± 0.05, g 21.12 ± 0.07
  dim: plus up to 0.2 from the reference brightness; r 19.5, g 19.4 to 19.5 in January 2025
- label: Faintest earlier month of image C
  value: r 20.4 (December 2008)
  dim: 2003 to 2025, with gaps every summer
- label: Image C in ATLAS
  value: low until about mid May 2026, then 40 to 50% of the loss regained
  dim: orange light, to 23 December 2026; 38 ± 6% in cyan
- label: Image D, predicted up to 6.7 years ahead
  value: errors 0.14 to 0.18 mag rms, correlation 0.81 to 0.86
  dim: ZTF r, 10-day averages; "no change" misses by 0.23 to 0.27
reproduce:
  command: 'cd findings/code/sdssj1004-4112-image-c-low/ && uv run --with numpy python check.py'
  files:
  - path: findings/code/sdssj1004-4112-image-c-low/README.md
    label: What each file is, how the analyses compare, and details left out of this page
  - path: findings/code/sdssj1004-4112-image-c-low/check.py
    label: Recomputes the numbers from the tables here
  - path: findings/code/sdssj1004-4112-image-c-low/ztf_nights.csv
    label: Nightly ZTF magnitudes of images A to D, 2018-2025
  - path: findings/code/sdssj1004-4112-image-c-low/forced.csv
    label: ZTF forced photometry of images C and A from the alerts
  - path: findings/code/sdssj1004-4112-image-c-low/atlas_nights.csv
    label: Nightly ATLAS brightness changes of image C and of A and B together
  - path: findings/code/sdssj1004-4112-image-c-low/munoz2022.csv
    label: Light curves of 2003-2018, copied from Muñoz et al. 2022
  - path: findings/code/sdssj1004-4112-image-c-low/other_lenses.csv
    label: The same kind of forecast for 21 image pairs in 14 lenses
  - path: findings/code/sdssj1004-4112-image-c-low/make_figure.py
    label: Draws the figure
  - path: findings/code/sdssj1004-4112-image-c-low/build_data.py
    label: How the tables were made from the public downloads
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: ZTF; ATLAS; the monitoring campaign of Muñoz et al. 2022 (Fred Lawrence Whipple Observatory and partners)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The lens was discovered by Inada et al. (2003). The delays are the work of Fohlmeister et al. (2007, 2008) and Muñoz et al. (2022). Using image C as an early warning was proposed by Fohlmeister et al. in 2008. The 2025 fade, the test on later data, the check with ATLAS and the dates: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: ZTF; ATLAS; Muñoz et al. 2022; ALeRCE
  release: ZTF DR24 light curves through the SNAD mirror; ZTF alerts and their forced photometry to January 2026 through ALeRCE; ATLAS forced photometry on difference images, October 2024 to 23 December 2026; VizieR J/ApJ/937/34
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; DR24 light curves doi:10.26131/IRSA598; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; the light curves were read through the SNAD ZTF viewer (Malanchev et al. 2023) and, in one analysis, from the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology. Alerts: ALeRCE broker (Förster et al. 2021). ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. Light curves of 2003-2018: Muñoz et al. 2022, ApJ 937, 34, through VizieR, CDS, Strasbourg (doi:10.26093/cds/vizier.19370034).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex (local copy and pull requests on GitHub, 2026-12-26)
  - ADS full text by the name of the lens, and papers citing Muñoz et al. 2022 (2026-12-26)
  - arXiv, OpenAlex, Zenodo and GitHub code by the name of the lens (2026-12-26)
  - VSX, NED and ALeRCE by position, with Skydex's checker (2026-12-26)
  result: 'Known before: the lens (Inada et al. 2003, Nature 426, 810), its delays, its microlensing (Fian et al. 2016, ApJ 830, 149; Hawkins 2020, A&A 643, A10; Forés-Toribio et al. 2024, A&A 691, A97), and the idea of using image C as a forecast (Fohlmeister et al. 2008, ApJ 676, 761, and PoS(GMC8)016). Forecasts of a trailing image for other lenses: Kundić et al. 1995 (ApJ 455, L5), confirmed in Kundić et al. 1997 (ApJ 482, 75); Goicoechea & Shalyapin 2009 (ATel 2228); Dahle et al. 2015 (arXiv:1505.06187). Skydex lensed-qso-chromatic-microlensing-h0-audit (@SinatrasC) re-derived the delays of A and B after C from ZTF and Gaia, but not that of D. We found no report of the 2025 fade of image C and no test of the 6.7-year delay on data after 2018. VSX lists a quasar, QSO B1001+4127, at the place of image B, NED a lensed quasar at image A; ALeRCE has alerts at images A, B and C. Not checked: SIMBAD (offline) and most VizieR tables (the mirror answered with errors on 2026-12-26).'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/sdssj1004-4112-image-c-low/ztf_nights.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[2018.27687, 19.833, 0.0969], [2018.3071, 20.012], [2018.34891, 20.065, 0.114], [2018.3948, 19.9525], [2018.4166, 20.125], [2018.466, 19.7575], [2018.7133, 19.589], [2018.7433, 19.744], [2018.7625, 19.632], [2018.83919, 19.5355, 0.0602], [2018.86193, 19.493, 0.0531], [2018.89249, 19.494, 0.0707], [2018.9145, 19.541, 0.11], [2018.94732, 19.478, 0.0835], [2018.97813, 19.521, 0.0674], [2019.0074, 19.4835, 0.123], [2019.0327, 19.435, 0.0964], [2019.06413, 19.388, 0.0654], [2019.0826, 19.378], [2019.2035, 19.33, 0.0979], [2019.23307, 19.271, 0.153], [2019.27092, 19.3205, 0.124], [2019.30525, 19.339, 0.15], [2019.3394, 19.4095], [2019.3572, 19.354, 0.112], [2019.41175, 19.375, 0.12], [2019.43935, 19.423, 0.0793], [2019.4871, 19.352], [2019.72355, 19.356, 0.108], [2019.75727, 19.408, 0.0954], [2019.7919, 19.4515, 0.117], [2019.8248, 19.435], [2019.83773, 19.358, 0.105], [2019.863, 19.395], [2019.9437, 19.476, 0.0816], [2019.96308, 19.454, 0.0966], [2019.99897, 19.4905, 0.0723], [2020.01918, 19.464, 0.0603], [2020.04506, 19.552, 0.0428], [2020.07782, 19.627, 0.0365], [2020.10894, 19.571, 0.047], [2020.13524, 19.6715, 0.0458], [2020.16541, 19.587, 0.0608], [2020.1803, 19.514], [2020.2524, 19.671, 0.0793], [2020.2895, 19.8095, 0.0844], [2020.3162, 19.737, 0.0623], [2020.34016, 19.694, 0.0537], [2020.36748, 19.6985, 0.0606], [2020.40217, 19.6755, 0.0519], [2020.4264, 19.682], [2020.4673, 19.7945], [2020.47941, 19.7555, 0.061], [2020.50914, 19.576, 0.0529], [2020.72063, 19.68, 0.0707], [2020.74615, 19.696, 0.073], [2020.76665, 19.7415, 0.0807], [2020.79974, 19.636, 0.0616], [2020.83326, 19.611, 0.0772], [2020.86135, 19.527, 0.0889], [2020.883, 19.4795, 0.152], [2020.9139, 19.5565, 0.128], [2020.94874, 19.562, 0.0975], [2020.9691, 19.5335], [2021.01263, 19.4685, 0.131], [2021.04373, 19.4825, 0.211], [2021.10049, 19.3805, 0.107], [2021.11903, 19.389, 0.101], [2021.14573, 19.34, 0.0861], [2021.17405, 19.461, 0.124], [2021.21487, 19.4395, 0.152], [2021.23932, 19.2965, 0.115], [2021.26373, 19.315, 0.12], [2021.2942, 19.5325, 0.169], [2021.32457, 19.225, 0.195], [2021.35094, 19.3995, 0.121], [2021.38384, 19.177, 0.138], [2021.4037, 19.422, 0.231], [2021.4999, 19.22, 0.109], [2021.51997, 19.3125, 0.105], [2021.7014, 19.246, 0.194], [2021.72389, 19.1935, 0.148], [2021.7824, 19.4825], [2021.8179, 19.414, 0.235], [2021.84527, 19.3675, 0.125], [2021.87082, 19.454, 0.159], [2021.89175, 19.215], [2021.9189, 19.3745], [2022.0558, 19.17], [2022.11736, 19.353, 0.189], [2022.12955, 19.266, 0.0769], [2022.16161, 19.393, 0.133], [2022.25678, 19.512, 0.148], [2022.27784, 19.601, 0.113], [2022.3109, 19.591, 0.135], [2022.3291, 19.577, 0.172], [2022.36311, 19.545, 0.0825], [2022.38113, 19.533], [2022.4851, 19.5165, 0.127], [2022.50423, 19.5085, 0.0775], [2022.7214, 19.7835], [2022.7324, 19.717, 0.151], [2022.77694, 19.457, 0.141], [2022.79945, 19.7785, 0.182], [2022.8227, 19.788, 0.136], [2022.85303, 19.782, 0.135], [2022.88733, 19.643, 0.148], [2022.90743, 19.7785, 0.162], [2022.94586, 19.466, 0.162], [2022.9698, 19.568, 0.108], [2023.017, 19.2325], [2023.06016, 19.4815, 0.12], [2023.1862, 19.623], [2023.20123, 19.68, 0.182], [2023.2356, 19.689], [2023.26326, 19.432, 0.221], [2023.2929, 19.6885, 0.129], [2023.31753, 19.4725, 0.119], [2023.3558, 19.742, 0.207], [2023.37182, 19.418, 0.154], [2023.41265, 19.892, 0.116], [2023.46535, 19.8765, 0.153], [2023.49625, 19.646, 0.117], [2023.5189, 19.584, 0.0832], [2023.70006, 19.653, 0.127], [2023.7271, 19.541, 0.0725], [2023.7591, 19.911, 0.143], [2023.78693, 19.918, 0.0855], [2023.822, 19.6765, 0.144], [2023.83995, 19.597, 0.0703], [2023.8602, 19.768, 0.114], [2023.93684, 19.681, 0.0856], [2023.95327, 19.807, 0.0973], [2023.9911, 19.384], [2024.00885, 19.6925, 0.111], [2024.03823, 19.571, 0.0909], [2024.08044, 19.577, 0.175], [2024.11315, 19.703, 0.162], [2024.12453, 19.47, 0.131], [2024.1638, 20.078, 0.236], [2024.18087, 19.453, 0.219], [2024.21575, 19.3375, 0.218], [2024.2649, 19.436], [2024.29664, 19.475, 0.16], [2024.33593, 19.6365, 0.159], [2024.36341, 19.422, 0.158], [2024.3855, 19.4745], [2024.50426, 19.48, 0.0944], [2024.7009, 19.715], [2024.79812, 19.621, 0.1], [2024.82405, 19.707, 0.123], [2024.85816, 19.6695, 0.0953], [2024.88685, 19.653, 0.116], [2024.90964, 19.635, 0.126], [2024.9377, 19.7385, 0.0886], [2024.9774, 19.6725, 0.126], [2025.0043, 19.556, 0.281], [2025.01945, 19.803, 0.109], [2025.04962, 19.7295, 0.125], [2025.14509, 19.806, 0.124], [2025.185, 19.789], [2025.2072, 19.812, 0.136], [2025.22563, 19.73, 0.102], [2025.26793, 19.769, 0.161], [2025.28311, 19.655, 0.127], [2025.3177, 19.814, 0.0981], [2025.38107, 19.8445, 0.0986], [2025.3957, 19.628], [2025.7027, 19.67, 0.0988], [2025.75695, 19.8395], [2025.7837, 19.8105, 0.094]]
    - label: "g (binned)"
      color: "#c83232"
      style: "points"
      points: [[2018.23149, 19.901, 0.137], [2018.2962, 20.1875], [2018.3195, 19.946, 0.164], [2018.3537, 20.199], [2018.41753, 20.105, 0.167], [2018.4331, 20.199], [2018.4659, 19.8275], [2018.7433, 19.4655], [2018.83507, 19.6465, 0.0852], [2018.85171, 19.684, 0.0669], [2018.87955, 19.67, 0.0864], [2018.9075, 19.757], [2018.94735, 19.6075, 0.118], [2018.96513, 19.5785, 0.0787], [2018.99993, 19.5885, 0.0724], [2019.02392, 19.575, 0.0821], [2019.06133, 19.4275, 0.0854], [2019.0744, 19.4835], [2019.11, 19.517, 0.164], [2019.208, 19.451], [2019.2408, 19.393], [2019.2682, 19.4535, 0.155], [2019.28978, 19.408, 0.104], [2019.31937, 19.4135, 0.132], [2019.35117, 19.45, 0.12], [2019.41224, 19.4435, 0.117], [2019.431, 19.421, 0.0585], [2019.4515, 19.306], [2019.4872, 19.5225], [2019.7262, 19.362], [2019.76363, 19.4905, 0.152], [2019.78376, 19.374, 0.127], [2019.8084, 19.5835], [2019.87555, 19.468, 0.0941], [2019.9563, 19.359], [2019.99813, 19.684, 0.066], [2020.01414, 19.647, 0.0779], [2020.04903, 19.654, 0.0659], [2020.07756, 19.6695, 0.0597], [2020.10451, 19.6935, 0.0424], [2020.13499, 19.967, 0.0488], [2020.16544, 19.694, 0.0648], [2020.1799, 19.609], [2020.2375, 19.9155], [2020.24822, 19.754, 0.0446], [2020.2894, 19.9915, 0.0702], [2020.31634, 19.937, 0.0419], [2020.34213, 19.85, 0.0427], [2020.366, 19.86, 0.049], [2020.39847, 19.836, 0.0502], [2020.4262, 19.995], [2020.4865, 19.7485], [2020.7584, 19.731], [2020.78326, 19.8715, 0.149], [2020.8022, 19.892, 0.0883], [2020.83679, 19.9185, 0.0838], [2020.8693, 19.9035, 0.136], [2020.89061, 19.874, 0.124], [2020.92125, 19.693, 0.143], [2020.9498, 19.8435, 0.169], [2020.97175, 19.798, 0.159], [2021.01462, 19.599, 0.14], [2021.03749, 19.594, 0.178], [2021.10175, 19.552, 0.11], [2021.12774, 19.555, 0.127], [2021.15385, 19.4795, 0.0882], [2021.1771, 19.567, 0.205], [2021.21471, 19.529, 0.145], [2021.2485, 19.559, 0.136], [2021.27058, 19.638, 0.151], [2021.30256, 19.42, 0.188], [2021.33587, 19.537, 0.208], [2021.35767, 19.6435, 0.16], [2021.38737, 19.277, 0.208], [2021.4067, 19.151], [2021.79323, 19.312, 0.187], [2021.83361, 19.281, 0.272], [2021.85296, 19.3565, 0.143], [2021.8826, 19.19, 0.0982], [2021.9191, 19.4365], [2022.11956, 19.26, 0.0776], [2022.14921, 19.4325, 0.173], [2022.16409, 19.379, 0.227], [2022.25838, 19.642, 0.15], [2022.29367, 19.577, 0.0882], [2022.3223, 19.6705, 0.124], [2022.34922, 19.541, 0.116], [2022.3756, 19.6465], [2022.51875, 19.394, 0.0932], [2022.76331, 19.811, 0.166], [2022.79255, 19.667, 0.214], [2022.81619, 19.822, 0.134], [2022.85, 19.772], [2022.88078, 19.76, 0.219], [2022.9061, 19.694, 0.15], [2022.9387, 19.666, 0.134], [2022.96605, 19.6565, 0.112], [2022.97857, 19.8095], [2023.03004, 19.648, 0.255], [2023.05663, 19.554, 0.209], [2023.0658, 19.9805], [2023.2026, 19.828, 0.25], [2023.2354, 19.525], [2023.2493, 19.412], [2023.28303, 19.683, 0.163], [2023.30952, 19.545, 0.199], [2023.3284, 19.584], [2023.37132, 19.505, 0.172], [2023.4215, 18.851], [2023.468, 20.359], [2023.78147, 19.624, 0.0963], [2023.80461, 19.845, 0.064], [2023.84004, 19.7065, 0.116], [2023.8604, 19.9365, 0.138], [2023.9369, 19.7995], [2023.95113, 19.87, 0.0874], [2024.00901, 19.901, 0.142], [2024.03807, 19.893, 0.0887], [2024.0694, 19.109], [2024.09805, 19.901, 0.199], [2024.12153, 19.955, 0.115], [2024.1557, 19.4945, 0.232], [2024.18289, 19.913, 0.22], [2024.2131, 19.738], [2024.24857, 19.5455, 0.255], [2024.27203, 19.574, 0.232], [2024.29561, 19.5735, 0.18], [2024.33381, 20.302, 0.164], [2024.3482, 19.909, 0.213], [2024.3745, 19.46], [2024.7802, 19.788], [2024.79666, 19.7925, 0.101], [2024.82415, 19.6745, 0.171], [2024.85735, 19.637, 0.107], [2024.88973, 19.869, 0.245], [2024.91343, 19.8735, 0.136], [2024.93615, 19.6975, 0.201], [2024.9772, 19.8975, 0.182], [2025.00588, 19.9865, 0.133], [2025.0233, 19.422], [2025.05692, 19.6495, 0.117], [2025.14951, 19.887, 0.12], [2025.1848, 19.735], [2025.21143, 19.929, 0.0864], [2025.22961, 19.959, 0.202], [2025.26613, 19.817, 0.0742], [2025.2888, 19.9605], [2025.32985, 19.862, 0.132], [2025.3572, 19.983], [2025.3807, 19.911, 0.0772], [2025.3954, 20.007], [2025.75851, 20.214, 0.126], [2025.79333, 20.059, 0.0535]]
---

## Plain-language summary
The date to watch is 24 November 2027. A cluster of galaxies splits the light of one distant quasar into several images, which show its changes up to 6.7 years apart. The first one lost about two thirds of its light in 2025. If the quasar itself dimmed, the second image should be faint by that date at the latest. If stars in the cluster dimmed only the first image (microlensing), the second should stay brighter.

## Introduction
Inada et al. (2003) discovered this lens: a quasar at redshift 1.734 behind a cluster at 0.68. After image C come B (782 days later), A (825) and D (2458; Muñoz et al. 2022). Fohlmeister et al. (2008) proposed C as an early warning for A and B. Kundić et al. (1995, 1997) made and confirmed such a forecast for Q0957+561.

## Methods
We used two public sky surveys, ZTF and ATLAS. From ZTF we took catalogue magnitudes and, for the low state, the forced measurements in its alert packets: the brightness at the place of the image, measured even when nothing is detected. Here r is red and g is green light, and a larger magnitude is fainter. As a test, we moved the published curve of C, which ends in June 2018, by 2458 days and compared it with D in ZTF. AI agents repeated this separately, once without knowing the result; ranges show where they differ.

## Results
- **C fell** from r 19.5, g 19.4 to 19.5 in January 2025 to r 20.8, g 21.0 in October. It stayed low until about mid May 2026 and then regained 40 to 50% of the loss (ATLAS, orange light).
- **Test.** B should be at g 20.9 if the quasar did all of the fall, and at 20.3 if it did half of the part after May 2025. B may be low already when it returns from behind the Sun in September 2027. Fainter than 20.3 we will read as the quasar, brighter than 20.0 as mostly C alone.
- **D came as predicted.** It missed the prediction by 0.14 to 0.18 mag (rms); "no change" misses by 0.23 to 0.27. Our script leaves out three wild single nights of D; with them the miss is 0.16 instead of 0.14 mag and the correlation 0.81 instead of 0.86. Delays up to about 30 days from the published one fit equally well.
- **A and B together** dimmed until spring 2026 and were brighter again in December, as C forecasts (ATLAS, 95 nights: chi-squared 131, against 222 for no change). In November they were fainter than forecast.

## Ruled out

| Explanation | Why not |
|---|---|
| A camera fault | Two surveys saw the fall; image A, 12 arcsec away, stayed at r 19.8 |
| D matched by chance | Wrong delays reach a correlation of 0.65 at most; unrelated random curves reach 0.81 in about 1% of trials at most |
| All images vary together | The correlation of D with A, B or C at the same moment is only -0.13 to +0.25 |
| **Not ruled out:** microlensing of C alone by objects in the cluster | C lost 1.25 mag. With the delays removed, B and A have so far drifted from C within about a year by at most about 0.5 mag (0.85 if months with a single night are counted). But C is a known suspect: Fian et al. (2016) report an event of about 0.5 mag in C, and Hawkins (2020) gives changes of 1.0 to 1.1 mag over 4.5 years (we get 0.2 to 0.4 for those years). See also Muñoz et al. (2022), Forés-Toribio et al. (2024) |

## Discussion
In our comparison neither cause has a precedent of this size: the largest earlier fade within 330 days was 0.6 to 0.8 mag in C and 0.7 to 0.9 in B, depending on how the nights are averaged. The record is C's alone: B was at r 20.7 in February 2011, fainter than the 20.55 forecast now.

Limits: the forecast assumes that B stays about 0.23 mag brighter than C (delay removed), as since 2020; in early 2011 it was up to 0.26 mag fainter. Public ZTF images from after January 2026 probably exist at IRSA; we did not measure them. A trial on 14 lenses was not conclusive, so we claim nothing for others.

## Corrections
- 2026-12-27: Title, short description and claim now open with the fade of 2025, which was measured; the forecast for image B follows as its test. The title said "test by 24 November 2027"; the test runs from that date to about the end of June 2028. The measurements and the forecast are unchanged.
