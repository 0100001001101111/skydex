# A 1996 test of the second binary in NSV 19992

**Ning Ye (@Atlearia)** · 30 December 2026 · [Existing Skydex finding](https://skydex.org/nsv-19992-second-binary)

Can the motion of the faint spectrum in 2014–15 predict where that spectrum appears in 1996? This follow-up tests a velocity measured relative to the centre of mass of the bright eclipsing pair. Positive means receding. The test uses different photons from the VLT observations and only **one** early night. The inferred companion remains unseen.

## Reproduce the numbers

Run the following in this directory with Python 3.12, NumPy and SciPy. Tested with NumPy 2.3.5 and SciPy 1.17.0. Use a recent NumPy with a matching SciPy. Run Python with assertions enabled.

    python3 audit.py
    python3 forecast.py
    python3 orbit_check.py --scan

1. **audit.py** finds the unrestricted maximum of the 1996 stellar spectrum at +28.009 km/s, the sky at +11.207 and the slit wings at +11.287. It recomputes the plotted stellar trace, resamples the 32 common wavelength blocks, scores all 17 withheld UVES visits and fits the 26-visit orbit.
2. **forecast.py** predicts +29.278 and −12.757 km/s using later data only. It tests starting periods from 19.002 to 19.155 d in 0.009 d steps. It uses no 1996 flux or measured velocity. It compares with the saved predictions after fitting.
3. **orbit_check.py** scans 0.2–500 d with two harmonics, then fits an eccentric orbit locally near 19 d with a constant and a linear trend. The strongest harmonic peak lies near 19.10 d. The Kepler fit gives 19.073520 ± 0.005112 d, e = 0.43831 ± 0.00428 and K = 26.897 ± 0.176 km/s. The internal errors come from omitting each observation in turn. This local trend cannot be extended to 1996.

## From the detector data

Add Astropy and requests. The following optional commands download about 48 MB of AAT and template inputs, then about 102 MB of ESO data to two local folders. Reuse the cache. Omit --fetch to work offline. Tested with Astropy 8.0.3. If an archive changes a product, compare its metadata and checksum before using it. Pick an unused output filename.

    python3 pixels.py --cache aat-cache --fetch
    python3 recover.py --cache uves --fetch --output recovered.csv
    python3 orbit_check.py --scan --recovered recovered.csv

**AAT.** The five detector frames comprise two 1800 s integrations and three quartz flats. The script checks the inputs in aat_manifest.csv, derives the order geometry, fits point-source and uniform-slit profiles and removes the two bright spectra. Without a matching 4511 Å lamp, it starts from the supplied optical shape derived from a 4120 Å lamp (19960607100053). It fits the wavelength solution to the bright pair on alternating groups of four orders and evaluates it on the complementary orders after excluding overlap. The derived calibration.json supplies the shape coefficients, hot-star velocities, exposure geometry and solar control. This yields a relative velocity only. The nominal slit pointing is 6–7 arcseconds from the catalogued position. The recovered bright pair in both frames provides the identity check.

The scan uses a 6500 K PHOENIX template broadened for projected rotation of 7.5 km/s. This temperature is a template choice. The primary method models the uniform sky separately. The score is a weighted cross-correlation after removal of nuisance spectra. For every trial velocity, blocks.csv stores the two sums G (template times residual) and D (squared template) for each of 32 log-wavelength intervals from 4000 to 5231 Å. Both exposures are pooled by wavelength. The plotted score is sum(G) / sqrt(sum(D)). The grid has 201 velocities spaced by 1.5 km/s. Its best bin is +28.5. Parabolic interpolation gives +28.01. The score has no Gaussian significance interpretation.

**Controls.** profiles.csv contains the plotted stellar and uniform-sky scores and the additional tests. Extraction without explicit sky separation gives +24.63. Projecting out a solar template, changing the extraction aperture and masking strong hot lines give +26.71, +27.38 and +26.09. A solar template on the stellar trace also correlates near +27.42. Velocity separation from the sky and spatial checks matter more than template identity. Thirty of 32 blocks favor the signal at the winning grid point. Dropping successive wavelength quarters gives +27.20 to +29.60. Separate integrations peak about 5 km/s apart. Their scatter and the lack of an independent wavelength zero point limit the accuracy.

The 95% block interval (+25.34 to +31.41) uses 4,999 resamples. No peak in 19,999 random common sign flips reaches the observed maximum. This test assumes approximately independent, sign-symmetric blocks. Calibration, shared spectral features and choices made earlier in the research can violate this assumption. Neither statistic measures the probability that the binaries are bound.

## How the historical prediction works

The forecast uses a two-orbit approximation. training.csv contains 22 selected UVES velocities and 21 UCLES velocities from three nights in May 2000, with times in BJD TCB. The UVES series uses a different estimator from the 26-visit orbit check. It requires a predicted separation of at least 70 km/s between the two bright stars and omits r02 and r18. All four omitted visits remain in velocities.csv. The UVES frame is absolute, the UCLES frame relative to the bright pair. The 2000 data alone are sensitive to the first night and cannot yield a unique period.

constraints.json contains the 2000 block covariance in observation order, two 1996 test times, and a conditional seven-parameter outer-orbit estimate from Gaia astrometry, ASAS-SN and TESS eclipse timing and the published UVES velocities of the bright stars. It supplies the mean and lower Cholesky factor. The parameter order is period in days, eccentricity, periastron in days since BJD TCB 2457000, two light-time coefficients in seconds, cosine of inclination and systemic velocity in km/s. The model uses a 0.5 km/s velocity floor, 0.65 km/s night offsets and a 1 km/s UCLES offset. These derived constraints and the 2000 measurements are inputs. This packet does not independently reconstruct those surveys.

The linked fit lets the faint pair recoil in the opposite direction to the bright pair with a fitted amplitude ratio. A competing fit holds the faint pair's systemic velocity constant and frees its zero point. predictions.csv preserves the full set of frozen model summaries, including three exploratory profile fits that did not converge. Only the base and unrelated rows define the two predictions. H1 and H2 are the predicted relative velocities for the two frames. Q0–Q4 are conditional percentiles for frame 1. The approximate +21 to +37 km/s interval omits long-term dynamical uncertainties. A wider error model and a freely accelerating unrelated pair weaken the distinction. This one test cannot prove a common orbit.

The prediction table and test procedure were saved privately before retrieving the June 1996 target frames. These are private time records, with no public preregistration or claim of first public disclosure. The 1995 NTT velocities conflict with a simple long orbit if the absolute calibration is accurate. An attempted 2001 RGO recovery failed a sky check. Neither is counted as a positive test.

## UVES cross-check

- **velocities.csv** gives heliocentric times (HJD UTC minus 2400000.5) and velocities in km/s. The main measurement uses a synthetic template and a wavelength-domain fit. The additional columns preserve other reductions and flags. The large raw blue discrepancy at r17 is retained.
- **holdout.csv** is a separate earlier test. Nine observations and a slow drift assumption gave predictions for 17 reserved dates. The strongest red peaks at r03 and r17 missed by +19.02 and −9.34 km/s near the bright secondary. Blue checks reuse the same epochs. These comparisons do not supply additional nights.
- **uv_manifest.csv** lists public products, hashes and starting bright-star velocities rounded to 2 km/s. The alternative extraction in recover.py uses Procyon and 11 wavelength intervals. It takes the strongest peak within ±160 km/s with no faint-star orbit input. It gives about 19.06815 d, median absolute difference 0.363 km/s to the main table. Multiple estimates from the same raw observations are not independent detections.

## Data and credits

The original observations were made by the Anglo-Australian Telescope UCLES teams (1996 header credits Ryan) and the [ESO VLT/UVES teams](https://arxiv.org/abs/1611.01819). Data from the [AAO Data Central archive](https://archives.datacentral.org.au/) and [ESO Science Archive Facility](https://doi.org/10.18727/archive/50) under programmes 593.D-0037(A/B) and 266.D-5655(A). See [UVES POP](https://www.eso.org/sci/observing/tools/uvespop.html), [PHOENIX](https://doi.org/10.1051/0004-6361/201219058), [Exter et al.](https://arxiv.org/abs/1009.1919) and [Jones & Boffin](https://arxiv.org/abs/1611.01819). Additional constraints use Gaia DR4 source 5870592987893097984, ASAS-SN and TESS. No raw spectra are redistributed.

Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. The analysis uses the same UVES observations as the [existing report](https://skydex.org/nsv-19992-second-binary). The 1996 UCLES test supplies the separate observational evidence.
