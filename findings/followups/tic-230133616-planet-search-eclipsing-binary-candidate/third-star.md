---
parent: tic-230133616-planet-search-eclipsing-binary-candidate
id: third-star
title: "TIC 230133616 probably has a hidden third star, which would make the companion heavier"
kind: follow-up
author: "Maxim Brochin (@brochin5671)"
date: "2026-12-28"
summary: "Gaia DR4 shows signs of a hidden third star in the light of TIC 230133616. If it gives 30 to 50% of the light, the companion weighs about 0.13 to 0.19 Suns, not 0.09. That makes a small star more likely than a brown dwarf, but it is not proven."
evidence:
  - label: "Position scatter"
    value: "0.66 mas of extra scatter along 61 ± 4 degrees and 0.09 mas in every direction, from 67 Gaia DR4 passes. 200 runs with shuffled angles gave nothing close"
  - label: "Gaia's image shape"
    value: "ipd_gof_harmonic_amplitude 1.875 and ipd_gof_harmonic_phase 61.7 degrees. Of 757 similar stars nearby, 31 have an amplitude this high"
  - label: "Companion mass from speeds"
    value: "0.09 Suns (0.07 to 0.11) with no third star, 0.13 (0.10 to 0.16) if it gives 30% of the light, 0.19 (0.15 to 0.23) if it gives 50%"
  - label: "Companion mass from size"
    value: "0.16 Suns (0.15 to 0.17), with or without a third star"
  - label: "Speeds"
    value: "K = 5.4 km/s (4.3 to 6.5), eccentricity 0.20 (0.09 to 0.33), from the same 42 Gaia DR4 speeds as my first entry"
  - label: "Main dips"
    value: "30 full dips between 2019 and 2024, period 23.752981 ± 0.000021 d, scatter 4.2 min with a median error of 4.7 min"
  - label: "ASAS-SN"
    value: "The main dip is 0.71 ± 0.17% deep at the predicted times. No other phase is as deep"
  - label: "Second dip, candidate only"
    value: "Phase 0.441, 219 ± 54 ppm, false-alarm chance 5.7%. It does not pass the 1% mark that I set beforehand"
images:
  figure: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/assets/third-star/third-star.webp
  figure_caption: "Left: the main dip in TESS data, folded on the period. Middle: Gaia DR4's speeds on the same period, with the average taken off. Right: how far each Gaia DR4 pass lies from the expected position, against the direction of the scan."
reproduce:
  command: "uv run --with numpy==2.5.5 --with scipy==1.18.1 python findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/fit.py"
  data_inputs: "TESS-SPOC light curves (MAST), 37 sectors between 16 and 86. Gaia DR4 epoch positions, epoch speeds, all_source_astrometry and ap_rvs. Gaia DR3 gaia_source. ASAS-SN Sky Patrol V3. Star models of Baraffe et al. (2015)."
  files:
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/fit.py
      label: "Position scatter, dip times, speeds and masses"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/fit_output.txt
      label: "Output of fit.py"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/second_dip.py
      label: "Second dip search and fake dips"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/second_dip_output.txt
      label: "Output of second_dip.py"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/asassn.py
      label: "ASAS-SN check"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/figure.py
      label: "Draws the figure (needs matplotlib)"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/measure.py
      label: "Downloads the data and writes the tables (needs astropy)"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/positions.csv
      label: "Gaia DR4 epoch positions"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/image_shape.csv
      label: "Gaia's image-shape values for this star and 757 others"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/speeds.csv
      label: "Gaia DR4's 42 epoch speeds"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/dips.csv
      label: "Times of the 30 full dips"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/fold.csv
      label: "Folded main dip"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/brightness_1.csv
      label: "Half-hour brightness, sectors 16 to 53"
    - path: findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/code/third-star/brightness_2.csv
      label: "Half-hour brightness, sectors 54 to 86"
credit:
  observed_by: "NASA TESS (TESS-SPOC light curves); ESA Gaia; ASAS-SN (Shappee et al. 2014, Kochanek et al. 2017, Sky Patrol V3)"
  measured_by: "Maxim Brochin with Claude (Anthropic)"
---

## The system

TIC 230133616 looks like one star, but its light probably comes from three:

