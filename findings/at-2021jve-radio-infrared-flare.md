---
id: at-2021jve-radio-infrared-flare
name: "AT 2021jve"
short_description: "A 2021 flash in a galaxy's centre was followed by a long infrared glow and a radio flare that has since faded."
claim: >-
  The unclassified 2021 nuclear optical transient AT 2021jve has a radio counterpart: 5.12 ± 0.57 mJy at 1.66 GHz in
  January to March 2022 and 1.53 ± 0.17 mJy at 3 GHz in June 2023 (map noise; add about 10% for the flux scale), undetected
  in 2018-2021 and in November 2025. No earlier report of the radio source was found. The galaxy's 1.18 mag rise at
  4.6 microns, already listed as a variable in the VarWISE catalogue, began within weeks of the optical discovery.
  The WISE Transients Project alerts could not be searched and probably contain the infrared rise too.
claim_type: link
status: candidate
kind: nuclear transient of unknown type
uat:
  - Radio transient sources
  - Galaxy nuclei
  - Infrared sources
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
  - src: "findings/assets/at-2021jve-radio-infrared-flare/preview-stamp.webp"
    label: "First panel: VLASS 3 GHz, four epochs, 41 arcsec wide (N up, E left)"
    crosshair: false
  fov_arcsec: 41
  figure: "findings/assets/at-2021jve-radio-infrared-flare/figure.webp"
  figure_caption: "Optical (top), mid-infrared (middle) and radio (bottom) history of AT 2021jve. Open triangles are 3-sigma limits. Grey crosses are later alerts that look like image-subtraction effects."
coords:
  ra_deg: 315.4352479
  dec_deg: -20.0293101
  epoch_mjd: null
identifiers: ["AT 2021jve", "ATLAS21mwi", "ZTF21abbcsyb", "LEDA 847207", "WISEA J210144.45-200145.5", "VarWISE J210144.45-200145.4"]
summary_rows:
  - {label: "Radio, 1.66 GHz", value: "5.12 ± 0.57 mJy", dim: "RACS-high, January to March 2022"}
  - {label: "Radio, 3 GHz", value: "1.53 ± 0.17 mJy", dim: "VLASS, 2023-06-12, map noise only; under 0.65 mJy (3 sigma) on 2025-11-22"}
  - {label: "Infrared rise, 4.6 µm", value: "1.18 mag", dim: "NEOWISE, 2021 to 2023"}
reproduce:
  command: "python3 findings/code/at-2021jve-radio-infrared-flare/analyze.py figure.png"
  files:
    - {path: findings/code/at-2021jve-radio-infrared-flare/analyze.py, label: "All numbers and the figure, no network"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/radio.csv, label: "Radio measurements"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/neowise.csv, label: "NEOWISE single exposures"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/ztf_alerts.csv, label: "All 82 ZTF alert detections (ALeRCE), later ones marked"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/gaia_dr4_epochs.csv, label: "Gaia DR4 epoch photometry, 2014-2020"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/results.txt, label: "Output of analyze.py"}
  data_inputs: "CASDA AS110 RACS catalogues; CDS RACS HiPS; CADC VLASS quick-look images; IRSA NEOWISE-R; ALeRCE ZTF alerts; Gaia DR4 epoch photometry; IRSA VarWISE; TNS"
credit:
  observed_by: "ATLAS and ZTF (optical transient); ASKAP RACS; NRAO VLASS; NEOWISE"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"
data:
  survey: "RACS, VLASS, NEOWISE, ZTF"
  release: "RACS-low DR1, RACS-mid, RACS-high, RACS-low2; VLASS 1.1, 2.1, 3.1, 4.1 quick-look"
  usage_rules: "Public archives"
