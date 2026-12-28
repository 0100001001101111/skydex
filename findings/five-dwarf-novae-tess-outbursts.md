---
id: five-dwarf-novae-tess-outbursts
name: "Five dwarf novae seen by TESS and by Gaia or ZTF, three with superhumps (Gaia J0856-7423, ZTF20aavtfxl, J114358, AT 2022iwn, ZTF19actnsda)"
batch_count: 5
short_description: "TESS and, independently, Gaia or ZTF detected outbursts of five faint stars: dwarf novae, three with superhumps."
claim: "TESS and, independently, a second telescope detected outbursts of five faint stars, all dwarf novae: Gaia saw other outbursts than TESS in Gaia J0856-7423, AT 2022iwn and J114358, while ZTF saw the same one in ZTF19actnsda (December 2020) and the same three in ZTF20aavtfxl. TESS alone shows superhumps in the long outbursts of three of them, every 2.132 hours (Gaia J0856-7423), 89.0 and 89.5 minutes (ZTF20aavtfxl) and 92.6 minutes (J114358), which marks the last two as SU UMa stars and the first as a probable one; no spectra were found, and the orbits are only estimated."
claim_type: measurement
kind: dwarf novae
uat:
  - Dwarf novae
  - SU Ursae Majoris stars
  - Cataclysmic variable stars
  - Stellar accretion disks
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: "findings/assets/five-dwarf-novae-tess-outbursts/figure.webp"
  figure_caption: "Top: the superhumps of three stars, seen by TESS alone. All waves of an outburst are laid on top of each other, averaged and shown twice; bars are 1 standard error, and for J114358 they are smaller than the symbols. Its wave is folded with the slow drift of the period taken out. Bottom: every outburst we know of; marks above each other are one outburst seen by two telescopes, and 'two' stands for two outbursts nine days apart. Many more went unseen: Gaia's published data end in January 2020, ZTF does not reach the three southernmost stars, and TESS watches a place for about a month at a time."
coords:
  ra_deg: 134.206734
  dec_deg: -74.386688
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5216957931043790336"
  - "Gaia DR3 5216957931043790336"
  - "Gaia DR2 5216957931043790336"
  - "TIC 804953196"
  - "ZTF20aavtfxl"
  - "AT 2017fpa"
  - "ATLAS17ivx"
  - "ZTF J172958.54+693952.4"
  - "DESI J262.4939+69.6646"
  - "Gaia DR4 5234187759307526912"
  - "Gaia DR3 5234187759307526912"
  - "TIC 906852709"
  - "2SXPS J114358.8-690700"
  - "1eRASS J114359.4-690703"
  - "AT 2022iwn"
  - "ATLAS22net"
  - "SMSS J164932.75-890712.8"
  - "Gaia DR4 5764660132090980480"
  - "Gaia DR3 5764660132090980480"
  - "ZTF19actnsda"
  - "Gaia DR4 2914491002348601216"
  - "Gaia DR3 2914491002348601216"
  - "TIC 706667206"
  - "1eRASS J055323.3-250957"
summary_rows:
  - label: Gaia J0856-7423
    value: "superhumps every 2.132 ± 0.005 h, 0.26 mag from top to bottom"
    dim: "TESS alone, June 2025; ten outbursts 2014 to 2025, six in Gaia, four in TESS"
  - label: ZTF20aavtfxl
    value: "superhumps every 89.0 ± 0.2 min (2020) and 89.5 ± 0.3 min (2024)"
    dim: "TESS alone; nine outbursts since 2017: one in ATLAS alone, eight in ZTF, three of them also in TESS"
  - label: J114358
    value: "superhumps every 92.6 min on average (0.0643 d)"
    dim: "TESS alone, 2023 and 2026, with the same drift; outbursts: two in Gaia, three in TESS"
  - label: AT 2022iwn
    value: "nine outbursts, 2015 to 2023"
    dim: "Gaia, SkyMapper, ATLAS and TESS; 0.9° from the south celestial pole"
  - label: ZTF19actnsda
    value: "six outbursts, 2017 to 2026"
    dim: "Gaia, ZTF and TESS; the one of December 2020 in both TESS and ZTF"
  - label: Orbits
    value: "about 2.05 h, 87 min and 90.5 min (estimates)"
    dim: "From the superhumps, in the order above, each within about 2 min; not measured"
  - label: Spectra
    value: "none found"
    dim: "One spectrum per star would confirm the class"
