---
parent: red-giant-eclipses-harvard-plates-tess
id: asas-sn-shows-all-fifteen-eclipses
title: "ASAS-SN shows the eclipses of all 15 giants, including the four doubtful ones"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "ASAS-SN, a survey the entry did not use, shows every one of the 15 giants fading on the dates of the entry, over 9 to 117 eclipses each. This includes the four stars that the old plates left open. TYC 6560-136-1 has longer eclipses than listed, and its date moves by 0.65 days."
reproduce:
  command: cd findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/run.sh
      label: "Runs every test"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/asget.py
      label: "ASAS-SN light curves"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/ecl.py
      label: "Depth at the dates of the entry, with controls"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/ecl.txt
      label: "Its output"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/asassn.csv
      label: "Depth, error and controls per star"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/fit.py
      label: "Date, period, length and depth from ASAS-SN alone"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/fit.txt
      label: "Its output"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/fit.csv
      label: "Same, as a table"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/oc.py
      label: "TESS date against ASAS-SN date"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/oc.txt
      label: "Its output"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/plates.py
      label: "Harvard plates on the ASAS-SN dates"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/plates.txt
      label: "Its output"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/check.py
      label: "TESS and ASAS-SN side by side, cameras, swapped stars"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/check.txt
      label: "Its output"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/plot.py
      label: "Plot tables"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/p_6.csv
      label: "Plot: HD 297152"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/p_7.csv
      label: "Plot: TYC 6560-136-1"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/p_10.csv
      label: "Plot: TYC 8364-1556-1"
    - path: findings/followups/red-giant-eclipses-harvard-plates-tess/code/asas-sn-shows-all-fifteen-eclipses/p_15.csv
      label: "Plot: BD+53 506"
  data_inputs: "ASAS-SN V3 light curves; plate, TESS and star tables of the entry"
plot:
  mode: scatter
  x_label: "Time from mid-eclipse (in eclipse lengths)"
  y_label: "Fading in ASAS-SN g (mag)"
  series:
    - label: "TYC 6560-136-1"
      color: "#C2410C"
      style: points
      points:
        - [-1.9, -0.0073]
        - [-1.7, 0.0172]
        - [-1.5, 0.0087]
        - [-1.3, -0.0073]
        - [-1.1, -0.0071]
        - [-0.9, 0.0102]
        - [-0.7, -0.0034]
        - [-0.5, 0.0448]
        - [-0.3, 0.2776]
        - [-0.1, 0.3138]
        - [0.1, 0.3206]
        - [0.3, 0.247]
        - [0.5, 0.0096]
        - [0.7, 0.0055]
        - [0.9, -0.015]
        - [1.1, 0.0064]
        - [1.3, -0.0043]
        - [1.5, -0.004]
        - [1.7, 0.0323]
        - [1.9, 0.0028]
    - label: "TYC 8364-1556-1"
      color: "#2563EB"
      style: points
      points:
        - [-1.9, 0.0028]
        - [-1.7, 0.0048]
        - [-1.5, 0.0076]
        - [-1.3, -0.0055]
        - [-1.1, -0.0044]
        - [-0.9, -0.0099]
        - [-0.7, -0.013]
        - [-0.5, -0.0065]
        - [-0.3, 0.1345]
        - [-0.1, 0.1565]
        - [0.1, 0.1553]
        - [0.3, 0.1358]
        - [0.5, 0.0135]
        - [0.7, -0.002]
        - [0.9, -0.0079]
        - [1.1, -0.0136]
        - [1.3, -0.0033]
        - [1.5, 0.0097]
        - [1.7, -0.01]
        - [1.9, 0.0073]
    - label: "BD+53 506"
      color: "#15803D"
      style: points
      points:
        - [-1.9, 0.0065]
        - [-1.7, 0.0006]
        - [-1.5, 0.0066]
        - [-1.3, -0.0013]
        - [-1.1, -0.0046]
        - [-0.9, -0.008]
        - [-0.7, -0.0079]
        - [-0.5, 0.0044]
        - [-0.3, 0.1211]
        - [-0.1, 0.1244]
        - [0.1, 0.1273]
        - [0.3, 0.1192]
        - [0.5, 0.0149]
        - [0.7, -0.0061]
        - [0.9, -0.0083]
        - [1.1, -0.003]
        - [1.3, -0.001]
        - [1.5, 0.0024]
        - [1.7, 0.0059]
        - [1.9, -0.0011]
    - label: "HD 297152"
      color: "#7C3AED"
      style: points
      points:
        - [-1.9, -0.0062]
        - [-1.7, -0.0005]
        - [-1.5, -0.0029]
        - [-1.3, -0.0056]
        - [-1.1, 0.0157]
        - [-0.9, -0.0134]
        - [-0.7, 0.0017]
        - [-0.5, 0.0079]
        - [-0.3, 0.08]
        - [-0.1, 0.0757]
        - [0.1, 0.0999]
        - [0.3, 0.0725]
        - [0.5, 0.0387]
        - [0.7, -0.0058]
        - [0.9, -0.0069]
        - [1.1, 0.0054]
        - [1.5, 0.0021]
        - [1.7, 0.0164]
        - [1.9, -0.0025]
