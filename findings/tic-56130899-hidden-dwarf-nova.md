---
id: tic-56130899-hidden-dwarf-nova
name: "TIC 56130899: an eclipsing dwarf nova hidden in the light of a Sun-like star"
short_description: "TESS and ASAS-SN independently detected outbursts of an eclipsing dwarf nova hidden beside a Sun-like star"
claim: "TESS and ASAS-SN independently detected the same outbursts (December 2018, November 2020, October 2026) of an eclipsing SU UMa dwarf nova; Gaia and, independently, ZTF place the outburst light about 0.3 to 0.4 arcsec north-west of the G 11.8 star TIC 56130899, so it is probably the star's companion. The eclipses, every 125.277 minutes from 2018 to 2026 and also inside the outbursts, and the superhumps rest on TESS alone."
claim_type: new discovery
kind: eclipsing dwarf nova beside a Sun-like star
uat:
  - Dwarf novae
  - SU Ursae Majoris stars
  - Eclipsing binary stars
  - Wide binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/tic-56130899-hidden-dwarf-nova/figure.webp"
  figure_caption: "(a) TESS sector 98, quiet light folded on 125.277 minutes: a hump, then a narrow eclipse. Right: a comparison star of similar brightness, folded in the same way. (b) Outbursts of the hidden dwarf nova in ASAS-SN (orange), diluted by the G star's light. Blue bands: TESS sectors 5, 32, 98, 109 and 110. Triangles: outbursts seen by Gaia. (c) Offset of the extra light from the G star (yellow star), measured separately by Gaia (three scans, without that of March 2017) and ZTF (second fit). Grey ring: 0.3 to 0.4 arcsec. Cross: where a motionless background star would stand today. Bars: 1 standard error."
coords:
  ra_deg: 71.07739
  dec_deg: -10.40722
  epoch_mjd: null
identifiers:
  - "TIC 56130899"
  - "Gaia DR3 3184318611867438720"
  - "Gaia DR4 3184318611867438720"
  - "2MASS J04441852-1024256"
  - "GSC 05324-01381"
  - "UCAC4 398-006889"
  - "ZTF18acuxwwc"
  - "ZTF24abqqgfo"
  - "1eRASS J044418.4-102425"
  - "GALEX J044418.5-102424"
summary_rows:
  - label: Orbit
    value: "125.277 minutes"
    dim: "TESS, one clock from 2018 to 2026"
  - label: Eclipse
    value: "7.5 ± 0.5 minutes wide"
    dim: "hides 0.10 % of the G star's light (TESS sector 98)"
  - label: Eclipse in outburst
    value: "6 to 8 % of the extra light"
    dim: "TESS, November 2020 and October 2026: what erupts is what is eclipsed"
  - label: Superhumps
    value: "4.2 and 4.4 % longer than the orbit"
    dim: "TESS, long outbursts of November 2020 and October 2026"
  - label: Offset from the G star
    value: "about 0.3 to 0.4 arcsec to the north-west"
    dim: "Gaia and, independently, ZTF"
  - label: Pair with the G star
    value: "probable, not proven"
    dim: "If so: 319.8 ± 1.2 pc, about 95 to 130 au apart on the sky"
