---
id: roman-orion-38-cold-objects
name: 38 possible lone planets hiding around the Orion Nebula
batch_count: 38
short_description: Cold, dim and without a star. Hubble shows one is young, and most may weigh less than 13 Jupiters
claim: Public Roman images reveal 38 cold, point-like candidates in no list we could check; at an age of 3 Myr, 37 of them would lie below 13 Jupiter masses. A Hubble spectrum confirms one as cold and young.
claim_type: new discovery
kind: brown-dwarf
uat:
- Brown dwarfs
- Star formation
moving: false
discoverer: Sumeet Badgujar (@Haikoitoh)
discovered_date: '2026-12-29'
viewer: sky-map
viewer_data:
  sky_map:
    points:
    - ra: 83.66782
      dec: -4.33444
    - ra: 84.08168
      dec: -5.85699
    - ra: 83.79932
      dec: -5.77926
    - ra: 84.31509
      dec: -4.90743
    - ra: 82.85277
      dec: -5.57036
    - ra: 84.11804
      dec: -6.19249
    - ra: 83.67388
      dec: -4.85203
    - ra: 83.90304
      dec: -5.76664
    - ra: 84.38409
      dec: -6.03739
    - ra: 83.66876
      dec: -4.3266
    - ra: 84.01835
      dec: -4.84759
    - ra: 83.78254
      dec: -4.76138
    - ra: 83.51391
      dec: -5.59214
    - ra: 83.40969
      dec: -5.95858
    - ra: 84.97633
      dec: -5.12907
    - ra: 83.54011
      dec: -5.29964
    - ra: 84.26271
      dec: -5.50767
    - ra: 83.9577
      dec: -4.6733
    - ra: 84.21984
      dec: -5.46411
    - ra: 83.54325
      dec: -4.37287
    - ra: 84.04762
      dec: -6.03154
    - ra: 83.4797
      dec: -5.70105
    - ra: 84.26417
      dec: -5.57743
    - ra: 83.8144
      dec: -5.00574
    - ra: 83.86131
      dec: -5.82019
    - ra: 84.52574
      dec: -5.92848
    - ra: 84.31018
      dec: -4.68284
    - ra: 83.71146
      dec: -5.05585
    - ra: 83.6036
      dec: -5.16816
    - ra: 83.60905
      dec: -5.9571
    - ra: 83.58754
      dec: -5.99827
    - ra: 83.89921
      dec: -4.98968
    - ra: 84.01551
      dec: -6.05107
    - ra: 83.71686
      dec: -6.17237
    - ra: 83.79924
      dec: -5.77204
    - ra: 83.62301
      dec: -4.9719
    - ra: 84.28457
      dec: -5.001
    - ra: 83.58697
      dec: -5.71619
    caption: The 38 unlisted objects.
identifiers: []
reproduce:
  files:
  - path: findings/code/roman-orion-38-cold-objects/paper.pdf
    label: Full paper (preprint, not peer reviewed)
  - path: findings/code/roman-orion-38-cold-objects/catalog.csv
    label: Full table
  - path: findings/code/roman-orion-38-cold-objects/hubble_spectrum.csv
    label: Hubble spectrum
  - path: findings/code/roman-orion-38-cold-objects/mean_spectrum.csv
    label: Mean spectrum
credit:
  observed_by: Nancy Grace Roman Space Telescope, program 1083; Hubble, program 13763; SPHEREx
  measured_by: Roman public source catalogues; own calibration, image checks and spectra
  found_by: Sumeet Badgujar, with Claude (Anthropic)
data:
  survey: Roman WFI, Hubble WFC3, SPHEREx
  release: Roman public data of 8 October 2026; HST program 13763; SPHEREx DR1 and quick release
  usage_rules: Public NASA data. Credit Roman, Hubble, STScI, SPHEREx and IRSA.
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
New images from the Roman telescope show 38 faint, cold points of light around the Orion Nebula that no list had flagged. If they are as young as the nebula, most weigh less than 13 Jupiters and formed without a parent star.

## Introduction
The lightest objects that can form alone set the lower limit of star formation. Deep infrared searches have concentrated on the centre of Orion, and Roman now covers its surroundings.

## Methods
I searched 2.85 square degrees in five filters with a colour index that separates low temperature from dust, Q = (F062 - F106) - 2.4 (F106 - F158) above about 3. I ran the same search on two control fields of 1.1 square degrees, compared positions with images 10 to 20 years older, and inspected all 42 faint candidates. I then searched the main archives for spectra and averaged SPHEREx data for 28 of the objects. Claude (Anthropic), an AI system, did the searches, analysis code and drafting under my direction.

## Results
Between F158 = 17.5 and 19.5 the control fields gave no candidates and Orion gave 77 before cleaning. Of the 42 objects fainter than 19, 38 were in no list we checked. With cloudless Sonora Bobcat models, 37 of the 38 lie below 13 Jupiter masses at 3 Myr, and 26 at 5 Myr. In an older Hubble survey, 19 of 23 objects in the full list show water absorption. An archival Hubble spectrum of J053515.46-050020.7 matches the young M9.5 brown dwarf KPNO 4 and passes both tests for very low gravity. The mean SPHEREx spectrum of 28 others has water bands at 1.4 and 1.9 microns.

## Discussion
From the control fields, 5 to 15 of the 42 are probably impostors, so apart from the one with a spectrum the claim is for the group. The masses depend on the assumed age, and the first Roman calibration drifts by 10 to 15%. The 811 sources of Robberto (arXiv:2612.37584) are brighter and do not include these. Infrared spectra of more objects would settle it.
