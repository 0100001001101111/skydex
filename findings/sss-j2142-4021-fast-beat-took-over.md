---
id: sss-j2142-4021-fast-beat-took-over
name: "SSS J214230.4-402150: an RR Lyrae star whose slow beat gave way to a fast one within a few years"
short_description: "ATLAS and TESS independently show a fast beat ruling an old star that Siding Spring saw beating slowly in 2005-2007"
claim: "ATLAS (2017-2026) and TESS (2018-2026) independently show the RR Lyrae star SSS J214230.4-402150 ruled by a fast beat of 0.3523 days; its slow beat waxes and wanes every 118 days and reaches at most about half the fast one's strength. Gaia, too, shows the fast beat ruling in 2014-2019. In 2005-2007 the Siding Spring telescope of the Catalina survey saw the slow beat (0.4743 days) at least twice as strong as the fast one. That old state, and so the change, rests on Siding Spring alone."
claim_type: measurement
kind: RR Lyrae star that changed its main pulsation mode
uat:
  - RR Lyrae variable stars
  - Stellar pulsations
  - Horizontal branch stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/sss-j2142-4021-fast-beat-took-over/figure.webp"
  figure_caption: "Top: light over one and a half beats, each time with the other beat taken out; brighter is up. Left: slow beat, unfiltered light; right: fast beat, orange light, which swings less. Middle: strength of the slow beat against the fast one, on a logarithmic scale. Bars and arrows for Siding Spring are 95% limits; the green band is the range in Gaia's light curve, the orange line a fit to the ATLAS images of each year. Bottom: the two waves of today's slow beat in ATLAS, with 1-sigma bars."
coords:
  ra_deg: 325.627674
  dec_deg: -40.363095
  epoch_mjd: null
identifiers:
  - "SSS J214230.4-402150"
  - "TIC 159858808"
  - "Gaia DR4 6584574779079293184"
  - "Gaia DR3 6584574779079293184"
  - "2MASS J21423064-4021470"
  - "AllWISE J214230.63-402147.5"
  - "USNO-B1.0 0496-0797116"
  - "GSC2.3 SCI8007293"
  - "SMSS J214230.63-402147.0"
  - "ASASSN-V J214230.39-402150.2"
summary_rows:
  - label: Slow beat, 2005-2007
    value: "0.49 ± 0.05 mag, every 0.4743 days"
    dim: "Siding Spring; more than 2.0 times as strong as the fast beat (95% limit)"
  - label: Both beats, 2008-2010
    value: "about equal"
    dim: "Siding Spring; slow against fast 0.9 to 2.0"
  - label: Fast beat today
    value: "0.28 mag, every 0.3523 days"
    dim: "ATLAS, orange light; TESS and Gaia independently show it ruling too"
  - label: Slow beat today
    value: "at most about half of the fast one"
    dim: "Waxing and waning in 118 days; TESS and ATLAS agree sector by sector"
  - label: Growing part of the slow beat
    value: "0.4740 days, 0.03 to 0.09 mag"
    dim: "ATLAS, 2017-2019 to 2024-2026"
  - label: Known before
    value: "One beat, slow or fast"
    dim: "Slow: arXiv:1410.7653 and VSX. Fast: Gaia. No catalogue lists both"
reproduce:
  command: "python3 findings/code/sss-j2142-4021-fast-beat-took-over/verify.py"
  files:
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/verify.py
      label: "Recomputes the quoted numbers in about a minute (standard library)"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/swings.csv
      label: "Strength of both beats per telescope and year, with errors"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/catalina.csv
      label: "Siding Spring light (Catalina), 2005 to 2013"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/catalina_fits.csv
      label: "Both beats at Siding Spring in three spans"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/catalina_limits.csv
      label: "Limits for Siding Spring from planted stars"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/tests.py
      label: "Makes the two tables above (needs numpy, two minutes)"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/second_wave.py
      label: "Tests of the second slow wave in 2005-2007 and of the growth (needs numpy)"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/gaia_dr4.csv
      label: "Gaia DR4 light, 68 visits, 2014 to 2019"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/atlas.csv
      label: "Our photometry of 3,182 ATLAS images, 2017 to 2026"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/atlas_neighbours.csv
      label: "The same fit for eight steady neighbours"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/tess.csv
      label: "Our photometry of six TESS sectors, half-hour averages"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/sss-j2142-4021-fast-beat-took-over/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Catalina Surveys light curve (Siding Spring Survey); Gaia DR4 epoch photometry; ATLAS images from Hawaii, Chile and South Africa (NASA PDS Small Bodies Node, CATCH); TESS full-frame images, sectors 1, 28, 68, 95, 105 and 106 (MAST TESScut)"
