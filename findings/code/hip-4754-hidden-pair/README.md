# HIP 4754 Ab | Reproducing the two cool spectra

Run these commands from the root of the Skydex repository using Python 3, NumPy, SciPy, Astropy, requests, Matplotlib and Pillow. The first three use only the attached tables.

```sh
D=findings/code/hip-4754-hidden-pair
python3 "$D/compare_blind.py"
python3 "$D/orbit.py"
python3 "$D/figure.py" --out hip4754.webp
```

To repeat the two-order blind measurement from the [Keck Observatory Archive](https://koa.ipac.caltech.edu/) and the [PHOENIX library](https://phoenix.astro.physik.uni-goettingen.de/data/v1.0/HiResFITS/), use the commands below. Allow about 400 MB of downloads. Only small extracted arrays are retained. The dispersion coefficients and barycentric corrections are supplied as fixed inputs. [BLIND.md](BLIND.md) describes the analysis, its exploratory choices and the shuffled visits.

```sh
python3 "$D/blind_extract.py" --out hip4754-orders
python3 "$D/blind_fit.py" --input hip4754-orders
```

For the original six-order reduction, run the following separately. This route caches the public FITS files.

```sh
python3 "$D/measure.py" --cache hip4754-fits --out hip4754-out
python3 "$D/orbit.py" --input hip4754-out
```

The cache and output directories are local. Numerical results can vary slightly across libraries. With the test environment, two reductions from the same raw files produced byte-identical copies of measurements.csv, profiles.csv and grid.csv. The reported decimals allow comparisons between runs. Several km/s of systematic velocity error are plausible.

## Reading the evidence

- **measurements.csv** gives UT night, mean UTC Julian date, number of science exposures, bright-star velocity, two fitted cool velocities, their simple mean and their separation. All velocities are barycentric in km/s. Blue and red are ordered afresh each night. No period or permanent component label enters the search. Blank peaks on 2004-01-28 mean one blended measurement in the center column.
- **profiles.csv** gives the normalized correlation with one shifted cool template after projecting out the bright template and its derivative. All 161 trial lags per visit are tabulated.
- **grid.csv** gives the two fitted integer lags, single-template lag and percentage reduction in projected squared residuals against a rotation-broadened single star. The full grid spans ±80 pixels with 4.28 km/s per pixel. The separation floor is four pixels. All grid rows force a pair, including the unresolved visit and the reversed-template control. Peak stability is essential.

## Reading the figure

The [waterfall](../../assets/hip-4754-hidden-pair/profiles.webp) stacks six nightly correlation profiles on a common scale. Every row uses the same fixed horizontal velocity window around the independently predicted motion of Ab. The dotted line is zero in that frame. The trace shows the six-order correlation with a cool-star template, with stronger positive correlations filled in. Shape-preserving interpolation joins adjacent samples within each night. Dates are equally spaced for display.

Gold ticks mark the velocities from the two-order blind fit, positioned vertically on the trace for visibility. The right axis gives the separation of the two blind velocities in km/s. The single January mark represents an unresolved blend. See [measurements.csv](measurements.csv) for the original velocities and [blind_estimates.csv](blind_estimates.csv) for the second fit.

## From images to velocities

[frames.csv](frames.csv) identifies 32 science frames of BD +15 150, 16 reference exposures and 52 calibration frames. The original programs were led by Heasley and Prato. For each adjacent position pair, subtract the other exposure to remove the sky. Trace each echelle order quadratically, correct flat-field defects and combine 13 rows with Gaussian weights. The narrow check keeps only the central three rows using the same trace and wavelength registration. GL 402 uses darks from 2003-09-08 in its flat correction. The target uses same-night calibration.

Register atmospheric features against HD 25152, interpolate the shifts for orders 49 and 47, suppress strong atmospheric lines and filter a roughly 15-pixel detector pattern. Use six orders (50 through 45), giving order 49 substantial weight because it is relatively clean. This is a relative velocity analysis. A single nominal dispersion approximates the wavelength scale. Absolute zero points use the velocities of [HD 186760](https://simbad.idia.ac.za/simbad/sim-id?Ident=HD+186760) and [GL 402](https://doi.org/10.1086/340570) corrected to their observing epochs. HD 106516 supplies a second bright-star line shape. Its 15.2-pixel template offset enters only the bright-star velocity.

At every visit, project out the bright star and its slope in each order. Test all pairs of shifted GL 402 spectra with positive coefficients over the grid. Then refine within 2.1 pixels with independent linear amplitudes by order. The single rotating template comparison integrates a limb-darkened rotation kernel over the lag grid (linear coefficient 0.6, projected speeds 0–85.6 km/s). The two-template model has more freedom. Its improvement is descriptive, not a significance level. With the template reversed in wavelength the largest gain is 0.58%. The split nights give 2.34–6.66% with the real template, against 0.16% for January.

The first and last checks use disjoint complete nod pairs. On six-frame visits the middle pair is left out of these checks. The bright template alignment is shared. A separation is retained if both lags stay within one pixel of the full solution in each half and in the three-row extraction. This descriptive criterion was chosen after inspection. Order 49 alone reproduces all five split pairs within one pixel. Without it, four pairs recur and the September blue peak changes. One June peak overlaps the primary. These tests are correlated and give no survey-wide false-alarm probability.

## Independent orbital test

[primary.csv](primary.csv) includes 39 time-tagged velocities from [Latham et al. 2002](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/124/1144) for G33-30 and 21 [Gaia DR4 epoch radial velocities](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&ID=2784436545062394112&RELEASE=Gaia+DR4&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_GAIA) for 2784436545062394112. Add 2455197.5 to Gaia obs_time_rv. The velocities and errors are rounded to four decimal places. Differences between heliocentric, barycentric and UTC epochs are negligible at this precision for the 347-day orbit.

Fit only these 60 primary measurements with a Keplerian curve allowing linear drift of the argument of periastron and separate velocity amplitudes and offsets for the two surveys. The best of 36 starts has a sidereal period of 347.381 days and weighted chi-square 42.22 for 51 degrees of freedom. This is an interpolation model, not a measurement of the origin of apsidal motion.

For the comparison adopt the Gaia velocity zero point and primary-to-secondary mass ratio 0.86351/0.86831 from Gaia DR4 nss_masses. Predict the companion velocity by reversing the primary velocity about the systemic value and scaling the excursion by this ratio. The fitted Keck peaks play no role in this calculation. A simple mean approximates the barycenter only if the two cool stars have similar masses. The RMS over five split visits is 1.10 km/s for the mean, 26.05 for the closer individual peak and 9.41 for the mean relative to its best constant. Including the blend gives 1.21 km/s. The equal-mass approximation is insensitive to rounding the outer mass ratio to unity.

## Credits and scope

The Keck Observatory Archive is run by W. M. Keck Observatory and the NASA Exoplanet Science Institute under NASA contract. Thanks to the original observers and the people of Hawaiʻi for the privilege of observing from Maunakea. This work also draws on ESA Gaia data processed by DPAC, the original radial-velocity observers, CDS SIMBAD and VizieR, and NASA ADS/SciX. AI-assisted extraction and checks reuse the same Keck frames. See [PRIOR.md](PRIOR.md) for what was already known.
