---
id: 77au-object
name: JW1400A
short_description: "~77 AU TNO candidate"
claim: "A candidate trans-Neptunian object of AB 27.0 at 76.9 au from the Sun (95 per cent range 74.7-79.1 au) in public Roman images of 23-27 December 2026. It shows at 9.2 sigma where predicted in seven visits not used to find it, and matches no known or published object in the sources we checked."
claim_type: new discovery
kind: trans-Neptunian object candidate
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-28"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/77au-object/stack.webp
      label: "Roman, 14 visits stacked along the motion"
      crosshair: [0.5, 0.5]
    - src: findings/assets/77au-object/heldout.webp
      label: "Only the 7 visits not used to find it"
      crosshair: [0.5, 0.5]
    - src: findings/assets/77au-object/v61.webp
      label: "Roman F146, 2026-12-23 18:19 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/77au-object/v62.webp
      label: "Roman F146, 2026-12-24 13:10 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/77au-object/v63.webp
      label: "Roman F146, 2026-12-27 12:16 UTC"
      crosshair: [0.5, 0.5]
  fov_arcsec: 2.0
  scale_label: '0.5" (~28,000 km)'
coords:
  ra_deg: 37.0375
  dec_deg: -4.9095
  epoch_mjd: 61399.5
identifiers: ["JW1400A"]
summary_rows:
  - label: distance from Sun
    value: "76.9 au"
    dim: "95%: 74.7-79.1 au"
  - label: arc
    value: "4.41 d, 13 visits"
  - label: held-out test
    value: "9.2 sigma"
    dim: "best of 4,000 blank tracks: 3.9"
  - label: brightness
    value: "AB 27.0"
viewer_data:
  dots:
    - [37.0375, -4.9095, 76.9]
reproduce:
  command: python3 findings/code/77au-object/fit.py
  files:
    - path: findings/code/77au-object/fit.py
      label: Distance fit and perihelion limits
    - path: findings/code/77au-object/astrometry.csv
      label: 13 visit positions with Roman's location, marking those used for discovery
  repo: null
  data_inputs: "Public Roman WFI program 1400 visit coadds and catalogues from MAST (visit names in astrometry.csv)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, High-Latitude Wide-Area Survey (program 1400)"
  measured_by: "Joshua Wolk (@WoshuaJolk) with Claude (Anthropic)"
  found_by: "Joshua Wolk (@WoshuaJolk) with Claude (Anthropic)"
data:
  survey: Roman WFI program 1400, XMM-LSS field
  release: "MAST public products, pipeline 1.2.0, images of 23-27 December 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-30"
  sources: ["Skydex pages, and data files of 42 posts on this field", "JPL Small-Body Identification", "IMCCE SkyBoT (28 December)"]
  result: "No match. The Minor Planet Center's isolated tracklets were not checked."
reported_to: "not yet"
---

## Plain-language summary
We found a faint speck that drifts slowly across five days of images from NASA's new Roman telescope. Its motion puts it about 77 times farther from the Sun than Earth is, roughly twice as far as Pluto.

## Introduction
Roman visits the XMM-LSS field several times within days, so distant bodies show parallax as the telescope moves. Several teams have published moving objects from these images, beginning with [@lbillings-pixel's batch of 164](https://skydex.org/roman-1400-xmm-lss-tnos); this one is in none of the lists we checked.

## Methods
We linked catalogue detections that have no fixed counterpart, removing Roman's own motion at a grid of trial distances. The search gave 171 tracks, and none when the parallax was reversed. We then measured the images at the predicted place in seven visits the track had not used, and repeated that on 4,000 blank tracks nearby.

## Results
The seven unused visits add up to 9.2 sigma, against 3.9 for the best blank track. A fit to 13 visits, with no bound orbit assumed, gives the values below.

| Quantity | Value |
|---|---|
| Distance from the Sun | 76.9 au (95%: 74.7-79.1) |
| Leaving out any one day | 76.5-77.4 au |
| Smallest perihelion, if bound | 25 au (95%: 22-28) |
| Diameter, if it reflects 4-20% of sunlight | about 55-125 km |

## Discussion
This is a candidate with no orbit: 4.4 days cannot show whether it is moving toward or away from the Sun, and nothing sets it apart from ordinary scattered objects. It is too faint for most single exposures, so positions come from visit coadds, and one further visit fell below our 3.5 sigma limit for a position. A sighting weeks from now, with Roman or a very large telescope, would test it.
