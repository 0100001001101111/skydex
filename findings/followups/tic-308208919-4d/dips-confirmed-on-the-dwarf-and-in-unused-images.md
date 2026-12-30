---
parent: tic-308208919-4d
id: dips-confirmed-on-the-dwarf-and-in-unused-images
title: "The 4.28-day dips are confirmed on the dwarf and in images the search never used"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We measured the dips again from the raw TESS images: 9.3 sigma, in all six sectors, centred on the dwarf. Images left out of the search show them too. They are probably slightly deeper, 4.3 to 5.0%. It remains a candidate until seen from the ground."
reproduce:
  command: cd findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/gettc.sh
      label: "Downloads the TESS images"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/tap.py
      label: "Helper: Gaia archive query"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/ep.py
      label: "Downloads the Gaia readings"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/maps.py
      label: "Light changes at every pixel"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/maps_kern.py
      label: "Helper: spot fit"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/dip.py
      label: "Depth, sectors, other phases, map"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/dip.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/unused.py
      label: "Images the entry left out"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/unused.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/more.py
      label: "Timing and shape"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/more.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/centre.py
      label: "Position of the lost light"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/centre.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/scale.py
      label: "Depth scale on known stars"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/scale.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/plant.py
      label: "Planted dips"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/plant.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/bls_c.txt
      label: "Blind search, C code"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/blind.py
      label: "Blind search"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/blindsum.py
      label: "Summary of the blind search"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/blind.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/rival.py
      label: "Rival signals tested alike"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/rival.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/gaia.py
      label: "Gaia readings of similar dwarfs"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/gaia.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/nights.py
      label: "Dips to watch from the ground"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/nights.txt
      label: "Its output"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/plot.py
      label: "Plot data"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/p_dip.csv
      label: "Plot: at the dip"
    - path: findings/followups/tic-308208919-4d/code/dips-confirmed-on-the-dwarf-and-in-unused-images/p_half.csv
      label: "Plot: half an orbit later"
  data_inputs: "TESS full-frame images, sectors 2, 29, 69, 96, 106, 107; Gaia DR4 epoch photometry; light curves of the entry"
plot:
  mode: scatter
  x_label: "Minutes from the predicted mid-dip"
  y_label: "Light (%)"
  series:
    - label: "At the dip"
      color: "#C2410C"
      style: points
      points:
        - [-84.0, 99.09]
        - [-76.0, 100.67]
        - [-68.0, 99.76]
        - [-60.0, 99.78]
        - [-52.0, 98.98]
        - [-44.0, 100.83]
        - [-36.0, 98.26]
        - [-28.0, 99.94]
        - [-20.0, 99.76]
        - [-12.0, 96.56]
        - [-4.0, 96.62]
        - [4.0, 94.75]
        - [12.0, 97.33]
        - [20.0, 100.31]
        - [28.0, 99.55]
        - [36.0, 100.32]
        - [44.0, 101.69]
        - [52.0, 98.83]
        - [60.0, 98.62]
        - [68.0, 97.1]
        - [76.0, 99.46]
        - [84.0, 99.52]
    - label: "Half an orbit later"
      color: "#2855A7"
      style: points
      points:
        - [-84.0, 99.51]
        - [-76.0, 100.2]
        - [-68.0, 101.34]
        - [-60.0, 98.87]
        - [-52.0, 100.88]
        - [-44.0, 98.12]
        - [-36.0, 100.0]
        - [-28.0, 99.35]
        - [-20.0, 99.66]
        - [-12.0, 101.51]
        - [-4.0, 100.38]
        - [4.0, 100.53]
        - [12.0, 98.98]
        - [20.0, 101.76]
        - [28.0, 100.59]
        - [36.0, 101.17]
        - [44.0, 101.3]
        - [52.0, 100.08]
        - [60.0, 100.11]
        - [68.0, 99.49]
        - [76.0, 100.8]
        - [84.0, 101.93]
evidence:
  - label: "Strength of 36 dips"
    value: "9.3 sigma; best of 1,000 other phases 3.2"
  - label: "Images the search never used"
    value: "5.7 +- 1.3% deep (4.2 sigma); 0 of 1,980 other phases as strong"
  - label: "Depth"
    value: "5.0 +- 0.5% (TESS, here), 4.3 +- 0.5% (one Gaia reading)"
  - label: "Position of the lost light"
    value: "0.1 pixels from the dwarf, 90% error 0.3 pixels"
  - label: "Blind search"
    value: "4.277483 days; 1 of 133 other places stronger, from one sector only"
---

## Findings

**The 4.28-day dips are real as far as TESS can tell, and they come from the place of the dwarf. They also appear in images that the search never used, and one Gaia reading supports them. They are probably a little deeper than published. It is still a candidate: nobody has seen a single clear dip from the ground.**

