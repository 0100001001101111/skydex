# Three stellar spectra in HD 215532

A two-star catalogue fit can switch from one pair of stars to another as their lines cross. HD 215532 makes that problem visible. In eight HARPS exposures from 24 August 2022, three sets of absorption lines appear together. A model fitted to earlier Gaia spectra predicts their velocities to within 3.57 km/s. I recorded the prediction in December 2026 before inspecting the HARPS spectra.

I use A for the slowly drifting spectrum and B and C for the stronger and weaker signatures of the close pair. They say nothing about official component names, brightness in the Gaia G band or which two stars any one published pipeline measurement represents. The separate visual companion 56 arcseconds away is outside the claim.

## Run the analysis

From the repository root, use a fresh Python 3 environment with network access.

```sh
python3 -m pip install numpy pandas scipy astropy requests matplotlib pillow
python3 findings/code/hd-215532-inner-pair/run.py --refit
```

The runner writes to `hd215532-results` in the working directory. Use `--out PATH` for another directory. Allow about 100 MB of storage. The procedure downloads two Gaia DR4 spectral series, the pipeline velocity table, 11 HARPS target spectra, two standards, the iron line list and a PHOENIX model. The first run may take several minutes. Rerunning uses the same local cache. If a data service is offline, retry when available. Archive hashes are checked. Inspect release or file changes before accepting a different product.

The command regenerates the data behind the figure, checks key derived tables and writes `summary.json` and `orbits.webp`. For a quick offline redraw from the included tables run `python3 findings/code/hd-215532-inner-pair/figure.py`. The output is a new image in the current directory. Different fonts or WebP libraries can change its bytes.

Reference software used Python 3.12, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Astropy 8.0.3 and requests 2.34.2. All velocities are in km/s. Quoted time intervals are in days unless hours are given.

## What should survive a replay

| Test | Selection | Result |
| --- | --- | --- |
| Early Gaia orbit | 35 of 60 spectra | 9.855642 d inner period, local standard error 0.000159 d |
| Later Gaia peaks | All eight predicted to have separations of at least 40 km/s in five time groups | 24 velocities within 2.98 km/s |
| Independent Fourier model | All 25 later spectra in 16 groups | Squared prediction error fell 40.97% versus the best pair, 27.91% away from the Ca II triplet |
| HARPS optical profiles | All eight first-night exposures, 20 wavelength blocks | All three components pass in each exposure, maximum absolute prediction error 3.565 km/s |
| Iron line stack | 185 wavelengths, split into two halves as a check | Three main peaks in each first-night exposure, no clean third peak on the second night |

The Gaia and ESO observations came from different instruments. A separate AI reviewer received the target identity without the fitted period or velocities, independently implemented the Fourier test and used a separate iron mask on the ESO data. This is a computational replication. No human peer review is implied.

### Finding the period

