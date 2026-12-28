---
id: five-eclipse-period-checks
name: Shallow dips halfway between deep eclipses
short_description: Two of five Gaia eclipse candidates have catalog periods twice the spacing between deep dips.
claim: At the Gaia hybrid frequencies, five selected systems show midpoint contrasts of 0.056 to 0.097 mag in G. The evidence for a shallow dip is strongest in J2203 and J1339.
claim_type: recovery
kind: eclipse morphology and period comparison
uat:
  - Eclipsing binary stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 5
coords:
  ra_deg: 330.8212538794788
  dec_deg: 48.401257219936866
identifiers:
  - Gaia DR4 1976163793474760320
  - ZTF J220317.09+482404.6
  - Gaia DR4 5592976850319875072
  - TIC 774363039
  - Gaia DR4 6720592377561161088
  - Gaia DR4 5835075571196069376
  - Gaia DR4 5850478389027852288
summary_rows:
  - label: J2203+4824
    value: 78.188 min
    dim: ZTF catalog gives 156.375 min
  - label: J0731-3149
    value: 117.036 min
    dim: TESS sectors 61 and 88 recover the ~117 min period
  - label: J1339-6818
    value: 191.397 min
    dim: Gaia eclipse model gives 382.795 min
viewer: data-plot
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/five-eclipse-period-checks/figure.webp
  figure_caption: Gaia G observations and a ZTF check. Shading marks the shallower dip. The horizontal axis uses the spacing of deep dips.
reproduce:
  command: python3 findings/code/five-eclipse-period-checks/check.py
  files:
    - path: findings/code/five-eclipse-period-checks/README.md
      label: Selection, units and limitations
    - path: findings/code/five-eclipse-period-checks/sample.csv
      label: Five Gaia IDs, coordinates and trial frequencies
    - path: findings/code/five-eclipse-period-checks/epochs.csv
      label: Gaia G epochs
    - path: findings/code/five-eclipse-period-checks/ztf.csv
      label: J2203 folded ZTF observations
    - path: findings/code/five-eclipse-period-checks/s61.csv
      label: J0731 TESS sector 61
    - path: findings/code/five-eclipse-period-checks/s88.csv
      label: J0731 TESS sector 88
    - path: findings/code/five-eclipse-period-checks/check.py
      label: Recompute contrasts, TESS peaks and figure
  data_inputs: Attached measurements from Gaia DR4, IRSA ZTF and MAST TESSCut. See README for extraction and dependencies.
credit:
  observed_by: ESA Gaia / DPAC, ZTF, NASA TESS
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and TESS
  release: Gaia DR4, ZTF public light curves and TESS full-frame images
  usage_rules: Derived measurements with original survey credits.
known_check:
  date: '2026-12-27'
  sources:
    - Gaia DR4 gaia_source, vari_classifier_feature, vari_short_timescale and vari_eclipsing_binary
    - Chen et al. 2020 ZTF catalog and AAVSO VSX via VizieR
    - Skydex public index and GitHub pull request search by Gaia ID
  result: All five have Gaia ECL classifications and public frequencies. J2203 is also VSX 2132794. This is a comparison of known signals. SIMBAD access was unsuccessful and prior work under other aliases remains possible.
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/five-eclipse-period-checks/ztf.csv
  plot:
    mode: "phase"
    x_label: "Orbital phase"
    y_label: "Magnitude change"
    invert_y: true
    series:
    - label: "ZTF r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.23982518, 0.0081024, 0.0138], [-0.21933329, 0.0101041, 0.00632], [-0.19846781, 0.015047, 0.0129], [-0.18024963, 0.0019417, 0.0131], [-0.15685246, 0.0100593, 0.0204], [-0.1398431, 0.0206843, 0.0151], [-0.11901682, 0.0059291, 0.0133], [-0.099254527, 0.0311671, 0.0145], [-0.079001065, 0.0469208, 0.0186], [-0.055901667, 0.124729, 0.0185], [-0.039725214, 0.250034, 0.0153], [-0.020119189, 0.348526, 0.0163], [-0.00068484167, 0.377115, 0.0243], [0.022224224, 0.315716, 0.0214], [0.041989006, 0.248965, 0.0181], [0.060467278, 0.11798, 0.0191], [0.082524378, 0.0282936, 0.0163], [0.10132938, 0.0112304, 0.0194], [0.12056367, 0.0374193, 0.0201], [0.14129399, 0.0156031, 0.0222], [0.16153147, 0.0033217, 0.0142], [0.18238814, 0.0097638, 0.0174], [0.20072331, 1.53e-05, 0.00894], [0.22126741, -0.0160942, 0.0132], [0.24080216, -0.0167866, 0.0121], [0.25856195, 0.0075341, 0.02], [0.2798046, 0.00851445, 0.0176], [0.30030196, -0.0202313, 0.0168], [0.32138909, -0.0490914, 0.0124], [0.34005043, -0.046545, 0.0173], [0.36120505, -0.0584258, 0.0159], [0.38180914, -0.0393533, 0.0149], [0.39991736, -0.0485829, 0.0144], [0.42142982, -0.0662784, 0.0127], [0.43854621, -0.0419064, 0.0228], [0.46004341, 0.008749, 0.0136], [0.48168493, 0.0290508, 0.0147], [0.50030231, 0.0225487, 0.00942], [0.51982005, 0.0350923, 0.0134], [0.5428635, 0.0140115, 0.0166], [0.55847888, -0.0561656, 0.016], [0.57880204, -0.0738811, 0.0184], [0.59893615, -0.0453186, 0.0162], [0.62029874, -0.0507583, 0.0185], [0.63928351, -0.0461541, 0.0118], [0.66038912, -0.0277386, 0.0234], [0.68135044, -0.0488682, 0.0183], [0.69868917, -0.0129109, 0.00974], [0.71788621, -0.0208731, 0.0252], [0.74044902, -0.0244903, 0.0109]]
    - label: "ZTF g (binned)"
      color: "#c83232"
      style: "points"
      points: [[-0.23655193, -0.0295382, 0.0182], [-0.21512041, 0.0047273, 0.0125], [-0.19305206, 0.0062637, 0.0124], [-0.17725315, 0.0215559, 0.0144], [-0.15655591, 0.0162, 0.0105], [-0.13410959, 0.0303011, 0.0104], [-0.11453449, 0.0294762, 0.0195], [-0.09603945, 0.0290918, 0.0162], [-0.076377944, 0.0278492, 0.0137], [-0.054857647, 0.115535, 0.0273], [-0.037785029, 0.291372, 0.0141], [-0.015741059, 0.355744, 0.0208], [0.002918, 0.374918, 0.0194], [0.02592575, 0.361282, 0.0211], [0.045254655, 0.213284, 0.027], [0.06115198, 0.11255, 0.0141], [0.082393, -0.000515, 0.0246], [0.10231714, 0.0298881, 0.0128], [0.11884927, 0.0128154, 0.0171], [0.13849652, 0.0298528, 0.0114], [0.16132517, 0.0143976, 0.018], [0.18169078, -0.015277, 0.0123], [0.20034305, -0.0135336, 0.0163], [0.22314577, -0.010705, 0.019], [0.24085735, 0.0153895, 0.014], [0.26141524, -0.0220137, 0.0197], [0.2808337, -0.0360384, 0.0132], [0.30097424, -0.0642176, 0.0157], [0.31952129, -0.0194236, 0.0166], [0.34180985, -0.0351448, 0.0189], [0.36321374, -0.0387145, 0.0146], [0.3796957, -0.0501452, 0.011], [0.40090101, -0.0684576, 0.0139], [0.41938127, -0.0643425, 0.0133], [0.43989139, -0.0237571, 0.00827], [0.46165534, 0.0465001, 0.016], [0.47757667, 0.0233069, 0.0137], [0.4991896, 0.0255927, 0.0193], [0.51914506, 0.043435, 0.0152], [0.53873958, 0.0153293, 0.0141], [0.55796417, -0.0196886, 0.0204], [0.58328627, -0.0441409, 0.0164], [0.59884638, -0.0424205, 0.0181], [0.61661898, -0.0511867, 0.0164], [0.63766509, -0.0487853, 0.0126], [0.65563123, -0.0317698, 0.0107], [0.67836629, -0.0215883, 0.0128], [0.69689492, -0.0015917, 0.0148], [0.7173911, -0.0210619, 0.0129], [0.73814923, -0.0083171, 0.0133]]