We made our own light curves from the raw TESS images of all six sectors, with the entry's period and times held fixed.

| | Here | Entry |
|---|---|---|
| Strength of all 36 dips | 9.3 sigma | 9.9 sigma |
| Best of 1,000 other phases | 3.2 sigma | 2.9 sigma |
| Depth (0.4 hour box) | 5.0 ± 0.5% | 3.9 ± 0.4% (its second measurement) |
| Period, blind search | 4.277483 days | 4.277488 days |

**1. Every sector shows the dip.**

| Sector | 2 | 29 | 69 | 96 | 106 | 107 |
|---|---|---|---|---|---|---|
| Depth (%) | 6.2 ± 1.4 | 6.2 ± 1.2 | 6.3 ± 1.2 | 5.0 ± 1.6 | 4.4 ± 1.2 | 2.8 ± 1.2 |

The dips of 2018 and 2020 (sectors 2 and 29) and those of 2025 and 2026 (96 to 107) come at the predicted time within 3 minutes.

**2. Unused images.** The entry's search left out images with a bright sky. Eleven dips fall in them. In our light curve those images alone give 5.7 ± 1.3% (4.2 sigma). None of 1,980 other phases does as well. This is the best TESS evidence, because these images had no part in finding the signal.

**3. Position.** We measured the dip at every pixel around the dwarf. It is strongest on the dwarf itself (10.0). At 504 places more than 2 pixels away the best is 3.7. The lost light is centred 0.1 pixels (2 arcsec) from the dwarf, and the 90% error is 0.3 pixels (7 arcsec). This cannot rule out the active galaxy 6 arcsec away. The Gaia reading below does that better.

**4. Gaia.** The faint reading of 29 May 2017 is there: 4.3 ± 0.5% low, 0.12 hours from mid-dip. We asked how often this happens to similar stars. Among 8,004 good readings of 119 quiet red dwarfs, 25 are more than 3.5% low (1 in 320). So one such reading among 97 is not rare by itself. What counts is its time: a dip covers only 0.4% of the orbit. The next reading, 1.8 hours later, is normal again.

**5. Depth and size.** The entry's second measurement assumes a star image that is a bit too sharp. On two isolated stars of known brightness its formula finds only 91% of the light on average (80 to 98%, depending on the sector). Corrected for that, its 3.9% becomes about 4.3%. This equals the Gaia value. Our own 5.0 ± 0.5% is corrected in the same way. Scaled from the entry's 2.8 Earth radii for a full crossing, 4.3 to 5.0% means about 2.9 to 3.1, so the size hardly changes. We did not test the scale of the entry's main light curve, which gives 4.0 ± 0.5%.

## Controls

- **Blind search, periods of 1 to 10 days.** The dwarf gives 4.2775 days at once (8.1). The next period range reaches 5.7. We ran the same search at 133 quiet places in the same images. One of them is stronger (9.4 at 6.755 days), but nearly all of it comes from sector 107. The others stay below 7.1.
- **Is the signal spread over all sectors?** The weakest sector of the dwarf has 2.9 sigma. None of the 133 places reaches more than 2.5. Without its three strongest dips the dwarf keeps 7.7; the best other place has 6.6. We chose these two tests after seeing the rival.
- **Planted dips.** We put 4.00% dips into the raw images at 18 places. We get 3.89 ± 0.01% back.
- **A mistake of ours.** Our first version took out slow changes in time before the sky. During steady ramps of the sky this erased the signal, and the unused images showed only 1.1 sigma. After we changed the order they show 4.2. All numbers here are from the corrected version.

## Limits

- **TESS alone does not settle it.** A curve through our 133 places gives a chance of about 1 in 900 for one star to show such a signal by accident. The entry searched 1,630 stars, so an accident somewhere would not be surprising. That estimate is pessimistic, because it includes the one-sector rival. The entry finds 8% with shuffled light curves. The unused images and Gaia carry the case beyond that.
- We use the same TESS images as the entry. Only our method is independent.
- The Gaia support is a single reading. A second one, 0.36 hours after a mid-dip, is normal (−0.4 ± 0.9%). That fits a dip that ends after about 16 minutes, as in the graph.
- Gaia's red band shows 2.5 ± 1.4% in the same reading. This is too uncertain to test the colour of the dip.
- We did not test whether a faint pair of stars hides closer than Gaia can see, and we did not repeat the size fit.

## Next steps

One dip watched from the ground in red light would settle it. We checked the dates of the entry and they are right. It misses a very good one: **16 June 2027, 02:20 UT, from South Africa**, with the star at 50° in a fully dark sky. On 21 May 2027 at 10:26 UT the star stands at 53° in Chile, at the start of dawn. The other good dates are 8 January at 19:59, 17 May at 03:47, 11 June at 19:41 (Australia) and 20 June at 08:59 (Chile). Each is uncertain by about 4 minutes.
