---
id: uranus-inner-rings-jwst-moonlet-search
name: "A moonlet search in Uranus’s ζ ring and rings 6, 5 and 4"
short_description: "Webb shows moving ring light and a close match that needs another look"
claim: "In my JWST search, moving rings 6, 5 and 4 at their expected rates gave a mean cross-visit correlation of +0.104. Two peaks near ζ agreed within 24 km under the selected rate, but the October 6 position failed detector screening."
claim_type: null-result
status: candidate
kind: planetary ring moonlet search
uat:
  - Planetary rings
  - Uranian satellites
moving: false
discoverer: "James Mifflin (@JM12344321)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: "findings/assets/uranus-inner-rings-jwst-moonlet-search/oct06.webp"
  cutout_label: "Uranus and its rings · JWST NIRCam F162M · 6 October 2025 · context image"
  crosshair: false
  survey: auto
summary_rows:
  - label: "ζ region"
    value: "18.19 and 23.85 km"
    dim: "position errors between the two selected October peaks"
  - label: "Alternating exposures"
    value: "294 to 530 km"
    dim: "errors when finding the peaks again in separate halves"
  - label: "Rings 6, 5 and 4"
    value: "+0.104 forward, +0.018 stationary, −0.007 reversed"
    dim: "mean correlation between 6 and 7 October 2025"
  - label: "Source shape at 10 nJy"
    value: "32 of 32 unresolved"
    dim: "16 artificial points and 16 compact particle clouds"
viewer_data:
  plot:
    made_from: {"file": "findings/code/uranus-inner-rings-jwst-moonlet-search/alignment.csv", "x": "offset", "line": ["mean"]}
    mode: "scatter"
    x_label: "Extra rotation (degrees)"
    y_label: "Mean correlation"
    series:
      - label: "Rings 6, 5 and 4"
        style: line
        points:
          [[-12, -0.01756], [-11.75, -0.01076], [-11.5, -0.00556], [-11.25, -0.00258], [-11, -0.0017], [-10.75, -0.00215], [-10.5, -0.00279], [-10.25, -0.00252],
           [-10, -0.00065], [-9.75, 0.00297], [-9.5, 0.00808], [-9, 0.02018], [-8.75, 0.02579], [-8.5, 0.03054], [-8.25, 0.03434], [-8, 0.03722],
           [-7.75, 0.0391], [-7.5, 0.03968], [-7.25, 0.03855], [-7, 0.03529], [-6.75, 0.02968], [-6.5, 0.02185], [-6.25, 0.01245], [-6, 0.00268],
           [-5.75, -0.0061], [-5.5, -0.01281], [-5.25, -0.01718], [-5, -0.0197], [-4.5, -0.02311], [-4.25, -0.02574], [-4, -0.02938], [-3.75, -0.03343],
           [-3.5, -0.03673], [-3.25, -0.03796], [-3, -0.03598], [-2.75, -0.03007], [-2.5, -0.01997], [-2.25, -0.00601], [-2, 0.01101], [-1.75, 0.02989],
           [-1.5, 0.04935], [-1.25, 0.06807], [-1, 0.08473], [-0.75, 0.09796], [-0.5, 0.10631], [-0.25, 0.10845], [0, 0.10356], [0.25, 0.09183],
           [0.5, 0.07456], [0.75, 0.05402], [1, 0.03284], [1.25, 0.01322], [1.5, -0.00366], [1.75, -0.01783], [2, -0.03007], [2.25, -0.04106],
           [2.5, -0.05087], [2.75, -0.0589], [3, -0.06421], [3.25, -0.06591], [3.5, -0.06351], [3.75, -0.05728], [4, -0.04836], [4.25, -0.03841],
           [4.5, -0.02921], [4.75, -0.02218], [5, -0.018], [5.25, -0.01661], [5.5, -0.01732], [6, -0.0211], [6.25, -0.02247], [6.5, -0.0228],
           [6.75, -0.02179], [7, -0.01925], [7.25, -0.01507], [7.5, -0.00944], [7.75, -0.00286], [8, 0.00397], [8.25, 0.0103], [8.5, 0.01553],
           [8.75, 0.01926], [9, 0.02127], [9.25, 0.02147], [9.5, 0.01988], [9.75, 0.01679], [10.25, 0.00862], [10.5, 0.00531], [10.75, 0.0033],
           [11.25, 0.00115], [11.5, -0.00123], [11.75, -0.00536], [12, -0.01066]]