`hd215532.py` reproduces the target-level analysis. See [the search history](SCREENING.md) for all six early selection snapshots, 129 unique shortlisted sources and controls. The shortlist was exploratory. The script starts at HD 215532 and does not replay a full-sky survey. Catalogue selection used some full-mission metadata. All target fluxes used to derive the forecast were earlier than day 3000 in BJD TCB minus 2455197.5. Later observation times and quality flags were available. The [Gaia DR4 orbital row](https://cdn.gea.esac.esa.int/Gaia/gdr4/Non-single_stars/NssTwoBodyOrbit/data/region=B102/sector_001/NssTwoBodyOrbit_B102_001_001.parquet) initialized the long orbit. The velocity fit then allowed that orbit to change.

The template comes from 26 [18 Sco RVS spectra](https://gea.esac.esa.int/data-server/data?ID=4345775217221821312&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) with an approximate velocity zero point of 11.70 km/s set by the Ca II triplet. A search from −210 to +210 km/s on a 3 km/s grid with four widths finds peaks in [HD 215532](https://gea.esac.esa.int/data-server/data?ID=6503212194230117760&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) before assigning stellar labels. It keeps peaks at least 34 km/s apart. A frequency scan from 0.025 to 2.5 cycles/day in steps of 1/32000 cycle/day gives a circular estimate near 9.85744 days. A joint fit adds a Keplerian outer orbit, light-time delay and two second-harmonic coefficients for the inner velocities. Its local block covariance omits orbital model errors. The last few decimals depend on model and data subset. The physical result is approximately 9.856 days.

### Prediction and controls

The original time cut, velocity and line checks were recorded before testing the later spectra. `predictions.csv` includes all 60 modeled visits. `velocities.csv` contains 15 early and eight later visits selected by forecast separation alone. In the lower panel the modeled slow motion of the inner pair is subtracted from the measured velocities. The curves in `inner_curve.csv` are predictions at uniformly spaced phases. Phase zero is a model convention, unrelated to an eclipse. Closely spaced observations overlap. Gaps near crossing velocities reflect the selection of cleanly separated spectra.

`results_confirm.csv` includes full, calcium-only and other wavelength tests. To assess C, the model projects away the depths, widths and small velocity shifts of A and B. The eight separated visits give a mean relative line strength of 0.1875 ± 0.0047 with equal weight per time block. This coefficient is a template scale. It cannot measure a share of the total light. The all-visit score also beats the deliberately displaced phases. Scripts retain the unrounded criteria. In `calibration.csv`, 10,000 simulated two-star trials with block-sampled residuals gave zero passes for the tested subset of cuts. These simulations do not give a survey-wide false-alarm probability.

`verify_gaia.py` estimates separate spectra in Fourier space, without the 18 Sco template. Its 0, 1, 2 indices correspond to A, C, B. Each pair gets an independent fit. The full model and pairs are trained on the same first 35 visits. The later 25 spectra are predicted without fitting new spectra or velocities. For each passband, `predictions_late.csv` gives the squared errors per transit. Compare the sum of `sse012` with the smallest column sum among `sse01`, `sse02` and `sse12`. The model wins in all 16 groups in the full band and in the non-calcium test. This loss has no calibrated chi-square interpretation. The optional `--refit` repeats local early-data optimization from the exploratory solution. Without that flag the code uses saved orbital parameters and derives all spectral templates afresh. See `orbits.py` for conventions.

### Optical data from a second telescope

`harps-manifest.csv` gives all 11 public products and SHA-256 digests. The 2022 data were reserved for this test. `optical.py` regenerates the early Gaia forecast at the light-time-corrected mid-exposures and checks it against `forecast-harps.csv`. No phase or zero-point adjustment was fitted to the optical results. It fits three broadened responses within ±8 km/s per predicted velocity, repeating the fit with each possible pair. Response 0 is the main PHOENIX test, response 1 an empirical 18 Sco sensitivity check. `measured.csv` gives the per-component parameters. The 20 disjoint blocks each use 7200 log-wavelength samples at 0.5 km/s. Positive residual amplitudes test how consistently the omitted pattern appears across blocks.

The preselected requirement was at least six of eight first-night exposures with all three components within 6 km/s of prediction, at least 16 positive blocks, block mean divided by its standard error at least 4, profile error reduction at least 35% and response scale at least 0.045. The difference between the last two and first two mean velocities had to be below 3 km/s in absolute value for A, at least +4 for B and at most −4 for C. Over 5.74 hours A, B and C shifted by +0.02, +7.47 and −7.51 km/s. These are fitted changes, with systematics larger than the last digit. The C velocities run 3.0–3.6 km/s above the short-baseline prediction. This offset is retained. The other three exposures on 25 August had predicted minimum separations below 10 km/s. Their fitted velocities are blend-sensitive.

`iron.py` starts with [Sousa et al. (2007)](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FA%2BA%2F469%2F783&-out.all=1&-out.max=5000). It applies equivalent-width and wavelength cuts, rescales each line by its local 90th percentile and smooths the median absorption by a 1.25 km/s Gaussian. It uses no predicted velocities. Read the three peaks in increasing velocity order as B, A, C only on the first night. On the second night the automatic search can return a weak unrelated maximum in addition to two obvious peaks. The table keeps these failures.

In the top panel each row uses the same nonlinear brightness scale for absorption, clipped at 2.5% and 24.5%. Higher brightness means deeper absorption. The tick marks locate the first exposure's peaks and the triangles mark the last exposure's peaks. Rows are equally spaced and labeled by UTC midpoint. The DSS2 image shows all three components as a single point of light.

## Data credits

This work uses [ESA Gaia](https://www.cosmos.esa.int/gaia) observations processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). National institutions, particularly those participating in the Gaia Multilateral Agreement, fund DPAC. See the [DR4 release and data-processing references](https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/), [RVS epochs](https://arxiv.org/abs/2612.04042) and [RVS processing](https://arxiv.org/abs/2612.05093).

Based on data obtained from the [ESO Science Archive Facility](https://doi.org/10.18727/archive/33). The HARPS programmes were 109.2317.001 for HD 215532, 0100.D-0444(A) for 18 Sco and 60.A-9709(G) for HD 10700. The [Phase 3 products](https://www.eso.org/sci/observing/phase3/data_releases/harps.pdf) use a barycentric wavelength scale. The [PHOENIX library](https://doi.org/10.1051/0004-6361/201219058) provides the solar-metallicity 5400 K, log g 4.5 template. SIMBAD and VizieR are services of CDS, Strasbourg. See [the source history](PRIOR.md) for the novelty check and its limits.
