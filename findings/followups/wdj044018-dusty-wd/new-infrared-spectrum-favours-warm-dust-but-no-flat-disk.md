---
parent: wdj044018-dusty-wd
id: new-infrared-spectrum-favours-warm-dust-but-no-flat-disk
title: "417 SPHEREx images show a warm glow at about 770 K, and a hidden galaxy is unlikely"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "The infrared excess is real and starts near 2.6 microns. Below that the star is an ordinary white dwarf, so a hidden galaxy would have to be extremely red. We estimate a chance below 1% for one in the whole search. A flat dust disk is too faint by more than a factor of 2."
reproduce:
  command: cd findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/run.sh
      label: "Runs every test"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/sph.py
      label: "Fetches the SPHEREx cutouts"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/cw.py
      label: "Neighbours from CatWISE"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/catwise.csv
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/sphot.py
      label: "Light at the star, at other stars and at blank places"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/sphot.csv
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/spec.py
      label: "Mean spectrum"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/spec.txt
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/spec.csv
      label: "The same as a table"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/extra.py
      label: "Visits, temperature, energy, flat disk"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/extra.txt
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/tap.py
      label: "Gaia archive queries"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/wdg.csv
      label: "Comparison white dwarfs"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/wdcal.py
      label: "Their AllWISE brightness"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/wdw.csv
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/wdvhs.py
      label: "Their VHS brightness"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/wdv.csv
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/sed.py
      label: "Extra light in Y, J, Ks, W1, W2 and W3"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/sed.txt
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/irsa.py
      label: "Fetches WISE tables"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/vhs.py
      label: "Fetches VHS tables"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/vhs_me.csv
      label: "VHS row of the star"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/count.py
      label: "Background sources that could imitate the excess"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/count.txt
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/visits.py
      label: "WISE brightness by visit"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/neo.txt
      label: "Its output"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/p_spec.csv
      label: "Plot: SPHEREx"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/p_phot.csv
      label: "Plot: VHS and WISE"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/p_mod.csv
      label: "Plot: star plus warm body"
    - path: findings/followups/wdj044018-dusty-wd/code/new-infrared-spectrum-favours-warm-dust-but-no-flat-disk/p_star.csv
      label: "Plot: star alone"
  data_inputs: "SPHEREx DR1 and QR3 images, VHS and AllWISE catalogues, NEOWISE single exposures, Gaia DR3 white dwarfs"
plot:
  mode: scatter
  x_label: "Wavelength (microns)"
  y_label: "Brightness (mJy)"
  series:
    - label: "SPHEREx, 417 images"
      color: "#C2410C"
      style: points
      points:
        - [0.845, 0.15485]
        - [1.035, 0.12846]
        - [1.26, 0.10702]
        - [1.525, 0.10247]
        - [1.825, 0.07202]
        - [2.21, 0.07043]
        - [2.61, 0.08973]
        - [3.0, 0.10096]
        - [3.4, 0.12497]
        - [3.725, 0.13514]
        - [4.025, 0.15942]
        - [4.325, 0.17212]
        - [4.75, 0.17042]
    - label: "VHS and WISE"
      color: "#2855A7"
      style: points
      points:
        - [1.02, 0.1316]
        - [1.25, 0.09]
        - [2.149, 0.0673]
        - [3.353, 0.1113]
        - [4.603, 0.2043]
    - label: "White dwarf plus 770 K body"
      color: "#444444"
      style: line
      points:
        - [0.8, 0.1431]
        - [0.9, 0.13888]
        - [1.0, 0.13212]
        - [1.1, 0.12215]
        - [1.2, 0.11182]
        - [1.3, 0.10229]
        - [1.4, 0.0932]
        - [1.5, 0.08577]
        - [1.6, 0.0798]
        - [1.7, 0.07516]
        - [1.8, 0.07177]
        - [1.9, 0.06943]
        - [2.0, 0.0682]
        - [2.1, 0.06807]
        - [2.2, 0.06896]
        - [2.3, 0.07017]
        - [2.4, 0.07227]
        - [2.5, 0.07523]
        - [2.6, 0.07894]
        - [2.7, 0.08327]
        - [2.8, 0.08813]
        - [2.9, 0.09341]
        - [3.0, 0.09902]
        - [3.1, 0.10483]
        - [3.2, 0.1108]
        - [3.3, 0.11685]
        - [3.4, 0.12293]
        - [3.5, 0.12878]
        - [3.6, 0.13458]
        - [3.7, 0.14027]
        - [3.8, 0.14581]
        - [3.9, 0.15119]
        - [4.0, 0.15637]
        - [4.1, 0.16133]
        - [4.2, 0.16606]
        - [4.3, 0.17055]
        - [4.4, 0.17495]
        - [4.5, 0.17913]
        - [4.6, 0.18303]
        - [4.7, 0.18666]
        - [4.8, 0.19021]
        - [4.9, 0.19366]
        - [5.0, 0.19684]
    - label: "White dwarf alone"
      color: "#9CA3AF"
      style: line
      points:
        - [0.845, 0.1431]
        - [1.035, 0.12997]
        - [1.26, 0.10629]
        - [1.525, 0.08288]
        - [1.825, 0.06558]
        - [2.21, 0.05055]
        - [2.61, 0.03817]
        - [3.0, 0.03017]
        - [3.4, 0.02431]
        - [3.725, 0.02022]
        - [4.025, 0.0173]
        - [4.325, 0.01497]
        - [4.75, 0.0132]