- **The bright star:** an F star, a little hotter than the Sun and about twice as wide
- **The companion:** a small, dim body that crosses the bright star every 23.753 days and blocks 0.6% of the light
- **The third star:** probably there, too close to the others for Gaia to list it separately

In my first entry I treated all the light as coming from one star. That gave a companion of about 0.09 Suns, close to the line between stars and brown dwarfs at about 0.075.

![Animation of the companion crossing the bright star, above the TESS and Gaia data. The data are real. The close-up is to scale if a third star gives 40% of the light. The orbit is a sketch, and the third star's place is unknown.](findings/followups/tic-230133616-planet-search-eclipsing-binary-candidate/assets/third-star/system.webp)

## Signs of a third star

Gaia measured the star's position on 67 passes, each along a different direction. The positions scatter by an extra 0.66 mas along 61 ± 4 degrees, but by only 0.09 mas at right angles to it. The scatter also appears within single passes of about 40 seconds. An orbit is far too slow for that, but two blended stars can do it.

Gaia DR4 gives its own measure of the image shape, and it points the same way. The amplitude is 1.875 and the phase is 61.7 degrees. Gaia's documentation says that a large amplitude means a source that is not round, like a binary or a galaxy. For a close binary, the phase should give the direction between the two stars.

Of 757 stars of similar brightness nearby, 31 have an amplitude this high. Only 1 of the 550 with clean positions (RUWE below 1.2) does.

## What it changes

Light from a third star makes the dip look shallower and the bright star's motion look slower. If it gives 30 to 50% of the light, the companion weighs about 0.13 to 0.19 Suns. Its size, about 0.19 Suns wide, suggests 0.16. Without a third star, the two disagree.

So the companion is more likely a small star than a brown dwarf. That is not proven, since I inferred the third star's share of the light and did not measure it.

## New dips

My first entry used TESS sectors 40 to 86. Sectors 16 to 26 are older and add nine full dips, all on time within the errors. ASAS-SN shows the main dip too, 0.71 ± 0.17% deep at the predicted times.

## A possible second dip

If the companion is a small star, a faint second dip should appear when it passes behind the bright star. The strongest one is at phase 0.441, 219 ± 54 ppm deep. The chance that noise makes one as strong at any phase is 5.7%. I set a mark of 1% before I looked, so it does not pass, and I count it only as a candidate.

A real dip of this size could easily fail my test. Of the fake dips that I added, 18% passed at 200 ppm and 48% at 250 ppm.

## What would settle it

- **A sharp image** from a large telescope could show the third star and measure its light
- **Spectra** over the 23.753 days could separate the stars and give the masses

## Limits

- The masses assume that the third star is about as warm as the bright star, that its speed is steady, and that the bright star weighs about 1.35 Suns.
- I do not know if the third star belongs to the system. It could also be a star in the same line of sight.
- I also assume that the companion crosses the bright star, not the third one.
- Both signs of a third star come from the same Gaia observations. Gaia's documentation warns that the phase is harder to read for stars brighter than about magnitude 13, and this one is 12.6. If Gaia partly separates the two stars, the phase can be off by 90 degrees.
- Gaia DR3 gave an amplitude of only 0.020. DR3's values are that low for most stars nearby, even those with a RUWE above 4, so I use DR4.
- The dip times show no third star, but a wide orbit would not show in them.
- Nobody seems to have reported this system before, going by what I could check. I did not search every catalogue.
  - **28 December 2026, no entry:** VSX, the TESS EB live catalogue, arXiv, OpenAlex, Zenodo, Gaia DR3's binary and variability tables, Prša et al. (2022), Zasche et al. (2022), Kostov et al. (2022), IJspeert et al. (2021), Chen et al. (2020) and Vaessen et al. (2024)
  - **28 December 2026, listed:** Kostov et al. (2025) have it among about 900,000 unvetted targets, with no period, and Green et al. (2023) tested it for a different kind of binary and scored it 0 on a scale of 0 to 1
  - **28 December 2026, not checked:** SIMBAD did not answer, but its IDIA mirror listed nothing within 30 arcsec on 18 December
  - **17 to 19 December 2026:** the catalogues in my first entry, like ExoFOP, the NASA Exoplanet Archive and Gaia DR4's binary tables
