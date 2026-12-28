---
id: grb-230309a-tess-optical
name: A candidate optical counterpart to GRB 230309A in TESS images
short_description: A point of light in the gamma-ray burst’s sky region faded over the next few hours.
claim: TESS recorded a fading optical transient within the IPN localization of the long gamma-ray burst GRB 230309A. Its timing, position and persistence support a candidate association that lacks independent optical confirmation.
claim_type: new discovery
kind: gamma-ray-burst-optical-counterpart-candidate
uat:
- Gamma-ray bursts
- Photometry
moving: false
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-27'
viewer: data-plot
coords:
  ra_deg: 88.72365236
  dec_deg: -62.54789931
  epoch_mjd: 60012.52335228431
identifiers:
- GRB 230309A
- GRB230309_T45138
summary_rows:
- label: First TESS exposure
  value: T ≈ 15.55
  dim: Excess light averaged over the retained samples in a 200-second frame
- label: Optical position
  value: 05h 54m 53.68s   −62° 32′ 52.4″
  dim: ICRS, with a 4″ working search radius in a crowded field
- label: Repeat search
  value: 19 sectors at 200 s cadence
  dim: No comparable rise and fading at this position in 225,345 other overlapping windows
images:
  cutout: findings/assets/grb-230309a-tess-optical/trigger.webp
  cutouts:
  - src: findings/assets/grb-230309a-tess-optical/trigger.webp
    label: TESS burst frame · −21 to +179 s
  - src: findings/assets/grb-230309a-tess-optical/next.webp
    label: TESS next frame · +3 to 6 min
  - src: findings/assets/grb-230309a-tess-optical/third.webp
    label: TESS · +6 to 10 min
  - src: findings/assets/grb-230309a-tess-optical/ten-minutes.webp
    label: TESS · +10 to 16 min
  - src: findings/assets/grb-230309a-tess-optical/twenty-minutes.webp
    label: TESS · +16 to 33 min
  - src: findings/assets/grb-230309a-tess-optical/before.webp
    label: TESS · preceding 7 min
  cutout_label: TESS, 9 Mar 2023. Orange shows excess light and blue shows deficits against a fixed, earlier grz field from Legacy Surveys / D. Lang (Perimeter Institute). The final frame precedes the burst.
  fov_arcsec: 302
  crosshair: true
  figure: findings/assets/grb-230309a-tess-optical/light-curve.webp
  figure_caption: TESS differences and count rates. The fit excludes the burst frame. Bars show time spans and scatter from shifted exposures.
credit:
  observed_by: NASA’s TESS mission and the Interplanetary Network. Static sky from Legacy Surveys / D. Lang (Perimeter Institute).
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe measured the TESS images. Waratkar et al., Kozyrev et al. and Ridnaia et al. reported the burst, triangulation and Konus-Wind timing.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: TESS, IPN, Gaia DR3, Legacy Surveys DR10 and DELVE-MC DR3
  release: Public TESS sector 62, camera 4, CCD 2 plus 43 comparison sectors. Public IPN probability map.
  usage_rules: Derived measurements and numerical cutouts. Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0. Attribution and processing notes accompany the images.
