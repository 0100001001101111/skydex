---
parent: tess-69-sector-kilonova-search-null
id: atlas-open-events
title: "ATLAS saw nothing at one more open event, J2103−3926, five hours after its TESS peak; ten others stay untested"
kind: follow-up
author: "Henrik (@GovNova), with AI assistance (Claude)"
date: "2026-12-31"
summary: "ATLAS images rule out the expected light for J2103−3926, less firmly at the core of the galaxy ESO 341-G032. Ten other open events have no ATLAS image early and deep enough. With ZTF's two, the parent's volume limit falls to 770,000 per Gpc³ and year."
evidence:
  - label: "Data"
    value: "2,121 public ATLAS difference images of 11 open events and 287 of 2 control supernovae, within 60 days of the TESS peak; rules frozen before any event image was loaded"
  - label: "J2103−3926"
    value: "Not seen: 95.7% of a 35″ radius excluded, 0.22 days after the peak (four o images, expected light 11σ, highest measured 3.6σ); weaker at the core of ESO 341-G032"
  - label: "Not testable"
    value: "J1303−4222 (images too shallow), J1916+6535 (no image to day 10), and eight without an image in the first day: J1919+4131, J1416+0715, J2152−8035, J0656+7803, J1250−1429, J0353−0755, J0944−3602, J1233−2103"
  - label: "Controls"
    value: "2 of 2 supernovae recovered within 1.4″; 1 false find in the 48 offset fields with useful data (52 searched), at a saturated star"
  - label: "Limit like AT 2017gfo"
    value: "< 770,000 per Gpc³ and year (90%, N = 7, with the ZTF follow-up); < 930,000 if the two events with a weak galaxy core stay open (N = 9)"
reproduce:
  command: "python3 findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/check_results.py"
  data_inputs: "The attached tables are enough for the numbers here. query_atlas_images.py requests the public images from the ATLAS forced photometry server again (free account needed)."
  files:
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/check_results.py
      label: "Recomputes the numbers in this text"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/prereg.json
      label: "Frozen thresholds"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/FROZEN.txt
      label: "Date and checksums of the frozen files"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/search_atlas.py
      label: "The search in the difference images"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/correct_atlas.py
      label: "The correction made after freezing"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/event_verdicts.csv
      label: "Verdicts for events, controls and offset fields"
    - path: findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/event_nights.csv
      label: "Every ATLAS night from day −0.25 to +10"
---

## What this adds

The [ZTF follow-up](https://skydex.org/tess-69-sector-kilonova-search-null#followup-ztf-open-events) struck two of the 23 open events. This one checks 11 of the other 21 with ATLAS.

- **J2103−3926 is not backed by ATLAS.** Light as bright as TESS suggests would have stood out, and nothing is there.
- **Ten stay open.** Nine have no ATLAS image from the first day after the peak; J1303−4222 has some, but too shallow.
- **No event was confirmed.**

## Method

The search is that of the ZTF follow-up, with the same thresholds. It looks at every place within 35″ of the listed one, because the TESS positions are rough. An event counts as refuted if at least 95% of that area is excluded. A place is excluded if the expected light would reach 8σ in a night between 0.25 days before and 1 day after the peak, and less than 5σ was measured.

The [rules were committed](https://github.com/GovNova/skydex/commit/a2200010209fed59a4dedcc794abcc967e7bb65a) before any event image was loaded. **One rule differs from the ZTF part, and I changed it because a control failed.** A find only counts if the place was quiet at other times. SN 2018fpm lies beside a bright galaxy core whose remains change from night to night, and the old rule called it a variable source. Nights at other times are now judged with the same scaled errors as the find itself. The cost: artificial flickering sources pass as quiet somewhat more often (11 to 22% instead of 9 to 12% if they flash in every fifth night).

**One correction after freezing.** In 51 event images ATLAS did not write the date of the reference sky, and the frozen script skipped them. Two events, J1916+6535 and J0944−3602, therefore came out as incomplete. The corrected run gives such images a reference group of their own. All 51 lie outside the search window, no threshold changed, and only the verdicts of these two events and their offset fields changed, to not testable. The verdicts of the frozen run are attached.

## Results

| Event | Peak (T) | ATLAS nights to day 10 | First one | Verdict |
|---|---|---|---|---|
| J2103−3926 | 17.7 | 8 | day 0.22 | refuted, weaker at the galaxy core |
| J1303−4222 | 17.5 | 5 | day 0.49 | not testable: expected light only 3.1σ |
| J2152−8035 | 18.1 | 1 | day 1.02 | not testable |
| J0944−3602 | 19.1 | 3 | day 1.36 | not testable |
| J0656+7803 | 18.2 | 1 | day 1.78 | not testable |
| J1416+0715 | 17.9 | 4 | day 1.92 | not testable |
| J0353−0755 | 19.6 | 8 | day 2.80 | not testable |
| J1919+4131 | 17.6 | 3 | day 3.20 | not testable |
| J1250−1429 | 17.2 | 4 | day 4.57 | not testable |
| J1233−2103 | 19.1 | 3 | day 5.45 | not testable |
| J1916+6535 | 15.8 | 0 | none | not testable |

Nights are counted per filter and only where a baseline exists. The first image of J2152−8035 missed the one-day window by about ten minutes. The window was not changed.

## Caveats

- **J2103−3926 and ESO 341-G032.** This galaxy (z = 0.009, NED) lies 1″ from the listed place and is probably the host. ATLAS subtracts its core less well. Within 3″ of it the expected light would reach only 5 to 10σ, so most of these places miss the 8σ rule. Nothing above 1.2σ was measured there.
- **Two of the four offset fields of J2103−3926 are marked unclear.** I looked at their images after the verdict. In one, a single exposure of four was hit by a cosmic ray (a track one or two pixels wide). In the other, a bright star leaves light and dark remains in every night. Neither lies in the area of the event itself.
- **The false find** in an offset field of J1919+4131 is the edge of a saturated, masked star.
- **Single nights above 5σ** at J1919+4131, J1250−1429 and J1233−2103 have the shape of star or galaxy remains, not of a star.
- **Struck after the fact.** The parent keeps an event open if its cause was backed only after the limits were first computed. These events were struck later, so the lower limit is not a like-for-like replacement of the parent's.
- **"Refuted" means** that light of the expected brightness was not there. A much redder or faster fading source could still be missed.

## Effect on the limit

With J1153+4327, J0312−1030 and J2103−3926 struck, the parent's limit for kilonovae like AT 2017gfo falls from 1,000,000 to **770,000** per Gpc³ and year (90%, N = 7). If the two with a weak galaxy core, J0312−1030 and J2103−3926, stay open, it is 930,000 (N = 9). Near galaxies at magnitude 17.5 to 18.5 the limit falls from 0.015 to 0.011 per square degree and year (N = 5). Exposure and found share are the parent's.

This is a small gain. Surveys such as ZTF and ASAS-SN set limits hundreds of times lower.

## Next

Twenty of the 23 events stay open. For the ten checked here, public ZTF and ATLAS images cannot settle them under these rules. ASAS-SN could reach the brightest, J1916+6535, which is very probably a star of our Galaxy.

## Data

ATLAS difference images come from the [ATLAS forced photometry server](https://fallingstar-data.com/forcedphot/) (Tonry et al. 2018; Smith et al. 2020; Shingles et al. 2021). Galaxy names and redshifts come from NED.
