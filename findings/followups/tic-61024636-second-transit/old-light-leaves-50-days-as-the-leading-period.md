---
parent: tic-61024636-second-transit
id: old-light-leaves-50-days-as-the-leading-period
title: "TIC 61024636: older light rejects four of the 17 periods and favours 50.07 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "SuperWASP and ASAS-SN light rejects 4 of the 17 periods, among them the shortest, and speaks against 5 more. The period of 50.07 days leads, but it is not proven. A dip on 1 June 2027 would test it alone."
reproduce:
  command: cd findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/light.py
      label: "SuperWASP light against neighbours"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/light.txt
      label: "Its output"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/shape.py
      label: "Dip shape (TESS) and time (HATPI)"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/shape.txt
      label: "Its output"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/t2.csv
      label: "How well each time of the second dip fits"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/test.py
      label: "Score of a period in SuperWASP and Gaia"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/test.txt
      label: "Its output"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/asget.py
      label: "Fetches ASAS-SN"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/asas.py
      label: "The same test in ASAS-SN, with controls"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/asas.csv
      label: "Its table"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/known.py
      label: "Two known planets in ASAS-SN"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/known.txt
      label: "Its output"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/joint.py
      label: "All light together"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/joint.csv
      label: "Score of every period"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/variants.csv
      label: "Other settings"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/visits_in_dips.csv
      label: "ASAS-SN visits inside predicted dips"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/cal.py
      label: "Moved times and planted dips, SuperWASP"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/cal.csv
      label: "Its table"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/truth.py
      label: "Each period planted as the true one"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/truth.csv
      label: "Its table"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/chance.py
      label: "How often chance does as well"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/chance.txt
      label: "Its output"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/settings.sh
      label: "Eighteen ways to make the light"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/settings.txt
      label: "Its output"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/timing.py
      label: "Effect of the time of the second dip"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/timing.txt
      label: "Its output"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/dates.py
      label: "Next dips"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/dates.csv
      label: "Dates for 50.07 days"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/p_all.csv
      label: "Plot: score"
    - path: findings/followups/tic-61024636-second-transit/code/old-light-leaves-50-days-as-the-leading-period/p_true.csv
      label: "Plot: score if true"
  data_inputs: "SuperWASP DR1 (NASA Exoplanet Archive), ASAS-SN Sky Patrol V3, Gaia DR4 epoch photometry, TESS and HATPI points of the entry"
plot:
  mode: scatter
  x_label: "Period (days)"
  y_label: "Score (ln of the odds, dip against no dip)"
  series:
    - label: "All light together"
      color: "#2563EB"
      style: points
      points:
        - [36.26, -11.83]
        - [50.07, 5.12]
        - [52.57, -9.03]
        - [58.41, -2.36]
        - [61.85, -11.16]
        - [70.1, -4.86]
        - [80.88, -3.17]
        - [87.62, 0.59]
        - [105.15, -9.81]
        - [116.83, -3.15]
        - [150.21, -0.65]
        - [175.24, 0.5]
        - [210.29, -3.86]
        - [262.86, 0.11]
        - [350.49, 0.5]
        - [525.73, -0.0]
        - [1051.46, -0.0]
    - label: "Typical score if the period were true"
      color: "#F59E0B"
      style: points
      points:
        - [36.26, 13.64]
        - [50.07, 10.06]
        - [52.57, 9.01]
        - [58.41, 6.66]
        - [61.85, 5.35]
        - [70.1, 4.39]
        - [80.88, 4.4]
        - [105.15, 2.68]
        - [116.83, 3.36]
        - [150.21, 2.48]
        - [210.29, 1.08]
evidence:
  - label: "Rejected in every setting"
    value: "36.26, 52.57, 61.85 and 105.15 days"
  - label: "Disfavoured"
    value: "58.41, 70.10, 80.88, 116.83 and 210.29 days"
  - label: "Leading period"
    value: "50.07 days: dips of 13.1 ± 3.6 mmag at its times (expected 15)"
  - label: "Chance that any period looks this good"
    value: "1.3% (320 tests with moved times)"
  - label: "Test date for 50.07 days"
    value: "1 June 2027, about 06:20 to 07:00 UT"
---

## Findings

**The entry leaves 17 possible periods. Older public light rejects four of them, among them the shortest one, and speaks against five more. One period, 50.07 days, now leads. It is not proven yet.**

**1. New light.** The entry tested its periods with TESS alone. Two other surveys watched this star for years, and the entry did not use them.

| Survey | Years | Amount |
|---|---|---|
| SuperWASP | 2006 to 2008 | 11,743 points; 129 usable nights |
| ASAS-SN | 2014 to 2026 | 1,840 usable visits |
| Gaia DR4 | 2014 to 2019 | 68 visits |

For each period, we predicted every dip. We then compared the light with two pictures: a dip with the shape and depth seen by TESS, or no dip. The score is the natural logarithm of the odds. A score of +5 means about 150 to 1 for the dip. A score of -5 means the same against it.