reproduce:
  command: "python3 findings/code/tic-56130899-hidden-dwarf-nova/verify.py"
  files:
    - path: findings/code/tic-56130899-hidden-dwarf-nova/README.md
      label: "What each file is, and how the numbers come about"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector005.csv
      label: "TESS sector 5, 2018"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector032.csv
      label: "TESS sector 32, 2020"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector098.csv
      label: "TESS sector 98, 2025"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector109.csv
      label: "TESS sector 109, 2026"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector110.csv
      label: "TESS sector 110, 2026"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/comparison_star_sector098.csv
      label: "Comparison star in TESS sector 98"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_controls.csv
      label: "Strength of the clock against 16 stars and 24 empty places"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/asassn_nights.csv
      label: "ASAS-SN brightness, 2013 to 2026"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/gaia_brightness.csv
      label: "Gaia DR4 brightness of TIC 56130899"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/gaia_scans.csv
      label: "Offset along four scan directions of Gaia"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/offsets.csv
      label: "Offsets by Gaia and by ZTF, season by season"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/bright_star_counts.csv
      label: "Gaia stars at least this bright, by latitude (for the chance estimate)"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/galex_sunlike_stars.csv
      label: "GALEX ultraviolet brightness of 90 similar stars nearby"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/ztf_image_positions.csv
      label: "Place of the star in 177 ZTF images, for the second fit"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_photometry.py
      label: "From public TESS cutouts to the light curves"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 5, 32, 98, 109, 110 (MAST, TESScut); ASAS-SN Sky Patrol; Gaia DR4 epoch photometry, astrometry and spectra; ZTF science images (IRSA); GALEX all-sky survey (VizieR II/335)"
credit:
  observed_by: "NASA TESS; ASAS-SN; ESA Gaia; ZTF; NASA GALEX"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude); X-ray source and its place on the G star: SRG/eROSITA"
