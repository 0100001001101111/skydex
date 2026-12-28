---
id: j1828-unequal-eclipses
name: A blue eclipsing binary candidate with a possible 13.56-hour orbit
short_description: J1828+3236 fades every 6.78 hours. In 2,077 ZTF observations, alternate dips look deeper in both filters.
claim: J1828 shows a 6.78-hour signal. At twice that period, the two windows differ by 0.056 mag in ZTF g and 0.070 mag in r. Uneven sampling leaves a 13.56-hour orbit unconfirmed.
claim_type: recovery
kind: alternating eclipse depths in a Gaia variable
uat:
  - Eclipsing binary stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 277.2392539236529
  dec_deg: 32.60343589687522
identifiers:
  - Gaia DR4 4592199446865014912
  - TIC 1687659441
  - PS1 147122772392094686
summary_rows:
  - label: Dip spacing
    value: 6.781 hours
    dim: ZTF g and r independently recover the Gaia timescale
  - label: Alternating dips
    value: 0.056 and 0.070 mag
    dim: Median differences between phase windows in g and r
  - label: Possible orbit
    value: 13.5616 hours
    dim: Two dips per cycle
viewer: data-plot
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1828-unequal-eclipses/figure.webp
  figure_caption: ZTF observations folded over two successive dips. The lines trace median brightness. Shading marks the comparison windows. The lower panels show a brighter neighbor on a different vertical scale.
reproduce:
  command: python3 findings/code/j1828-unequal-eclipses/check.py
  files:
    - path: findings/code/j1828-unequal-eclipses/README.md
      label: Source identifiers, archive query and tests
    - path: findings/code/j1828-unequal-eclipses/ztf.csv
      label: ZTF photometry for the target and its neighbor
    - path: findings/code/j1828-unequal-eclipses/check.py
      label: Period searches, depth differences, uncertainty and figure
  data_inputs: Public IRSA ZTF photometry and the Gaia DR4 hybrid frequency. The attached data allow offline reproduction.
credit:
  observed_by: ESA Gaia / DPAC and ZTF
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and public ZTF light curves at IRSA
  usage_rules: Derived analysis with original survey credits.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR4 gaia_source, vari_classifier_feature and vari_eclipsing_binary
    - AAVSO VSX and Chen et al. 2020 via VizieR
    - SkyDex findings and GitHub pull request search
  result: Gaia already classifies this source as ECL and supplies the short timescale. No row was returned for this ID in the Gaia DR4 eclipsing binary model table. No VSX or Chen catalog match was found within 8 arcsec. SIMBAD was unavailable. Earlier orbit measurements under other names remain possible.
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/j1828-unequal-eclipses/ztf.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 13.56-hour double cycle"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "ZTF r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.48998224, 20.3893, 0.0347], [-0.46981145, 20.3904, 0.0456], [-0.45100322, 20.281, 0.047], [-0.4320455, 20.2885, 0.0271], [-0.40850823, 20.2222, 0.0285], [-0.39114989, 20.1981, 0.044], [-0.36854114, 20.1797, 0.0269], [-0.35160819, 20.2033, 0.0396], [-0.33125208, 20.1726, 0.0287], [-0.30795572, 20.2308, 0.0254], [-0.2922931, 20.2155, 0.0284], [-0.26895137, 20.1837, 0.0247], [-0.25123277, 20.2053, 0.0605], [-0.2280396, 20.2337, 0.0339], [-0.20742552, 20.2089, 0.0376], [-0.18597461, 20.1545, 0.0284], [-0.17031737, 20.2317, 0.0288], [-0.14854072, 20.1622, 0.0279], [-0.12898548, 20.2294, 0.0316], [-0.10947727, 20.2213, 0.0286], [-0.087708197, 20.151, 0.0471], [-0.071051877, 20.2243, 0.0226], [-0.050029582, 20.3052, 0.0421], [-0.030181642, 20.4665, 0.0386], [-0.010844839, 20.43, 0.033], [0.0087166493, 20.4449, 0.0536], [0.031810444, 20.4611, 0.039], [0.051786953, 20.4373, 0.0491], [0.06780761, 20.2355, 0.0415], [0.090939138, 20.2303, 0.0278], [0.10833437, 20.2226, 0.0231], [0.12820575, 20.2406, 0.024], [0.15039269, 20.2311, 0.0263], [0.1681497, 20.1618, 0.0215], [0.18903739, 20.1976, 0.0196], [0.20954257, 20.2002, 0.0236], [0.23037365, 20.1931, 0.0216], [0.24820171, 20.2007, 0.0286], [0.2714554, 20.2017, 0.0241], [0.28950335, 20.2112, 0.0309], [0.307677, 20.1875, 0.027], [0.33141569, 20.2311, 0.0285], [0.34966892, 20.1979, 0.0265], [0.37078772, 20.1789, 0.0193], [0.38910175, 20.1545, 0.0222], [0.4093988, 20.2117, 0.0236], [0.43005458, 20.2274, 0.019], [0.44920072, 20.2215, 0.0222], [0.46929138, 20.3583, 0.0226], [0.48832349, 20.4502, 0.04]]
    - label: "ZTF g (binned)"
      color: "#c83232"
      style: "points"
      points: [[-0.49125843, 20.3201, 0.0319], [-0.46775684, 20.4183, 0.0326], [-0.44950128, 20.2578, 0.0333], [-0.42822085, 20.1646, 0.0303], [-0.40912368, 20.1102, 0.0283], [-0.38757872, 20.1757, 0.0299], [-0.36741616, 20.1139, 0.0378], [-0.34947639, 20.1861, 0.0321], [-0.3304112, 20.1409, 0.0256], [-0.30714827, 20.1582, 0.0232], [-0.29153556, 20.1205, 0.0495], [-0.26833066, 20.1225, 0.0527], [-0.24573502, 20.1305, 0.103], [-0.2277141, 20.1309, 0.0218], [-0.20844244, 20.1281, 0.025], [-0.19116874, 20.1823, 0.0316], [-0.16796024, 20.1754, 0.0219], [-0.14993477, 20.2283, 0.0275], [-0.12928942, 20.1475, 0.0227], [-0.10856703, 20.2174, 0.0328], [-0.089778868, 20.1441, 0.0232], [-0.067732296, 20.2464, 0.0443], [-0.049294131, 20.2766, 0.0427], [-0.030473034, 20.4443, 0.0283], [-0.0078989578, 20.4503, 0.0334], [0.010955041, 20.4795, 0.0381], [0.030411253, 20.4009, 0.0534], [0.05231125, 20.3506, 0.0266], [0.069644772, 20.2776, 0.0588], [0.09194717, 20.1811, 0.0386], [0.10952748, 20.1628, 0.0298], [0.13200052, 20.2106, 0.0289], [0.15027408, 20.172, 0.032], [0.16965742, 20.1705, 0.0298], [0.19347165, 20.1445, 0.0455], [0.21032379, 20.209, 0.0325], [0.2309119, 20.1622, 0.0318], [0.24879881, 20.1493, 0.0389], [0.27132524, 20.1675, 0.0299], [0.2900413, 20.1422, 0.04], [0.31074628, 20.2171, 0.0459], [0.33004876, 20.1478, 0.0205], [0.3496718, 20.1057, 0.0231], [0.37147329, 20.1306, 0.0437], [0.38986217, 20.1832, 0.0246], [0.41073287, 20.204, 0.0211], [0.4308042, 20.1107, 0.0403], [0.44899203, 20.1959, 0.0372], [0.46884482, 20.2931, 0.0311], [0.49020186, 20.399, 0.0313]]