viewer_data:
  # graph drawn from findings/code/five-dwarf-novae-tess-outbursts/gaia_j0856_tess_sector93.csv
  export_pill: "Five dwarf novae from TESS, Gaia and ZTF, three with superhumps"
  plot:
    mode: "timeseries"
    x_label: "Time (BJD - 2457000, days)"
    y_label: "TESS brightness (electrons/s)"
    series:
    - label: "Gaia J0856-7423 (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[3846.7126, 0.575], [3846.7358, -1.93], [3846.7578, 1.52], [3846.7798, -0.145], [3846.8029, -1.24], [3846.8249, 0.21], [3846.8469, 0.63], [3846.8689, 2.99], [3846.8909, 1.65], [3846.914, 0.04], [3846.936, 1.25], [3846.958, -0.06], [3846.98, 2.85], [3847.002, 2.365], [3847.0251, 1.595], [3847.0471, -2.0], [3847.0691, -0.42], [3847.0911, -0.58], [3847.1131, 0.285], [3847.1363, 2.76], [3847.1582, 2.18], [3847.1802, 1.205], [3847.2022, -1.38], [3847.2242, -0.4], [3847.2474, -0.315], [3847.2694, -0.68], [3847.2913, 0.505], [3847.3145, 0.47], [3847.3365, -1.91], [3847.3585, 1.85], [3847.3805, -1.54], [3847.4025, 0.32], [3847.4256, 1.335], [3847.4476, 1.97], [3847.4696, 1.485], [3847.4916, -0.35], [3847.5136, -0.785], [3847.5367, -0.77], [3847.5587, 0.98], [3847.5807, 0.47], [3847.6027, 0.56], [3847.6247, 0.125], [3847.6478, 0.69], [3847.6698, -0.55], [3847.6918, 2.425], [3847.7138, 2.2], [3847.7358, 0.365], [3847.7589, 0.355], [3847.7809, -0.57], [3847.8029, -1.04], [3847.8249, -2.51], [3847.8469, -2.365], [3847.87, 1.735], [3847.892, 1.2], [3847.914, -0.775], [3847.9372, 0.39], [3847.9592, -1.49], [3847.9812, -1.565], [3848.0031, 0.91], [3848.0251, 1.025], [3848.0483, 2.1], [3848.0703, 1.64], [3848.0923, -1.225], [3848.1142, 0.31], [3848.1362, 0.735], [3848.1594, 0.16], [3848.1814, -2.15], [3848.2034, -1.095], [3848.2254, 1.19], [3848.2474, -0.16], [3848.2705, -1.535], [3848.2925, -0.06], [3848.3145, 1.025], [3848.3365, 1.43], [3848.3585, -0.945], [3848.3816, 0.575], [3848.4036, -1.05], [3848.4256, 0.06], [3848.4476, -1.48], [3848.4696, -2.655], [3848.4927, 0.02], [3848.5147, -0.04], [3848.5367, 0.795], [3848.5598, 1.98], [3848.5818, -2.87], [3848.6038, 2.34], [3848.6258, -1.63], [3848.6478, -1.04], [3848.671, -0.735], [3848.6929, -0.1], [3848.7149, -0.01], [3848.7369, 1.11], [3848.7589, -2.52], [3848.7821, -0.07], [3848.8041, -0.87], [3848.826, -1.815], [3848.848, 0.18], [3848.87, -1.3], [3848.8932, -0.755], [3848.9152, -1.39], [3848.9372, 2.42], [3848.9591, 2.07], [3848.9811, -2.135], [3849.0043, 0.445], [3849.0263, 0.75], [3849.0483, -0.35], [3849.0703, 0.05], [3849.0922, 0.405], [3849.1154, -0.13], [3849.1374, -1.01], [3849.1594, 0.15], [3849.1825, -0.085], [3849.2045, -0.76], [3849.2265, -0.105], [3849.2485, 1.33], [3849.2705, 1.885], [3849.2936, -2.26], [3849.3156, 1.83], [3849.3376, -1.31], [3849.3596, -0.87], [3849.3816, -2.13], [3849.4047, -0.045], [3849.4267, -0.61], [3849.4487, 1.94], [3849.4707, -0.93], [3849.4927, -0.33], [3849.5159, -0.835], [3849.5378, -1.55], [3849.5598, -2.92], [3849.5818, 0.39], [3849.6038, 0.45], [3849.627, -1.04], [3849.649, 0.62], [3849.6709, 1.595], [3849.6941, -0.63], [3849.7152, 2.64], [3849.7331, 1.95], [3849.7554, 0.95], [3849.7809, 3.045], [3849.8064, 1.135], [3849.8253, 1.75], [3849.8411, 1.635], [3849.8712, 1.425], [3849.8851, -4.05], [3850.1177, -0.095], [3850.1385, 0.9], [3850.1605, 0.7], [3850.1825, -1.16], [3850.2045, 3.01], [3850.2265, -1.12], [3850.2496, 2.89], [3850.2716, 0.03], [3850.2936, 3.49], [3850.3168, 3.99], [3850.3388, 4.75], [3850.3607, 7.315], [3850.3827, 6.49], [3850.4047, 9.415], [3850.4279, 11.935], [3850.4499, 12.41], [3850.4719, 14.025], [3850.4939, 18.09], [3850.5158, 16.485], [3850.539, 16.525], [3850.561, 15.28], [3850.583, 17.345], [3850.605, 17.66], [3850.6269, 16.54], [3850.6501, 18.795], [3850.6721, 17.43], [3850.6941, 18.845], [3850.7161, 15.62], [3850.7381, 18.48], [3850.7612, 19.84], [3850.7832, 19.84], [3850.8052, 20.19], [3850.8272, 18.36], [3850.8492, 16.4], [3850.8723, 19.82], [3850.8943, 19.46], [3850.9163, 20.78], [3850.9394, 19.66], [3850.9614, 21.87], [3850.9834, 20.62], [3851.0054, 22.0], [3851.0274, 21.04], [3851.0506, 22.28], [3851.0725, 25.89], [3851.0945, 23.94], [3851.1165, 24.58], [3851.1385, 24.96], [3851.1617, 23.67], [3851.1837, 25.0], [3851.2056, 24.895], [3851.2276, 25.54], [3851.2496, 21.235], [3851.2728, 20.105], [3851.2948, 24.29], [3851.3168, 23.105], [3851.3387, 23.0], [3851.3607, 21.555], [3851.3839, 23.72], [3851.4059, 23.46], [3851.4279, 23.92], [3851.4499, 23.57], [3851.4718, 21.035], [3851.495, 23.38], [3851.517, 23.5], [3851.539, 22.425], [3851.5621, 23.5], [3851.5841, 22.08], [3851.6061, 22.29], [3851.6281, 24.05], [3851.6501, 20.635], [3851.6732, 21.92], [3851.6952, 21.24], [3851.7172, 22.05], [3851.7392, 22.29], [3851.7612, 23.4], [3851.7843, 20.62], [3851.8063, 21.3], [3851.8283, 23.53], [3851.8503, 23.25], [3851.8723, 22.535], [3851.8954, 23.115], [3851.9174, 22.06], [3851.9394, 22.025], [3851.9614, 20.97], [3851.9834, 22.85], [3852.0066, 21.165], [3852.0286, 22.24], [3852.0505, 21.895], [3852.0737, 23.07], [3852.0957, 22.07], [3852.1177, 23.34], [3852.1397, 21.13], [3852.1617, 23.21], [3852.1848, 21.225], [3852.2068, 21.97], [3852.2288, 20.435], [3852.2508, 21.54], [3852.2728, 21.45], [3852.2959, 23.34], [3852.3179, 20.14], [3852.3399, 20.11], [3852.3619, 21.62], [3852.3839, 24.465], [3852.407, 20.685], [3852.429, 19.73], [3852.451, 20.335], [3852.473, 22.88], [3852.495, 20.23], [3852.5181, 19.96], [3852.5401, 21.2], [3852.5621, 21.97], [3852.5841, 19.88], [3852.6061, 18.54], [3852.6292, 20.11], [3852.6512, 20.35], [3852.6732, 20.67], [3852.6964, 19.395], [3852.7184, 24.22], [3852.7403, 23.17], [3852.7623, 21.51], [3852.7843, 21.09], [3852.8075, 19.945], [3852.8295, 26.91], [3852.8515, 20.75], [3852.8734, 20.92], [3852.8954, 21.21], [3852.9186, 26.205], [3852.9406, 19.88], [3852.9626, 21.905], [3852.9846, 21.23], [3853.0065, 26.715], [3853.0297, 19.76], [3853.0517, 17.74], [3853.0737, 21.18], [3853.0957, 26.97], [3853.1177, 22.38], [3853.1408, 21.735], [3853.1628, 19.71], [3853.1848, 24.54], [3853.2068, 22.35], [3853.2288, 20.27], [3853.2519, 18.745], [3853.2739, 22.65], [3853.2959, 21.555], [3853.319, 19.415], [3853.341, 21.07], [3853.363, 25.35], [3853.385, 20.64], [3853.407, 18.67], [3853.4302, 21.215], [3853.4521, 25.31], [3853.4741, 20.42], [3853.4961, 16.62], [3853.5181, 20.345], [3853.5413, 22.52], [3853.5632, 19.73], [3853.5852, 20.0], [3853.6072, 18.72], [3853.6292, 21.36], [3853.6524, 17.645], [3853.6744, 19.84], [3853.6963, 18.32], [3853.7183, 20.19], [3853.7403, 20.805], [3853.7635, 16.125], [3853.7855, 18.93], [3853.8075, 23.56], [3853.8306, 20.49], [3853.8526, 19.92], [3853.8746, 20.495], [3853.8966, 22.69], [3853.9186, 19.095], [3853.9417, 17.785], [3853.9637, 19.68], [3853.9857, 23.125], [3854.0077, 20.25], [3854.0297, 17.995], [3854.0528, 19.04], [3854.0748, 25.52], [3854.0968, 20.005], [3854.1188, 18.72], [3854.1408, 20.11], [3854.1639, 23.285], [3854.1859, 18.42], [3854.2079, 15.79], [3854.2299, 21.56], [3854.2519, 22.78], [3854.275, 17.555], [3854.297, 18.8], [3854.319, 20.675], [3854.341, 22.83], [3854.363, 19.12], [3854.3861, 19.43], [3854.4081, 18.72], [3854.4301, 22.21], [3854.4533, 16.735], [3854.4753, 16.04], [3854.4973, 22.2], [3854.5192, 22.19], [3854.5412, 18.215], [3854.5644, 17.2], [3854.5864, 20.86], [3854.6084, 19.545], [3854.6304, 18.13], [3854.6523, 19.195], [3854.6755, 21.05], [3854.6975, 22.76], [3854.7195, 17.665], [3854.7415, 20.05], [3854.7635, 21.34], [3854.7866, 18.835], [3854.8086, 18.22], [3854.8306, 19.355], [3854.8526, 19.55], [3854.8746, 21.02], [3854.8977, 16.8], [3854.9197, 18.97], [3854.9417, 19.415], [3854.9637, 20.04], [3854.9857, 20.23], [3855.0088, 18.965], [3855.0308, 21.34], [3855.0528, 22.665], [3855.0758, 18.39], [3855.0979, 16.95], [3855.1199, 23.745], [3855.1419, 19.84], [3855.1639, 15.45], [3855.1871, 16.26], [3855.2091, 20.44], [3855.231, 20.085], [3855.253, 17.17], [3855.275, 17.915], [3855.2983, 18.18], [3855.3202, 21.75], [3855.3422, 20.9], [3855.3641, 15.54], [3855.3861, 19.97], [3855.4093, 24.12], [3855.4313, 21.61], [3855.4533, 20.405], [3855.4753, 23.31], [3855.4981, 19.22], [3855.5197, 27.62], [3855.5424, 20.03], [3855.5653, 24.08], [3855.5875, 24.52]]
