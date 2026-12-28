---
id: gaia-dr4-fourteen-microlensing-candidates
name: 'Fourteen more microlensing candidates in Gaia DR4 light curves'
short_description: Fourteen one-time brightenings in Gaia DR4 that a gravitational lens may explain, none of them proven
batch_count: 14
claim: 'Candidate list. Among 25,843 further stars from Gaia DR4''s list of lens probabilities, fourteen show one isolated brightening of 0.39 to 0.90 mag in Gaia''s G band that a single gravitational lens can fit and that we found in no event list we checked. In two controls with ordinary stars, the same search on G alone passes 0 of 25,762 and 1 of 2,999. It also passes none of 108 published lensing events among these stars; Gaia saw most of those too few times or too low. Other surveys confirm three of the brightenings: 4157915095749762944 at the height Gaia gives (ZTF), 4320766790952424576 at 1.4 times that height (ZTF), and 5864420505757053184 at twice that height in infrared Ks light (VVVX). No lens is proven: a lens alone brightens all colours alike, other shapes fit about as well, and three more of the fourteen are doubtful.'
claim_type: 'candidates: microlensing events (no prior report found as of 2026-12-27)'
kind: microlensing events
uat:
- Gravitational microlensing
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-fourteen-microlensing-candidates/figure.webp
  figure_caption: 'The fourteen light curves, in magnitudes above the quiet level. Line: one lens fitted to Gaia alone. Where the line leaves the panel, the peak fell between Gaia visits and its height is unknown. DECam points of 5977912405191777664 are not drawn, because a neighbour is blended in, nor VVVX points before mid-2014. The DECam level of 5337108026250594688 comes mostly from 2013, outside the panel. The two DECam points of 2018521482509801600 have no quiet level of their own and were placed on the Gaia curve; only their difference is a measurement (0.46 mag, the curve gives 0.34). The high point of 2035137375254582400 in early 2018 is a single pass with a large error. ZTF points are medians of three or more measurements.'
coords:
  ra_deg: 274.197455
  dec_deg: -8.891037
  epoch_mjd: null
identifiers:
- Gaia DR4 4157915095749762944
- Gaia DR4 4320766790952424576
- Gaia DR4 5864420505757053184
summary_rows:
- label: Candidates
  value: 14 of 25,843 stars, three of them doubtful
  dim: quiet G 19.3 to 20.6, peaks from 2015 to 2019
- label: Confirmed as brightenings by a second survey
  value: '3'
  dim: one at Gaia's height; two at 1.4 and 2.0 times it, in other colours
- label: Proven to be lenses
  value: '0'
  dim: bumps of other shapes fit about as well
- label: Ordinary stars that pass the same search
  value: 0 of 25,762
  dim: an earlier control had 1 of 2,999
reproduce:
  command: 'cd findings/code/gaia-dr4-fourteen-microlensing-candidates/ && uv run --with numpy,pandas,scipy,astropy python check_candidates.py && uv run --with numpy,pandas,scipy,astropy python check_season.py && uv run --with numpy,pandas,scipy,astropy python check_repeat.py'
  files:
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/README.md
    label: What each file is, the search, the controls
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/check_candidates.py
    label: Rebuilds the numbers
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/check_season.py
    label: Tests whether the Earth's motion shows
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/check_repeat.py
    label: Looks for a second event in ZTF
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/lensfit.py
    label: The lens curve used by the scripts
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/candidates.csv
    label: Positions and fits, with the withdrawn star
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/results.csv
    label: Results of the script, star by star
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/lightcurves.csv
    label: Gaia DR4 G, BP and RP measurements with scan directions
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/second_survey.csv
    label: ZTF, DECam and VVVX measurements
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/ztf_nights.csv
    label: ZTF nightly means of the six stars with many points
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/season_test.csv
    label: Result of the test of the Earth's motion
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/repeat_test.csv
    label: Result of the search for a second event
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/control_counts.csv
    label: Every control, with the number of stars tried and passed
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/published_events.csv
    label: The 108 published events and why they fail
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/position_test.csv
    label: Where the extra light comes from
  - path: findings/code/gaia-dr4-fourteen-microlensing-candidates/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. The other light curves of the search are not attached.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; DECam; VVVX (ESO VISTA telescope)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The stars come from the Gaia DR4 variability classifier; the Gaia table of 1,359 events (1,360 in the paper) is Wyrzykowski et al. (2026, arXiv:2612.04044). Events missing from that table were published earlier by others, among them Myung, Roberts, McDermott, Ajmera, J. J. Kim and Flanagan (Zenodo, December 2026) and J. West-Roberts and Project Aletheia (Skydex, December 2026).'
