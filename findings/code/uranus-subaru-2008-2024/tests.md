# How to read the four orbit tests

The four 2024 tracklets were already reported. The question here is which earlier images belong with them. The original Subaru fits and residual plot remain available as a reference. The MPC ticket numbers are requests for review.

Run `python3 findings/code/uranus-subaru-2008-2024/check.py` with Python 3.10 or later. It checks the supplied positions, prediction errors, grid centers and sums of χ² contributions. It does not refit the orbits or rebuild the stacks. The [original repository](https://github.com/JM12344321/ObjectStorage/tree/52dbaded9e9de8badd140265c974fad95f74c30bba1229105b900c6edbbae836) covers the first three reference fits and the earlier period comparison.

## Which measurements changed?

The original plot uses ten Subaru directions per tracklet. The reference fit to u24112b missed two withheld CFHT positions in September 2004 by 0.160″ and 0.360″. For u24116a the corresponding misses on two Gemini North nights in January 2025 were 0.258″ and 0.154″.

The extended fits replace the December 2024 directions with a position and angular rate for each of two nights, using their covariance. The profiles use 24 and 25 HSC exposures. Counting the original December positions again would duplicate the data. Files with the same date or multiple reductions of a source can share exposures.

- `models.csv` gives 15 solutions. The three expanded fits use the selected archival positions and the December profiles. The six D102 endpoint fits use 2008 and December 2024. The other six test u24108b against two sources with three measurement models. The integer in the test ID is the rounded period. Use the period column for calculations.
- `season_fits.csv` gives a separate six-parameter refit for each omission, starting from the selected solution. Epochs are JD TDB. The states use the Uranus system barycenter, ICRF axes, AU and AU per day. Periods are instantaneous two-body values.
- `omitted_positions.csv` lists the withheld positions and residuals. The rows for the December profiles give the date and center residual only. The 2004 CFHT directions retain the Maunakea code 568 used in these fits. The original table labels the CFHT observations T14. These are the same nights. The two July 2005 observations of u24116a use Cerro Paranal (309). January 2025 and December 2024 form one apparition.
- The new residual columns are computed minus measured, opposite to the original plot. Radial RMS is the square root of the mean squared east and north separation summed per center. Each center counts once. The block χ² values in `model_residuals.csv` include motion terms where fitted. Numeric date tags give the MJD day. Date strings identify observations to the minute.

## u24112b in 2021 and 2024

The orbit fit used the proposed 2004, 2007 and 2008 identifications. The December tracklet informed the original choice of these identifications. Removing December from the numerical fit cannot undo that selection.

I held the predicted motion fixed within each night and fitted a constant east and north offset and amplitude to the native HSC data. Both orbit forecasts are compared to those same two centroids. The 48 frame IDs in `hsc_frames.csv` correspond to 12 exposures on September 8, 2021 and 36 on November 27, 2024. The time in `hsc_transfer.csv` is MJD UTC at Subaru. Directions are in degrees. The raw and adjusted directions are two estimates from the same exposures.

| Date | Fixed score | First half | Second half | Reversed motion |
| --- | ---: | ---: | ---: | ---: |
| 2021-09-08 | 4.22 | 3.28 | 1.83 | −2.81 |
| 2024-11-27 | 5.30 | 6.22 | 2.81 | −1.70 |

The late September half failed the original split test. Artificial sources at r = 27.2 gave small estimated centroid biases. Subtracting them changes the two misses from 0.090″ and 0.282″ to 0.102″ and 0.278″. Only 9 and 19 of 72 injections per night met the localization criterion. The small residuals are conditional on the motion used for the fit.

## What happens in the earlier images?

I removed the whole season before sampling the existing CFHT and Subaru maps at the prediction. Each comparison displaced both nights by the same sky offset, 5–22″ away, and used the lower of the two scores. A match has a lower score at least as high as the lower score at the prediction.

| Tracklet | September 2004 matches / usable shifts | October 2007 matches / usable shifts |
| --- | ---: | ---: |
| u24112b | 0 / 2,048 | 0 / 1,595 |
| u24116a | 0 / 2,048 | 0 / 1,752 |
| u24112c | 1 / 2,047 | No usable pair at the prediction |

The two counts in each pair of `early_images.csv` rows refer to one comparison. The full 2007 stacks for u24112b and u24116a have support, but their October 16 second halves do not. For u24112c even the full October 16 stack lacks support at the prediction. The October 17 score is 1.95. Blank entries mean masked, unsupported or unavailable. Scores are local contrasts. The shifts overlap and cannot give a survey-wide false alarm rate.

Each of the 12 cutouts in `early_grids.csv` has 31 by 31 samples at 0.2″ spacing. The center is the forecast. Plot with north increasing upward and east to the left. The grids cover ±3″, so they show the core of the test, not the 5–22″ comparison region. The earlier `response_grids.csv` includes reversed-motion controls. Blue on the original panels denotes masked pixels.

## Two unresolved identifications

**u24112c.** Remeasuring the ten reference directions gave similar RMS at 1,138 and 947 days (0.117″ and 0.120″). In the earlier 172-exposure comparison the 947-day family ranked first on each of three omissions, with 6 of 1,024 displaced searches matching or exceeding the full score. In the new endpoint fits, the 947.52-day solution comes closest to the four proposed earlier positions. It still misses by 4.12″ RMS. Adding those same positions moves the period to 947.38 days. See `d102_predictions.csv` for all six trials. This comparison tests the proposed early directions, not every possible counterpart in those fields.

**u24108b.** D101 adds less χ² on linkage in all 15 original comparisons. In the original test without September 29, D101 missed by 1.479″ and D31 by 1.230″. The newer table compares total χ² within each measurement model. The profiles use 2008 and 2024 nightly positions and rates. The second variant adds floors of 0.075″ and 0.075″ per hour in quadrature. The third uses six 2008 directions and four original December directions with 0.20″ uncertainty per coordinate. The first two favor D101. The third favors D31. The tested D31 link here has a period near 948 days and uses different December positions from the separate 906-day proposal.