reproduce:
  command: "python3 findings/code/five-dwarf-novae-tess-outbursts/verify.py"
  files:
    - path: findings/code/five-dwarf-novae-tess-outbursts/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/five-dwarf-novae-tess-outbursts/README.md
      label: "Data, method, limits and credits in more detail, star by star"
    - path: findings/code/five-dwarf-novae-tess-outbursts/stars.csv
      label: "The five stars: positions, names, quiet brightness, Gaia classes"
    - path: findings/code/five-dwarf-novae-tess-outbursts/outbursts.csv
      label: "All 39 known outbursts: date, telescope, magnitude"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_j0856_tess_sector93.csv
      label: "Gaia J0856-7423: the long outburst with superhumps, every 200 seconds"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_j0856_superhump_measurements.csv
      label: "Gaia J0856-7423: three separate measurements of the superhumps"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_tess_light.csv
      label: "ZTF20aavtfxl: TESS light of the star and of four empty places"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_ztf_images.csv
      label: "ZTF20aavtfxl: the star measured in 675 ZTF images"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_outbursts.csv
      label: "ZTF20aavtfxl: length and kind of the nine outbursts"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_tess_sectors.csv
      label: "ZTF20aavtfxl: the 42 TESS sectors and what they show"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_quiet_stretches.csv
      label: "ZTF20aavtfxl: the same period search in 186 quiet stretches"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_tess_humps.csv
      label: "J114358: TESS light every 200 seconds during both long outbursts"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_tess_hourly.csv
      label: "J114358: TESS light hour by hour, May 2019, May 2023 and January 2026"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_hump_times.csv
      label: "J114358: how early or late the humps come, and their size"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_local_periods.csv
      label: "J114358: the period in short stretches"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_controls.csv
      label: "J114358: the same search at 32 empty places"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_gaia_epochs.csv
      label: "J114358: Gaia DR4 brightness, pass by pass"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_extract_tess.py
      label: "J114358: measures the star in public TESS cutouts (needs numpy, scipy, astropy)"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_leftover_signal.py
      label: "J114358: what remains once the humps are removed (needs numpy)"
    - path: findings/code/five-dwarf-novae-tess-outbursts/tess_light_curves.csv
      label: "TESS light curves of eight outbursts of Gaia J0856-7423, AT 2022iwn and ZTF19actnsda"
    - path: findings/code/five-dwarf-novae-tess-outbursts/tess_checked_days.csv
      label: "Days on which TESS would have shown an outburst of these three, by sector"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_dr4_passes.csv
      label: "Gaia DR4 brightness of these three, pass by pass"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_visits.csv
      label: "All times at which Gaia looked at Gaia J0856-7423 and AT 2022iwn"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf19actnsda_ztf_points.csv
      label: "ZTF measurements of ZTF19actnsda"
    - path: findings/code/five-dwarf-novae-tess-outbursts/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/five-dwarf-novae-tess-outbursts/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 6 to 110 (MAST TESScut); Gaia DR4 epoch photometry, on-board detections, astrometry and classifier (ESA Gaia archive); ZTF light curves and public images (IRSA) and alerts (ALeRCE); SkyMapper DR4; NOIRLab Source Catalog DR2; Legacy Surveys DR9; Pan-STARRS1 (brightness scale of 21 ZTF images); eRASS1; Gaia DR3 dust estimates of neighbouring stars"
