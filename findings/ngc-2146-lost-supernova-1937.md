---
id: ngc-2146-lost-supernova-1937
name: The star explosion of 1937 that nobody noticed
short_description: A probable supernova sat unseen on Harvard glass photographs for almost 90 years
claim: Harvard plates from two telescopes show a star of magnitude 12.35 in NGC 2146 in January 1937 that no list we checked records. It is a probable supernova with no spectrum.
claim_type: new discovery
kind: supernova
uat:
- Supernovae
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
coords:
  ra_deg: 94.64958
  dec_deg: 78.34464
summary_rows:
- label: peak
  value: magnitude 12.35
  dim: 17 January 1937
- label: seen on
  value: seven nights, two telescopes
  dim: third camera supports it
- label: gone by
  value: 28 February 1937
- label: repeat outbursts
  value: none on 914 plates
- label: spectrum
  value: none
  dim: so the type is unknown
images:
  cutouts:
  - src: findings/assets/ngc-2146-lost-supernova-1937/sn_rh07486.webp
    label: '5 Jan 1937: nothing'
  - src: findings/assets/ngc-2146-lost-supernova-1937/sn_rh07493.webp
    label: 14 Jan 1937
  - src: findings/assets/ngc-2146-lost-supernova-1937/sn_rh07496.webp
    label: 17 Jan 1937
  - src: findings/assets/ngc-2146-lost-supernova-1937/sn_rh07514.webp
    label: 31 Jan 1937
  - src: findings/assets/ngc-2146-lost-supernova-1937/sn_rh07521.webp
    label: 4 Feb 1937
  - src: findings/assets/ngc-2146-lost-supernova-1937/sn_rh07527.webp
    label: '11 Feb 1937: fading'
  - src: findings/assets/ngc-2146-lost-supernova-1937/sn_rl01244.webp
    label: '11 Mar 1937: gone'
  cutout_label: NGC 2146 on Harvard plates (DASCH), negative images
  crosshair: true
  fov_arcsec: 318
identifiers:
- NGC 2146
reproduce:
  files:
  - path: findings/code/ngc-2146-lost-supernova-1937/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/ngc-2146-lost-supernova-1937/lightcurve.csv
    label: Lightcurve
credit:
  observed_by: Harvard College Observatory
  measured_by: DASCH measurements; own image checks
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: Harvard plates (DASCH)
  release: DASCH DR7
  usage_rules: Digitised by DASCH. Credit the Harvard College Observatory.
known_check:
  date: '2026-12-31'
  sources:
  - Skydex
  - Zenodo
  - arXiv
  - SIMBAD (mirror, data to 2026-10-14)
  - TNS
  result: No earlier report found, apart from the work credited in the text.
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/ngc-2146-lost-supernova-1937/lightcurve.csv", "x": "day_of_1937", "y": ["magnitude", "plate_limit"], "err": "error"}
    mode: "scatter"
    x_label: "Day of 1937"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "Seen"
        style: points
        points:
          [[14.07, 12.79, 0.3], [17.06, 12.35, 0.3], [24.07, 12.53, 0.3], [28.24, 12.81, 0.5], [31.02, 12.34, 0.3], [35.19, 12.57, 0.3], [42.12, 13.18, 0.3], [42.19, 13.35, 0.3]]
      - label: "Not seen, faintest star the plate could show"
        style: points
        points:
          [[5.08, 15.2], [6.16, 14.7], [59.05, 14], [66.14, 14.4], [70.1, 14.9]]
---

## Plain-language summary
Old glass photographs show a bright new star in the galaxy NGC 2146 in January 1937, and it faded within weeks. Nobody seems to have reported it, so it is probably a supernova that went unnoticed for almost 90 years.

## Introduction
Few galaxies were watched regularly before modern searches, so old plates may still hold unreported supernovae. The DASCH project has digitised the Harvard collection.

## Methods
I looked for uncatalogued stars inside nearby galaxies that repeat on at least two plates within 250 days and are absent from equally deep plates outside that time, with rules fixed beforehand. The search recovered five known supernovae (1895B, 1937C, 1940B, 1981B and 1985P), and four false candidates were rejected by eye. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
The star is absent on 5 January 1937, reaches magnitude 12.35 +/- 0.3 on 17 January, and is gone by 28 February. It lies 6 arcsec west and 45 arcsec south of the nucleus. Plates from two telescopes show it clearly on seven nights, near magnitude 12.3 to 12.6 until 4 February. A third camera shows extra light at the place on four plates and on none of 23 control plates. The 914 plates deeper than magnitude 14 show no repeat.

## Discussion
There is no spectrum, so the type is unknown, and a nova in the outskirts of our own galaxy is very unlikely but not excluded. The reading of 28 January sits at the plate limit. All three cameras stood at one observatory. I worked from scans only. Inspection of the original plates at Harvard would test it.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