data:
  survey: Gaia DR4; ZTF; DECam; VVVX
  release: Gaia DR4 epoch photometry, epoch astrometry and classifier table; ZTF public light curves, 2018 to 2025; NOIRLab Source Catalog DR2; VIRAC2 light curves of VVV and VVVX, 2010 to 2019
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves read through the SNAD mirror (Malanchev et al. 2023). DECam: NOIRLab Source Catalog DR2 (Nidever et al. 2021), through the Astro Data Lab at NOIRLab; Dark Energy Camera, Cerro Tololo Inter-American Observatory. VVVX: VIRAC2 (Smith et al. 2025, MNRAS 536, 3707); based on data obtained from the ESO Science Archive Facility with DOI https://doi.org/10.18727/archive/68 (CC BY 4.0). Published events: OGLE Early Warning System (Udalski et al. 2015, Acta Astronomica 65, 1; https://ogle.astrouw.edu.pl/ogle4/ews/ews.html), MOA alerts, and KMTNet (Kim et al. 2016, JKAS 49, 37; https://kmtnet.kasi.re.kr/ulens/), operated by the Korea Astronomy and Space Science Institute at CTIO, SAAO and SSO, with data transfer supported by KREONET.'
known_check:
  date: '2026-12-27'
  sources:
  - 'By position - Gaia DR4 and DR3 microlensing tables, Gaia science alerts, OGLE early-warning lists (2013 to 2019), OGLE-IV bulge and disc papers (Mroz et al. 2019, 2020), KMTNet (2016 to 2020), MOA (2011 to 2021), ZTF events (Mroz et al. 2020, Rodriguez et al. 2022, Medford et al. 2023, Zhai et al. 2025), samples of VVV and UKIRT events, ZTF alerts through ALeRCE (the ten stars north of -30 degrees), AAVSO VSX, VizieR (18 catalogues of variables, events and VVV sources, 3 arcsec), Skydex'
  - 'By Gaia number - Skydex (2,922 entries and their files, and pull requests), GitHub code search, ADS full text (also by J2000 name), and Zenodo records of December 2026, up to 27 December 11:53 UTC, that mention Gaia DR4 (all descriptions; most of the small tables up to 25 December)'
  result: 'None of the fourteen found as a lens. VSX has one of them, 4323342293823804288, as an irregular variable (type L, from Gaia DR3). One more star that passes all our cuts, 4263419734723474560, was published by J. J. Kim (Zenodo 25308495) and is left out. The newest such list, ten events by Flanagan of 26 December (Zenodo 25669772), shares none with ours. Not checked: SIMBAD (offline), the Transient Name Server, KMTNet 2015, full VVV and UKIRT lists, 14 Zenodo records on lensing without readable files.'
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/gaia-dr4-fourteen-microlensing-candidates/lightcurves.csv
  plot:
    mode: "timeseries"
    x_label: "Year"
    y_label: "Gaia G flux (electrons per second)"
    series:
    - label: "Gaia DR4 4157915095749762944"
      color: "#1d4ed8"
      style: "points"
      points: [[2014.7042, 164.294, 5.21], [2014.7044, 171.214, 5.26], [2014.7984, 208.57, 56.9], [2014.7986, 172.707, 5.5], [2015.147, 175.013, 5.59], [2015.6836, 161.776, 4.51], [2015.6838, 162.001, 2.4], [2015.7597, 168.744, 3.74], [2015.8259, 168.082, 2.87], [2015.8261, 178.31, 3.85], [2016.1745, 165.721, 5.61], [2016.2557, 169.721, 3.71], [2016.3155, 158.904, 10.2], [2016.8009, 169.15, 3.38], [2016.8507, 168.095, 8.35], [2016.8509, 174.003, 7.43], [2017.2029, 173.173, 3.54], [2017.2964, 165.561, 1.5], [2017.2966, 173.195, 4.74], [2017.3402, 174.726, 3.81], [2017.3404, 159.485, 8.2], [2017.6088, 172.42, 4.98], [2017.6094, 164.91, 3.72], [2017.6097, 171.238, 3.58], [2017.6348, 161.275, 4.17], [2017.635, 166.764, 1.36], [2017.8484, 175.642, 4.06], [2017.8489, 175.078, 3.87], [2017.8491, 173.46, 5.62], [2017.8495, 168.687, 7.29], [2017.8498, 163.953, 4.47], [2017.8667, 174.355, 4.61], [2017.8669, 176.871, 4.3], [2017.8674, 175.173, 3.02], [2017.8676, 177.621, 7.42], [2017.868, 168.46, 3.4], [2017.8682, 170.973, 5.43], [2018.1011, 168.335, 4.49], [2018.1015, 179.672, 5.93], [2018.1017, 182.669, 4.9], [2018.2318, 181.374, 9.06], [2018.341, 189.315, 3.79], [2018.3417, 188.003, 3.67], [2018.3419, 189.755, 4.41], [2018.3424, 190.351, 5.89], [2018.3426, 185.168, 2.32], [2018.3583, 192.607, 3.38], [2018.3588, 189.101, 3.67], [2018.359, 188.705, 4.45], [2018.3595, 193.345, 3.87], [2018.6301, 210.636, 7.89], [2018.6787, 208.894, 7.45], [2018.6789, 220.771, 7.68], [2018.7704, 219.858, 4.61], [2019.1215, 258.164, 3.59], [2019.1217, 282.839, 31.3], [2019.1749, 233.624, 3.98], [2019.1751, 242.402, 4.45], [2019.2604, 203.107, 6.19], [2019.6307, 181.418, 5.54], [2019.6309, 180.95, 3.79], [2019.6876, 178.806, 5.85], [2019.6878, 162.268, 15.1], [2019.7728, 171.768, 5.72]]
