---
id: kana-heart
name: "Kana’s Heart"
short_description: |-
  To impress my love,
  I searched ten years of starlight
  and found her a heart.
claim: "A candidate heart-shaped dust feature in Sh 2-142 shows two dark lobes separated by a brighter notch in seven INT Hα exposures and two independent CFHT r-band stacks. Its connection to a nearby pillar remains unresolved."
claim_type: measurement
status: candidate
kind: optical nebulosity
uat: ["Interstellar dust", "H II regions"]
moving: false
discoverer: "Tomi Blanchard (@Tomiblanchard)"
discovered_date: "2026-12-30"
coords:
  ra_deg: 341.847288
  dec_deg: 57.946906
identifiers: []
viewer: data-plot
images:
  cutout: findings/assets/kana-heart/cover.webp
  cutout_label: "CFHT MegaCam · r band · MP9601 · north up, east left"
  fov_arcsec: 20
  scale_label: "2 arcsec"
  crosshair: false
summary_rows:
  - label: "Field"
    value: "Wizard Nebula, Cepheus"
  - label: "INT Hα"
    value: "7 exposures on 5 nights, 2003–2013"
  - label: "Independent view"
    value: "CFHT MegaPipe, 2005–2011 and 2018"
  - label: "Position"
    value: "22h 47m 23.35s  +57° 56′ 48.9″"
viewer_data:
  plot:
    made_from: {"file": "findings/code/kana-heart/profile.csv", "x": "west_arcsec", "y": ["signal"]}
    mode: "scatter"
    x_label: "Offset along the lobes (arcsec)"
    y_label: "Median signal (image units)"
    series:
      - label: "CFHT r band"
        style: points
        points:
          [[-5, 15.25], [-4.5, 14.4], [-4, 15.27], [-3.5, 12.74], [-3, 7.11], [-2.5, 1.98], [-2, -4.62], [-1.5, -1.78],
           [-1, 4.52], [-0.5, 15.45], [0, 13.99], [0.5, 11.6], [1, -4.25], [1.5, -4.39], [2, -7.72], [2.5, -8.58],
           [3, 2.66], [3.5, 8.49], [4, 17.38], [4.5, 19.39], [5, 22.04]]
reproduce:
  command: "python3 findings/code/kana-heart/measure.py"
  files:
    - path: findings/code/kana-heart/profile.csv
      label: The numbers in the chart
    - path: findings/code/kana-heart/measure.py
      label: "Recreate the cover and measurements"
    - path: findings/code/kana-heart/sources.csv
      label: "Public source images and astrometric shifts"
    - path: findings/code/kana-heart/measurements.csv
      label: "Native pixel measurements"
    - path: findings/code/kana-heart/registration.csv
      label: "Field star registration and controls"
    - path: findings/code/kana-heart/README.md
      label: "Methods, credits and prior identification checks"
  data_inputs: "CADC MegaPipe.362.296.R.MP9601, MP9602 and seven IGAPS Hα frames listed in sources.csv"
credit:
  observed_by: "Isaac Newton Telescope Wide Field Camera, IPHAS/IGAPS. Canada–France–Hawaii Telescope MegaCam, processed by MegaPipe at CADC."
  measured_by: "OpenAI Codex performed the archival search and measurements at Tomi Blanchard’s request."
  found_by: "Tomi Blanchard initiated the search and selected the heart for this dedication."
data:
  survey: "IPHAS/IGAPS and CFHT MegaPipe"
  release: "Public IGAPS pipeline images and CADC MegaPipe.362.296.R.MP9601 and MP9602"
  usage_rules: "Derived cutout with survey attribution. Source references and archive links are in the accompanying notes."
known_check:
  date: "2026-12-30"
  sources: ["SIMBAD", "VizieR", "2MASS", "Gaia DR3", "NED", "Skydex", "Sharma et al. (2022)", "Indexed amateur astronomy discussions"]
  result: "Sh 2-142 is known. No prior identification of this particular heart-shaped silhouette was found in the sources checked. Earlier images of the field exist. Its physical independence and historical priority remain open."
reported_to: "not yet"
---

## Plain-language summary

To me, the bright star and the curve of dust beneath it look like someone holding out a heart. My only bid for astronomical priority is a romantic one — I wanted to be the first to point at it and say, “That one’s for Kana.”

## Introduction

I went looking for a heart in the sky to impress my girlfriend. What caught my eye was a tiny silhouette against glowing hydrogen in the Wizard Nebula in Cepheus, also called [Sh 2-142](https://arxiv.org/abs/2203.10243), a region astronomers have studied for decades.

## Methods

A search for dark shapes with two lobes and a taper picked out this feature in an Isaac Newton Telescope exposure from August 2004. We aligned seven exposures using 65–72 nearby stars per frame, with typical positional residuals of 0.15–0.18 arcseconds. We then checked the same position in two independently observed sets of red images from the Canada–France–Hawaii Telescope.

## Results

On all five observing nights from 2003 to 2013, the gap between the lobes was brighter than either lobe in the original pixels. The cover combines observations from 2005 and 2011, and a separate 2018 image shows the same shape. The two dips in the graph mark the dark lobes in the cover image. The two 2013 frames have visible detector noise, so the five earlier exposures carry more weight.

## Discussion

[Zooming out](https://aladin.cds.unistra.fr/AladinLite/?target=341.847288%20%2B57.946906&fov=0.008&survey=CDS%2FP%2FIPHAS%2FDR2%2Fhalpha) reveals a faint strand running toward a larger pillar. The heart could be a dense tip of that pillar or a separate knot seen in projection. I use **Kana’s Heart** as a personal nickname for the silhouette and leave the question of its physical independence open.
