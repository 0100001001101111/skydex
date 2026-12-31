# HIP 4754 Ab | A blind comparison across wavelengths

**Question.** Could a separate fit recover the faint lines in two wavelength ranges left out of the original velocity measurement? On the five nights with separated peaks, all ten estimates matched the original velocities within 1.11 km/s. Both fits found a single blended feature on 28 January 2004.

## What was hidden

A separate OpenAI Codex analysis received six visits in shuffled order and approximate properties of the warm primary. It had the extracted data for orders 52 and 51, the wavelength solution, velocity corrections, comparison stars and synthetic templates. It knew that the star had been selected for possible multiplicity. It had no target name, dates, orbital parameters, six-order velocities or expected number of faint signals.

Orders 51–52 contain strong atmospheric absorption and had previously been used in wavelength registration. They were omitted from the original six-order stellar velocity fit. This tests different spectral lines on the **same detector exposures**. It shares observing conditions and some calibration inputs with the original analysis. It is an internal computational check, with no external peer review implied.

## What changed during inspection

1. The initial search for one additional signal passed its original cut in visits 2, 3, 5 and 6. Visits 1 and 4 missed it.
2. A second feature in the residuals motivated an exploratory search for two cool spectra. Both the search window and the choice to report one blended centroid for visit 3 were made after seeing the shuffled data. A second signal on that visit gave little improvement. The ten velocities are the results of this exploratory fit.
3. The reviewer recorded the [shuffled estimates](blind_estimates.csv) before receiving the [dates](blind_key.csv) and comparison velocities on 31 December 2026. The comparison script checks the original file digest, restoring CSV line endings if necessary. A digest checks file integrity. By itself it cannot establish when a file was created.

## Repeating the fit

Follow the commands in [README.md](README.md). The replay preserves the selected component counts. It does not automate the exploratory decisions above. The raw route uses 32 target exposures, 12 hot-standard exposures and 36 flat or dark frames. [blind_frames.csv](blind_frames.csv) lists these files in processing order. Some also appear in the earlier six-order reduction.

- Trace and extract the two orders from sky-subtracted pairs with a tapered aperture. Adjacent exposures share a subtraction. Register them to the first HD 25152 exposure and model the atmosphere with three hot standards. The dispersion is fixed by atmospheric features in a standard. For detector column x, put t = x − 512. The velocity coordinate is v0 + step × t + quad × (t/400)² + cubic × (t/400)³, equal to 299792.458 × ln(vacuum wavelength in Å / 16000) in km/s.
- Fit the warm spectrum with a 5900 K [PHOENIX-ACES model](https://doi.org/10.1051/0004-6361/201219058). Project out changes in the primary's profile, including a 5800 K comparison template. Scan a 3800 K spectrum in 2 km/s steps within 140 km/s of the fitted primary. Test a single broadened feature and pairs with positive amplitudes at least 18 km/s apart on the grid. Jointly refine the chosen velocities and widths. The reported grid gain is a difference in fitted weighted scores, with no probability interpretation.
- Add the supplied barycentric correction to each velocity. Match visits by the date key, ordering the cool velocities from lower to higher within each night. This does not assign individual stellar identities across conjunction. The approximate 3–4 km/s scales in the table allow for template and calibration uncertainty. They are judgment estimates.

## What the comparison can establish

The RMS difference across the ten matched velocities is 0.621 km/s. For similar component masses the simple midpoint estimates the motion of Ab. Compared with the primary-only orbital prediction, the blind midpoints differ by 1.189 km/s RMS and the original midpoints by 1.096 km/s RMS. All three comparisons exclude the blend. The ten estimates form five correlated pairs, so they cannot be counted as ten independent confirmations.

Atmospheric residuals matter. Several peaks fall near −72 km/s in the observer frame, and subtracting a common observer-frame pattern weakens the June result. The June overlap with the primary and the September sensitivity to order 49 warrant particular caution. Separate optical tests did not uniquely require two moving cool components. A repeated exchange of the two velocities in independent high-resolution spectra would be especially informative. Neither a unique inner period nor binding to the wider visual neighbor is claimed.
