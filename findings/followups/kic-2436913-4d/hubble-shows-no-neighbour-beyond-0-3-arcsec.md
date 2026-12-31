---
parent: kic-2436913-4d
id: hubble-shows-no-neighbour-beyond-0-3-arcsec
title: "Hubble images show no star beside KIC 2436913 that could cause the dip, from 0.3 arcsec outwards"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "The entry had no sharp images. Nine public Hubble images from 2004 to 2025 show the star alone: nothing bright enough to cause the dip stands 0.3 to 1.1 arcsec away. Two faint stars missing in Gaia, at 2.0 and 2.6 arcsec, are at the wrong place. A closer companion can still hide."
reproduce:
  command: cd findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/fetch.sh
      label: "Fetches the images"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/cut.py
      label: "Reads a small piece of a big Hubble image"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/tap.py
      label: "Gaia archive query"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/run.sh
      label: "Runs every test"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/near.py
      label: "Removes the star and searches beside it"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/near.txt
      label: "Its output"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/limits.py
      label: "Comparison stars and planted fakes"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/limits.txt
      label: "Its output"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/field.py
      label: "Stars farther out, colours"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/field.txt
      label: "Its output"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/field_stars.csv
      label: "Places and brightness of the stars"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/place.py
      label: "Faint stars against the place of the missing light"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/place.txt
      label: "Its output"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/p_limit.csv
      label: "Plot: faintest neighbour seen"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/p_full.csv
      label: "Plot: fully eclipsed star"
    - path: findings/followups/kic-2436913-4d/code/hubble-shows-no-neighbour-beyond-0-3-arcsec/p_half.csv
      label: "Plot: half eclipsed star"
  data_inputs: "Hubble images of programmes 10265, 11924, 12116, 12692, 17077 and 17402 (MAST), Gaia DR3 and DR4"
plot:
  mode: scatter
  x_label: "Distance from the star (arcsec)"
  y_label: "Magnitudes fainter than the star"
  series:
    - label: "Faintest neighbour we would see"
      color: "#2563EB"
      style: line
      points:
        - [0.08, 0.0]
        - [0.1, 3.0]
        - [0.12, 4.0]
        - [0.15, 4.5]
        - [0.2, 5.5]
        - [0.25, 6.0]
        - [0.3, 6.5]
        - [0.4, 7.0]
        - [0.5, 7.5]
        - [0.7, 8.0]
        - [0.9, 8.0]
    - label: "Needed for the dip: fully eclipsed star"
      color: "#DC2626"
      style: line
      points:
        - [0.08, 6.23]
        - [0.9, 6.23]
    - label: "Needed for the dip: half eclipsed star"
      color: "#F59E0B"
      style: line
      points:
        - [0.08, 5.48]
        - [0.9, 5.48]
evidence:
  - label: "Images"
    value: "9 from Hubble, 2004 to 2025, three filters"
  - label: "No possible cause"
    value: "from 0.30 to 1.1 arcsec (fully eclipsed star), from 0.20 (half eclipsed star)"
  - label: "Strongest point within 0.6 arcsec"
    value: "1.1 sigma (33 other stars: middle 2.5)"
  - label: "Chance of an unrelated star closer than 0.3 arcsec"
    value: "1.6%, before it also has to eclipse"
  - label: "Faint stars missing in Gaia"
    value: "2.0 and 2.6 arcsec away, 7 to 13 errors from the missing light"
---

## Findings

**The main doubt of the entry was an unseen star right beside this one, because "there are no sharp images". There are: Hubble has photographed this star many times since 2004. We used nine of these images. No star that could cause the dip stands between 0.3 and 1.1 arcsec from KIC 2436913.**

The dip takes 0.32% of the light. A second star can only cause it if it is bright enough: at most 6.2 magnitudes fainter if it is fully eclipsed, and at most 5.5 magnitudes fainter if half of it is covered.

We removed the light of KIC 2436913 from each image with the pictures of other stars in the same image. Then we joined the images and searched what was left. We also planted fake neighbours to learn how faint a star we would see.

| Distance (arcsec) | Faintest fake star found in at least 11 of 12 trials (magnitudes fainter) | Could a cause still hide there? |
|---|---|---|
| 0.10 | 3.0 | Yes |
| 0.15 | 4.5 | Yes |
| 0.20 | 5.5 | Only if more than half eclipsed |
| 0.25 | 6.0 | Only if almost fully eclipsed |
| 0.30 | 6.5 | No |
| 0.40 | 7.0 | No |
| 0.50 | 7.5 | No |
| 0.70 and 0.90 | 8.0 | No |

**The place of the missing light.** The entry measured it 0.3 to 0.6 arcsec west of the star, 1.9 to 2.6 times its error. We find no star there. So this shift is probably a measuring error.

**One very faint point.** At 1.00 arcsec, towards the north, there is a point of light 7.2 magnitudes fainter. It gives only 0.14% of the light. Even if it vanished fully, the dip would be too small.

**Two faint stars that Gaia does not list.** They stand 2.0 and 2.6 arcsec away and are 4.3 and 4.7 magnitudes fainter in red light. The entry tested only Gaia's stars, so it did not test these two. They are bright enough to cause the dip with a deep eclipse. But they are 7 to 13 errors away from the entry's place of the missing light, so they are very unlikely.

**What can still hide.** An unrelated star closer than 0.3 arcsec is unlikely: the images hold 0.056 stars per square arcsec that are bright enough, which gives a chance of 1.6% before we ask that it also eclipses. But a companion that belongs to KIC 2436913 could easily hide. At this distance, 0.2 arcsec is about 800 times the distance from the Earth to the Sun.

**An equal twin is unlikely.** Hubble's colour puts the star on the main line of the cluster stars, within 0.6 of the scatter. Two equal stars should look about 0.15 magnitudes redder, 3.8 times the scatter. Only 4 stars fix that second value, so this is a hint. A small red companion would not show.

## Controls

- **Other stars.** 33 other stars went through the same steps. Within 0.6 arcsec of our star the strongest point is 1.1 sigma. Beside the other stars it is 2.5 sigma in the middle case and 7.1 or less, except for one star with a clear neighbour at 0.18 arcsec, which the method found.
- **Range.** The search went out to 1.1 arcsec, the fakes to 0.9 arcsec.
- **Whole reruns.** The table scales the effect of one fake star per place. So we also planted 24 fakes of 5.5 magnitudes at random places from 0.2 to 0.9 arcsec and ran everything again. All 24 were found.
- **Cosmic rays.** Marks near the star in some images are cosmic rays, because they appear in one image only. We dropped the highest value at each place before joining the images. This also makes the search a little less sensitive.

## Limits

- We set the limit of 6 sigma after we had seen the values of the comparison stars. Three comparison stars lie above it.
- The fakes had the same colour as the star. A red neighbour is easier to see in the red images and harder in the blue one.
- We used the depth of 0.32%. The entry's second value, 0.37%, makes the limits easier to meet.
- We did not measure the Kepler light again, and we did not calculate the chance of 6.5% again.

## Next steps

- The entry's calculation of the chance that this is not a planet can now use a measured limit: no star up to 6.5 magnitudes fainter from 0.3 arcsec outwards. This should lower the part that comes from background stars.
- The two faint stars at 2.0 and 2.6 arcsec should be added to the entry's pixel test.
