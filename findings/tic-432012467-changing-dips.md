---
id: "tic-432012467-changing-dips"
name: "TIC 432012467: a disintegrating planet candidate"
short_description: "A planet candidate whose dips change depth and sometimes vanish, as if the planet is turning to dust"
claim: "The 10.43-hour dips of known planet candidate TIC 432012467.01 (Montalto 2022) change depth. In TESS sector 34 they range from undetected to about 1% and vary 2.7 times more than noise. We propose it as a disintegrating planet candidate; a hidden, fast-spinning red dwarf is not ruled out."
claim_type: "follow-up"
kind: "exoplanet candidate"
uat: ["Exoplanets", "Transits", "Transit photometry"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-27"
viewer: data-plot
images: {"figure": "findings/assets/tic-432012467-changing-dips/figure.png", "figure_caption": "Top: depth of each dip in sector 34. Bottom: the average dip in each of four TESS sectors."}
viewer_data:
  # graph drawn from findings/code/tic-432012467-changing-dips/dips.csv
  plot:
    mode: "timeseries"
    x_label: "Time (days, BJD − 2459000)"
    y_label: "Dip depth (%)"
    y_ref: 0
    series:
    - label: "TESS sector 34"
      color: "#1d4ed8"
      style: "points"
      points: [[229.4677, 0.3069, 0.0973], [229.9023, 0.0543, 0.0973], [230.3369, 0.3268, 0.0973], [230.7716, 0.5605, 0.0973], [231.2062, 0.212, 0.0973], [231.6408, 0.2348, 0.0973], [232.0754, 0.5926, 0.0973], [232.51, 0.1952, 0.0973], [232.9446, 0.1406, 0.0973], [233.3793, 0.0401, 0.0973], [233.8139, 0.8151, 0.0973], [234.2485, 0.3312, 0.0973], [234.6831, 0.668, 0.0973], [235.1177, 0.1819, 0.0973], [235.5523, 0.1848, 0.0973], [235.987, 0.2791, 0.0973], [236.4216, 0.0582, 0.0973], [236.8562, -0.0596, 0.0973], [237.2908, 0.1684, 0.0973], [237.7254, 0.1267, 0.0973], [238.1601, 0.2356, 0.0973], [238.5947, 0.1961, 0.0973], [239.0293, 0.4611, 0.0973], [239.4639, 0.2906, 0.0973], [239.8985, 0.2531, 0.0973], [240.3331, 0.0563, 0.0973], [240.7678, 0.4593, 0.0973], [242.9409, 0.0793, 0.0973], [243.3755, 0.1019, 0.0973], [243.8101, 0.0237, 0.0973], [244.2447, -0.1732, 0.0973], [244.6793, -0.1144, 0.0973], [245.1139, 0.0612, 0.0973], [245.5486, -0.0253, 0.0973], [245.9832, -0.014, 0.0973], [246.4178, -0.2145, 0.0973], [246.8524, 0.1789, 0.0973], [247.287, 0.6877, 0.0973], [247.7217, 0.2575, 0.0973], [248.1563, 0.217, 0.0973], [248.5909, 0.6221, 0.0973], [249.0255, 0.0995, 0.0973], [249.4601, 0.5625, 0.0973], [249.8947, 0.1193, 0.0973], [250.3294, 0.5435, 0.0973], [250.764, 0.2816, 0.0973], [251.1986, 0.3053, 0.0973], [251.6332, 0.1874, 0.0973], [252.0678, 0.4016, 0.0973], [252.5025, 0.7911, 0.0973], [252.9371, 0.4591, 0.0973], [253.3717, 0.6827, 0.0973], [253.8063, 0.9873, 0.0973]]
coords: {"ra_deg": 129.36487, "dec_deg": 4.976457}
identifiers: ["TIC 432012467", "CTOI-432012467.01", "Gaia DR3 594482164495322496", "2MASS J08372763+0458357"]
summary_rows: [{"label": "period", "value": "10.43 h (0.434618 d)"}, {"label": "single dips, 2021", "value": "undetected to about 1%"}, {"label": "average depth", "value": "0.27% (2021); 0.05 to 0.11% (2019, 2023, 2025)"}, {"label": "star", "value": "K dwarf, 114 pc, TESS mag 12.2"}]
reproduce: {"command": "python3 findings/code/tic-432012467-changing-dips/measure_dips.py", "files": [{"path": "findings/code/tic-432012467-changing-dips/measure_dips.py", "label": "Measures every dip from the public TESS pictures"}, {"path": "findings/code/tic-432012467-changing-dips/dips.csv", "label": "Depth of each dip"}, {"path": "findings/code/tic-432012467-changing-dips/folded_light.csv", "label": "Light against time from mid-dip"}], "repo": null, "data_inputs": "TESS sectors 7, 34, 61 and 88 (TESScut, MAST)"}
credit: {"observed_by": "NASA TESS", "measured_by": "Analysis and draft largely by Claude (Anthropic AI), directed by Naelis; not checked by a professional astronomer", "found_by": "Candidate and period: M. Montalto (ExoFOP, October 2022; arXiv 2210.14559). The changing depth: Naelis"}
data: {"survey": "TESS", "release": "public archive data", "usage_rules": "public"}
known_check: {"date": "2026-12-27", "sources": ["ExoFOP", "NASA Exoplanet Archive", "TESS pipeline signals", "arXiv", "VizieR", "VSX", "DataCite/Zenodo", "ALeRCE", "GitHub", "Planet Hunters Talk", "Skydex"], "result": "A known candidate. We found no earlier report of changing depth or of a disintegrating planet here. SIMBAD and OpenAlex did not answer, so a mention inside a paper could have been missed. ALeRCE lists a few ZTF alerts here; all score low for being real and none falls in a dip."}
reported_to: "not yet"
---

## Plain-language summary
Every 10.4 hours, something blocks a little of this orange star's light: about 1% on one pass, nothing we can detect on another. A solid planet would block the same amount every time. A crumbling one wouldn't, because the cloud of dust around it keeps changing. Only four crumbling (disintegrating) planets are known around ordinary stars ([arXiv 2612.17747](https://arxiv.org/abs/2612.17747)), and TIC 432012467 could be a fifth.

## Introduction
M. Montalto listed this star as a planet candidate in 2022, from one TESS sector and with a single fixed depth. Changing dips are how disintegrating planets such as Kepler-1520 b and K2-22 b were recognised, so we searched about 243,500 TESS stars for them. This was the only good candidate left at the end.

## Methods
We measured the dips one by one in the raw images from four TESS sectors. For comparison, we made the same measurement at 18 other points in the orbit, where any variation is just noise. A second analysis with separate code found the same pattern.

## Results
In January 2021 (sector 34), the dips varied 2.7 times more than noise. The deepest reached about 1%. A week earlier, seven in a row were missing, with good data at every one. Averaged together, those seven measure −0.07 ± 0.04%, so any dips hiding there were shallower than about 0.07% on average (2σ), a quarter of the sector's usual depth.

| TESS sector | Average depth | Dip-to-dip variation | Noise per dip |
|---|---|---|---|
| 7 (2019) | 0.11 ± 0.02% | 0.112% | 0.093% |
| **34 (2021)** | **0.27 ± 0.04%** | **0.262%** | **0.097%** |
| 61 (2023) | 0.10 ± 0.02% | 0.131% | 0.087% |
| 88 (2025) | 0.05 ± 0.01% | 0.089% | 0.093% |

The errors on average depth include the dip-to-dip variation. Even so, a single fixed depth does not fit the four sectors.

- **Shape:** the dips last about 0.8 hours and look symmetrical within the errors. In sector 34, the light lost in the hour or so after a dip, compared with before it, is −0.01 ± 0.01%.
- **Odd and even dips:** they match overall, differing by 0.02 ± 0.02%. Sectors 34 and 61 each differ by about 2σ, in opposite directions.
- **Position:** in sector 34 the missing light comes from the star itself, to about 1 arcsecond.

We chose the star from sectors 7 and 34. The dips then appeared on schedule in sector 61, and more weakly in sector 88.

## Discussion
The strong variation is in one sector, so this is still a candidate. We found no sign of a dust tail, but a very short or very long, faint one could be missed. The main alternative is a faint, fast-spinning red dwarf hidden beside the star, with dust or gas trapped around it. We found no X-rays, extra ultraviolet light or obvious flares, but a faint one could escape all three. Gaia DR4 velocities rule out a second star circling this one every 10.4 or 20.9 hours, and a white dwarf with rubble should be far brighter in ultraviolet than GALEX saw.

The best test is to watch several dips in two colours, because fine dust blocks more blue light than red. A spectrum or sharp imaging would check for the red dwarf. The star is well placed from January to April.
