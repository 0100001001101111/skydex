---
parent: nsv-19992-second-binary
id: aat-1996-velocity-test
title: "The faint star in NSV 19992 turns up in spectra taken 18 years earlier"
kind: follow-up
author: "Ning Ye (@Atlearia)"
date: "2026-12-30"
summary: "Two spectra from 1996 put the faint component at +28.0 km/s relative to the eclipsing pair. A fit to later data predicted +29.3 km/s. The sky peaks at +11.2 km/s. This supports a shared orbit, though one night cannot establish binding."
coords:
  ra_deg: 208.930095
  dec_deg: -59.377734
evidence:
  - label: "Anglo-Australian Telescope"
    value: "7 June 1996 · two 30-minute spectra"
  - label: "Faint star relative to bright pair"
    value: "+28.01 km/s"
  - label: "Shared orbit prediction"
    value: "+29.28 km/s"
  - label: "Sky background"
    value: "+11.21 km/s"
  - label: "UVES period from 26 visits"
    value: "19.0735 ± 0.0051 days"
reproduce:
  command: "python3 findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/audit.py"
  files:
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/profiles.csv
      label: "Starlight, background and six control scans"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/audit.py
      label: "Offline velocity search and checks"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/blocks.csv
      label: "Paired wavelength blocks for resampling"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/forecast.py
      label: "Regenerate both predictions without the 1996 measurements"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/training.csv
      label: "22 VLT velocities and 21 AAT velocities from later years"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/constraints.json
      label: "Conditional orbital constraints, covariance and test times"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/predictions.csv
      label: "Saved predictions and sensitivity checks"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/pixels.py
      label: "Optional 1996 replay from the original detector frames"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/aat_manifest.csv
      label: "AAO and PHOENIX input identifiers and hashes"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/calibration.json
      label: "Detector shape, geometry and bright-star ephemeris"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/orbit_check.py
      label: "Velocity period search and local orbit fit"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/velocities.csv
      label: "All 26 UVES epochs and quality flags"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/holdout.csv
      label: "17 reserved visits, including both missed peaks"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/recover.py
      label: "Optional independent UVES red extraction"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/uv_manifest.csv
      label: "ESO product identifiers, starting velocities and hashes"
    - path: findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/README.md
      label: "Reproduction guide, controls and archive credits"
  data_inputs: "AAT UCLES 19960607100060 and 19960607100061, quartz frames 64–66, PHOENIX models and ESO UVES 593.D-0037(A/B). See README for the May 2000, Gaia, ASAS-SN and TESS constraints."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/nsv-19992-second-binary/code/aat-1996-velocity-test/profiles.csv", "x": "km_s", "line": ["star", "sky"]}
    mode: "scatter"
    x_label: "Velocity relative to the bright pair (km/s)"
    y_label: "Template match score"
    highlight_x: [21.0, 37.0]
    series:
      - label: "Starlight"
        style: line
        points:
          [[-150, -0.165], [-148.5, -0.302], [-147, -0.556], [-145.5, -0.911], [-142.5, -1.736], [-141, -2.089], [-139.5, -2.342], [-138, -2.479],
           [-136.5, -2.51], [-135, -2.458], [-133.5, -2.338], [-132, -2.15], [-130.5, -1.89], [-129, -1.564], [-126, -0.835], [-124.5, -0.509],
           [-123, -0.249], [-121.5, -0.071], [-120, 0.026], [-118.5, 0.065], [-117, 0.091], [-115.5, 0.156], [-114, 0.304], [-112.5, 0.544],
           [-109.5, 1.147], [-108, 1.379], [-106.5, 1.489], [-105, 1.456], [-103.5, 1.295], [-102, 1.044], [-99, 0.454], [-97.5, 0.189],
           [-96, -0.014], [-94.5, -0.131], [-93, -0.149], [-91.5, -0.07], [-90, 0.099], [-88.5, 0.345], [-87, 0.658], [-85.5, 1.017],
           [-84, 1.394], [-82.5, 1.75], [-81, 2.04], [-79.5, 2.211], [-78, 2.228], [-76.5, 2.087], [-75, 1.828], [-73.5, 1.52],
           [-72, 1.235], [-70.5, 1.024], [-69, 0.904], [-67.5, 0.851], [-66, 0.814], [-64.5, 0.734], [-63, 0.574], [-61.5, 0.328],
           [-60, 0.015], [-57, -0.677], [-55.5, -0.986], [-54, -1.226], [-52.5, -1.378], [-51, -1.436], [-49.5, -1.417], [-46.5, -1.283],
           [-45, -1.246], [-43.5, -1.269], [-42, -1.358], [-40.5, -1.497], [-39, -1.654], [-37.5, -1.79], [-36, -1.863], [-34.5, -1.83],
           [-33, -1.656], [-31.5, -1.337], [-30, -0.907], [-28.5, -0.436], [-27, -0.004], [-25.5, 0.322], [-24, 0.511], [-22.5, 0.562],
           [-21, 0.492], [-19.5, 0.332], [-18, 0.11], [-15, -0.394], [-12, -0.883], [-10.5, -1.141], [-9, -1.425], [-6, -2.037],
           [-4.5, -2.31], [-3, -2.516], [-1.5, -2.635], [0, -2.66], [1.5, -2.597], [3, -2.458], [4.5, -2.253], [6, -1.99],
           [7.5, -1.673], [9, -1.299], [10.5, -0.856], [12, -0.332], [13.5, 0.286], [15, 1.002], [16.5, 1.808], [18, 2.685],
           [19.5, 3.598], [21, 4.495], [22.5, 5.31], [24, 5.975], [25.5, 6.442], [27, 6.691], [28.5, 6.726], [30, 6.561],
           [31.5, 6.219], [33, 5.73], [34.5, 5.128], [36, 4.454], [37.5, 3.739], [42, 1.521], [43.5, 0.827], [45, 0.218],
           [46.5, -0.263], [48, -0.587], [49.5, -0.739], [51, -0.727], [52.5, -0.571], [54, -0.301], [55.5, 0.058], [57, 0.481],
           [60, 1.402], [61.5, 1.804], [63, 2.087], [64.5, 2.196], [66, 2.104], [67.5, 1.813], [69, 1.354], [70.5, 0.784],
           [72, 0.184], [73.5, -0.343], [75, -0.692], [76.5, -0.778], [78, -0.579], [79.5, -0.215], [81, 0.074], [82.5, 0.126],
           [84, -0.031], [87, -0.561], [88.5, -0.767], [90, -0.878], [91.5, -0.895], [93, -0.852], [94.5, -0.795], [96, -0.772],
           [97.5, -0.811], [99, -0.913], [100.5, -1.065], [103.5, -1.417], [105, -1.572], [106.5, -1.693], [108, -1.778], [111, -1.913],
           [112.5, -2.011], [114, -2.147], [115.5, -2.316], [118.5, -2.689], [120, -2.852], [121.5, -2.972], [123, -3.044], [124.5, -3.074],
           [132, -3.078], [133.5, -3.06], [135, -2.992], [136.5, -2.85], [138, -2.63], [139.5, -2.346], [141, -2.025], [142.5, -1.678],
           [144, -1.309], [145.5, -0.918], [148.5, -0.108], [150, 0.286]]
      - label: "Sky background"
        style: line
        points:
          [[-150, -1.22], [-148.5, -0.88], [-147, -0.5], [-145.5, -0.087], [-141, 1.233], [-139.5, 1.65], [-138, 2.015], [-136.5, 2.298],
           [-135, 2.478], [-133.5, 2.546], [-132, 2.498], [-130.5, 2.345], [-129, 2.111], [-127.5, 1.84], [-126, 1.585], [-124.5, 1.387],
           [-123, 1.259], [-120, 1.098], [-118.5, 0.971], [-117, 0.769], [-115.5, 0.492], [-114, 0.159], [-112.5, -0.193], [-111, -0.523],
           [-109.5, -0.783], [-108, -0.93], [-106.5, -0.941], [-105, -0.832], [-103.5, -0.649], [-102, -0.455], [-100.5, -0.3], [-99, -0.206],
           [-97.5, -0.161], [-96, -0.127], [-94.5, -0.047], [-93, 0.129], [-91.5, 0.414], [-90, 0.767], [-88.5, 1.108], [-87, 1.355],
           [-85.5, 1.438], [-84, 1.291], [-82.5, 0.864], [-81, 0.146], [-79.5, -0.793], [-78, -1.797], [-76.5, -2.67], [-75, -3.261],
           [-73.5, -3.52], [-72, -3.484], [-70.5, -3.237], [-69, -2.866], [-66, -2.023], [-64.5, -1.63], [-63, -1.287], [-61.5, -1.007],
           [-60, -0.797], [-58.5, -0.637], [-54, -0.224], [-52.5, -0.103], [-51, -0.027], [-49.5, -0.009], [-48, -0.04], [-45, -0.14],
           [-42, -0.208], [-40.5, -0.262], [-39, -0.357], [-37.5, -0.501], [-36, -0.69], [-34.5, -0.916], [-30, -1.671], [-28.5, -1.885],
           [-27, -2.053], [-25.5, -2.174], [-24, -2.257], [-22.5, -2.316], [-21, -2.355], [-19.5, -2.365], [-18, -2.33], [-16.5, -2.236],
           [-15, -2.087], [-13.5, -1.897], [-12, -1.683], [-10.5, -1.457], [-9, -1.209], [-7.5, -0.917], [-6, -0.554], [-4.5, -0.094],
           [-3, 0.482], [-1.5, 1.187], [0, 2.018], [1.5, 2.95], [4.5, 4.934], [6, 5.864], [7.5, 6.655], [9, 7.233],
           [10.5, 7.534], [12, 7.525], [13.5, 7.207], [15, 6.612], [16.5, 5.801], [18, 4.845], [21, 2.799], [22.5, 1.846],
           [24, 0.999], [25.5, 0.266], [27, -0.361], [28.5, -0.89], [30, -1.318], [31.5, -1.634], [33, -1.829], [34.5, -1.902],
           [36, -1.862], [37.5, -1.727], [39, -1.52], [40.5, -1.269], [43.5, -0.744], [45, -0.513], [46.5, -0.322], [48, -0.186],
           [49.5, -0.123], [51, -0.147], [52.5, -0.254], [54, -0.433], [55.5, -0.674], [57, -0.967], [58.5, -1.296], [60, -1.639],
           [61.5, -1.964], [63, -2.244], [64.5, -2.453], [66, -2.572], [67.5, -2.581], [69, -2.463], [70.5, -2.208], [72, -1.83],
           [73.5, -1.37], [75, -0.88], [76.5, -0.428], [78, -0.096], [79.5, 0.033], [81, -0.048], [82.5, -0.227], [84, -0.387],
           [85.5, -0.482], [88.5, -0.57], [90, -0.636], [91.5, -0.733], [93, -0.842], [94.5, -0.934], [96, -0.981], [97.5, -0.971],
           [99, -0.9], [100.5, -0.773], [103.5, -0.444], [105, -0.321], [106.5, -0.27], [108, -0.287], [109.5, -0.327], [111, -0.32],
           [112.5, -0.199], [114, 0.074], [115.5, 0.507], [117, 1.073], [120, 2.364], [121.5, 2.909], [123, 3.263], [124.5, 3.379],
           [126, 3.26], [127.5, 2.954], [129, 2.534], [130.5, 2.072], [132, 1.629], [133.5, 1.246], [135, 0.931], [136.5, 0.674],
           [138, 0.451], [139.5, 0.246], [141, 0.06], [142.5, -0.098], [144, -0.216], [145.5, -0.294], [150, -0.421]]