known_check:
  date: '2026-12-27'
  sources:
  - GCN
  - Skydex
  - arXiv
  - OpenAlex
  - Zenodo
  - ExoFOP
  - NED
  - VizieR
  - AAVSO VSX
  - Gaia
  - MAST
  - IRSA
  - Legacy Surveys
  - NOIRLab
  result: The burst is known from GCN 33464, 33484 and 33511. We found no earlier optical association in the sources checked. The checks were incomplete, including SIMBAD and TNS, and do not establish priority. See literature.csv and the README.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/grb-230309a-tess-optical/replay.py
  data_inputs: Offline with NumPy, SciPy, pandas and Astropy. The README explains optional public archive downloads, comparison-field tests and figure regeneration.
  files:
  - path: findings/code/grb-230309a-tess-optical/README.md
    label: README.md
  - path: findings/code/grb-230309a-tess-optical/replay.py
    label: replay.py
  - path: findings/code/grb-230309a-tess-optical/alternatives.py
    label: alternatives.py
  - path: findings/code/grb-230309a-tess-optical/archive.py
    label: archive.py
  - path: findings/code/grb-230309a-tess-optical/field.py
    label: field.py
  - path: findings/code/grb-230309a-tess-optical/lightcurve.py
    label: lightcurve.py
  - path: findings/code/grb-230309a-tess-optical/photometry.py
    label: photometry.py
  - path: findings/code/grb-230309a-tess-optical/recurrence.py
    label: recurrence.py
  - path: findings/code/grb-230309a-tess-optical/render.py
    label: render.py
  - path: findings/code/grb-230309a-tess-optical/screen.py
    label: screen.py
  - path: findings/code/grb-230309a-tess-optical/visits.py
    label: visits.py
  - path: findings/code/grb-230309a-tess-optical/230309A_visit61.json
    label: 230309A_visit61.json
  - path: findings/code/grb-230309a-tess-optical/230309A_visit63.json
    label: 230309A_visit63.json
  - path: findings/code/grb-230309a-tess-optical/centroids.csv
    label: centroids.csv
  - path: findings/code/grb-230309a-tess-optical/controls.csv
    label: controls.csv
  - path: findings/code/grb-230309a-tess-optical/covariance.csv
    label: covariance.csv
  - path: findings/code/grb-230309a-tess-optical/delve-photometry.csv
    label: delve-photometry.csv
  - path: findings/code/grb-230309a-tess-optical/delve.csv
    label: delve.csv
  - path: findings/code/grb-230309a-tess-optical/detector-wcs.txt
    label: detector-wcs.txt
  - path: findings/code/grb-230309a-tess-optical/examples.csv
    label: examples.csv
  - path: findings/code/grb-230309a-tess-optical/extra-field-peaks.csv
    label: extra-field-peaks.csv
  - path: findings/code/grb-230309a-tess-optical/extra-field-tests.csv
    label: extra-field-tests.csv
  - path: findings/code/grb-230309a-tess-optical/extremes.csv
    label: extremes.csv
  - path: findings/code/grb-230309a-tess-optical/failed-repeats.csv
    label: failed-repeats.csv
  - path: findings/code/grb-230309a-tess-optical/ffi.csv
    label: ffi.csv
  - path: findings/code/grb-230309a-tess-optical/field-stacks.csv
    label: field-stacks.csv
  - path: findings/code/grb-230309a-tess-optical/fixed-positions.csv
    label: fixed-positions.csv
  - path: findings/code/grb-230309a-tess-optical/frames.csv
    label: frames.csv
  - path: findings/code/grb-230309a-tess-optical/gaia.csv
    label: gaia.csv
  - path: findings/code/grb-230309a-tess-optical/gaussian-tie.csv
    label: gaussian-tie.csv
  - path: findings/code/grb-230309a-tess-optical/geometry.csv
    label: geometry.csv
  - path: findings/code/grb-230309a-tess-optical/injections.csv
    label: injections.csv
  - path: findings/code/grb-230309a-tess-optical/ipn.csv
    label: ipn.csv
  - path: findings/code/grb-230309a-tess-optical/legacy-credit.txt
    label: legacy-credit.txt
  - path: findings/code/grb-230309a-tess-optical/legacy.csv
    label: legacy.csv
  - path: findings/code/grb-230309a-tess-optical/literature.csv
    label: literature.csv
  - path: findings/code/grb-230309a-tess-optical/model-tests.csv
    label: model-tests.csv
  - path: findings/code/grb-230309a-tess-optical/motion-pixels.csv
    label: motion-pixels.csv
  - path: findings/code/grb-230309a-tess-optical/motion.csv
    label: motion.csv
  - path: findings/code/grb-230309a-tess-optical/notices.csv
    label: notices.csv
  - path: findings/code/grb-230309a-tess-optical/observation.json
    label: observation.json
  - path: findings/code/grb-230309a-tess-optical/operators.csv
    label: operators.csv
  - path: findings/code/grb-230309a-tess-optical/other-catalogs.csv
    label: other-catalogs.csv
  - path: findings/code/grb-230309a-tess-optical/peaks.csv
    label: peaks.csv
  - path: findings/code/grb-230309a-tess-optical/predictions.csv
    label: predictions.csv
  - path: findings/code/grb-230309a-tess-optical/prf-1536-1069.csv
    label: prf-1536-1069.csv
  - path: findings/code/grb-230309a-tess-optical/prf-1536-557.csv
    label: prf-1536-557.csv
  - path: findings/code/grb-230309a-tess-optical/prf-2048-1069.csv
    label: prf-2048-1069.csv
  - path: findings/code/grb-230309a-tess-optical/prf-2048-557.csv
    label: prf-2048-557.csv
  - path: findings/code/grb-230309a-tess-optical/rates.csv
    label: rates.csv
  - path: findings/code/grb-230309a-tess-optical/recurrence.csv
    label: recurrence.csv
  - path: findings/code/grb-230309a-tess-optical/regions.csv
    label: regions.csv
  - path: findings/code/grb-230309a-tess-optical/search.csv
    label: search.csv
  - path: findings/code/grb-230309a-tess-optical/sector-1.csv
    label: sector-1.csv
  - path: findings/code/grb-230309a-tess-optical/sector-2.csv
    label: sector-2.csv
  - path: findings/code/grb-230309a-tess-optical/sector-3.csv
    label: sector-3.csv
  - path: findings/code/grb-230309a-tess-optical/sha256.txt
    label: sha256.txt
  - path: findings/code/grb-230309a-tess-optical/short-samples.csv
    label: short-samples.csv
  - path: findings/code/grb-230309a-tess-optical/sources.csv
    label: sources.csv
  - path: findings/code/grb-230309a-tess-optical/spatial.csv
    label: spatial.csv
  - path: findings/code/grb-230309a-tess-optical/stack-pixels.csv
    label: stack-pixels.csv
  - path: findings/code/grb-230309a-tess-optical/star-pixels.csv
    label: star-pixels.csv
  - path: findings/code/grb-230309a-tess-optical/stars.csv
    label: stars.csv
  - path: findings/code/grb-230309a-tess-optical/tiles.csv
    label: tiles.csv
  - path: findings/code/grb-230309a-tess-optical/time-positions.csv
    label: time-positions.csv
  - path: findings/code/grb-230309a-tess-optical/training.csv
    label: training.csv
  - path: findings/code/grb-230309a-tess-optical/visits.csv
    label: visits.csv
  - path: findings/assets/grb-230309a-tess-optical/localization.webp
    label: localization.webp
  - path: findings/assets/grb-230309a-tess-optical/legacy-field.webp
    label: legacy-field.webp