---
## Plain-language summary

J1828+3236 dims about every 6 hours and 47 minutes. Every other dip appears deeper in two colors. If we are seeing first one star and then the other pass in front, a full orbit could take 13 hours and 34 minutes.

## Introduction

Gaia DR4 already identifies [4592199446865014912](https://gea.esac.esa.int/archive/) as an eclipsing variable. Its classifier lists a hybrid frequency of 3.5394034 cycles per day. I used independent ZTF observations to ask whether consecutive dips look alike.

## Methods

I searched each ZTF filter separately from 0.45 to 12 cycles per day. For the alternating-depth test I used twice the Gaia timescale, 13.5616076 hours. I compared median magnitudes within 0.04 cycle of each minimum, using the same phase centers in both colors. I resampled observing days 5,000 times. AI tools assisted with the analysis, figure and writing.

## Results

| Filter | Points | Strongest period (h) | Difference (mag) | 95% interval (mag) |
| --- | ---: | ---: | ---: | ---: |
| ZTF g | 914 | 6.780778 | 0.056 | 0.029 to 0.124 |
| ZTF r | 1,163 | 6.780755 | 0.070 | 0.024 to 0.101 |

The same dip is deeper in each time half of both filters. The early r interval includes zero, as does the full r sample with a narrower window of 0.025 cycle. These intervals assume the chosen fold and windows.

A brighter star lies 3.28 arcseconds away. At the Gaia frequency its ZTF powers are 0.0053 in g and 0.0003 in r, compared with 0.1945 and 0.1720 for J1828+3236. The signal is much stronger at the target position, although some light may be shared.

## Discussion

Within each filter, no observing day (integer HJD) samples both minimum windows at the adopted half-width of 0.04 cycle. In r, the median observing dates of the two windows differ by about 633 days. Long-term changes could therefore mimic part of the apparent depth difference.

Allowing just the two dip depths to differ improves the fit in both colors. A more flexible model that lets the whole waveform change between dips loses its advantage after accounting for the extra parameters. The strongest measured period remains 6.78 hours. Spectra covering both dips could test whether the radial velocity returns to its starting value only after 13.56 hours.

## Corrections

2026-12-28 — I clarified that different nights sample the two minimum windows and that the red observations have uneven date coverage. The 13.56-hour orbit remains a possibility.
