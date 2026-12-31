# Uranus's inner rings | James Mifflin

I carried out the ζ search and the motion analysis of rings 6, 5 and 4 using archival JWST measurements, with computational assistance from OpenAI Codex. My original records date the α comparison to 9 December 2026 UTC, the ring profiles to 10 December, and the ζ assessment to 15 December. Constance and Elinor were parts of the same investigation. They shared data. The labels sPmi_25 and t2_02 identify search results.

## Reproduce the comparisons

Run `python verify.py` in this directory with Python 3.10 or later and NumPy. The script reads the extracted data, recomputes the main comparisons and checks every point in the plot. It runs offline. The starting point is the measured profiles, response grids and catalog positions. It does not recalibrate the raw detector reads or repeat the original search over orbits.

## Exposures

Use the stems in [exposures.csv](exposures.csv) with `_uncal.fits` or `_cal.fits` at [MAST](https://mast.stsci.edu/). The time columns give light-time corrected TDB seconds since MJD zero. The visit labels give observing dates in UTC. Shutter indices start at zero.

| Key | Observation | NIRCam | Count | Use |
|---|---|---|---:|---|
| F | 2 February 2025 | F150W2 | 10 | ζ and α fit |
| C | February 2025 | F150W, F115W, F070W | 6 | α prediction |
| P | 6 October 2025 | F162M | 10 | ζ comparison, 6/5/4 and α prediction |
| O | 7 October 2025 | F150W2 | 6 | ζ and α fit, 6/5/4 |
| L | 8 October 2026 | F140M | 10 | ζ fit and α prediction test |

The α fit uses F and O. The remaining 26 exposures were excluded from that fit but had been inspected before. For ζ, F, O and L helped select the orbital rate. P helped retain the case. All four visits are retrospective.

The context panel is a 320 by 320 pixel detector cutout from the [October 6 calibrated file](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/jw08975002001_02101_00001_nrca3_cal.fits). F162M is in the pupil wheel. Run `python stamp.py jw08975002001_02101_00001_nrca3_cal.fits` with Astropy, NumPy and Pillow to reproduce it. A single arcsinh stretch displays the rings. Blank pixels are black. This image provides orientation only.

## ζ region

[positions.csv](positions.csv) preserves the four catalog peaks. The circular templates impose a rate. Their apparent radii and longitudes refer to a fit over an entire visit. They are neither instantaneous astrometry nor independent velocity measurements. Angles increase in the direction of orbital motion in the original Uranus equatorial frame. The position scales are working values in km. The trial rate was 1,466.3103 degrees/day. The historical [four-visit fit](four_visit_fit.csv) gives 40,448.61 km for the semimajor axis conditional on the assignments.

For each visit, [verify.py](verify.py) projects a first-order eccentric orbit onto the circular templates at the times in [times.csv](times.csv). Inverting the two-coordinate mapping on P predicts the apparent position on O. Interchanging visits gives the second discrepancy. These share the selected rate. In [october.csv](october.csv), use the catalog row with the full cadence. P_error is the miss at P. The two full-visit errors do not establish 20 km precision.

- **Selection.** Across the original 60 positive proposals, 241 of 28,481 shifted longitudes matched or beat the two-way agreement. The [phase table](phase.csv) reports the historical comparisons, including the opposite sign. The shifts reuse peaks and preserve earlier choices. They do not measure the probability of a moon.
- **Alternating exposures.** [picks.csv](picks.csv) gives the positions found separately in each half. P0 predicts O1 and P1 predicts O0, with reciprocal tests. Of [992 ordered mismatches](pairs.csv) made from 32 background sites, 49 yielded four positions. Among those 49, 25 did as well as the target on the largest miss. Missing positions have blank residuals and an infinite maximum. [Control totals](split_counts.csv) also include planted sources.
- **Detector screening.** Each candidate cell must score at least 1.6 and be a maximum over five radius steps by seven longitude steps. At P the [grid](cells.csv) margin over the strongest neighbor fell from +0.00682 to −0.25710 when positive detector events were screened before background estimation. The [decision trace](peak.csv) shows the neighboring cell also losing to a stronger cell. [Reassignment](checks.csv) found no qualifying P peak within the original 625 km trajectory tolerance. O moved only 27.83 km. All 18 previously recovered [implants](injections.csv) survived at P. Two more passed. Brightness measured at the old position cannot supply a fresh position.
- **Motion.** At L, the [original reduction](path.csv) favors a local circular path at the same mean apparent intercept over the four-visit fit. The score difference is −9.927 and stays negative under all [ten individual omissions](omissions.csv). The [controls](path_power.csv) identify 29/32 imposed eccentric tracks and 30/32 circular tracks at the tested brightness. The detector-screened repeat was incomplete.
- **Shape.** The [shape experiment](shapes.csv) compared points and a particular compact packet of particles at equal brightness. The classifier returned no decision in all 32 trials at 10 nJy. That limitation applies to this experiment. It sets no general limit on the telescope.

## Rings 6, 5 and 4

The [profiles](profile.csv) cover 360° in 0.25° bins. Each row has one normalized brightness residual per ring and visit. Main is October 7. Other is October 6. The profiles already account for the changing geometry of the eccentric ring centers and transport to a common reference. I used mean radii 41,837.092, 42,234.893 and 42,571.124 km and the oblate-planet frequencies in the script.

The graph shows the middle ±12° of the [alignment test](alignment.csv). Zero is the expected rotation. The highest nearby value, +0.10845, is one bin away at −0.25°. The quoted +0.10356 uses zero. The arithmetic mean gives the three profiles equal weight. Their light overlaps on the detector.

The script checks all 1,439 nonzero rotations. For [the stationary and reversal checks](rings_motion.csv) it changes the transport between visits while retaining the fits within each visit. Removing any one 30° sector and renormalizing leaves at least +0.08989. The broader [rotation comparison](rings_rotations.csv) spans two reductions, two geometries and four angular frequency bands. Its fixed-angle and ±2° window counts were 7 and 52. These are archived totals. The script replays the primary profile test. None of these correlated counts is a discovery significance.

## Why I set aside t2_02

At a trial semimajor axis of 44,885.45 km, I tested the extra predictive value of a point source beside α. [The first four compact models](alpha.csv) give gains of +5.13, +5.00, −0.02 and −2.97. Each is twice the difference between the joint and training log likelihood ratios relative to the corresponding background alone. The models allow a time-dependent detector background, then global ring structure, then local dense knots and finally local changes in diffuse light too.

The early 4.03 km estimate was a brightness-equivalent diameter. The [Skydex α limit](https://skydex.org/uranus-hidden-moon-limits-jwst-2025) is a radius at a different orbit under a separate reflectivity assumption. I found no connection to the [proposed wake sources](https://arxiv.org/abs/1610.02376). For background see the [PDS ring table](https://pds-rings.seti.org/uranus/uranus_rings_table.html) and [Voyager ζ analysis](https://arxiv.org/abs/2305.07190).

## Observation credits

This work uses public NASA, ESA and CSA James Webb Space Telescope observations from [6379](https://www.stsci.edu/jwst-program-info/program/?program=6379) and [9482](https://www.stsci.edu/jwst-program-info/program/?program=9482), led by Maryame El Moutamid, and [8975](https://www.stsci.edu/jwst-program-info/program/?program=8975), led by Varun Bajaj. The Mikulski Archive for Space Telescopes at STScI supplied the data. AURA operates STScI under NASA contract NAS5-03127 for JWST.
