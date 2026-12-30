---
id: nsv-19992-second-binary
name: "A second binary in NSV 19992?"
short_description: "A faint star’s 19-day orbit points to a second pair of stars in NSV 19992."
claim: "A third star in NSV 19992 appears to orbit an unseen companion every 19.07 days. The two pairs appear to orbit each other about every seven years."
claim_type: new discovery
kind: multiple-star
uat: ["Multiple stars", "Spectroscopic binary stars", "Planetary nebulae"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 150
  survey: dss2
coords:
  ra_deg: 208.930129
  dec_deg: -59.377726
identifiers: ["NSV 19992", "PN SuWt 2", "TIC 208692532", "Gaia DR4 5870592987893097984", "TYC 8676-1161-1"]
summary_rows:
  - label: "Known eclipsing pair"
    value: "4.91 days"
  - label: "Third star's orbit"
    value: "19.074 ± 0.005 days"
    dim: "Formal joint-fit uncertainty"
  - label: "Proposed outer orbit"
    value: "6.94 ± 0.07 years"
    dim: "Conditional on light contribution"
  - label: "Stars seen in the spectra"
    value: "Three"
    dim: "Fourth body inferred"
viewer_data:
  plot:
    made_from: {"file": "findings/code/nsv-19992-second-binary/phase.csv", "x": "phase", "y": ["corrected"], "line": ["curve"]}
    mode: "scatter"
    x_label: "Orbital phase from periastron"
    y_label: "Third star velocity (km/s)"
    series:
      - label: "Third star velocity (km/s)"
        style: points
        points:
          [[0.0089, -19.45], [0.0458, -6.53], [0.0648, -3.27], [0.08, -3.76], [0.1139, -2.09], [0.2139, -18.96], [0.2305, -12.85], [0.3204, -20.36],
           [0.3469, -22.83], [0.3758, -25.4], [0.3909, -26.23], [0.4201, -30.01], [0.4814, -33.31], [0.5446, -38.38], [0.6314, -43.93], [0.6498, -44.96],
           [0.7351, -48.84], [0.7666, -52.34], [0.7905, -54.35], [0.8279, -55.84], [0.8546, -55.76], [0.8947, -54.94], [0.9095, -53.27], [0.9162, -52.06],
           [0.9186, -53.3], [0.959, -42.17]]
      - label: "Orbit fit (km/s)"
        style: line
        points:
          [[0.0089, -19.43], [0.0458, -6.66], [0.0648, -3.59], [0.08, -2.53], [0.1139, -2.96], [0.2139, -11.45], [0.2305, -13.02], [0.3204, -21.04],
           [0.3469, -23.22], [0.3758, -25.53], [0.4201, -28.93], [0.4814, -33.4], [0.5446, -37.84], [0.6314, -43.75], [0.6498, -44.98], [0.7351, -50.53],
           [0.7666, -52.44], [0.7905, -53.75], [0.8279, -55.37], [0.8546, -55.95], [0.8947, -54.95], [0.9095, -53.59], [0.9162, -52.73], [0.9186, -52.38],
           [0.959, -42.09]]
reproduce:
  command: "python3 findings/code/nsv-19992-second-binary/check.py"
  files:
    - path: findings/code/nsv-19992-second-binary/phase.csv
      label: The numbers in the chart
    - path: findings/code/nsv-19992-second-binary/check.py
      label: "Period search, mass geometry and ultraviolet comparison"
    - path: findings/code/nsv-19992-second-binary/extract.py
      label: "Optional extraction of 538–574 nm velocities from ESO products"
    - path: findings/code/nsv-19992-second-binary/inputs.csv
      label: "ESO product IDs, published velocities and frame shifts"
    - path: findings/code/nsv-19992-second-binary/velocities.csv
      label: "Third-star velocities and pilot predictions in km/s"
    - path: findings/code/nsv-19992-second-binary/drifts.csv
      label: "Outer orbit fits excluding velocities"
    - path: findings/code/nsv-19992-second-binary/timing.csv
      label: "TESS timing checks in seconds"
  data_inputs: "ESO UVES 593.D-0037(A/B), HARPS HD 146233, Gaia DR4 5870592987893097984, ASAS-SN, TESS sectors 11, 65, 100–102 and IUE SWP39086 and SWP41915."
credit:
  observed_by: "ESO observing teams, Gaia, ASAS-SN, TESS and IUE teams"
  measured_by: "Naelis with OpenAI Codex, using published A-star velocities from Jones and Boffin"
  found_by: "Naelis with OpenAI Codex"
data:
  survey: "ESO UVES and HARPS, Gaia, ASAS-SN, TESS, IUE"
  release: "ESO public spectra, Gaia DR4, ASAS-SN Sky Patrol, TESS QLP and full-frame images, MAST IUE"
  usage_rules: "Public archival observations. Derived measurements only. Original teams and programmes credited above."
known_check:
  date: "2026-12-30"
  sources: ["https://simbad.u-strasbg.fr/simbad/sim-basic?Ident=PN+SuWt+2", "https://arxiv.org/abs/1009.1919", "https://arxiv.org/abs/1611.01819", "https://doi.org/10.1093/mnras/stt1116", "https://skydex.org/gaia-dr4-ztf-pn-binary-central-stars"]
  result: "The eclipsing pair, an earlier third-body hypothesis and a poorly constrained Gaia orbit are public. I found no report of this 19-day spectrum or two bound pairs. Priority remains open."
reported_to: "not yet"
---

## Plain-language summary

NSV 19992 is a pair of bright stars seen near the centre of SuWt 2, also called the Wedding Ring Nebula. In their combined light I found traces of a third star moving back and forth every 19 days. That motion suggests it has a companion of its own.

## Introduction

The two bright stars eclipse each other every 4.91 days. Neither is hot enough to explain why the surrounding gas glows. Could a much hotter star be hidden in their glare?

[Exter and colleagues](https://arxiv.org/abs/1009.1919) suspected an unseen companion was pulling on the bright pair. [Jones and Boffin](https://arxiv.org/abs/1611.01819) followed the pair for a year and found little change in its average velocity. I went back to the same observations with a different question. Could I pick out another star’s light directly?

## Methods

Each star leaves a pattern of dark lines in its spectrum. As the star moves towards us or away from us, the whole pattern shifts. I used 26 [Very Large Telescope spectra](https://archive.eso.org/scienceportal/home?pos=208.9301,-59.37773&r=0.006) from 2014–15 to separate out the two bright stars’ patterns.

A much fainter set of lines remained. I tracked its motion, then repeated the measurement in a different part of the spectrum. This time I took the strongest match at each date without using the first result to tell me where to look.

## Results

The faint star’s motion repeated every **19.07 days**. The simplest explanation is that it orbits a fourth body. Together they would form the second binary. The second measurement agreed with the first orbit’s prediction to within 3 km/s in 25 of 26 observations. The largest miss, 8.2 km/s, came when the bright stars’ lines overlapped.

**What connects the two pairs?** Once I accounted for the motion within each pair, I could see a slower change. The bright pair was accelerating away from us while the faint pair was accelerating towards us. That’s what we’d expect if they were pulling on each other.

I used Gaia’s measurements of the system’s position and the changing arrival times of the bright pair’s eclipses to predict those accelerations. I left the telescope’s velocity measurements out of that calculation so I could compare them afterwards.

| Pair | Predicted change in velocity per day | Measured change per day |
|---|---:|---:|
| Bright pair | +6.82 m/s | +6.14 ± 1.08 m/s |
| Faint pair | −19.62 m/s | −18.41 ± 1.38 m/s |

The agreement supports an orbit of **about seven years** for the two pairs around each other. The exact period depends partly on how much light comes from the faint pair.

## Discussion

Could the unseen companion be the source of the ring’s glow?

[Danehkar and colleagues](https://doi.org/10.1093/mnras/stt1116) calculated that a hot stellar remnant with about 60% of the Sun’s mass could power the nebula. A remnant of that mass fits the 19-day orbit at some viewing angles. An ordinary faint star would fit too.

Two clues complicate the picture. The [1990 ultraviolet spectrum](https://archive.stsci.edu/pub/vospectra/iue2/swp39086mxlo_vo.fits) is fainter than I’d expect from simple estimates for the proposed hot remnant, and the [1991 observation](https://archive.stsci.edu/pub/vospectra/iue2/swp41915mxlo_vo.fits) is too noisy to settle the question. The stars also differ in speed from the [surrounding gas](https://arxiv.org/abs/0909.0448) by about 11 km/s along our line of sight. They may simply appear near the centre of the ring from Earth.

The clearest next test is to watch in far-ultraviolet light over a full 19-day orbit. I’d look for a hot star whose lines shift in the opposite direction to the third star’s. That would identify the companion. Its ultraviolet brightness would tell us whether it could keep the ring glowing.