known_check:
  date: "2026-12-25"
  sources: [TNS, SIMBAD, NED, OpenAlex, Skydex, "VarWISE (arXiv 2605.19059)", "arXiv 2401.01403", "arXiv 2407.12097", "arXiv 2510.01773", "arXiv 2601.22309"]
  result: "The optical transient is known (TNS, reported by ATLAS and ALeRCE) and has no class, redshift or spectrum there. The infrared variability is catalogued as VarWISE J210144.45-200145.4, with automatic type 'sn' and no confidence value; the VarWISE paper does not name AT 2021jve. No report of the radio source was found. Not searched: the WISE Transients Project alerts (arXiv 2611.38160; no public query service or files found), ADS and AstroNotes."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/at-2021jve-radio-infrared-flare/neowise.csv
  plot:
    mode: "timeseries"
    x_label: "Date (MJD)"
    y_label: "Brightness at 4.6 microns (mag)"
    invert_y: true
    series:
    - label: "NEOWISE W2"
      color: "#1d4ed8"
      style: "points"
      points: [[56781.981, 13.01], [56782.113, 13.162], [56782.245, 13.087], [56782.376, 12.887], [56782.508, 13.021], [56782.574, 13.046], [56782.574, 13.051], [56782.639, 13.045], [56782.837, 12.917], [56782.968, 13.055], [56963.966, 13.094], [56964.097, 13.101], [56964.229, 12.859], [56964.36, 13.06], [56964.426, 13.06], [56964.492, 13.067], [56964.558, 13.094], [56964.623, 12.903], [56964.689, 12.961], [56964.821, 13.007], [56964.952, 12.801], [56964.952, 13.046], [57143.931, 12.999], [57144.062, 13.038], [57144.193, 13.022], [57144.259, 12.978], [57144.325, 13.131], [57144.39, 13.039], [57144.522, 13.091], [57144.653, 13.055], [57144.784, 13.123], [57144.915, 13.053], [57153.251, 11.107], [57323.064, 13.019], [57323.195, 13.039], [57323.195, 12.898], [57323.326, 13.058], [57323.457, 13.123], [57323.523, 12.918], [57323.588, 13.038], [57323.654, 13.01], [57323.785, 13.197], [57324.047, 12.934], [57511.045, 13.131], [57511.176, 13.152], [57511.307, 13.077], [57511.373, 12.984], [57511.438, 12.997], [57511.504, 12.946], [57511.569, 13.193], [57511.569, 13.381], [57511.635, 12.927], [57511.766, 13.109], [57511.897, 12.909], [57512.028, 13.011], [57682.068, 13.065], [57682.199, 13.089], [57682.33, 13.037], [57682.461, 13.166], [57682.526, 13.026], [57682.592, 12.908], [57682.657, 13.01], [57682.788, 12.959], [57682.919, 12.99], [57683.05, 12.954], [57683.05, 13.114], [57875.108, 13.008], [57875.239, 13.064], [57875.37, 13.12], [57875.435, 12.886], [57875.501, 13.233], [57875.566, 13.05], [57875.631, 12.899], [57875.697, 12.945], [57875.697, 12.98], [57875.828, 13.014], [57875.959, 12.799], [57876.09, 13.05], [57876.09, 12.99], [58042.741, 13.084], [58042.872, 12.982], [58043.003, 12.991], [58043.068, 13.003], [58043.134, 13.078], [58043.199, 13.012], [58043.265, 13.006], [58043.33, 13.059], [58043.461, 13.014], [58043.592, 13.017], [58043.723, 13.087], [58239.334, 13.065], [58239.464, 13.108], [58239.595, 13.046], [58239.661, 13.192], [58239.726, 13.033], [58239.792, 13.079], [58239.857, 13.068], [58239.857, 12.987], [58239.923, 13.078], [58240.053, 12.936], [58240.184, 12.935], [58240.315, 13.177], [58246.14, 13.012], [58403.22, 13.145], [58403.351, 13.095], [58403.482, 12.877], [58403.613, 13.049], [58403.678, 12.964], [58403.744, 13.149], [58403.809, 13.197], [58403.875, 13.088], [58403.94, 13.034], [58404.071, 13.0], [58404.202, 12.895], [58409.763, 13.544], [58606.411, 12.987], [58606.541, 12.949], [58606.672, 12.954], [58606.803, 13.093], [58606.868, 13.118], [58606.869, 13.064], [58606.934, 13.61], [58606.999, 12.964], [58607.065, 13.111], [58607.13, 12.867], [58607.261, 12.948], [58607.392, 12.981], [58607.523, 13.071], [58770.371, 13.105], [58770.501, 13.117], [58770.632, 13.138], [58770.763, 12.85], [58770.829, 12.984], [58770.894, 13.034], [58770.894, 13.056], [58770.959, 13.002], [58771.025, 13.087], [58771.09, 13.086], [58771.221, 13.227], [58771.352, 13.108], [58970.616, 13.107], [58970.747, 12.969], [58970.878, 12.949], [58971.009, 12.946], [58971.074, 13.043], [58971.139, 13.282], [58971.205, 12.968], [58971.27, 13.12], [58971.336, 13.017], [58971.466, 13.127], [58971.597, 13.052], [59134.785, 12.97], [59134.916, 12.938], [59135.046, 13.032], [59135.112, 12.869], [59135.177, 13.003], [59135.177, 12.991], [59135.243, 13.287], [59135.373, 13.091], [59135.504, 12.877], [59135.635, 13.404], [59334.816, 12.616], [59334.947, 12.806], [59335.078, 12.945], [59335.143, 12.847], [59335.208, 12.818], [59335.274, 12.935], [59335.339, 12.827], [59335.404, 12.746], [59335.535, 13.034], [59335.666, 12.91], [59335.797, 12.89], [59338.15, 13.041], [59338.215, 12.803], [59338.281, 12.964], [59338.412, 12.472], [59338.542, 12.446], [59338.673, 12.94], [59498.762, 12.427], [59498.892, 12.406], [59499.088, 12.46], [59499.154, 12.442], [59499.219, 12.428], [59499.284, 12.506], [59499.35, 12.456], [59499.48, 12.4], [59499.611, 12.334], [59499.742, 12.423], [59502.225, 12.675], [59502.486, 13.132], [59502.617, 13.106], [59701.878, 12.098], [59702.009, 12.193], [59702.139, 12.149], [59702.27, 12.145], [59702.335, 12.11], [59702.4, 12.117], [59702.531, 12.342], [59702.596, 12.124], [59702.727, 12.127], [59702.857, 12.12], [59865.765, 11.843], [59865.896, 11.963], [59866.026, 11.936], [59866.156, 11.951], [59866.157, 11.897], [59866.222, 11.883], [59866.287, 11.8], [59866.352, 11.979], [59866.417, 11.923], [59866.482, 11.924], [59866.613, 11.886], [59866.743, 11.958], [60066.08, 11.846], [60066.21, 11.858], [60066.34, 11.941], [60066.469, 11.794], [60066.534, 11.914], [60066.664, 11.882], [60066.729, 11.853], [60066.794, 11.917], [60066.924, 11.902], [60067.054, 11.836], [60067.054, 11.82], [60230.019, 11.876], [60230.148, 11.834], [60230.278, 11.93], [60230.407, 11.889], [60230.407, 11.859], [60230.471, 11.889], [60230.536, 11.893], [60230.601, 11.867], [60230.666, 11.877], [60230.731, 11.919], [60230.86, 11.881], [60230.99, 11.895], [60430.245, 11.897], [60430.373, 12.03], [60430.502, 11.867], [60430.63, 12.038], [60430.694, 12.018], [60430.694, 12.073], [60430.758, 12.051], [60430.758, 12.019], [60430.822, 11.763], [60430.887, 12.423], [60431.079, 11.954], [60431.207, 11.878], [60431.208, 11.88], [60433.196, 11.887], [60433.325, 11.895], [60433.325, 11.936], [60433.453, 11.961], [60433.581, 12.005], [60433.645, 11.917], [60433.774, 11.821], [60433.838, 11.986], [60433.902, 11.985], [60434.03, 11.927], [60434.03, 12.06], [60434.159, 11.907]]
