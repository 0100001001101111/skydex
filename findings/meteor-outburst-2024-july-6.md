---
id: meteor-outburst-2024-july-6
name: Eight meteors that point to a comet nobody has seen
batch_count: 8
short_description: They hit within two hours from one direction, on one orbit that matches no known comet (candidate outburst)
claim: Eight Global Meteor Network meteors on 2024 July 6 share one radiant, speed (56.0 km/s) and nearly parabolic orbit that match no listed shower, comet or asteroid. A candidate outburst from an unknown long-period comet.
claim_type: new discovery
kind: meteor-outburst
uat:
- Meteor streams
- Meteor radiants
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
summary_rows:
- label: meteors
  value: 8 in about two hours
  dim: about 12 with looser quality
- label: speed
  value: 56.0 km/s
- label: closest to the Sun
  value: 0.188 au
  dim: tilt 120 degrees
- label: score
  value: '15.3'
  dim: best chance result 7.4 after known showers
- label: nearest known comet
  value: no match
identifiers: []
reproduce:
  files:
  - path: findings/code/meteor-outburst-2024-july-6/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/meteor-outburst-2024-july-6/members.csv
    label: Members
credit:
  observed_by: Global Meteor Network stations in Australia and New Zealand
  measured_by: Global Meteor Network trajectories
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: Global Meteor Network
  release: Public trajectory summaries, December 2018 to December 2026
  usage_rules: CC BY 4.0. Credit the Global Meteor Network.
known_check:
  date: '2026-12-31'
  sources:
  - Skydex
  - Zenodo
  - arXiv
  - SIMBAD (mirror, data to 2026-10-14)
  result: No earlier report found, apart from the work credited in the text.
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/meteor-outburst-2024-july-6/members.csv", "x": "radiant_ra_deg", "y": ["radiant_dec_deg"], "err": "dec_error_deg"}
    mode: "scatter"
    x_label: "Radiant right ascension (degrees)"
    y_label: "Radiant declination (degrees)"
    series:
      - label: "Radiant declination (degrees)"
        style: points
        points:
          [[338.2962, -26.6746, 0.6598], [338.5919, -26.5616, 0.1699], [338.9875, -26.2592, 0.2327], [339.0031, -26.2466, 0.3213], [338.6848, -26.6228, 0.2622], [338.3823, -26.1313, 0.1858], [338.3983, -25.9224, 0.1058], [339.0342, -26.1381, 0.2316]]
---

## Plain-language summary
On one evening in July 2024 eight shooting stars came from the same direction, at the same speed and on the same path around the Sun. They match no known shower, so they are probably dust from a comet that nobody has seen.

## Introduction
A meteor outburst of a few hours can be the first sign of an undiscovered long-period comet.

## Methods
I scanned eight years of public trajectories for tight groups in direction and speed, with quality cuts set beforehand, and removed the showers on the IAU list. The controls were ten copies of the data with scrambled times. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
The eight meteors fell between 18:12 and 20:24 UT at solar longitude 104.82 to 104.91 degrees, from a radiant near RA 338.6, Dec -26.3. The orbit has a perihelion of 0.188 au and an inclination of 120.1 degrees. The group scores 15.3, against 13.9 for the best control before known showers are removed and 7.4 after.

## Discussion
It rests on eight meteors and did not recur in 2025 or 2026. The search procedure was amended four times, once after the list was seen, and the paper lists the changes. The CAMS map shows an unlabelled concentration at the same place, so that team may already know of it. Records of other networks for that evening would test it.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
