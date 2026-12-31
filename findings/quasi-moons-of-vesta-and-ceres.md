---
id: quasi-moons-of-vesta-and-ceres
name: Vesta has three quasi-moons, and Ceres has a new one
batch_count: 4
short_description: Four known asteroids keep looping around Vesta or Ceres, held for tens of thousands of years
claim: 2015 RN81, (548222) 2010 ET95 and (447375) 2006 AY55 are current quasi-satellites of Vesta, and 2013 AN220 is one of Ceres. All 128 versions of each JPL orbit stay captured for at least 30,000 years.
claim_type: link
kind: asteroid
uat:
- Asteroid Vesta
- Asteroid Ceres
moving: true
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
viewer: solar-orbit
viewer_data:
  orbits_file: findings/code/quasi-moons-of-vesta-and-ceres/orbits.csv
summary_rows:
- label: around Vesta
  value: 2015 RN81, 2010 ET95, 2006 AY55
- label: around Ceres
  value: 2013 AN220
- label: orbit versions captured
  value: 128 of 128 for each
- label: earliest escape
  value: 32,000 years ahead
  dim: most stay about 100,000
- label: without the host gravity
  value: none is held
identifiers:
- 2015 RN81
- 2010 ET95
- 2006 AY55
- 2013 AN220
reproduce:
  files:
  - path: findings/code/quasi-moons-of-vesta-and-ceres/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/quasi-moons-of-vesta-and-ceres/orbits.csv
    label: Orbits
  - path: findings/code/quasi-moons-of-vesta-and-ceres/capture_times.csv
    label: Capture times
  - path: findings/code/quasi-moons-of-vesta-and-ceres/versions_128.csv
    label: Versions 128
credit:
  observed_by: Many surveys, through the Minor Planet Center
  measured_by: JPL Small-Body Database orbits; own integrations
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: JPL Small-Body Database
  release: Orbits and covariances of December 2026
  usage_rules: Public NASA/JPL data.
known_check:
  date: '2026-12-31'
  sources:
  - Skydex
  - Zenodo
  - arXiv
  - SIMBAD (mirror, data to 2026-10-14)
  result: No earlier report found, apart from the work credited in the text.
reported_to: not yet
---

## Plain-language summary
Four known asteroids travel in step with Vesta or Ceres and seem to loop around them, although they really orbit the Sun. The gravity of the larger body holds them there for tens of thousands of years.

## Introduction
Christou and Wiegert (arXiv:1110.4810) found one current quasi-satellite of Ceres, (76146), and none of Vesta. The number of known asteroids has grown several-fold since then.

## Methods
I searched 1,604,100 orbits and tested the best cases with 21 versions of each JPL orbit, which cover its uncertainty and the push of sunlight, for 500,000 years in both directions. The rule was fixed beforehand: at least 90% must be captured now and stay so for 20,000 years. A separate code then ran 128 versions of each orbit for 130,000 years both ways. As a control I removed the mass of the host. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
All 21 versions of all four are captured now, and so are all 128 in the larger run. There the earliest escape is 32,000 years ahead, for 2015 RN81, although 95% of its versions stay for 100,000 years. With the host mass removed none keeps oscillating. The known case (76146) also passes both.

## Discussion
Others discovered the asteroids; the new part is the link to their hosts. The orbits are mildly chaotic, so the dates are estimates, and the push of sunlight has not been measured for any of the four. Two other candidates, 2025 TA4 and 2008 RE125, failed the test. A repeat by an independent group would confirm it.

## Corrections
2026-12-31: telescope pictures, a clearer chart where needed, and quick facts added. The claim is unchanged.