evidence:
  - label: "Stars that fade on the entry dates"
    value: "15 of 15, by 0.07 to 0.69 mag"
  - label: "The four stars the plates left open"
    value: "0.073, 0.243, 0.130 and 0.111 mag"
  - label: "Same test with dates of the other stars"
    value: "210 tests, highest 0.052 mag, scatter 0.008"
  - label: "Eclipses covered per star"
    value: "9 to 117 (2012 to 2026)"
  - label: "TESS date against ASAS-SN date"
    value: "within 0.11 d for 11 stars, 0.29 d for V1540 Cyg, 0.63 to 0.65 d for three"
  - label: "Length of TYC 6560-136-1"
    value: "2.4 ± 0.1 days (entry: 1.3)"
  - label: "Harvard plates for TYC 8364-1556-1"
    value: "a clear eclipse in our version of the test"
---

## Findings

**All 15 giants are eclipsing. The ASAS-SN sky survey, which the entry did not use, shows every one of them fading on the right dates. This includes the four stars that the old Harvard plates did not clearly confirm.**

ASAS-SN has watched these stars since 2012 to 2017, depending on the star. We took the period and the TESS date of the entry, changed nothing, and asked if each star is fainter on those days.

**1. Every star fades.** The value is the median over all eclipses, so one bad night cannot make a signal.

| Star | Fading (mag) | Eclipses covered | Highest value at other places in the orbit |
|---|---|---|---|
| TYC 9377-23-1 | 0.089 | 9 | 0.014 |
| TYC 3648-1751-1 | 0.123 | 9 | 0.013 |
| V1540 Cyg | 0.689 | 11 | 0.007 |
| TYC 4313-1117-1 | 0.151 | 18 | 0.012 |
| GSC 03672-00715 | 0.286 | 23 | 0.012 |
| **HD 297152** | 0.073 | 19 | 0.009 |
| **TYC 6560-136-1** | 0.243 | 30 | 0.023 |
| TYC 3732-223-1 | 0.099 | 32 | 0.007 |
| GSC 09037-02148 | 0.092 | 42 | 0.004 |
| **TYC 8364-1556-1** | 0.130 | 58 | 0.029 |
| TYC 1632-425-1 | 0.087 | 52 | 0.011 |
| 2MASS J21040673+4715087 | 0.154 | 57 | 0.005 |
| TYC 3258-1235-1 | 0.193 | 46 | 0.009 |
| BD+00 691 | 0.103 | 91 | 0.006 |
| **BD+53 506** | 0.111 | 117 | 0.005 |

Stars in bold are the four that the plates left open. Each star was fainter than normal in at least 93% of its eclipses.

**2. The colour fits.** All stars fade more in blue-green light (ASAS-SN g) than in the red light of TESS, by 1.4 to 5.7 times. This is what the entry expects when a hot star goes behind a cool giant.