credit:
  observed_by: "NASA TESS; ESA Gaia; Zwicky Transient Facility; SkyMapper; ATLAS; Legacy Surveys; SRG/eROSITA; Swift"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data; Gaia magnitudes: Gaia DPAC"
  found_by: "Gaia J0856-7423: listed as variable by Mowlavi et al. 2021 and in Gaia DR4, without a class. ZTF20aavtfxl: seen by ATLAS on 2017-07-21 and reported as AT 2017fpa, without a class; public ZTF alerts since April 2020. J114358: X-ray source of Swift, cataclysmic variable candidate in Wang and Takata 2025 and by Gaia DR4's classifier. AT 2022iwn: reported by ATLAS on 2022-04-28, without a class. ZTF19actnsda: public ZTF alerts since 2019; class cataclysmic variable from Gaia DR4's automatic classifier. Outburst histories and superhumps: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; Gaia; ZTF; SkyMapper; Legacy Surveys"
  release: "TESS sectors 6 to 110; Gaia DR4; ZTF public light curves to 2025 and public images to February 2026; SkyMapper DR4; Legacy Surveys DR9"
  usage_rules: "Public data; credit NASA/MIT/TESS and MAST, ESA/Gaia/DPAC, ZTF and IRSA, the ALeRCE broker, SkyMapper, the DESI Legacy Imaging Surveys, Pan-STARRS1 and eROSITA (see README)"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR4", "Gaia DR3", "VSX", "VizieR", "Open CV Catalog", "Ritter & Kolb", "Downes et al.", "GCVS", "more than 20 lists of cataclysmic variables", "ALeRCE", "eRASS1", "Swift 2SXPS", "Latest Supernovae lists with TNS names, 2000 to 2024", "vsnet-alert", "MAST", "arXiv", "NASA ADS", "Zenodo", "Skydex", "web search"]
  result: "Gaia J0856-7423 is in a list of large-amplitude Gaia variables (Mowlavi et al. 2021, A&A 648, A44) and flagged variable in Gaia DR4, without a class. ZTF20aavtfxl was reported once, by ATLAS on 21 July 2017 at magnitude 18.3 (AT 2017fpa), type unknown, and has public ZTF alerts since 2020; ALeRCE's main classifiers lean towards a supernova, two newer ones put 'CV/Nova' first (90% and 20%). J114358 is an X-ray source (Swift 2SXPS, eRASS1), a cataclysmic variable candidate without a period in Wang and Takata 2025 (A&A 698, A321), and CV in Gaia DR4 (0.9998). AT 2022iwn was reported once, by ATLAS on 28 April 2022 at magnitude 18.8, type unknown; Gaia DR4 flags it as variable without a class and lists it as a quasar candidate (0.89). ZTF19actnsda is CV in Gaia DR4 (0.99995), without a clear class at ALeRCE. We found no earlier report of repeated outbursts, superhumps or a period for any of the five. Apart from the lists named above, none is in VSX (VizieR copy; for ZTF20aavtfxl also the live page), Ritter & Kolb, Downes et al., the further lists of variable stars checked for each star, or Skydex, and arXiv and Zenodo give nothing under any of their names. The catalogue of TESS periods of 2,544 cataclysmic variables (arXiv:2603.03539) uses only two-minute targets, and none of the five was one. NASA ADS full text (23 December 2026): no earlier report of this result under any of their names; AT 2017fpa stands only in ATLAS's own alert report. Not reached: SIMBAD (no mirror answered; its name service does not know ZTF20aavtfxl), ASAS-SN photometry, the live Transient Name Server, the vsnet archive beyond subject lines, and the full table of arXiv:2603.03539. Full log: findings/code/five-dwarf-novae-tess-outbursts/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Five faint stars flare up again and again: dwarf novae, white dwarfs that take gas from a close companion. In three of them the light also pulses during long outbursts.

