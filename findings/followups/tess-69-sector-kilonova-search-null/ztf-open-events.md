---
parent: tess-69-sector-kilonova-search-null
id: ztf-open-events
title: "ZTF saw nothing at two of the 23 open events on the night after their TESS peak; seven more had no ZTF image in time"
kind: follow-up
author: "Henrik (@GovNova), with AI assistance (Claude)"
date: "2026-12-30"
summary: "ZTF difference images rule out the expected light for J1153+4327 and J0312-1030 (weaker at the core of Mrk 1071). Seven other open events had no ZTF image within a day of the peak. The parent's volume limit falls from 1,000,000 to 850,000 per Gpc³ and year."
evidence:
  - label: "Data"
    value: "Public ZTF difference images of 9 open events and 3 control supernovae, within 60 days of the TESS peak plus older ones where needed; rules frozen before any event image was loaded"
  - label: "J1153+4327"
    value: "Not seen: 100% of a 35″ radius excluded, 0.13 days after the peak (one g image, expected light 18.9σ)"
  - label: "J0312−1030"
    value: "Not seen: 96.3% excluded, 0.77 days after the peak (one r image, 10.8σ); not excluded within 3″ of the core of Mrk 1071"
  - label: "Not testable"
    value: "J0353−0755, J1233−2103, J1916+6535, J1919+4131, J1416+0715, J0656+7803, J1250−1429"
  - label: "Controls"
    value: "3 of 3 supernovae recovered within 0.5″; no find in the 35 offset fields with useful data (48 searched)"
  - label: "Limit like AT 2017gfo"
    value: "< 850,000 per Gpc³ and year (90%, N = 8); < 930,000 if J0312−1030 stays open (N = 9)"
reproduce:
  command: "python3 findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/check_results.py"
  data_inputs: "The attached tables are enough for the numbers here. query_ztf_images.py loads the public ZTF images from IRSA again (no account needed)."
  files:
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/check_results.py
      label: "Recomputes the numbers in this text"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/prereg.json
      label: "Frozen thresholds"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/FROZEN.txt
      label: "Date and checksums of the frozen files"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/search_images.py
      label: "The search in the difference images"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/event_verdicts.csv
      label: "Verdicts for events, controls and offset fields"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/event_nights.csv
      label: "Every ZTF night from day −0.25 to +10"
---

## What this adds

The parent entry says that another wide camera's images of those nights would settle the open events. ZTF can see nine of the 23. This follow-up checks them.

- **Two events are not backed by ZTF.** Light as bright as TESS suggests would have stood out, and nothing is there.
- **Seven stay open.** ZTF has no usable public image from the first day after the peak.
- **No event was confirmed.**

## Method

TESS positions are rough. For 37 known objects in the parent's tables the listed place is off by 10″ in the median and 32″ at most. I therefore searched every place within 35″, not only the listed one.

An event counts as refuted if at least 95% of that area is excluded. A place is excluded if the expected light would reach 8σ in a night between 0.25 days before and 1 day after the peak, and less than 5σ was measured. The expected light is the listed TESS magnitude, 1 mag fainter for fading, and another 0.5 mag (r, i) or 1 mag (g) for color.

The [rules were committed](https://github.com/GovNova/skydex/commit/b1ef5453178d5db173a0dfbbc0ddf273ef3b8c60) before any event image was loaded. They were tuned on the control supernovae, not on the events.

## Results

| Event | ZTF nights to day 10 | First one | Verdict |
|---|---|---|---|
| J1153+4327 | 5 | day 0.13 | refuted |
| J0312−1030 | 7 | day 0.77 | refuted, weaker at the galaxy core |
| J1919+4131 | 6 | day 1.07 | not testable |
| J1416+0715 | 7 | day 3.74 | not testable |
| J1233−2103 | 4 | day 4.21 | not testable |
| J1250−1429 | 5 | day 4.54 | not testable |
| J0353−0755, J1916+6535, J0656+7803 | 0 | none | not testable |

Nights are counted per filter. The first image of J1919+4131 missed the one-day window by under two hours. The window was not changed.

## Caveats

- **J0312−1030 and Mrk 1071.** This galaxy (z = 0.013, NED) lies 16″ from the listed place and is probably the host. ZTF subtracts its core badly. Within 3″ of it the expected light would reach only about 4σ, so nothing is excluded there, although nothing was seen either. The parent also gives a re-measured TESS magnitude of 16.34 instead of 18.02. With that value the whole area is excluded, core included. I looked at this after the verdict was known.
- **One image each.** Each of the two verdicts rests on a single exposure.
- **Two single flashes above 5σ are star or galaxy remains.** J1919+4131 on day 1.07 (6.9σ) lies beside a masked bright star that leaves a similar mark in the images before and after. J0312−1030 on day 9.71 (5.8σ) lies beside Mrk 1071 in an image with poor seeing.
- **Offset fields.** Of 48 empty fields, 12 had no image in the search window and one had almost no data. Only 35 say anything about false alarms.
- **Struck after the fact.** The parent keeps an event open if its cause was backed only after the limits were first computed. These two were struck later, under rules frozen before any event image was loaded. The lower limit is therefore not a like-for-like replacement of the parent's.
- **"Refuted" means** that light of the expected brightness was not there. A much redder or faster fading source could still be missed.

## Effect on the limit

With both events struck, the parent's limit for kilonovae like AT 2017gfo falls from 1,000,000 to **850,000** per Gpc³ and year (90%, N = 8). If J0312−1030 stays open, it is 930,000 (N = 9). Near galaxies at magnitude 17.5 to 18.5 the limit falls from 0.015 to 0.012 per square degree and year (N = 6). Exposure and found share are the parent's.

This is a small gain. Surveys such as ZTF and ASAS-SN set limits hundreds of times lower.

## Next

ATLAS may cover the seven untested events and four more that ZTF cannot see.