---

## Plain-language summary
In 2021 the centre of a galaxy flared in visible light. Archive data now show that radio waves appeared by early 2022 and had faded by late 2025, while the galaxy glowed in infrared for years. A star torn apart by a black hole and a star exploding inside dense gas could both do this, and the present data do not decide between them.

## Introduction
ATLAS reported AT 2021jve on 2021-04-15 in the galaxy LEDA 847207. It was never classified. Radio and infrared data help to show what such flares are.

## Methods
We compared the four public RACS catalogues to find sources bright in one epoch and absent in the others. This one was then measured in four VLASS epochs, NEOWISE, ZTF alerts and Gaia DR4. Limits use the local image noise. The brightest of about 500 random boxes in the 2023 VLASS image reached 0.70 mJy.

## Results
| Date | Band | Flux density (mJy) |
|---|---|---|
| 2018-02-12 | 3 GHz | < 0.51 |
| 2020-03-27 | 0.89 GHz | < 0.51 |
| 2020-11-05 | 3 GHz | < 0.53 |
| 2021-01-16/23 | 1.37 GHz | < 0.42 |
| January to March 2022 | 1.66 GHz | 5.12 ± 0.57 |
| 2022-04-09 | 0.89 GHz | 1.97 ± 0.22 |
| 2023-06-12 | 3 GHz | 1.53 ± 0.17 |
| 2025-11-22 | 3 GHz | < 0.65 |

Limits are 3 sigma. VLASS errors are map noise; with a 10% flux-scale error added, the fade from 2023 to 2025 is 4.3 sigma (5.0 without). The 2023 radio source lies 0.2 arcsec from the galaxy's infrared centre.

The galaxy was steady in NEOWISE for 14 visits (scatter 0.03 mag at 4.6 µm), then brightened by 1.18 mag, and its W1-W2 colour rose from 0.02 to 0.72. The optical flare stayed on a plateau (g about 18.6, r about 18.5) from May to mid-July 2021, then dropped by about 1 mag in a few weeks.

## Discussion
A tidal disruption and a supernova in dense gas are equal options. The nuclear position, the radio brightness and the slow infrared glow suit the first; the optical plateau and drop are ordinary for the second. A black hole switching on is not excluded.

The only redshift, z = 0.0406, is photometric (2MPZ). If it holds, the radio luminosity was about 1.9e29 erg/s/Hz and the infrared excess about 5e42 erg/s; an assumed redshift error of 0.015 changes both by factors from 2.5 down to 1.9 up. The radio points differ in date and frequency, so they give no clean spectrum or decay rate.

ALeRCE lists 11 later detections (July 2025 to October 2026). Ten are negative in i and one is positive in g, while ZTF direct photometry in g is flat at its pre-flare level, so they look like image-subtraction effects. Gaia DR4 flags the source as variable, but its data end in January 2020, before the flare. Its yearly median RP magnitudes agree within 0.03 mag; BP is less steady (17.18 to 17.35, the extreme from very few transits). G scatters more, as expected for an extended galaxy.

The WISE Transients Project alerts were not searched. An optical spectrum of the nucleus would give the redshift and test for an active nucleus.

![VLASS 3 GHz, four epochs, 41 arcsec wide (N up, E left)](findings/assets/at-2021jve-radio-infrared-flare/vlass.webp)
