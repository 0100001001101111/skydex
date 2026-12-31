# S/2023 U 1 in 2004, 2005 and 2007

Run check.py with Python 3 to verify the counts, epochs, central pixels, orbit summaries and comparison tests from the tables. Run early_plot.py with NumPy and Matplotlib to draw the six maps. Both use files in this directory. Repeating the image reductions requires the archive exposures in early_frames.csv.

## From images to positions

Times are UTC at the midpoint of each exposure. Angles are topocentric RA and declination in degrees. Offsets are east and north in arcseconds. The CFHT product ID ends in p. Its detector column is the MegaCam extension used here. For Subaru the frame ID includes the last detector digit. The two cameras are MegaCam and Suprime-Cam.

The six nights contribute 145 of 148 exposures to the fixed tests. Each score samples a stack along the orbit at the exposure times. It is measured relative to local comparison tracks, in units of background scatter estimated from the median absolute deviation. The image masks, filters and noise vary. For instance, 83 of 7,975 valid translations on August 2 alone matched the score of +4.28. Use the empirical comparisons when interpreting the numbers.

* September 2004. I fit the stationary sky in Fourier space, masked outliers and coadded the remaining response to a moving point source. The prediction uses the two October 2007 detector positions in addition to the 20 observations in orbit.json. The 2004 data had been examined with other orbits. See early_models.csv for the effect of changing the forecast.
* August 2005. I used the unchanged state in orbit.json to calculate the position and motion at each shutter midpoint. I registered the images to a common sky, removed a smooth background and fitted the shared stationary sky in Fourier space. The moving template uses Gaussian seeing and the trail during each exposure. Each split and single-frame omission refits the sky. I reversed the order of the predicted positions for the control. The reverse score uses the same scatter without subtracting the comparison median.
* October 2007. I sampled archived stacks on detector 5 at the predicted position and angular rate. These peaks were originally identified in a wider search. I also reduced the detector images again using nearby exposures as references. The same photons enter both reductions. On October 17 the second half of the catalogue stack failed its support check. The detector reduction gives +1.78 there for the second half and +2.45 for the full night. In october_native.csv, local_peak allows a search within 0.77″. The fixed score is in the score column.

In early_frames.csv, predicted_ra and predicted_dec give the fixed test path. In early_maps.csv, each row runs from negative to positive east offset, with zero in the middle. The step is in arcseconds in both directions. NA marks missing data. early_plot.py displays east to the left. The figure never recenters on a measured peak.

In early_positions.csv, I estimated the displacement of each moving source relative to the track in ref_ra and ref_dec. A quadratic surface around a local maximum gives delta_E and delta_N. The search radii were 0.85″ in 2004, 0.60″ in 2005 and 0.80″ in 2007. The grid_peak column gives the selected grid value. This is a different measurement from the score at the forecast.

For 2004, the centroid reference uses the catalogue pair from 2007. The fixed test uses the detector pair. For 2007, the map uses the catalogue reduction and the centroid uses the detector reduction. For 2005, both use the posted orbit. I evaluated the reference track at the stated epoch and added the measured offset. The epoch uses the supplied frame weights for 2004 and 2007. The 2005 coordinates report the fitted displacement at the mean exposure midpoint under the assumed motion. Extra digits allow recalculation. They do not describe the astrometric precision.

## Orbit records

The archive20 row in early_reference.csv uses the exact state vector in orbit.json. The earlier analysis reported χ² of 29.87. The propagation used here gives 34.50 at that same state and 27.90 after fitting the same 20 observations. I have kept the two calculations separate. All states are Uranus-centred ICRF vectors in au and au/day. The epoch_TDB column is Julian Date, equivalent to MJD 60252.

| State | Measurements used |
| --- | --- |
| published17 | 17 published positions from 2021 to 2025 |
| archive20 | Stored solution with three September 2008 positions added |
| refit20 or 20 | Same observations, fitted again in the later propagation code |
| with07 | 20 plus the two 2007 catalogue positions |
| plus07 or native07 | 20 plus the two 2007 detector measurements |
| plus04 | plus07 plus both 2004 measurements |

The numbers appended to 20 in early_fits.csv give the included nights by integer MJD. In early_residuals.csv, held equals 1 for a night left out of that fit. Its gap gives the length of the prediction error in arcseconds using frame weights over the whole night. The nearest grid value is sampled from the centroid map. The sensitivity_floor values of 0.20″ per axis in 2007 and 0.25″ and 0.40″ in 2004 are assumptions for this fit. The 24-position fit uses neither 2005 nor any pre-2004 data. The ADES files and Find_Orb result refer only to the original 2008 and later work.

## Comparison paths

In early_controls.csv, each trial applies the same offset on both nights in a year. Rows are retained when both scores are valid. Compare the lower score of each pair to the lower target score. Neighbouring offsets overlap.

* 2004 uses an 8.5 pixel grid at 0.187″ per pixel, between 3.5″ and 16″ from the prediction.
* 2005 uses 8,192 displacements drawn uniformly in area from 3.7″ to 11.8″. Both nights use the same random seed, 20090816.
* 2007 uses 8,192 displacements from 3.5″ to 41″, with seed 801830. The first and last columns for the splits in early_scores.csv refer to groups of exposure bins.

The earlier_nights.csv file preserves the original survey, including the plus04 test in 2005 and the Gaussian filter in 1999. The figures on the page use archive20 for both dates in August 2005 and the stellar profiles measured for July 1999.

For the seven usable 2002 and 2003 nights, older_controls.csv gives the sum of scores clipped individually to the range −3 to +3. Trial zero is the prediction. Other rows share an offset across all seven nights. I excluded October 5, 2002 because its signal vanishes in the second half and changes sign with an alternate sky reference. These retrospective tests share observations and search choices. They describe local comparisons, without assigning a discovery probability.
