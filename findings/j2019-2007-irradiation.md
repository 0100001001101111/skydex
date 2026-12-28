---
id: j2019-2007-irradiation
name: 1 white dwarf binary candidate with a 115.11-minute cycle
short_description: J2019+2007 varies twice as much in red as in green. A hot white dwarf may be heating a cool companion.
claim: Gaia and ZTF show a 115.11-minute cycle in Gaia DR4 1816584798991898496. The strong red modulation suggests
  a white dwarf heating a cooler companion. A catalogue mass estimate of 0.24 ± 0.16 M☉ raises the possibility of
  an extremely low-mass white dwarf.
claim_type: Colour-dependent brightness changes in a possible irradiated white dwarf binary
kind: white dwarf binary candidate
uat:
- Short period variable stars
- White dwarf stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
coords:
  ra_deg: 304.963887105695
  dec_deg: 20.133027037741314
identifiers:
- Gaia DR4 1816584798991898496
- WDJ201951.33+200758.90
summary_rows:
- label: Photometric period
  value: 115.11470 min
  dim: 131 Gaia visits over 1,861 days
- label: White dwarf mass estimate
  value: 0.24 ± 0.16 M☉
  dim: Gentile Fusillo et al. (2021), single-star fit with a pure hydrogen atmosphere
- label: Green light
  value: 0.227 mag peak to peak
  dim: 503 ZTF g observations
- label: Red light
  value: 0.500 mag peak to peak
  dim: 533 ZTF r observations
- label: Red minus green maximum
  value: −0.008 cycle
  dim: Fitted at the Gaia period, with a common ZTF time origin
- label: Without the busiest night
  value: 0.452 mag in red
  dim: 52 measurements remain after removing 481 on MJD 60496
reproduce:
  command: python3 findings/code/j2019-2007-irradiation/check.py
  files:
  - path: findings/code/j2019-2007-irradiation/gaia_checks.csv
    label: Gaia DR4 catalogue periods and scan-angle checks for each source
  - path: findings/code/j2019-2007-irradiation/periods.json
    label: Source IDs, exact folds, evidence and report history
  - path: findings/code/j2019-2007-irradiation/input.json
    label: Trial frequency and time origin
  - path: findings/code/j2019-2007-irradiation/ztf.csv
    label: ZTF photometry by band and object ID
  - path: findings/code/j2019-2007-irradiation/check.py
    label: Colour fits, separate searches and one-night exclusion
  - path: findings/code/j2019-2007-irradiation/primary.csv
    label: Time, relative brightness and error for the plotted Gaia data
  - path: findings/code/j2019-2007-irradiation/continuum.csv
    label: Gaia XP flux, marginal uncertainty and descriptive continuum
  - label: Object, units and folding frequency
    path: findings/code/j2019-2007-irradiation/plot.json
  - label: Rebuild the four-panel figure with Matplotlib and Pillow
    path: findings/code/j2019-2007-irradiation/plot.py
  - label: Figure notes, time conventions and data credits
    path: findings/code/j2019-2007-irradiation/README.md
  data_inputs: Python 3, NumPy, Astropy and SciPy. Uses the attached Gaia and ZTF measurements.
credit:
  observed_by: ESA Gaia / DPAC and ZTF
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and ZTF public photometry
  usage_rules: Derived measurements. Original survey credit applies.
known_check:
  date: '2026-12-27'
  sources:
  - Gentile Fusillo et al. (2021) white dwarf candidates
  - Project VSX and literature cross-matches
  - Skydex index and selected attached files
  result: Gaia DR4 already lists the period. We compare ZTF colours and repeat the red search after removing one densely sampled night.
reported_to: not yet
viewer: data-plot
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j2019-2007-irradiation/figure.webp
  figure_caption: Gaia visits, ZTF colour curves, red measurements excluding the busiest night, and the Gaia spectrum.
    One cycle lasts 115.11 minutes.