viewer_data:
  # graph drawn from findings/code/grb-230309a-tess-optical/sector-3.csv
  plot:
    mode: "timeseries"
    x_label: "Time since the gamma-ray burst (hours)"
    y_label: "Brightness change (electrons/s)"
    series:
    - label: "TESS"
      color: "#1d4ed8"
      style: "points"
      points: [[-2.2003061, -1.24492], [-2.1447505, -2.82286], [-2.089195, -4.00574], [-2.0336395, 0.753767], [-1.9780839, -2.62806], [-1.9225284, -3.61068], [-1.8669729, -1.28735], [-1.8114173, 0.822881], [-1.7558618, -1.47928], [-1.7003063, -2.23829], [-1.6447508, -2.34111], [-1.5891952, 0.102221], [-1.5336397, 0.481897], [-1.4780842, -0.214209], [-1.4225286, -2.01383], [-1.3669731, -2.55679], [-1.3114176, -0.685477], [-1.255862, -2.64002], [-1.2003065, -0.864553], [-1.144751, -3.36914], [-1.0891954, -3.1468], [-1.0336399, -2.30869], [-0.97808439, -0.4742], [-0.92252886, -3.42238], [-0.86697333, -0.326078], [-0.81141779, -6.01903], [-0.75586226, -3.02096], [-0.70030673, -1.02787], [-0.6447512, 0.479175], [-0.58919567, -1.39088], [-0.53364014, -1.50642], [-0.47808461, -0.758196], [-0.42252908, -0.291473], [-0.36697355, -0.805554], [-0.31141802, -1.05163], [-0.25586249, -3.78129], [-0.20030696, -4.50993], [-0.14475143, -4.72083], [-0.089195901, -1.05941], [-0.033640371, -2.9939], [0.021915159, 92.2411], [0.07747069, 52.6785], [0.13302622, 31.6514], [0.18858175, 22.1864], [0.24413728, 15.8828], [0.29969281, 18.4738], [0.35524834, 12.1732], [0.41080387, 11.3779], [0.4663594, 10.6103], [0.52191493, 7.12499], [0.57747046, 11.0975], [0.63302599, 6.91809], [0.68858152, 5.88171], [0.74413705, 7.42846], [0.79969258, 9.28139], [0.85524811, 6.43763], [0.91080364, 6.87124], [0.96635918, 9.80232], [1.0219147, 9.13894], [1.0774702, 7.14884], [1.1330258, 5.96175], [1.1885813, 8.59717], [1.2441368, 6.81022], [1.2996924, 3.94848], [1.3552479, 3.4767], [1.4108034, 3.43422], [1.4663589, 6.39141], [1.5219145, 6.81095], [1.57747, 3.34801], [1.6330255, 5.37666], [1.6885811, 12.9299], [1.7441366, 4.01073], [1.7996921, 3.79648], [1.8552477, 5.70154], [1.9108032, 3.08289], [1.9663587, 2.21795], [2.0219143, 3.73315], [2.0774698, 8.67623], [2.1330253, 1.89676], [2.1885808, 7.71779], [2.2441364, 5.4948], [2.2996919, 4.52855], [2.3552474, 1.88685], [2.410803, 1.24152], [2.4663585, 6.73243], [2.521914, 2.18018], [2.5774696, 0.588136], [2.6330251, 2.56618], [2.6885806, 3.59754], [2.7441361, 4.65927], [2.7996917, 6.56039], [2.8552472, 3.23253], [2.9108027, 5.87273], [2.9663583, 6.332], [3.0219138, 5.76092], [3.0774693, 7.43968], [3.1330249, 0.0330855], [3.1885804, 1.597], [3.2441359, 4.43185], [3.2996914, -0.658051], [3.355247, 2.89948], [3.4108025, 2.09028], [3.466358, 6.29005], [3.5219136, 1.5774], [3.5774691, 1.05993], [3.6330246, 1.60688], [3.6885802, 1.65698], [3.7441357, 4.42189], [3.7996912, 1.42332], [3.8552468, 4.5418], [3.9108023, 2.17974], [3.9663578, 3.82314], [4.0219133, 4.52757], [4.0774689, 3.05834], [4.1330244, 2.16602], [4.1885799, 3.06238], [4.2441355, 2.78612], [4.299691, 0.997444], [4.3552465, 1.55256], [4.4108021, 1.22455], [4.4663576, 3.80513], [4.5219131, 1.72565], [4.5774686, 6.0085], [4.6330242, 0.496562], [4.6885797, -0.0807415], [4.7441352, 5.37961], [4.7996908, 2.87609], [4.8552463, 1.71156], [4.9108018, 2.66015], [4.9663574, -1.73755], [5.0219129, 1.20018], [5.0774684, 5.53515], [5.1330239, 2.22577], [5.1885795, 3.0166], [5.244135, 3.24267], [5.2996905, -2.1817], [5.3552461, -0.204307], [5.4108016, 0.651542], [5.4663571, 3.04648], [5.5219127, 7.05395], [5.5774682, -2.02146]]