---

## A prediction made backwards

Where was the faint star moving in 1996? Two spectra at the [Anglo-Australian Telescope](https://archives.datacentral.org.au/) let me test the proposed link between the two pairs in [NSV 19992](https://skydex.org/nsv-19992-second-binary), 18 years before the first VLT observations used here.

I independently recovered the **19.07-day** signal in the same 26 [UVES visits](https://arxiv.org/abs/1611.01819). In an early test, nine visits and an assumed slow drift predicted the other 17. The strongest red peak fell within 4 km/s on 15 dates. On the other two, it landed near a bright star's lines.

I then used 22 cleaner VLT measurements, 21 spectra from May 2000 and constraints from eclipse times, astrometry and bright-star velocities. Before opening the June 1996 frames, I saved two predictions for the faint star's speed relative to the bright pair. Positive means moving away from us faster than the pair.

| Test | Relative velocity |
|---|---:|
| Predicted if both pairs share an orbit | +29.28 km/s |
| Predicted if the faint pair has a constant systemic velocity | −12.76 km/s |
| Measured in starlight | **+28.01 km/s** |
| Measured in sky background | +11.21 km/s |

## Could it be scattered sunlight?

The chart scans the full velocity range. Higher scores indicate a better match to the absorption lines. The shaded band marks the approximate shared-orbit prediction range. The sky and outer edges of the slit peak close to the expected sunlight velocity of +11.31 km/s. Thirty of 32 wavelength blocks favor the stellar peak. Removing each quarter of the wavelength range in turn moves it between +27.2 and +29.6 km/s.

## What one night can tell us

The two exposures count as **one night**. The bright stars set the relative wavelength scale because no matching comparison lamp was available. Resampling wavelengths gives a conditional 95% interval of +25.3 to +31.4 km/s. Calibration offsets are outside that interval's error budget. The individual measurements differ by about 5 km/s. A simpler extraction gives +24.6 km/s.

The result favors the shared-orbit forecast over the specified constant-velocity alternative. An independently accelerating pair remains possible. The 1995 absolute velocities are in tension with a simple orbit, and a 2001 test failed a background check. I cannot identify the unseen companion or establish a physical link to the Wedding Ring Nebula.

Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. The observation teams, data sources and reproduction instructions are listed in the attached README.