## Introduction

The gas gathers in a disc that lights up now and then. In SU UMa stars some outbursts last longer; the disc turns lopsided, and a hump of light returns slightly slower than the orbit: superhumps.

All five were known: Gaia J0856−7423 as a variable star (Mowlavi et al. 2021, A&A 648, A44), ZTF20aavtfxl as an unexplained flash (ATLAS, 2017: AT 2017fpa) and in ZTF alerts since 2020, J114358 (2SXPS J114358.8−690700) as an X-ray source and cataclysmic variable candidate (Wang and Takata 2025, A&A 698, A321), AT 2022iwn as another unexplained flash (ATLAS, 2022), and ZTF19actnsda as a cataclysmic variable from Gaia DR4's automatic classifier. We found no earlier report of repeated outbursts or superhumps for any of them.

## Methods

The stars turned up in a search of TESS images for new sources. We checked Gaia DR4 (2014 to 2020), ZTF and SkyMapper and searched the TESS outbursts for periods, with quiet stretches, neighbouring places and shuffled data as controls.

## Results

**TESS and, independently, Gaia or ZTF saw every star erupt.** ZTF caught the same outburst as TESS in ZTF19actnsda and the same three in ZTF20aavtfxl; in the others Gaia caught different ones. This entry's coordinates belong to the first row; rows two to five hold the other stars.