**3. Dates and lengths from ASAS-SN alone.** We also fitted date, period, length and depth without using the TESS date as a data point.

- For 11 stars the TESS date and the ASAS-SN date agree within 0.11 days.
- V1540 Cyg differs by 0.29 days, which is small for an eclipse of 19.8 days.
- **TYC 6560-136-1:** the eclipse lasts 2.4 ± 0.1 days, not 1.3. TESS has two gaps in this eclipse, one of them over most of the first half, so the TESS fit placed the middle 0.65 days too late.
- **GSC 03672-00715:** the eclipse lasts 5.0 days, not 4.3, and its middle is 0.63 days later than the TESS fit. TESS has a gap here too, but it did catch the end of the eclipse.
- TYC 3648-1751-1 differs by 0.63 days as well. TESS shows both sides of this eclipse, and only a few ASAS-SN nights fall on its edges, so we would keep the TESS date.

**4. Next mid-eclipses, from ASAS-SN.** The best chances in early 2027:

| Star | Next mid-eclipse (UTC) | Length (d) | Entry |
|---|---|---|---|
| TYC 8364-1556-1 | 5 January, 00:00 (± 1 h) | 4.2 | same |
| V1540 Cyg | 19 January, 14:00 | 19.8 | about 20 January |
| TYC 6560-136-1 | 25 January, 09:00 (± 1 h) | 2.4 | 0.6 days later |
| HD 297152 | 9 March, 09:00 (± 1 h) | 0.7 | same |
| GSC 03672-00715 | 8 April, 14:00 (± 1 h) | 5.0 | 0.6 days earlier |

**5. The old plates again.** We folded the plate values of the entry on the ASAS-SN dates, with a simpler score than the entry used.

| Star | Score in eclipse | Highest score elsewhere | Result |
|---|---|---|---|
| TYC 8364-1556-1 | 14.2 | 6.2 | now clear |
| HD 297152 | 0.5 | 4.5 | not seen |
| TYC 6560-136-1 | -0.1 | 2.5 | not seen (8 plates) |
| BD+53 506 | 4.9 | 18.5 | not seen |

For TYC 8364-1556-1 the score is just as high with the dates of the entry (14.4), so the change comes from the way of scoring, not from the dates. The other 11 stars stay clear, with scores of 3.7 to 23 against 1.6 to 3.8 elsewhere.

## Controls

- **Swapped dates.** We folded each star on the dates of the 14 others. In 210 such tests the highest value was 0.052 mag and the scatter 0.008. The smallest true value is 0.073 (HD 297152).
- **HD 297152, the weakest case.** The star is bright and its eclipse lasts under a day, so we looked closer. It fades in all five ASAS-SN cameras that caught an eclipse, by 0.055 to 0.087 mag, and in 18 of 19 eclipses. TESS shows it in Sectors 9, 90 and 99.
- **A first version was less clean.** With a mean in place of the median, two stars had one other place in the orbit nearly as deep as the eclipse (0.079 against 0.090 for TYC 9377-23-1, and 0.075 against 0.071 for HD 297152). Both came from a few bad nights and vanish with the median.

## Limits

- ASAS-SN pixels are 8 arcsec wide, so a close neighbour could share the light. The entry already argues that a neighbour is unlikely.
- Some of these stars are bright enough to come near the limit of the ASAS-SN cameras. Depths may be off by some percent.
- The errors come from resampling the eclipses. For the longest periods, with 9 to 11 eclipses, they are probably too small.
- The period of V1540 Cyg from ASAS-SN alone (289.580 days) is 0.031 days shorter than in the entry, which also uses the plates. The entry's value fits the plates better, so we would keep it.
- We did not search for the other eclipse, when the small hot star passes in front.

## Next steps

- Use the new dates and lengths for TYC 6560-136-1 and GSC 03672-00715.
- Spectra just before and after an eclipse. The light of the hot star then shines through the outer layers of the giant.