---

## Plain-language summary

A space telescope watching a crowded star field caught a point of light as several spacecraft recorded a gamma-ray burst. The light faded in the following hours, making it a candidate for the optical glow of the explosion.

## Introduction

AstroSat recorded a bright, long burst on 9 March 2023 ([GCN 33464](https://gcn.nasa.gov/circulars/33464)). The Interplanetary Network (IPN) narrowed its origin to a strip nearly three degrees long ([GCN 33484](https://gcn.nasa.gov/circulars/33484)), leaving many stars inside the search area.

## Methods

We searched 6,652 usable pixel positions in that strip in full-frame images from the Transiting Exoplanet Survey Satellite (TESS). We fitted the telescope’s response to a point source, checked the position against 13 Gaia stars and measured later images with separate reference exposures. To test for false matches, we shifted the burst time across the field and checked the same sky position in 44 observing sectors.

## Results

The optical position lies inside the IPN 90% probability region, at right ascension 88.72365° and declination −62.54790° (ICRS). The excess fell from 95.3 ± 2.8 to 54.5 ± 2.7 electrons per second in consecutive 200-second frames and remained visible in stacks covering 0.55–2.55 and 2.55–10.05 hours. A test requiring both an initial rise and sustained emission scored 29.14 here versus a maximum of 18.94 in 79,303,888 overlapping position and time comparisons.

## Discussion

The comparisons share pixels and exposures, so they give no formal probability of association. Two faint sources lie within a working 4″ search radius, a stellar flare remains possible, and all optical detections come from one instrument in one band. The first frame spans the entire [Konus-Wind burst](https://gcn.nasa.gov/circulars/33511) and almost two more minutes, so separate, faster images around 12:32 UTC would be the best test of whether any light arrived during the gamma rays.