| Star (RA, Dec in °) | Quiet, brightest | Outbursts in TESS | Outbursts elsewhere | Superhumps (TESS alone) |
|---|---|---|---|---|
| Gaia J0856−7423 (134.2067, −74.3867) | g 22.0, G 16.7 | 2019 Apr 2, 2023 Apr 8 and 2023 Jun 6, 2 to 3 days each; **2025 Jun 23, 5 days or more** | Gaia 2014 Aug 25, 2015 Apr 7, 2015 Nov 22, 2017 May 4, 2018 Nov 19, 2019 Jul 3 | 2.132 ± 0.005 h |
| ZTF20aavtfxl (262.4939, +69.6646) | g 23.4, g 17.3 | **2020 Apr 22, 16 days**; 2022 Feb 18, 3.5 days; **2024 Apr 19, 15 days** | ZTF: the same three; 2018 Nov 21, 14 days or more; 2021 Mar 24, 4 days at most; 2021 Apr 2, 11 to 13 days; 2023 Mar 17; 2025 Jan 18, under 4 days; ATLAS 2017 Jul 21, length unknown | 89.0 ± 0.2 min (2020), 89.5 ± 0.3 min (2024) |
| J114358 (175.9947, −69.1170) | G 19.7, T 15.0 | 2019 May 11, 3 days; **2023 May 16, 14.5 days**; **2026 Jan 5 (already fading) to 15 or later** | Gaia 2014 Nov 27, 2015 Aug 18 | 92.6 min on average (0.0643 days) |
| AT 2022iwn (252.3861, −89.1203) | g 22.3, G 17.3 | 2020 Jul 5 (end of a long one, 5 days or more); 2023 Jun 4, 2 days | Gaia 2015 May 5, 2015 Dec 13, 2016 Dec 6, 2018 Apr 10, 2018 Nov 21, 2019 Apr 22 with SkyMapper 2019 Apr 18 (counted as one); ATLAS 2022 Apr 28 | none found, but ordinary ones would have escaped us |
| ZTF19actnsda (88.3459, −25.1661) | g 21.0, g 16.3 | 2020 Dec 6, 5 days; 2026 Oct 19, 3 days | ZTF 2020 Dec 10 (the same), 2019 Nov 18, 2022 Dec 23, 2024 Mar 19; Gaia 2017 Jan 10 | none found |

