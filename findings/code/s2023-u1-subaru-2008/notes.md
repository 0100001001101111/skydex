# The CFHT test for S/2023 U 1

**July 18, 1999 UT** · CFH12K · R · program 99IC10 · exposures 497266, 497270, 497274 and 497278. Each exposure lasted 480 seconds. The predicted displacement between the first and last midpoints is 10.66″.

## Replay

Run `python3 check.py` from this directory for the original orbit checks and the arithmetic behind the 1999 timing and field comparisons. It uses the Python standard library.

For an independent replay from detector data with NumPy, SciPy and Astropy, run `python3 cfht1999.py WORKDIR`. It obtains FITS extension 11 (physical CCD 5) for each exposure from the Canadian Astronomy Data Centre and writes the comparison tables in WORKDIR. It reuses existing files named like `497266_11.fits`. It validates the shutter times, detector and pixel hashes. CADC sometimes changes the FITS creation date, so the code checks the array as little-endian 32-bit floats. The measurements provided here start from fixed plate solutions, star profiles and ephemerides. Rebuilding the orbital integrator and fitting the plate solutions are outside this replay.

## Positions and timing

The primary test uses the original 20-observation state in orbit.json, unchanged. I propagated that state from MJD 60252 TDB to the four UTC midpoints for Maunakea (568), including light travel time. The comparison holds the short exposure trails fixed. The forecast table uses degrees and arcsecond offsets east and north. Its labels identify distinct tests.

| Model | Inputs |
|---|---|
| skydex | Original 2008 and 2021–25 state |
| refit20 | Same 20 positions fitted again with the current propagator |
| plus07 | Refit with two additional Subaru estimates in October 2007 |
| plus04 | Also includes two CFHT estimates from September 2004. Origin for the offset columns |
| previous | Earlier reference from the JPL ura117 kernel |

I had already inspected this field using the longer arc. Testing the archived state is a retrospective check. I chose no offset from the 1999 image. The 2004 and 2007 estimates belong to comparison fits only. The tests are correlated.

In cf_frames.csv, x and y are zero-based detector pixels. The two rows of J convert east and north arcseconds to pixel displacements by right multiplication. The star counts and median leave-one-out plate residuals are based on Gaia DR3. Each cf_psfs.csv block gives a normalized 33 by 33 empirical star profile for one exposure. I used these profiles to fit the stationary sky jointly across the four images. The moving filter includes the trail expected during each exposure. Masked pixels and detector edges limit the available comparison area.

The unnormalized responses in cf_times.csv have exposures as rows and predicted positions as columns, in time order. Sum one entry per row and per column to compare all 24 assignments. The diagonal gives the true order. Each row also favors its own position. This additional test was noticed during inspection. It was applied to the comparison positions too.

## Field comparison

The score subtracts the local median and divides by 1.4826 times the median absolute deviation. I shifted the whole path on a 1.6″ lattice within 16″, excluding shifts shorter than 4.8″. Every combination of frame and position must have usable pixels. The local table begins with the unshifted track. Of 291 usable shifts, 6 scored at least as high and 2 of those also had four correct row maxima.

I repeated this at distinct sites across the detector using the same four images. The comparison excludes the patches containing the test position and the control position of Trinculo. One additional patch had fewer than 150 usable shifts. Among the other 118 patches, 655 of 31,476 shifts reached +2.449 and 608 reached the opposite tail. Of the 655 high scores, 87 also had four correct row maxima. Shared pixels, shared sky subtraction and inspection of multiple solutions prevent interpreting those counts as a discovery probability.

Trinculo was predicted separately from JPL ura117 on these same exposures. The two motion maps use identical grayscale limits. In cf_maps.csv the rows give north offsets and the numeric column headers give east offsets in arcseconds. The origin marks each prediction. In cf_scores.csv the indices 1 through 4 denote chronological frames. The sky fit is repeated for every split and omission.

## Search for a second night

The July CFH12K coverage table gives seconds of arc inside the nearest detector edge. Negative values are outside. Header estimates screen distant fields. The four positive cases have Gaia plate solutions. The other archive searches covered accessible records, with dates and fields summarized in archive_search.csv. Rounded sky coordinates from archive headers alone do not establish detector coverage. The two representative NTT exposures from 9 October were checked on the pixels against Gaia. The forecast fell about 262″ outside. The later PS1 and Legacy Survey images are checks for fixed light at the four positions. They have different depth and seeing and do not establish the absence of faint background sources.

The 14 rows in prospero_fields.csv use the observing times and positions of Prospero from [MPC observation data](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/get-obs/) for S/1999 U 3, reference 38967. Stations 675 and 695 are Palomar and Kitt Peak. The table lists the predicted position of S/2023 U 1 and the offset from the measured position of Prospero, with positive values east and north. The other-orbit column gives the change relative to the longer fit. Midpoints of the original frames could differ from the observation times in the record. These are leads for retrieving images. No additional U 1 detections enter this table.

The nightly comparison table preserves weaker results too. Its 1997 row uses a single frame, 1999–2003 and 2005 use the earlier Gaussian filter, 2004 uses the forecast through 2007 and later, and 2007 uses the original 20-position state. The October 5, 2002 score is excluded because it collapses in the second half and under a different sky subtraction. Scores from different reductions are not interchangeable.

## Credit

The 1999 headers name Kavelaars, Gladman, Holman and Petit. The Canada-France-Hawaiʻi Telescope is operated by the National Research Council of Canada, France’s CNRS through INSU, and the University of Hawaiʻi. The Canadian Astronomy Data Centre supplied the CFHT data. Other comparisons use public Subaru, CTIO and ESO archives, Gaia DR3, Pan-STARRS and the DESI Legacy Imaging Surveys. The 2004, 2005 and 2007 results are supporting measurements. The 2008 observation files are unchanged.