**2. Result for each period.** The last column shows how often a true period would score as low as the real light. We planted each of these periods 100 times to measure it.

| Period (days) | SuperWASP | ASAS-SN | All light | True period scores this low |
|---|---|---|---|---|
| 36.26 | -2.0 | -10.6 | **-11.8** | 0 of 100 |
| 52.57 | -5.8 | -4.3 | **-9.0** | 0 of 100 |
| 61.85 | 0.0 | -9.0 | **-11.2** | 0 of 100 |
| 105.15 | -5.8 | -3.9 | **-9.8** | 0 of 100 |
| 58.41 | 0.0 | -2.4 | -2.4 | 0 of 100 |
| 70.10 | -3.8 | -0.8 | -4.9 | 0 of 100 |
| 80.88 | 0.1 | -3.3 | -3.2 | 1 of 100 |
| 116.83 | 0.0 | -3.1 | -3.1 | 0 of 100 |
| 210.29 | -3.7 | 0.0 | -3.9 | 1 of 100 |
| 150.21 | -0.3 | -0.2 | -0.7 | 10 of 100 |
| **50.07** | **+2.8** | **+2.0** | **+5.1** | 19 of 100 |

The columns do not simply add up, because all surveys must agree on one time for the second dip.

- **Rejected:** 36.26, 52.57, 61.85 and 105.15 days. They fail for every setting and every time of the second dip that we allowed.
- **Disfavoured:** 58.41, 70.10, 80.88, 116.83 and 210.29 days. They could survive if the second dip was at the edge of its allowed time.
- **Open:** 87.62, 150.21, 175.24, 262.86, 350.49, 525.73 and 1051.46 days. The old light has little to say about them.

**3. The leading period.** At the times of 50.07 days, SuperWASP covers parts of two dips, and ASAS-SN has four visits.

| Light | Depth (mmag) |
|---|---|
| SuperWASP, 30 July 2006 | 8.7 ± 5.9 |
| SuperWASP, 18 September 2006 | 14.8 ± 5.4 |
| ASAS-SN, four visits | 17.3 ± 8.0 |
| Together | **13.1 ± 3.6** |

TESS saw 15.3. We moved all light in time 320 times and tested all 17 periods again. In 1.3% of these tests, some period scored as high as 50.07 days does. So this is a good hint and not a proof.

**4. A better date.** The entry proposes 12 April 2027, when many periods predict a dip. That night is still useful, but a dip there would not single out 50.07 days. The next one would: on **1 June 2027, at about 06:20 to 07:00 UT**, only 50.07 days predicts a dip among the periods that are not rejected. The star then stands about 76 degrees high in Chile, and the whole dip fits into the night.

## Controls

- **The entry's list.** Its program gives the same 17 periods when we run it.
- **Known planets.** ASAS-SN shows the dips of WASP-5 (14.9 ± 1.6 mmag, known 13.4) and WASP-6 (22.6 ± 1.8, known 22.9). These stars are about as bright as ours.
- **Other stars.** None of the 24 ASAS-SN comparison stars scores as high as our star at 50.07 days. None of 38 quiet SuperWASP neighbours does either.
- **Eighteen settings.** We made the SuperWASP light in six ways, with three limits for bad nights. The period of 50.07 days leads in all of them, with scores from 1.4 to 12.6. The four rejected periods stay below -4.4.
- **Planted true period.** With 50.07 days planted, the middle score is about 10, and it is the best of all periods in 88% of the tests.

## Tests that did not work

- **First ASAS-SN version.** At first, 50.07 days scored -4.7 in ASAS-SN. One visit in April 2019 caused this. It had a single usable image, taken in bad conditions: the archive flags it, and the comparison stars scatter by 32 mmag. We then required two good images per visit and let no visit change the score by more than 2. We made this rule after seeing the first result, so the lead of 50.07 days deserves some caution. With that change, 87.62 and 525.73 days also lost a false lead, which came from one image.
- **A bad SuperWASP night.** One night of 2007 seemed to show a dip of 43 mmag at 50.07 days. The neighbour stars were just as unsteady, so we left out such nights.
- **Gaia.** No visit falls deep inside a predicted dip. One visit near the edge speaks weakly against 61.85 days.
- **More HATPI light.** The full archive needs an account, so we used the one night that the entry published.

## Limits

- **The time of the second dip matters.** Our fit gives BJD 2460105.766 (68%: .740 to .773). The support for 50.07 days in SuperWASP is there only for times after about .765. At the best time of the entry, .760, it turns into -1.7. The rejections do not depend on this.
- If the HATPI dip is not real, all 17 periods fall, and so does this result.
- We assumed that the dips come at even steps. A strong pull from another planet could shift them.
- We did not test whether the object is a planet or a brown dwarf.

## Next steps

- Watch the star on 12 April and 1 June 2027.
- Someone with a HATPI account can check the nights of all dips of 50.07 days in 2023 and later.
- Fit the start time of the HATPI dip again with the full data. A time after .765 would strengthen 50.07 days, and an earlier one would weaken it.