reproduce:
  command: "python findings/code/uranus-inner-rings-jwst-moonlet-search/verify.py"
  files:
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/README.md
      label: "Methods, conventions and limits of the tests"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/verify.py
      label: "Replay the results from the measurements with NumPy"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/exposures.csv
      label: "42 NIRCam exposure identifiers and sample times"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/positions.csv
      label: "ζ region · original visit positions and assumed rates"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/times.csv
      label: "October 2025 · sample times for the positional test"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/october.csv
      label: "October 2025 · errors in both directions"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/picks.csv
      label: "Locations from alternating exposures"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/pairs.csv
      label: "992 mismatched pairs and the original pair"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/split_counts.csv
      label: "Split tests with artificial sources and background positions"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/phase.csv
      label: "Longitude shifts across the selected proposals"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/cells.csv
      label: "October 6 · scores around the original grid cell"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/peak.csv
      label: "October 6 · local peak decisions"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/checks.csv
      label: "Which October positions survived detector screening"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/injections.csv
      label: "Recovery of implanted tracks after screening"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/shapes.csv
      label: "Point source and compact material tests"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/four_visit_fit.csv
      label: "Historical four-visit hypothesis tested against the images"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/path.csv
      label: "October 2026 · motion along two trial paths"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/omissions.csv
      label: "October 2026 · leaving out individual exposures"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/path_power.csv
      label: "Recovery of imposed eccentric and circular motion"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/profile.csv
      label: "Rings 6, 5 and 4 · measured brightness profiles by longitude"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/rings_motion.csv
      label: "Predicted, stationary and reversed motion"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/rings_rotations.csv
      label: "Sensitivity to choices of processing and alignment"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/alignment.csv
      label: "Mean correlation against angular offset"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/alpha.csv
      label: "t2_02 · change in predictive likelihood beside α"
    - path: findings/code/uranus-inner-rings-jwst-moonlet-search/stamp.py
      label: "Render the context image from the calibrated Webb file"
  data_inputs: "MAST JWST NIRCam programs 6379, 8975 and 9482. Exposure stems are in exposures.csv. The replay uses the derived measurements."
credit:
  observed_by: "NASA, ESA and CSA James Webb Space Telescope. NIRCam programs 6379 and 9482 led by Maryame El Moutamid and 8975 led by Varun Bajaj."
  measured_by: "James Mifflin (@JM12344321), with computational assistance from OpenAI Codex."
  found_by: "James Mifflin (@JM12344321). Original ζ-region search and sPmi_25 association, motion measurements for rings 6, 5 and 4, and t2_02 analysis beside α."
data:
  survey: "JWST NIRCam"
  release: "Public MAST exposures from 2025 and 2026"
  usage_rules: "Public archival data. Program links, investigator credits and acknowledgement in the methods file."
known_check:
  date: "2026-12-31"
  sources:
    - "https://skydex.org/uranus-hidden-moon-limits-jwst-2025"
    - "https://skydex.org/uranus-ring-waves-jwst-2025"
    - "https://skydex.org/uranus-gamma-ring-arc-jwst-2023-2026"
    - "https://pds-rings.seti.org/uranus/uranus_rings_table.html"
    - "https://arxiv.org/abs/1610.02376"
    - "https://arxiv.org/abs/2305.07190"
  result: "The ζ-region trial at 40,449 km lies inward of the 41,000 km start of the tabulated Skydex moon limits. My 6/5/4 analysis compares brightness across one day. No association with a known moon or the proposed α or β wake sources is established."
reported_to: "not yet"
---

## Plain-language summary

I searched the dust around Uranus for small moons. I could follow a brightness pattern in rings 6, 5 and 4 from one night to the next, but I couldn't establish that the two peaks I found near ζ belonged to one moon.

## Introduction

I measured the motion of the light in rings 6, 5 and 4 on 10 December 2026 and completed my assessment of the ζ pair on 15 December. These are my results from the Constance and Elinor searches. [Li, Mohammad and Salunkhe](https://skydex.org/uranus-hidden-moon-limits-jwst-2025) used two of the same Webb visits in their moon search and [ring wave study](https://skydex.org/uranus-ring-waves-jwst-2025). Their [published limits](https://github.com/dexes-org/skydex/blob/860f20acd6b36eb3103a0dc58cf7150d18e719cc/findings/code/uranus-hidden-moon-limits-jwst-2025/limits.csv) start at 41,000 km, about 551 km outside my ζ trial orbit.

## Methods

I compared NIRCam exposures from February 2025, October 2025 and October 2026. For the 6 and 7 October 2025 visits, I moved each ring's brightness profile at its expected orbital speed and compared the alignment with stationary, reversed and shifted profiles. I also searched for compact moving peaks, repeated the search on alternating exposures and tested artificial sources.

## Results

Near ζ, I found a pair of peaks, **sPmi_25**, separated by 29.26 hours, almost five turns at the selected rate. The first peak predicted the second within 18.19 km and the reverse missed by 23.85 km. Both visits helped select the pair, and the working position scales were much larger, 200 and 125 km.

| Test | Result |
|---|---|
| Find the ζ peaks again in alternating exposures | Misses of 294 to 530 km |
| Screen positive detector events | Light remained at the October 6 position, but it lost its local maximum. October 7 survived. |
| Move rings 6, 5 and 4 at their expected rates | Mean correlation +0.104, versus +0.018 stationary and −0.007 reversed |
| Rotate the profiles together | 4 of 1,439 shifts matched or beat the chosen alignment. Allowing more processing choices and ±2° gave 52 of 1,439. |

## Discussion

I set aside an earlier lead beside α, **t2_02**. Adding a point source helped predict 26 withheld exposures until I let the ring brighten locally. The gain in twice log likelihood fell from +5.13 to −2.97.

For ζ, a circular path fit the original October 2026 sequence better than my proposed four-visit orbit. At 10 nJy the shape test left all 16 artificial points and 16 compact clouds unresolved. I'd look next for two fresh positions where the competing paths separate.
