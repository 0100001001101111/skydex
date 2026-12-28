---
id: icecube-2011-2012-event-times
name: "IceCube neutrino times from 2011-12, up to 0.9 seconds early"
short_description: "A year of public neutrino times has every fraction of a second written ten times too small"
claim: "In IceCube's public ten-year track release (doi:10.7910/DVN/VKL316), all 136,244 events of the 2011-12 season (IC86-I) have the fraction of a second divided by ten, so their times are 0 to 0.9 s early. Multiplying the fraction by ten recovers the time to about 0.01 s. The 2026 release has the right times but does not mention the change."
claim_type: correction
kind: correction
uat:
  - Neutrino astronomy
  - Astronomy databases
  - Time domain astronomy
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-28"
status: candidate
viewer: figure
images:
  figure: findings/assets/icecube-2011-2012-event-times/figure.png
  figure_caption: "Left: where events fall within a second. Right: stored fractions against the published times of 20 alerts."
identifiers:
  - "doi:10.7910/DVN/VKL316"
  - IC86-I
summary_rows:
  - label: Events affected
    value: "136,244"
    dim: "the whole 2011-12 season; the other nine seasons are fine"
  - label: Error
    value: "0 to 0.9 s early"
    dim: "0.45 s on average"
  - label: Repair
    value: "fraction times ten"
    dim: "good to about 0.01 s"
reproduce:
  command: "python3 findings/code/icecube-2011-2012-event-times/verify.py"
  files:
    - path: findings/code/icecube-2011-2012-event-times/verify.py
      label: Offline check, and a repair tool for the official file
    - path: findings/code/icecube-2011-2012-event-times/alerts_check.csv
      label: Stored, repaired and published times of 20 alerts
    - path: findings/code/icecube-2011-2012-event-times/seconds_by_season.csv
      label: Where events fall within a second, for every season of three releases
  data_inputs: "IceCube public releases doi:10.7910/DVN/VKL316 (2008-2018), the 2010-2012 track release, doi:10.7910/DVN/MMIIZA (2008-2022, read from a public GitHub copy) and the IceCat-1 alert catalogue (GitHub copy)"
credit:
  observed_by: "IceCube Collaboration"
  measured_by: "Claude (Anthropic AI agent), directed by Naelis"
  found_by: "Claude (Anthropic AI agent), directed by Naelis"
data:
  survey: "IceCube"
  release: "Ten-year track release, version 2.0"
  usage_rules: "Cite the IceCube releases."
known_check:
  date: "2026-12-28"
  sources:
    - "Skydex"
    - "Readme and DataCite text of the releases, and the paper on the 2026 release (arXiv:2605.19040)"
    - "Issues of IceCube's SkyLLH analysis code"
    - "Titles and abstracts of 202 papers citing the data; web searches"
  result: "No earlier report of this error was found. Harvard Dataverse was down, so the 2026 release was read from a copy and its version notes could not be opened."
reported_to: "not yet"
---

## Plain-language summary

**For one year of IceCube's public neutrino data, the fraction of a second in every time is ten times too small.** An event at 12.85 seconds is listed at 12.085. That matters only if you're matching neutrinos to something that lasts about a second or less, such as a short gamma-ray burst.

An AI agent did the analysis. No astronomer has reviewed it.

## How we know

- **They bunch up:** real events should fall evenly through each second. In the 2011-12 season every one sits in the first tenth of a second, give or take the file's rounding. The other nine seasons are even.
- **Published alerts:** 20 of these events also appear in IceCube's alert catalogue with exact times. Ten times our fraction matches all 20 to 0.011 seconds.
- **The 2026 release:** it has 55,006 of the same events at corrected times. The factor there is 9.9987 ± 0.0006.

## Which files

| Release | 2011-12 times |
|---|---|
| Ten-year tracks, 2008-2018 | wrong |
| Tracks 2010-2012 | wrong |
| TXS 0506+056 events | wrong (109 events) |
| [2013 list of 28 high-energy events](https://arxiv.org/abs/1311.5238) | wrong, its 2010-11 events too |
| 2014 and 2015 versions of that list | corrected |
| Tracks 2008-2022, released in 2026 | corrected |

## Using the files

Multiply the fraction by ten, only for this season. The attached script does it. Anyone starting fresh can use the 2026 release.

## What speaks against it

- **The effect is small.** We found no published result that it changes, but we only scanned titles and abstracts.
- **We read the 2026 release from a copy,** because the official site was down. The ten-year file is the official one.
- **We don't know the cause.** Dividing a count of nanoseconds by 10 billion instead of 1 billion would do it.

## Discussion

This turned up during a technosignature search. A separate one-second error in IceCube's older high-energy event lists, from 2012 to 2015, is already described in the notes of its [12-year release](https://doi.org/10.7910/DVN/PZNO2T).