credit:
  observed_by: "Catalina Surveys (Siding Spring Survey); ESA Gaia; ATLAS (University of Hawaii); NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "Slow beat: Torrealba et al. (2015), from Siding Spring data. Fast beat: Gaia DR2, DR3 and DR4. Change of the main beat, and the two waves of the slow one: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ATLAS; TESS; Gaia; Catalina"
  release: "ATLAS images in the NASA PDS, 2017 to 2026; TESS sectors 1 to 106; Gaia DR4; Catalina Surveys, 2005 to 2013"
  usage_rules: "Public data. Credit ATLAS and the NASA PDS Small Bodies Node, NASA/MIT/TESS and MAST, ESA/Gaia/DPAC and the Catalina Surveys"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (all tables by position)", "VSX (VizieR copy)", "Gaia DR2", "Gaia DR3", "Gaia DR4", "SIMBAD (name service)", "Peremennye Zvezdy", "arXiv", "Zenodo", "Skydex"]
  result: "Known RR Lyrae star. Torrealba et al. (J/MNRAS/446/2251) and VSX (VizieR copy) list the slow beat alone (RRab, 0.47427 d); Gaia DR2, DR3 and DR4 list the fast one alone (RRc, 0.3523 d); ASAS-SN (II/366) lists a variable star without a period. We found no earlier report of two beats or of a change. The star is not in the lists of two-beat and beat-changing RR Lyrae stars in Peremennye Zvezdy of 2012 to 2026. Nothing under 14 spellings of its names on arXiv and Zenodo, nor by name or position on Skydex. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. SIMBAD answered by name only, without its list of papers. Full log: findings/code/sss-j2142-4021-fast-beat-took-over/searches.json."
reported_to: "not yet"
viewer_data:
  # graph drawn from findings/code/sss-j2142-4021-fast-beat-took-over/atlas.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 0.3523-day beat"
    y_label: "Magnitude relative to median"
    invert_y: true
    series:
    - label: "ATLAS orange, 2017-2026 (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.48722564, -0.1265, 0.00743], [-0.46215897, -0.1385, 0.00999], [-0.43653252, -0.122, 0.011], [-0.41280845, -0.1255, 0.00934], [-0.38645024, -0.104, 0.0115], [-0.36200289, -0.089, 0.00967], [-0.33614926, -0.066, 0.0109], [-0.31203102, -0.057, 0.00995], [-0.28657636, -0.038, 0.00658], [-0.26155231, -0.013, 0.00868], [-0.23525877, 0.01, 0.00806], [-0.21226889, 0.026, 0.00834], [-0.18693964, 0.0345, 0.00876], [-0.16304664, 0.057, 0.0108], [-0.13687213, 0.062, 0.00969], [-0.1119651, 0.0825, 0.0098], [-0.087809602, 0.092, 0.0124], [-0.063735645, 0.1125, 0.00927], [-0.038836756, 0.124, 0.00886], [-0.013672537, 0.123, 0.00922], [0.011439645, 0.14, 0.00948], [0.039013458, 0.136, 0.0103], [0.063549046, 0.141, 0.0112], [0.088752622, 0.131, 0.00978], [0.11319103, 0.123, 0.00934], [0.13719586, 0.107, 0.00879], [0.16136777, 0.081, 0.00904], [0.18649003, 0.0465, 0.0087], [0.21051449, 0.0245, 0.0115], [0.23653129, -0.01, 0.0131], [0.2620491, -0.0775, 0.0168], [0.28817294, -0.095, 0.0116], [0.31114597, -0.076, 0.0143], [0.33846656, -0.107, 0.0104], [0.36175413, -0.103, 0.0125], [0.38642087, -0.149, 0.0125], [0.412284, -0.118, 0.0111], [0.43666058, -0.118, 0.00993], [0.46151929, -0.1255, 0.0114], [0.48700426, -0.139, 0.0103]]