data:
  survey: "TESS; ASAS-SN; Gaia; ZTF"
  release: "TESS sectors 5, 32, 98, 109, 110; ASAS-SN Sky Patrol; Gaia DR4; ZTF public images"
  usage_rules: "Public data. Cite NASA/MIT/TESS and MAST; ASAS-SN (Shappee et al. 2014, ApJ 788, 48; Kochanek et al. 2017, PASP 129, 104502); ESA/Gaia/DPAC; ZTF and IRSA; eRASS1"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "VSX (VizieR copy)", "Ritter & Kolb catalogue", "Downes et al. catalogue", "VizieR", "Transient Name Server (stored lists)", "ALeRCE", "Washington Double Star Catalog", "ExoFOP", "web search"]
  result: "A search of NASA ADS on 25 December 2026 under the star's names found no paper. Known before: the X-ray source 1eRASS J044418.4-102425, listed as the corona of the G star (2024A&A...684A.121F); the alerts ZTF18acuxwwc and ZTF24abqqgfo, without a class in ALeRCE. The object is not in VSX, in the catalogues of cataclysmic variables we searched, in the stored lists of the Transient Name Server or among the 48 pairs of 2025PASP..137g4201S. ExoFOP holds no sharp images and no spectra of TIC 56130899, and the archives of ESO, HST, Keck (NIRC2) and Gemini hold no sharp image within 60 arcsec. SIMBAD lists nothing within 20 arcsec. Not checked: the lists of SOAR speckle images. Full log: findings/code/tic-56130899-hidden-dwarf-nova/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/tic-56130899-hidden-dwarf-nova/tess_sector109.csv
  plot:
    mode: "timeseries"
    x_label: "Date (BJD - 2457000, days)"
    y_label: "TESS light (electrons per second)"
    series:
    - label: "TESS, October 2026 (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[4318.5989, 3293.8], [4318.6661, 3290.9], [4318.7332, 3292.6], [4318.8003, 3293.1], [4318.8675, 3293.1], [4318.9346, 3293.9], [4319.0006, 3292.9], [4319.0665, 3290.9], [4319.1337, 3296.8], [4319.2008, 3294.2], [4319.2679, 3293.5], [4319.3351, 3293.1], [4319.4022, 3295.6], [4319.4682, 3294.7], [4319.5342, 3297.0], [4319.6013, 3292.4], [4319.6684, 3296.6], [4319.7356, 3296.3], [4319.8027, 3297.5], [4319.8675, 3296.7], [4320.3676, 3302.7], [4320.4034, 3296.9], [4320.4694, 3293.8], [4320.5284, 3295.35], [4321.1454, 3294.6], [4321.2056, 3297.4], [4321.2716, 3298.15], [4321.3375, 3297.6], [4321.4047, 3300.7], [4321.4718, 3304.3], [4321.5389, 3301.9], [4321.6061, 3304.9], [4321.6732, 3309.4], [4321.7392, 3317.9], [4321.8052, 3322.3], [4321.8723, 3328.3], [4321.9394, 3339.6], [4322.0066, 3352.7], [4322.0737, 3375.4], [4322.1408, 3436.4], [4322.2068, 3501.05], [4322.2728, 3546.5], [4322.3399, 3568.9], [4322.407, 3580.1], [4322.4742, 3592.3], [4322.5413, 3601.6], [4322.6073, 3602.85], [4322.6733, 3604.2], [4322.7404, 3608.2], [4322.8075, 3602.0], [4322.8747, 3598.8], [4322.9418, 3594.1], [4323.0089, 3592.6], [4323.0749, 3592.55], [4323.1409, 3588.6], [4323.208, 3593.6], [4323.2752, 3606.7], [4323.3423, 3621.0], [4323.4094, 3643.4], [4323.4766, 3651.3], [4323.5425, 3652.3], [4323.6085, 3650.7], [4323.6756, 3647.2], [4323.7428, 3641.2], [4323.8099, 3637.1], [4323.877, 3648.0], [4323.9442, 3637.2], [4324.0102, 3623.85], [4324.0761, 3645.9], [4324.1433, 3659.3], [4324.2104, 3627.5], [4324.2775, 3633.3], [4324.3447, 3649.7], [4324.4097, 3625.2], [4324.4766, 3624.8], [4324.5438, 3649.3], [4324.6109, 3647.2], [4324.678, 3620.6], [4324.7452, 3636.7], [4324.8123, 3643.9], [4324.8783, 3606.5], [4324.9442, 3609.8], [4325.0114, 3676.8], [4325.0785, 3659.7], [4325.1457, 3619.15], [4325.2128, 3632.4], [4325.2799, 3659.1], [4325.3459, 3651.95], [4325.4119, 3622.0], [4325.4512, 3752.5], [4325.6943, 3613.4], [4325.7475, 3626.4], [4325.8135, 3627.0], [4325.8795, 3610.4], [4325.9466, 3610.7], [4326.0138, 3615.6], [4326.0809, 3593.0], [4326.148, 3588.8], [4326.2152, 3604.7], [4326.2811, 3602.05], [4326.3471, 3584.7], [4326.4142, 3590.4], [4326.4814, 3613.8], [4326.5485, 3611.4], [4326.6156, 3586.0], [4326.6816, 3597.25], [4326.7476, 3619.4], [4326.8147, 3619.8], [4326.8819, 3588.5], [4326.949, 3601.0], [4327.0161, 3612.0], [4327.0833, 3603.0], [4327.1492, 3586.25], [4327.2152, 3603.2], [4327.2824, 3608.1], [4327.3495, 3587.4], [4327.4166, 3574.6], [4327.4838, 3590.3], [4327.5509, 3573.4], [4327.6169, 3573.35], [4327.6828, 3563.6], [4327.75, 3578.5], [4327.8171, 3568.6], [4327.8842, 3552.6], [4327.9514, 3560.6], [4328.0185, 3563.0], [4328.0845, 3546.1], [4328.1505, 3547.4], [4328.2176, 3554.9], [4328.2847, 3554.8], [4328.3519, 3539.3], [4328.419, 3534.0], [4328.485, 3556.0], [4328.5509, 3558.4], [4328.6181, 3537.9], [4328.6852, 3538.3], [4328.7523, 3568.4], [4328.8195, 3561.2], [4328.8866, 3540.7], [4328.9526, 3541.0], [4329.0186, 3561.2], [4329.0857, 3559.2], [4329.1528, 3535.1], [4329.22, 3538.6], [4329.2871, 3548.6], [4329.3542, 3538.6], [4329.4202, 3521.85], [4329.4862, 3529.5], [4329.5533, 3532.3], [4329.6205, 3519.6], [4329.6876, 3511.4], [4329.7547, 3512.5], [4329.8219, 3513.7], [4329.8878, 3507.75], [4329.9538, 3505.4], [4330.0209, 3509.4], [4330.0881, 3506.0], [4330.1552, 3500.2], [4330.2223, 3497.1], [4330.2883, 3504.65], [4330.3543, 3493.0], [4330.4214, 3492.3], [4330.4886, 3495.8], [4330.5557, 3502.2], [4330.6228, 3494.4], [4330.69, 3490.1], [4330.7559, 3495.0], [4330.8219, 3502.4], [4330.889, 3497.9], [4330.9562, 3488.1], [4331.0233, 3494.4], [4331.0904, 3498.6], [4331.1576, 3489.4], [4331.2216, 3483.7], [4331.2894, 3499.7], [4331.3567, 3493.1], [4331.4238, 3483.9], [4331.4909, 3477.1], [4331.5581, 3492.1], [4331.6252, 3489.5], [4331.6784, 3478.8], [4331.9192, 3480.5], [4331.9586, 3466.9], [4332.0257, 3466.4], [4332.0928, 3465.9], [4332.1588, 3466.55], [4332.2248, 3461.8], [4332.2919, 3464.1], [4332.359, 3462.2], [4332.4262, 3454.1], [4332.4933, 3451.0], [4332.5593, 3454.75], [4332.6253, 3455.0], [4332.6924, 3448.2], [4332.7595, 3447.1], [4332.8267, 3453.8], [4332.8938, 3445.7], [4332.9609, 3448.0], [4333.0269, 3446.9], [4333.0929, 3448.7], [4333.16, 3444.5], [4333.2271, 3441.8], [4333.2943, 3443.8], [4333.3614, 3440.6], [4333.4285, 3438.8], [4333.4945, 3434.6], [4333.5562, 3439.1], [4334.3661, 3372.5], [4334.4298, 3366.55], [4334.4957, 3363.0], [4334.5629, 3356.5], [4334.63, 3351.6], [4334.6971, 3347.8], [4334.7643, 3345.3], [4334.8302, 3342.3], [4334.8962, 3336.6], [4334.9633, 3336.2], [4335.0305, 3334.3], [4335.0976, 3327.0], [4335.1647, 3325.8], [4335.2319, 3325.7], [4335.2979, 3322.5], [4335.3638, 3321.3], [4335.431, 3320.2], [4335.4981, 3317.2], [4335.5652, 3315.8], [4335.6324, 3312.8], [4335.6995, 3312.1], [4335.7655, 3313.9], [4335.8314, 3312.9], [4335.8986, 3309.8], [4335.9657, 3308.4], [4336.0328, 3311.6], [4336.1, 3307.8], [4336.1671, 3310.6], [4336.2331, 3309.6], [4336.2991, 3309.2], [4336.3662, 3305.5], [4336.4333, 3306.6], [4336.4996, 3306.05], [4336.5676, 3304.5], [4336.6336, 3303.75], [4336.6995, 3303.1], [4336.7667, 3299.6], [4336.8338, 3306.6], [4336.9009, 3306.4], [4336.9681, 3307.9], [4337.0352, 3308.6], [4337.1012, 3307.9], [4337.1672, 3303.8], [4337.2343, 3304.9], [4337.3014, 3305.0], [4337.3686, 3305.9], [4337.4357, 3302.8], [4337.5037, 3304.65], [4337.5688, 3300.45], [4337.6348, 3302.6], [4337.701, 3304.6], [4337.7688, 3304.0], [4337.8344, 3302.3], [4337.9024, 3301.05], [4337.9676, 3302.4], [4338.0327, 3301.1], [4338.1036, 3303.8], [4338.1707, 3303.6], [4338.2358, 3303.0], [4338.3038, 3303.7], [4338.3813, 3301.9], [4338.4381, 3302.1], [4338.504, 3305.85], [4338.57, 3304.9], [4338.6357, 3305.1], [4338.7028, 3306.05], [4338.7402, 3310.85], [4338.9821, 3339.7], [4339.0376, 3353.0], [4339.1048, 3373.3], [4339.1719, 3381.6], [4339.239, 3384.0], [4339.3062, 3390.8], [4339.3721, 3396.5], [4339.4381, 3395.4], [4339.5052, 3397.1], [4339.5724, 3397.7], [4339.6395, 3392.0], [4339.7066, 3387.5], [4339.7738, 3384.3], [4339.8397, 3379.6], [4339.9057, 3373.8], [4339.9729, 3369.5], [4340.04, 3365.9], [4340.1071, 3363.5], [4340.1743, 3356.4], [4340.2414, 3352.8], [4340.3074, 3349.35], [4340.3733, 3342.7], [4340.4405, 3342.1], [4340.5076, 3338.7], [4340.5747, 3337.2], [4340.6419, 3331.2], [4340.709, 3326.1], [4340.775, 3324.1], [4340.841, 3322.4], [4340.9081, 3316.3], [4340.9752, 3314.3], [4341.0423, 3313.1], [4341.1095, 3312.7], [4341.1755, 3307.55], [4341.2414, 3310.9], [4341.3086, 3306.3], [4341.3757, 3308.8], [4341.4428, 3306.5], [4341.51, 3307.3], [4341.5771, 3308.2], [4341.6431, 3307.25], [4341.709, 3308.8], [4341.7762, 3306.7], [4341.8433, 3307.7], [4341.9104, 3309.5], [4341.9776, 3306.1], [4342.0447, 3306.9], [4342.1107, 3307.1], [4342.1767, 3306.0], [4342.2438, 3305.0], [4342.3109, 3308.5], [4342.3781, 3309.9], [4342.4452, 3307.6], [4342.5123, 3304.9], [4342.5783, 3308.3], [4342.6443, 3306.2], [4342.7114, 3307.8], [4342.7785, 3306.4], [4342.8457, 3306.6], [4342.9128, 3306.3], [4342.9788, 3305.7], [4343.0448, 3305.9], [4343.111, 3308.3], [4343.1781, 3305.1], [4343.2462, 3305.8], [4343.3133, 3307.7], [4343.3804, 3305.7], [4343.4462, 3304.6], [4343.5124, 3307.1], [4343.5795, 3304.3], [4343.6466, 3307.7], [4343.7138, 3304.6], [4343.7809, 3304.8], [4343.848, 3307.8], [4343.913, 3306.6], [4343.98, 3305.5], [4344.0471, 3306.1], [4344.1142, 3309.3], [4344.1806, 3307.65], [4344.2485, 3305.6], [4344.3151, 3303.4], [4344.3811, 3305.4], [4344.4474, 3307.6], [4344.5171, 3305.5], [4344.5827, 3307.2], [4344.6497, 3306.8], [4344.7183, 3307.4], [4344.7841, 3306.65], [4344.8515, 3306.25], [4344.9168, 3309.4], [4344.983, 3304.75], [4345.0583, 3304.3], [4345.1165, 3307.7], [4345.1837, 3306.3], [4345.2509, 3307.2]]
