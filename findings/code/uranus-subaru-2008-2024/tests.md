# How to read the four orbit tests

The four 2024 tracklets were already reported. The question here is which earlier images belong with them. The original Subaru fits and residual plot remain available as a reference. The MPC ticket numbers are requests for review.

Run `python3 findings/code/uranus-subaru-2008-2024/check.py` with Python 3.10 or later. It checks the supplied positions, prediction errors, grid centers, sums of χ² contributions and counts of displaced controls. It does not refit the orbits or rebuild the stacks. The [original repository](https://github.com/JM12344321/ObjectStorage/tree/52dbaded9e9de8badd140265c974fad95f74c30bba1229105b900c6edbbae836) covers the first three reference fits and the earlier period comparison.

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

### How often do nearby positions score as well?

I compared six paths in the same two sets of Subaru exposures. In `native_models.csv`, `12plus07_omit24` is the u24112b forecast from 2004, 2007 and 2008. The comparison `10plus07_omit24` drops 2004 and scores +1.57 and +0.65. For u24116a, `CFJ08` uses both 2004 nights, both 2007 nights and six 2008 positions. It scores +2.33 and +4.53. `C15J1608` omits one 2004 and one 2007 night. The two original comparison paths are `10plus07` and `J16F`.

Each row of `native_controls.csv` shifts the path by 3.31–9.65″. The suffixes 21 and 24 denote September 8, 2021 and November 27, 2024. A blank means the shift failed the image support test. All six paths have measurements at 200 September offsets and 174 November offsets. These give 34,800 combinations, including 174 with the same offset both nights.

The joint score for night scores x, y and positive response coefficients a, b is (ax + by) / √(a² + b²). This assumes the same flux on both nights. For each offset pair I took the largest control score over all six paths and both signs on each night. I also counted pairs for which a single path met both individual thresholds. Each pair counts once per comparison.

| Forecast | Joint score | Joint matches / 34,800 | Both nights / 34,800 | Same offset, joint / 174 |
| --- | ---: | ---: | ---: | ---: |
| u24112b with 2004 | 6.75 | 82 | 0 | 0 |
| u24112b without 2004 | 1.58 | 19,901 | 5,976 | 98 |
| u24116a CFJ08 | 5.09 | 452 | 13 | 3 |

The 82 matches use 72 distinct September offsets and only two November offsets. The counts measure local contrast and reuse the same pixels. They do not include the cost of selecting the original candidate or its orbit.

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

## Which December tracklet goes with D101?

Two movers appear at the same four times. The original T09 directions in `december_labels.csv` put u24108a and u24108b about 145″ apart on December 2 and 147″ apart on December 3. The distinction is about the earlier images.

In `identity.csv`, I compare the full three-night 2008 sequences for D101 and D31 against each tracklet. Each fit uses six half-stack directions with correlated errors and two December position and rate profiles. This reduction of the 2008 measurements differs from the nightly profiles in `models.csv`. Each fit has 20 scalar constraints and six state parameters. The table gives the best converged bound fit among the starting solutions tested. Columns old and modern give the separate chi-square contributions. The last eight columns give the standardized December residuals after accounting for covariance. The state is relative to the Uranus system barycenter in ICRF axes, AU and AU/day at the listed JD TDB.

The default 2008 position floor is 0.03″. With extra_floor = 1 the 2008 floors are 0.075″ in position and 0.03″ per hour in rate. The December floors rise from 0.02 to 0.05 in the corresponding units. D101 still favors u24108b by 8.51 to 48.72 in total chi-square.

I also held the first four directions identical across six trials in `endpoints.csv`. This test uses a shared 0.10″ nightly plate error for each pair of 2008 directions. The periods refer to the December epoch. Both early nights use peaks 10-874 and 10-1019. The last digit of the polarity code is n for the two inverted September 29 controls.

| Tracklet | Row | September 29 peak | χ² for 14 degrees of freedom |
| --- | ---: | --- | ---: |
| u24108b | 449 | 10-904 (D101) | 9.75 |
| u24108a | 449 | 10-904 (D101) | 30.56 |
| u24108a | 10004 | 10-2454 | 10.61 |
| u24108a | 10001 | 10-1539 | 17.34 |

The alternate u24108a paths reuse light from both early D101 images. In `shared_light.csv`, A denotes 10001, C denotes 10004, and B denotes 449. In the C rows the first component refers to C. The early A path also uses a tentative 2021 position. The B fit used the early nights. These paths have different prior information.

On 65 and 67 usable exposures the mean A to B distances were 0.26″ and 0.30″, below the 0.82″ and 0.73″ median seeing. In the 01 row for both nights together, columns a and b give the individual profile scores, equal gives equal flux, and peak lets both fluxes vary above zero. Adding A to B improves the squared score by 0.81. I cannot resolve a second early source. September 29 separates the three locations. The scores for B, A and C are +8.86, +4.11 and +2.91 in `late_light.csv`. Each row measures an already selected location.

## November 27, 2024

The November images did not enter the orbit fits. The search is retrospective. Several reductions use the same exposures and the November fields have been inspected before.

I propagated the published models to the midpoint of each HSC exposure at T09. For each prediction I subtracted a stationary scene, accounted for the exposure time and motion in the stellar profile and measured the amplitude at the moving position. A score is the local contrast relative to the median and scaled median absolute deviation at displaced positions. The normalization is estimated separately for each path and subset. The 36 frames split chronologically into 18 and 18 or by pointing into 24 main and 12 interleaved exposures. These two ways of splitting the data overlap.

- `november_frames.csv` gives the image identifiers, UTC midpoints, predicted directions, rates and contributions for the two main solutions. The drop-one check removes one contribution at a time with the background held fixed.
- `november_models.csv` gives scores at fixed positions. Offsets refer to the saved Find_Orb trajectories below. The integration check halves the propagation step. The 2007 alternative for D101 uses the two previously selected October image offsets of node 1474 as additional constraints. Its state appears in `node1474.csv`.
- `november_controls.csv` repeats each prediction on a grid with 1.12″ spacing and radii of 3″ to 8.15″. Offset zero is the forecast. Blank entries lack data or refer to the other CCD. Controls require at least 65% of the available weight. D101 lies near a detector edge. The D101 and D31 comparison uses the two profile solutions. The D102 comparison maximizes over all six endpoint periods at every displacement. With either sign allowed the counts are 0 of 89 and 15 of 148. With positive flux alone they are 0 and 8. The shifts overlap. These counts cannot measure a survey-wide false alarm rate.
- `november_splits.csv` includes reversed motion and the two independent halves of each stack. In `november_grids.csv`, each 25 by 25 field has 0.168″ samples relative to the forecast. Positive offsets point east and north. The center gives the fixed score. `november_peaks.csv` gives the highest pixel within 0.65″ and its position after a local quadratic interpolation. These centroids are checks on the images. No November position enters the astrometry table.

### Replaying the older predictions

`saved_vectors.csv` uses heliocentric equatorial J2000 coordinates, AU and AU/day, JD TT. D101_01 is the ten-direction Find_Orb fit F01 including both December nights. D102_01 through D102_16 use the 2004, 2007 and 2008 material only. All 16 come from the same 947-day family. D102_02 had the smallest earlier December RMS, 0.150″ over four directions. Choosing it used knowledge of December. It is one sensitivity check.

I propagated these vectors with Find_Orb and DE440 without changing their states. `saved_forecasts.csv` gives the T09 directions and December discrepancies. The Y and N rows give the September 8, 2021 and November 27, 2024 map epochs. `registration.csv` samples the registered maps at those coordinates. N and B use the main and interleaved November exposures. Controls use neighboring shifts of 3″ to 20″ on a 0.84″ grid with the same frame count. These maps use a common tracking rate. Their scores differ from those obtained by following each orbit through the individual frames. Neither reference path stands out in September. S/2023 U 1 itself scores only +1.28 there.

For the two reference paths, `november_reference.csv` separates fixed scores from nearby peaks. In `november_transfers.csv` I choose the best of 45 grid points within 0.65″ in one pointing group and measure exactly that displacement in the other. The controls repeat the choice at every usable shift with full grid support in both groups. D101 gives +3.84 and +3.63, with 0 of 79 matches each way. D102 gives +2.57 and +2.41, with 4 of 148 matches each way. Both directions use the same two groups of exposures.

## D102 in the archive

The August 3, 2005 comparison uses the same six states in `models.csv` as November 27. Each uses six September 2008 directions and the two December 2024 position and motion profiles. August and November were excluded from those fits. The dates and the preferred period had been explored before this comparison.

I propagated each state to each shutter midpoint and used the local plate calibration to register the Suprime-Cam frames. I removed the stationary sky at the August 3 positions with August 2 frames. The 947.52-day prediction had seven science frames on CCDs 7 and 9 and ten reference frames covering the same sky. Other period solutions reach different fields with two to nine usable science exposures. The 1,138-day alternative has seven. Different coverage limits the comparison.

I filtered the images at the measured seeing scale and subtracted a broader Gaussian with 3.3 times that width. The stack clips individual responses at ±3.5, weights by inverse noise and seeing width, and divides by the square root of the summed squared weights. I used the median and 1.4826 times the median absolute deviation of shifted stacks for the zero point and scale. These are local contrast scores. Neighboring shifts overlap.

For the 947.52-day orbit, `d102_august_matrix.csv` gives each exposure’s response at each of the seven predicted positions in time order. All seven diagonal values are positive. Nine of 5,040 assignments, including the original, do at least as well. This measures sensitivity to time order. The first three and last four exposures score +1.50 and +2.15 and share the August 2 template. The two CCD 7 frames alone score +0.88. The five CCD 9 frames score +2.56.

Of the 3,072 translations 3.6″ to 12″ away, 3,045 work for the preferred trajectory and 93 equal or beat it. Requiring coverage of all six trajectories leaves 2,458 translations. At 239, at least one trajectory scores as high. I paired each of these translations with each of 148 November shifts and required a single period to clear both observed scores. Of 363,784 combinations, 311 do. Using the sum instead gives 1,409. The same offsets recur in many combinations. This retrospective comparison does not account for the choice of nights or the full search.

### The earlier dates

I varied the September 2008 state along the direction that most changes the September 15, 2004 sky position within the local covariance, refitting the other five directions to the September 2008 and December 2024 data. The two September 2004 map scores together select 947.350 days from 41 trials. The two nights therefore count as selection data. The September 16 score in a separate reduction of the same CFHT exposures is +3.84. The October 17, 2007 Subaru test gives +2.58 with the same trajectory. The September 8, 2010 CFHT halves disagree. The 947.350-day trial and the 947.52-day fit are nearby solutions. The 1,138-day orbit remains in the original table for reference.

The timeline uses the 947.350-day trial, including for November. Its training rows list earlier fitted scores separately. Coverage, masks and sensitivity differ by night. A missing score is not a zero. The table includes 2021 at the fixed map rate and 139 DECam exposures from 2019 and 2023. August 3 is also listed with a seven-frame sky reference for this trial. The six-period comparison uses the larger available reference set for each period.

For 2002, I tested six August nights at CFHT and CTIO and four Subaru nights. On September 1, ten Subaru frames cover the adjusted prediction, including SUPA00117585 near the detector edge. Nine give positive values. The direct stack scores +2.14. A separate reduction using the nine original cutouts and estimating the sky from other times in the same night retains seven contributions and scores +1.42. No August 31 detector in this set covers the September 1 position. In the opposite direction, subtracting September 1 raises August 31 from +0.39 to +2.19, but the stationary test also reaches +1.87. On October 5 the reversed path beats the forward path. On October 6 the stationary path does. I assigned no new positions from these tests.

The accompanying code checks the trial selection, stack arithmetic, assignments and control counts. The tables contain predictions and sampled responses. No new astrometry is inferred from a local maximum.