evidence:
  - label: "SPHEREx excess, 2.4 to 5.05 microns"
    value: "6 to 10 sigma in each of 7 bins (417 images; the entry had 60)"
  - label: "Extra light at 1.26 microns"
    value: "0.001 ± 0.006 mJy, against 0.19 mJy at 4.6 microns"
  - label: "Temperature of one warm body"
    value: "770 K (740 to 800 K)"
  - label: "Chance of a background source as bright, whole search"
    value: "0.3% within 0.16 arcsec, 0.9% within 0.26 arcsec"
  - label: "Flat opaque disk at 4.6 microns"
    value: "at most about 0.08 mJy; seen 0.19 mJy"
---

## Findings

**The infrared excess is real and looks like warm dust. A hidden galaxy behind the star is possible but unlikely. A simple flat dust disk does not work.**

**1. A much better spectrum.** SPHEREx now has 417 images of this place. The entry used 60. We measured the light in all of them and compared it with ordinary white dwarfs of the same Gaia colour.

| Wavelength (microns) | Light seen (mJy) | White dwarf alone | Extra light |
|---|---|---|---|
| 1.04 | 0.129 ± 0.010 | 0.130 | -0.002 (0 sigma) |
| 1.26 | 0.107 ± 0.006 | 0.106 | 0.001 (0 sigma) |
| 1.83 | 0.072 ± 0.010 | 0.066 | 0.006 (1 sigma) |
| 2.21 | 0.070 ± 0.009 | 0.051 | 0.020 (2 sigma) |
| 2.61 | 0.090 ± 0.008 | 0.038 | 0.052 (6 sigma) |
| 3.40 | 0.125 ± 0.012 | 0.024 | 0.101 (8 sigma) |
| 4.03 | 0.159 ± 0.015 | 0.017 | 0.142 (9 sigma) |
| 4.33 | 0.172 ± 0.016 | 0.015 | 0.157 (10 sigma) |
| 4.75 | 0.170 ± 0.018 | 0.013 | 0.157 (9 sigma) |

The excess is there in each of the three SPHEREx visits. It agrees with the entry and with WISE.

**2. The near-infrared survey VHS shows a bare white dwarf.** The entry did not use these data. Magnitudes are 17.99 in Y, 18.09 in J and 17.50 in Ks. After we subtract an ordinary white dwarf, the extra light is 0.0 sigma in Y, -1.9 in J and +1.0 in Ks. It is 27 sigma in W1 and 34 in W2.

**3. The temperature.** One warm body at 770 K (740 to 800 K) fits SPHEREx, VHS and WISE from 0.8 to 4.6 microns (chi-square 14.7 for 16 points). SPHEREx alone gives 830 K, VHS with WISE gives 670 K, and the entry has 705 K. At 11.6 microns this body gives 0.15 mJy, but WISE saw 0.51 ± 0.13. So there may also be cooler dust. That WISE detection is only 4 sigma.

**4. A hidden galaxy is unlikely.** The entry could not rule this out and gave a chance of 2 to 4% within 0.16 arcsec and 7 to 11% within 0.26 arcsec. It scaled this from five blends of all brightnesses. We counted real sources in 9.4 square degrees around the star instead. For the full search of 13,930 white dwarfs we get:

| Background sources that count | Per square degree | Chance within 0.16 arcsec | Within 0.26 arcsec |
|---|---|---|---|
| As bright as the excess in W2 (± 0.4 mag), W1-W2 above 0.8 | 38 | 0.3% | 0.9% |
| Also W1-W2 like the excess (± 0.3) | 12 | 0.1% | 0.3% |
| Also as faint in Ks as the excess | 8 | 0.07% | 0.2% |

The real chance is lower still. The hidden galaxy must also give almost no light at 1.0 to 1.3 microns, and VHS is not deep enough to count such sources.

**5. A flat disk is too faint.** A flat, opaque disk of dust, seen face on, can give at most about 0.08 mJy at 4.6 microns around this star. That needs dust as hot as 1,800 K at the inner edge. With 1,400 K it is 0.06 mJy. We see 0.19 mJy. The extra light is about 12% of all the light of the star. The entry found the same number and the same problem. So the dust must reach high above the plane, or surround the star in a cloud. This is unusual, and it is the best remaining argument for a hidden galaxy.

## Controls

- **Blank sky.** We ran the same measurement at 14 empty places in the same images. The mean is between -0.003 and +0.003 mJy in all bins. We used the scatter between these places as our error when it was larger.
- **Ordinary stars.** Seven stars of similar brightness give 0.98 ± 0.04 of their WISE brightness at 3.35 microns.
- **Reference white dwarfs.** The expected colours come from 362 white dwarfs with VHS data and from bright ones with clean AllWISE data (58 in W1, 22 in W2).
- **Neighbours.** The stars 13 and 20 arcsec to the west were fitted together with the target.
- **Ten years of WISE.** The brightness is steady: chi-square 29 and 26 for 20 degrees of freedom in W1 and W2. This fits dust and a galaxy alike.

## Limits

- The counts say how rare a chance alignment is. They do not say how rare such a bright, thick dust cloud is around a white dwarf of 8,000 K. A fair comparison needs both.
- Galaxies cluster, and our field is only 9.4 square degrees. The counts can be off by some tens of percent.
- The position of the infrared light was not improved. We used the limits of the entry.
- W2 is about 20% brighter than SPHEREx at the same wavelength (2 sigma).
- We found no spectrum of this star in SDSS DR17.

## Next steps

- An optical spectrum with the calcium lines at 3934 and 3968 Angstrom. Calcium in the star would show that it swallows rocky dust.
- An image at 3 to 4 microns with a sharp telescope, to see if the warm light sits exactly on the star.