---

## Plain-language summary

A white dwarf that steals gas from a small partner and often flares up has been hiding in the glare of a Sun-like star. TESS sees it eclipse every 125 minutes; if it belongs to the bright star, that star gives us its distance, and later perhaps its age.

## Introduction

In a dwarf nova, gas from a small star piles up around a white dwarf until the disc flares. Few are known to have a Sun-like companion: 12 of the 48 cataclysmic variables with wide companions tabulated by Shariat et al. (2025, PASP 137, 074201), by our cut. Their closest pair is 1.05 arcsec apart; ours isn't listed. Spectra betray closer cases: the eclipsing EC 19314-5915 also shows a G star (Buckley et al. 1992, MNRAS 258, 285).

## Methods

We measured TESS images of five sectors, with 16 stars of similar brightness and 24 empty places as controls. Inside the outbursts we took out the superhumps (waves slightly slower than the orbit) before looking for the eclipse. Gaia DR4 (four scan directions in outburst, 2015 to 2017) and ZTF images (outburst minus quiet nights) each give the place of the extra light.

## Results

**An eclipsing dwarf nova 0.3 to 0.4 arcsec from TIC 56130899.**

| What | Value | Data |
|---|---|---|
| Middle of eclipse, BJD(TDB) | 2461020.04064(27) + 0.08699791(2) E | TESS 2018 to 2026 |
| Eclipse | 7.5 ± 0.5 minutes wide at half depth; hides 0.10 % of the G star's light | TESS sector 98 |
| Eclipse during outbursts | hides 6 to 8 % of the extra light; 12 to 28 sigma in each of five stretches | TESS sectors 32 and 109 |
| Superhumps, November 2020 | 11.029(4) per day, 4.2 % slower than the orbit | TESS sector 32 |
| Superhumps, October 2026 | about 10.75, then 11.010(5) per day, 7 and 4.4 % slower | TESS sector 109 |
| Offset from the G star, Gaia, three scans | 0.17 ± 0.04 west, 0.20 ± 0.03 arcsec north | 2015 and 2016 |
| The same with the scan of 8 March 2017 | 0.25 ± 0.02 west, 0.27 ± 0.02 arcsec north | 2015 to 2017 |
| Offset, ZTF g | 0.24 ± 0.06 west, 0.34 ± 0.06 arcsec north | 2018 to 2026 |
| Offset, ZTF r (centre of the star saturated) | 0.16 ± 0.06 west, 0.13 ± 0.12 arcsec north | 2018 to 2026 |
| Offset, ZTF, second fit (share of the extra light measured) | g: 0.24 ± 0.04 west, 0.32 ± 0.05 north; r: 0.25 ± 0.06 west, 0.23 ± 0.09 arcsec north | 177 images, 2018 to 2026 |