---

## Plain-language summary

SSS J214230.4-402150 is an old star that swells and shrinks like a beating heart. Torrealba et al. (2015, arXiv:1410.7653) listed it with one beat, every 11.4 hours. A faster beat, every 8.5 hours, has since taken over, while the slow one swells and fades beside it.

## Introduction

In the slow beat of an RR Lyrae star all layers swell together; in the fast one, inner and outer layers move in opposite directions. Most of these stars keep their beat for as long as anyone has watched. Khruslov (2026, Peremennye Zvezdy 46, No. 2) lists fewer than ten well-documented changes.

## Methods

We fitted both beats together to the public light curves from Siding Spring (Catalina survey) and Gaia, and measured 3,182 ATLAS images and six TESS sectors ourselves. "Swing" is the full height of a beat's wave. The star swings less in the orange light of ATLAS than in the unfiltered light of Siding Spring, so compare the last column of the table. Limits for Siding Spring come from artificial stars on the same dates, with both periods left open.

## Results

**The slow beat ruled in 2005-2007.** Its 0.4743 days are the strongest of all periods in a blind search. Artificial stars in today's state never looked like this in 400 trials. A second slow wave of 0.4722 days (about 0.2 mag) ran beside it; 1,000 artificial stars without one never look that way. By 2008-2010 both beats were about equally strong, the slow one with 0.4724 days.

| Years | Telescope | Slow beat (mag) | Fast beat (mag) | Slow / fast |
|---|---|---|---|---|
| 2005-2007 | Siding Spring | 0.49 ± 0.05 | 0.12 ± 0.05 * | over 2.0 |
| 2008-2010 | Siding Spring | 0.38 ± 0.05 | 0.31 ± 0.05 | 0.9 to 2.0 |
| 2011-2013 | Siding Spring | 0.14 ± 0.05 | 0.26 ± 0.05 | below 1.0 |
| 2014-2019 | Gaia | 0.10 and 0.04 * | 0.34 | 0.2 to 0.4 |
| 2017-2019 | ATLAS, orange | 0.07 and 0.03 | 0.28 | 0.2 to 0.4 |
| 2024-2026 | ATLAS, orange | 0.05 and 0.09 | 0.28 | 0.1 to 0.5 |

\* not clearly above the noise. Two values: the waves of 0.4721 and 0.4740 days. Limits are 95%.

**Today ATLAS and TESS each show the fast beat ruling.** The slow beat still has two waves, 0.4721 and 0.4740 days long, so it waxes and wanes every 118 days. TESS finds it at 0.47, 0.26, 0.15, 0.28, 0.18 and 0.36 of the fast beat in its six sectors; a fit to each year's ATLAS images gives 0.42, 0.31, 0.07, 0.31, 0.20 and 0.32 for the same weeks. Their light peaks agree to 0.07 of a beat. A blind search of Gaia's light curve also yields 0.4721 days. Steady neighbours on the ATLAS images stay below 0.01 mag.

**One of the two waves is growing.** The wave of 0.4740 days has about tripled since 2017-2019 and has been the stronger one since 2024, in Chile and in South Africa alike. Steady artificial stars never imitate this.

## Discussion

**Is the old beat coming back?** Today's two slow waves match the two of 2005-2007 within 0.1%, and again the longer one is the stronger. But they are far weaker: at its pace since 2017 the growing one would need some 25 years to catch the fast beat. Both waves fit the usual ratio of fast to slow in two-beat stars (0.742 to 0.748, arXiv:1608.00576), and others that wax and wane are known (arXiv:1411.2447).

**Limits.** The old state, and with it the change, rests on one telescope; the 2015 catalogue used the same images. The years 2011-2013 have only 13 nights, so the date of the takeover is uncertain. We have nothing from before 2005, and a cycle of decades is not excluded.

ATLAS photometry of the next three years will show whether that wave keeps growing.