**Superhumps (outbursts in bold) come from TESS alone.**

- **Gaia J0856−7423:** a wave appeared two days after the rise began and grew to 0.26 magnitudes from top to bottom.
- **ZTF20aavtfxl:** the humps swing by about 6% either way; in both years they roughly double within two days.
- **J114358:** the humps swing by 11 to 13% either way near the top. Their period drifts: in 2023 it was 0.0648 days at first, 0.0640 two days later, 0.0645 within a week and 0.0640 at the end; 2026 repeats the last three steps. Superhumps usually drift like this (Kato et al. 2009, PASJ 61, S395); an orbit keeps time.

## Discussion

**Class.** Superhumps make ZTF20aavtfxl and J114358 SU UMa stars, and Gaia J0856−7423 probably one. We found no spectra; AT 2022iwn and ZTF19actnsda could still be AM CVn stars, whose gas is helium. Gaia DR4 lists AT 2022iwn as a quasar candidate, but quasars do not erupt like this.

**Orbits are estimates.** The usual link with superhumps (Gänsicke et al. 2009, MNRAS 397, 2170) gives about 2.05 hours, 87 minutes and 90.5 minutes, in table order.

**J114358 looks faint for its class.** At about 1,800 light-years (Gaia parallax), it reached absolute magnitude 6.3 in 2023, or 5.9 allowing for dust; about 4.6 is usual (Patterson 2011, MNRAS 411, 2695). A steeply tilted disc could explain this.

**ZTF20aavtfxl is far away:** 10,000 to 12,000 light-years if its peaks are as bright as usual (within 20%), and some 6,000 above our galaxy's disc.

**X-rays.** 1eRASS J055323.3−250957 (Merloni et al. 2024, A&A 682, A34) lies 3.8 arcsec from ZTF19actnsda; the chance of a random match so close is about 1 in 1,000.

One spectrum per star would settle the class: hydrogen lines, or helium alone.