The quiet light repeats a hump and a narrow dip every 125.277 minutes, on one clock since 2018; no control shows it. The dip reaches 16 sigma in sector 98 and 8 in sector 110, shuffled cycles at most 4.4.

**One object, not two.** In both long outbursts the eclipse goes on, on the same clock, and takes its share of the extra light: what erupts is what is eclipsed. The superhumps mark an SU UMa star. ASAS-SN saw the same outbursts as TESS, among 46 brightenings since 2014. Gaia caught four, three of them also seen by ASAS-SN; ZTF ten.

**The place rests on Gaia and ZTF**, which each see the outburst light shifted to the north-west; TESS and ASAS-SN are too coarse. Gaia lists no other star within 25 arcsec. GALEX saw far-ultraviolet light of magnitude 17.7; the next brightest of 90 similar stars nearby reaches 21.2.

## Discussion

**Probably a pair, not proven.** For it: by chance, about one star in 100 million has a cataclysmic variable this close; among the 2.65 million Gaia stars at least this bright we expect 0.1 cases. At the star's distance the outbursts have ordinary brightness. Gaia's three scans and ZTF favour common motion (chi-squared 8.3, against 30.0 for a motionless background star; 6.8 against 13.4 with ZTF's scale free). Gaia alone can't tell. If paired, they are 319.8 ± 1.2 pc away and 95 to 130 au apart on the sky.

**What would settle it:** a sharp image. A companion still stands at 0.3 to 0.4 arcsec, a background star now at 0.7 to 0.8.

**X-rays.** Freund et al. (2024, A&A 684, A121) list the X-ray source as the G star's corona; the hidden system is another candidate.

**Limits.** The dwarf nova's quiet brightness can't be separated from the star's. Gaia recorded the star twice on 8 March 2017, which may distort that scan: 0.37 arcsec with it, 0.26 without; ZTF's second fit: 0.39.

A search of NASA ADS on 25 December 2026 under the star's names found no paper.