---

## Plain-language summary
When a dim object passes in front of a distant star, its gravity makes the star look brighter once, for weeks or months. We read the light curves of 26,023 more stars that Gaia's software thought might be lensed, and could judge 25,843 of them. Fourteen show such a rise and are in no event list we checked. They are candidates: most of the rises were seen by Gaia alone.

Our search passes none of 108 published lensing events among the same stars. It needs three Gaia visits while the star is bright and a rise of 0.3 mag. By their published fits, 95 of 106 of those events gave Gaia less than that.

This continues [our list of 64](https://skydex.org/gaia-dr4-missed-microlensing).

## Results
Brightness is in magnitudes; a larger quiet G is a fainter star. G is Gaia's broad band, BP and RP its blue and red bands.

| Gaia DR4 | Quiet G | Rise at highest visit (mag) | When |
| --- | --- | --- | --- |
| 4157915095749762944 | 20.1 | 0.47 | Feb 2019 |
| 4320766790952424576 | 20.1 | 0.49 | Feb 2019 |
| 5864420505757053184 | 20.6 | 0.70 | Nov 2018 |
| 2018521482509801600 | 20.2 | 0.54 | Oct 2017 |
| 3349828101491131136 | 19.6 | 0.39 | Oct 2015 |
| 2059582095739600128 | 19.3 | 0.57 | Apr 2015 |
| 4312003167866215040 | 19.7 | 0.57 | Sep 2015 |
| 2035137375254582400 | 20.5 | 0.90 | Aug 2017 |
| 5977912405191777664 | 19.8 | 0.50 | Feb 2019 |
| 5337108026250594688 | 20.4 | 0.71 | Jan 2018 |
| 4266303032213723392 | 20.4 | 0.73 | Mar 2016 |
| 5960661445686645504 (doubtful) | 20.1 | 0.60 | Sep 2017 |
| 4323342293823804288 (doubtful) | 19.3 | 0.45 | Mar 2017 |
| 4532055950370810752 (doubtful) | 20.0 | 0.52 | Feb 2015 |

- **Second survey:** three brightenings are confirmed. The number is the height divided by the height Gaia predicts; a lens alone gives 1. In ZTF only the r band covers the events.
  - 4157915095749762944: 0.93 ± 0.13 (ZTF). Of the 20 exposures on the event, 15 are from the rise in 2018 and three from one night near the peak.
  - 4320766790952424576: 1.43 ± 0.10 (ZTF).
  - 5864420505757053184: 2.0 ± 0.3 in Ks (VVVX, six nights on the rise and fall, none near the peak). None of 80 neighbours rises as much on those nights.
- **False alarms:** the same search, on G alone, passes none of 25,762 ordinary stars of like brightness, and one of 2,999 in an earlier control. That means about one false alarm among our 25,843 stars, five at most (95 per cent range), if listed stars behave like ordinary ones.
- **Shape:** no lens is proven. For eleven stars a lopsided bump fits about as well as a lens. For 5864420505757053184 and 4532055950370810752 a lens fits better, but only with the Earth's motion included, and just as well with the Earth in a wrong season. For 5960661445686645504 the lens leads slightly, but the colours disagree (see Limits).

## Ruled out
| Explanation | Why not |
| --- | --- |
| Star that brightens often | Tested in ZTF for six stars, 2018 to 2025. An equal second event is excluded at 5 sigma on 95 to 100 per cent of the dates tested (89 for 4323342293823804288). The other eight were not tested this way |
| Fault in one Gaia visit | Each star is up in three or more visits, and its neighbours do not brighten with it |
| Neighbour seen along one scan direction | Quiet passes along the same directions read normal. For 5337108026250594688 two of three event visits have only one such pass |

The last test removed a fifteenth star, 4146940977608766720.

## Limits
- One-time outbursts are not excluded. Gaia picked the listed stars for lens-like curves, so stars that burst once may be more common among them than among ordinary stars.
- Colour: two of the three confirmed stars rise more in another colour than in G. A blended star of a different colour could cause that; so could an outburst. Gaia's BP is too uncertain to test in twelve stars. RP agrees with G in the eleven where it is good, but the two bands overlap.
- The search misses most events: it finds 16 of 200 from Gaia's own table and none of the 108 published ones of 2015 to 2019 (OGLE, KMTNet, MOA). Copies of those, planted in ordinary stars, pass 10 times in 403, so two or three passes would be expected. That accounts for most of the misses; it does not show that the fourteen are lenses.
- Doubtful stars: 5960661445686645504 rises three times as much in BP and RP as in G (3.4 ± 1.0, 2.9 ± 0.9), where a lens alone gives 1. 4323342293823804288 is an irregular variable in AAVSO VSX. 4532055950370810752 is still about 0.2 mag bright seven months after its peak.