viewer_data:
  # graph drawn from findings/code/j2019-2007-irradiation/ztf.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 115.11-minute cycle"
    y_label: "ZTF brightness (mag)"
    invert_y: true
    series:
    - label: "ZTF r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.4741227, 19.8293, 0.0233], [-0.4252248, 19.9166, 0.0264], [-0.37747318, 20.022, 0.0293], [-0.32691501, 20.0713, 0.0276], [-0.27833552, 20.1212, 0.0228], [-0.22336994, 20.2399, 0.0337], [-0.17576158, 20.2493, 0.0284], [-0.13848014, 20.2774, 0.0578], [-0.057333026, 20.2188, 0.0383], [-0.026557854, 20.158, 0.0357], [0.023228128, 20.2192, 0.0281], [0.072664043, 20.1787, 0.0295], [0.12392328, 20.1562, 0.0373], [0.17545184, 20.0429, 0.039], [0.22497196, 19.9881, 0.0268], [0.27434394, 19.8556, 0.0225], [0.32401788, 19.823, 0.0259], [0.37596961, 19.7859, 0.0178], [0.42783132, 19.7595, 0.0194], [0.47349, 19.787, 0.0176]]
    - label: "ZTF g (binned)"
      color: "#c83232"
      style: "points"
      points: [[-0.47671963, 19.6991, 0.031], [-0.4252781, 19.7068, 0.0241], [-0.3769609, 19.7662, 0.0184], [-0.32260601, 19.7651, 0.0229], [-0.27309953, 19.778, 0.0203], [-0.22326136, 19.8233, 0.0386], [-0.17463505, 19.8701, 0.0288], [-0.13638601, 20.034, 0.31], [-0.063006167, 19.9531, 0.208], [-0.025879375, 19.8231, 0.0435], [0.027160996, 19.8413, 0.0189], [0.076713248, 19.843, 0.0307], [0.1252803, 19.7973, 0.0229], [0.17605894, 19.7879, 0.0184], [0.22367935, 19.703, 0.0188], [0.27936615, 19.6937, 0.0244], [0.32395287, 19.657, 0.0267], [0.37471117, 19.6709, 0.0229], [0.42066201, 19.6663, 0.0237], [0.46900407, 19.6574, 0.0228]]
---
## Plain-language summary
This star reaches maximum brightness in red and green light at almost the same time every 115 minutes. The change in red light is more than twice as large in magnitudes. One explanation is that we see the heated side of a cool companion as it orbits a white dwarf.

## Candidate periods
Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 1816584798991898496|115.1147022|6906.882132|Possible irradiated binary|ZTF measures 0.500 mag in r and 0.227 mag in g. Both colours peak together.|both|below|

Gaia DR4 already lists this period in its classification features (115.11532 min from LS and 115.11470 min from the hybrid search). The new evidence here is the colour contrast and its persistence outside the most densely sampled night.

## Methods
We measured the cycle in 131 Gaia visits and searched the two ZTF filters separately for periods from 60 to 180 minutes. We then fitted a sinusoid in each filter at the Gaia period, with a common time origin and a separate offset for each ZTF object ID.

## Results
Gaia gives 115.11470 minutes. ZTF gives 115.11460 minutes in green and 115.11464 minutes in red. The red maximum precedes the green maximum by 0.008 cycle. The fitted peak-to-peak amplitudes are 0.227 mag in green and 0.500 mag in red. Removing the 481 red observations from MJD 60496 leaves 52 measurements with a fitted amplitude of 0.452 mag. A fresh 60–180 minute search of those 52 points alone peaks at 115.11473 minutes.

The six faintest green measurements cluster between phases 0.87 and 0.97. After noticing this feature, we repeated the fit without those points. The green amplitude fell to 0.211 mag and the fitted maximum shifted by less than 0.001 cycle.

## Discussion
[Gentile Fusillo et al. (2021)](https://doi.org/10.1093/mnras/stab2672) list this source as WDJ201951.33+200758.90. Their [pure hydrogen model](https://vizier.cds.unistra.fr/viz-bin/VizieR-5?-source=J/MNRAS/508/3877/maincat&GaiaEDR3=1816584798991898496) gives a mass of 0.24 ± 0.16 M☉ and an effective temperature of 25,864 ± 7,582 K. An extremely low-mass white dwarf is possible, although light from a companion could bias the single-star fit.

Gaia assigns a score of 0.804 to the delta Scuti or SX Phoenicis class. Pulsation is an alternative to irradiation. The estimate of 0.24 ± 0.16 solar masses assumes a single star with a hydrogen atmosphere. Blended light or a luminous companion could bias it. The mass alone cannot establish an extremely low-mass white dwarf. A neighbour 3 arcseconds away could dilute the two bands differently. High-speed photometry around minimum light could test for an eclipse, and radial velocities could establish the orbital period.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4) and [ZTF at Palomar via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).

## Measurements and credit
[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/j2019-2007-irradiation/periods.json). The digits reproduce the folds. Report history [#4170](https://github.com/macrogrants/skydex/pull/4170).

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV lists catalogue periods in minutes, computed as 1440 divided by frequency in cycles per day. Blank cells denote unavailable or unqueried quantities.

## Corrections

2026-12-27. Added the catalogue period and competing classification, qualified the mass estimate and repeated the red search without MJD 60496.