---
## Plain-language summary

We looked for a shallow dip halfway between deep eclipses in five systems. J2203 and J1339 show the clearest evidence. For the other three, the choice of folding period or light from nearby stars complicates the comparison.

## Introduction

[Chen et al. (2020), Table 2](https://doi.org/10.3847/1538-4365/ab9cae) list ZTF J220317.09+482404.6 as an EA system with a 156.37536 minute period. Its deep dips repeat every 78.188 minutes, which is also the timescale in the Gaia DR4 short-timescale table. For J1339, Gaia's fitted eclipse period is twice the spacing between deep minima.

## Methods

I selected five systems with narrow minima and folded 474 Gaia G measurements at the published [Gaia hybrid frequencies](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_cls/ssec_cu7var_cls_calibration.html). I compared the median magnitude within 0.04 cycle of phase 0.5 with that at offsets of 0.075 to 0.14 cycle on either side. Time splits and 5,000 within-window permutations check the contrast at fixed phase. AI tools assisted with analysis, figures and writing.

## Results

The contrast is positive in both time halves for each system. The ranges below are 95% bootstrap intervals conditional on the chosen fold and windows.

| Target | Deep-dip spacing (min) | G contrast (mag) | Central / flank points |
| --- | ---: | ---: | ---: |
| J2203+4824 | 78.188 | 0.086 (0.065–0.104) | 8 / 13 |
| J0731−3149 | 117.036 | 0.056 (0.039–0.076) | 12 / 14 |
| J1801−4541 | 66.386 | 0.074 (0.053–0.105) | 10 / 7 |
| J1613−5800 | 76.380 | 0.097 (0.077–0.133) | 9 / 5 |
| J1339−6818 | 191.397 | 0.067 (0.019–0.093) | 8 / 14 |

J2203 shows a similar contrast of 0.079 mag in each of ZTF g and r. For J0731, separate TESS searches over 1–100 cycles per day peak at 117.07 and 117.02 minutes in sectors 61 and 88.

## Discussion

I give the most weight to J2203 and J1339. In J0731 and J1801, small changes in folding frequency can change the midpoint contrast. J1613 lies in a crowded field. For J0731 the TESS peaks support the roughly 117-minute spacing alone. They do not independently establish the shallow dip. Fixed-phase TESS checks for J1801 and J1613 were inconclusive.

The profiles resemble the irradiated binaries in [Wang et al. (2023), Fig. 5](https://doi.org/10.1093/mnras/stad2120). Sparse sampling, broad modulation and blended light, especially for J1613, limit the interpretation. These selected profiles establish neither a hot subdwarf classification nor a revised orbit. A full radial velocity curve spanning twice the deep-dip spacing would test the alternatives.

## Corrections

2026-12-28 — I distinguished the five systems by the strength of the midpoint evidence and clarified the scope of the J0731 TESS recovery. All tabulated contrasts remain conditional on the adopted frequencies and windows.
