# MoonSearch III · 31 December 2026

## Reading the release

The [nine candidate pages](https://sso.fullnode.pro/n-sats/#moonsearch-iii) show the images, comparison fields, residuals and links to interactive PyRoOrb fits. The [study history](https://sso.fullnode.pro/n-sats/methods/#studies) describes each release, including the [29 December measurements and checks](https://sso.fullnode.pro/n-sats/methods/#dec29). The local labels carry no official designation or discovery priority.

Use catalog.csv as the index. Its 201 positions include 92 from the MPC Isolated Tracklet File and 109 measured in archival images. There are 103 candidate and UTC date combinations across 44 dates. Forty measurements combine exposures at the expected motion. Each stack contributes one position. Two single exposures replace ITF measurements. The reference files include 188 magnitudes. JUL0005 has three separate filter estimates for its one mixed stack. We left the magnitude of that stack blank, as well as the blended 8 February 2003 stack for J-C1C88A and ITF rows without a reported value. Treat archive magnitudes as approximate, often tied to Pan-STARRS1 r even for other instrumental filters. Colour, faint-source selection and blending can dominate the quoted random errors.

- Each ADES 2022 PSV contains the measured directions and available errors for one object. Join it to observations.csv by candidate and UTC. The original ITF labels appear in trkSub. The ITF record identifiers and observing stations distinguish individual measurements. The archive labels identify local measurements.
- In exposures.csv join candidate and measurement to candidate and id. Read frame as text. Each row names one constituent image. The same telescope visit can record more than one candidate. Use the listed frame IDs to retrieve the observations from [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/), [NOIRLab](https://astroarchive.noirlab.edu/) or [SMOKA](https://smoka.nao.ac.jp/).
- In observations.csv use fit_RA_deg and fit_Dec_deg for numerical residuals. Eight USNO-A2 positions of JW-56EA46 include the EFCC18 catalogue correction in these columns. The ADES files retain the measured directions. East means ΔRA cos(Dec). North means ΔDec. Residuals are observed minus calculated in arcseconds.
- Use effective_sigma_E_as, effective_sigma_N_as and fit_corr for the joint solution. For the first eight candidates, effective errors already include a 0.20″ floor per axis and a factor of √(N/3) for groups larger than three with successive gaps up to 12 hours. A centroid error describes the measurement, while an adopted error also allows for unmodelled effects. The web comparison uses diagonal uncertainties.
- In orbits.json the states are heliocentric ICRS at the indicated JD TDB, in au and au/day. Covariance matrices follow x, y, z, vx, vy, vz. The osculating elements refer to the Jupiter system barycentre in the J2000 ecliptic. Jupiter Fitter uses DE440, Jupiter J2 and J4, Io, Europa, Ganymede, Callisto, Himalia and Amalthea. An independent fit can differ with model, initial state and weighting.
- Compute radial RMS as the square root of the unweighted mean of east squared plus north squared. In seasons.csv a gap exceeding 140 days starts a new season. Each test refits the retained data and predicts the omitted positions on the selected branch. JUL0005 uses whole UTC years, which give the same grouping for that arc. Its two ITF positions alone cannot determine an orbit. The ITF-only refits for earlier candidates are retrospective. The original searches sometimes used additional observations. Formal uncertainties condition on the selected orbit and model. Neither test measures the global rate of chance associations.

## JUL0005

**31 December 2026.** The [gallery](https://sso.fullnode.pro/n-sats/jul0005/) shows all 14 archival measurements and the two original Subaru ITF positions. The cross shows a prediction made after leaving out a whole UTC year, computed on the selected orbital branch. The [web fit](https://sso.fullnode.pro/orbit-fit/n-sats/jul0005) starts from the 14 image positions alone and refits all 16 with PyRoOrb 0.9.4. It gives 0.139″ radial RMS. A separate PyRoOrb 0.9.5 fit with Jupiter selected and no supplied orbit gives 0.138″. Jupiter Fitter P6 gives 0.128″, with 0.281″ maximum and 0.170″ pooled radial RMS across the year tests. All 16 positions were retained.

The initial search for motion in CFHT images supplied three measurements from 16 exposures. One weak stack and one whose peak shifted with background removal were set aside. Possible ITF matches helped guide the subsequent searches. Two consecutive nights in May 2018 at Blanco helped distinguish competing solutions. The main arc uses 16 CFHT exposures, 66 DECam exposures and seven Subaru exposures for 14 freely measured positions. Two further Subaru frames identify the original ITF measurements. The two rows of j4c103b (00000Iy0ns) remained in the ITF when checked on 31 December. We preserve their MPC times, coordinates and photometry and assign 0.30″ per axis as a working uncertainty.

The file JUL0005-exposures.csv gives frame identifiers, chips, exposure times, midpoints and relative weights. ITF-check frames have different header midpoints from the reported observation times. The original ITF entries alone contribute to the fit. Image measurements use Gaia DR3 registration and the per-axis uncertainties in JUL0005.psv, including adopted floors. The fit uses diagonal weights. Stacks follow the predicted track and allow the source centre to move freely. A stack counts once at its weighted time. Image brightness estimates are approximate. I included a 0.42 mag calibration discrepancy in the DECam VR uncertainties for August 2022.

**Reading JUL0005-tests.csv.** The 13-position orbit leaves out July 2019, August 2022 and the 2003 trial. The 14-position orbit omits both ITF positions. The 16-position orbit predicts the three trial positions. Matches after a targeted search test orbital consistency. They cannot estimate the false-positive rate of the initial search.

- July 2019. One position combines eight r, eight i and fifteen g exposures across midnight. The estimate in each filter is r 24.17 ± 0.40, i 24.19 ± 0.30 and g 24.43 ± 0.25. Direct stacking gave only 0.51 local noise units against the crowded background. Removing stationary sources gave 6.99 at the forecast, with 5.15 under a different subtraction and −1.52 for reversed motion. Odd and even subsets peaked 0.048″ apart. Four of 336 displaced tracks gave a larger sum. None matched all three filter responses. These local controls overlap. The scores have no global Gaussian significance.
- August 2022. Two 170 s exposures give separate positions. The measured and predicted displacement lengths differ by 0.03″. The displacement vectors differ by 0.243″. The September pair and two WFI nights in 2009 gave no reliable additions.
- I excluded both nights of J4c8 at station 304 because of the change in mean east residual. The [2003 trial](https://sso.fullnode.pro/n-sats/jul0005/#trial) adds three stacks measured on 15 CFHT exposures. A nearby star affects the February test and the December detections are weak individually. The trial repeats the 16 primary positions. Do not combine files.

**Overlap checks.** I compared the 16 primary measurements at their stations and times with 115 known satellite ephemerides and 48 solutions from the [Jovian Moon Hunt catalogue](https://github.com/thunkii/jovian-moon-hunt/tree/76be5042aebc941546a2f419ec82a0d9356165b2), including S/2021 J 8 as a control. The closest nominal predictions were Eurydome at 222.84″ and JMRD236 at 487.37″. I also propagated the joint orbit to the times and sites of 324 earlier Jovian positions in MoonSearch, 95 in [James Mifflin’s tables](https://skydex.org/jupiter-itf-2011-2026), 23 in [Paul Friend’s table](https://skydex.org/jupiter-irregular-moon-candidate-2003-2011) and 16 in [Aditya Singh’s comparison arc](https://github.com/adonis-singh/jovian-candidate/blob/2c2b949a491a0e079781d909b279dd99570ab9bb/orbit/A.mpc). Minimum separations were 564″, 2,758″, 2,348″ and 6,814″ respectively. I checked the other two fields flagged by the repository search. The nearest of the 108 [Kuiper belt positions](https://skydex.org/two-rubin-outer-classical-kbo-decam-recoveries) was 11,535″ from the forecast. EPIC 212761920 is a fixed stellar target. These are finite comparisons of nominal orbits. Unpublished observations and other branches remain possible.

## MLJ05 · 30 December 2026 follow-up

[Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt/blob/b5d26eff911cc793354271a65e174a3e4296ee6c/SOURCES.md#L75-L76) independently linked j17E18b and j1c044a. They reported [five DECam positions](https://github.com/thunkii/jovian-moon-hunt/blob/00fe2a52c41996a6f3b24178fcb755ec426a3701/data/astrometry/extra_unpublished_moons.txt#L613-L617) from 5 and 6 July 2019. Their subsequent record uses all 19 MoonSearch positions for each of MLJ05 and JQ-6FCE8A2D18. The offsets in the 29 December comparison apply to the earlier snapshot only. These shared measurements count once.

I used the five positions to identify likely image groups in Blanco DECam programme 2019A-0915 (W84, NOIRLab). Group membership is my reconstruction. I knew the July recovery and refitted the selected branch after removing **all of 2019**. Those 18 measurements predict the five Moon Hunt positions to 0.572″ radial RMS with Jupiter Fitter P6 and 0.563″ with PyRoOrb 0.9.4 and ASSIST. Predictions from just the ten ITF positions differ by about 10″. This is a targeted test using the longer arc.

[Motion maps and data](https://sso.fullnode.pro/n-sats/mlj05/#moon-hunt) cover all five groups. I registered the exposures against Gaia DR3 and fitted a common sky image and a moving source with a stellar profile broadened for the exposure trail. The orbit specified the relative motion. The position and flux were free. Starting at either the forecast or the published Moon Hunt position led to the same local centre in both accepted groups. The two sets of six 120 s exposures share no frames. Calibration, field and orbit errors can still correlate the two measurements.

| UTC in July 2019 | Band | Exposures examined | Moon Hunt vs 18-point prediction | Treatment |
|---|---|---|---|---|
| 5 | r | 870201–207 | 0.375″ | Likely shared. Keep the original MoonSearch measurement once. |
| 5 | i | 870208–211 | 0.791″ | Weak response at the published centre. Comparison only. |
| 6 | r | 870619–624 | 0.544″ | One new stack centre. |
| 6 | i | 870625–631 | 0.236″ | One new centre from six frames. Omit 870629. |
| 6 | g | 870632–635 | 0.719″ | Response depends on the sky model. Interleaved centres differ by 1.06″. Keep as a check. |

On 5 July the r centres agree to 0.106″ after adjusting for an 8.25 s epoch difference. The magnitude estimates differ by 0.76 mag. On 6 July the new r and i centres are 0.375″ and 0.297″ from the respective Moon Hunt reductions after allowing for the reference times. The i times differ by 24.82 s. My approximate Pan-STARRS-calibrated magnitudes are 24.21 ± 0.59 and 24.07 ± 0.52. Moon Hunt reported 25.1 and 24.7. Treat the fluxes cautiously in this crowded field.

The 6 July i prediction on frame 870629 is 6.7 pixels from the edge. Only 16% of the positive profile survives masking the nine unstable columns. I required 90% coverage at the forecast before measuring the stack. An uncorrected seven-image stack gives a much weaker ordering test. Using a separate mask per exposure, including the usable pixels from that frame, changes the centre by 0.035″ with the nine-column mask. More aggressive cuts can move it by about 0.19″. The two interleaved halves differ by 0.277″ in r and 0.270″ in i. I used 220 artificial source recoveries per stack, split and background sensitivity, an alternative PSF reduction and field-star residuals to estimate the coordinate errors. Photometric errors include a 0.18 mag systematic allowance. The errors are conditional on the adopted motion.

In MLJ05-DECam-2019.csv, JF18 denotes the withheld-season prediction and JMH denotes Jovian Moon Hunt. Scores compare the moving-source response with the median at shifted sky positions in units of 1.4826 times the median absolute deviation. The two pair_cross columns use a second reduction with matched stellar profiles for pairs of frames. Its full control window extends beyond the detector on 6 July. Those values are diagnostics only. In g the sign changes between the two reductions. The ge counts give the number of responses at least as large. I shifted the tracks by 8–51″ and separately checked 52 nearby tracks along the detector boundary. On 6 July the forecast responses were matched or exceeded at 9 of 798 field controls in r and 4 of 800 in i. No edge control matched either. Holding each exposure’s stellar profile fixed, I permuted the expected displacements. True timing ranked first of 720 in r and second of 720 in i. The last two frames account for the leading alternative in i. These controls share pixels and do not measure a discovery false-alarm probability.

Use MLJ05-DECam-trial-21.ades.psv by itself. It includes MLJ05.psv and two additional MoonSearch positions. Combining the five original Moon Hunt positions with the 18 non-July positions instead gives 0.384″ RMS across 23 points. The 21-position solution gives 0.343″ in Jupiter Fitter P6 and 0.344″ in PyRoOrb 0.9.4 with ASSIST. For the season tests I removed all positions in the withheld season, then scored only the original test positions. Prediction RMS for 2003 changes from 2.186″ to 1.870″ with the reference weights and from 1.571″ to 1.246″ with individual errors. MLJ05-DECam-trial-21.json contains states, conditional covariances, residuals and the season tests. The trial gains a night within the existing 21.82-year arc. MLJ05 remains a candidate.

## Earlier comparisons

MLJ05 and JQ-6FCE8A2D18 span six seasons each. For MLJ05 I measured 24 exposures at CFHT, Subaru and Blanco. For JQ-6FCE8A2D18 I used 42 CFHT exposures. PyRoOrb fitted to the archival measurements alone predicted their ten ITF positions with 0.319″ and 0.501″ RMS respectively.

MLJ05 is sensitive to weighting. In Jupiter Fitter the 2003 prediction error decreases from 2.186″ to 0.699″ when I change the input uncertainties. The [measurement notes](https://github.com/dexes-org/skydex/blob/main/findings/code/moonsearch-iii-jupiter-2003-2026/NOTES.md#two-additions-on-29-december-2026) give the alternative fits, search areas and controls.

For [JD-30932A4A89-B](https://sso.fullnode.pro/orbit-fit/n-sats/jd-30932a4a89-b), 29 archive positions predict the eight withheld ITF measurements to 0.303″ RMS. I excluded one CFHT measurement after finding a feature fixed against the stars.

[Aditya Singh](https://github.com/adonis-singh/jovian-candidate/blob/2c2b949a491a0e079781d909b279dd99570ab9bb/orbit/controls.json#L14) previously listed the pair j4c013a and j2139c2. For [J-F303DF](https://sso.fullnode.pro/orbit-fit/n-sats/j-f303df), I linked it to as02c2b and measured nine positions from 73 exposures. The offsets for the three earlier CFHT nights were 0.20″, 0.41″ and 0.33″.

[Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt/blob/b4fade6e5bb8a3e226aeae74723f3823259581b3/SOURCES.md#L59-L65) credits MoonSearch for the original four linkages. Six of its nine extra JW-56EA46 positions may share exposures with my stacks. The other three agree to 0.291″ RMS.

JD-E853F0683D fits tightly but depends on 2017. Its ITF fit predicts the six archive positions to 0.150″ RMS with four measurements from that season retained. JW-2D4E47 lay 42.5″ from the nominal prediction. J-C1C88A has nightly east offsets of −0.260″ and +0.366″.

The [JW-56EA46 joint fit](https://sso.fullnode.pro/orbit-fit/n-sats/jw-56ea46) substitutes two Subaru measurements for overlapping ITF positions.

## Two additions on 29 December 2026

The two new ADES files keep all 20 MPC positions and all 18 archival measurements. Their photometry is complete. Frame identifiers and times refer to constituent exposures. A stack is a single measurement at the epoch in its ADES row. The short labels MLJ05 and JQ6FCE8 mark archive measurements. I retained the original MPC labels and record IDs on the ITF rows. The catalogue links to the [MLJ05](https://sso.fullnode.pro/n-sats/mlj05/) and [JQ-6FCE8A2D18](https://sso.fullnode.pro/n-sats/jq-6fce8a2d18/) galleries. The interactive fits use PyRoOrb 0.9.4 with the ITF starting states and effective axis errors in the web_sigma columns. With all 19 positions retained, the radial RMS is 0.360″ for MLJ05 and 0.176″ for JQ-6FCE8A2D18. The separate archive-only tests below use PyRoOrb 0.9.5.

For each new joint fit, Jupiter Fitter P6 used an initial uncertainty of 0.35″ per coordinate, no rejection and the group factor above. The ADES files also carry individual centroid uncertainties, covariance information and photometric errors where available. I repeated the fits with the individual astrometric errors and separately with PyRoOrb 0.9.5 in Jupiter mode using its own ADES weights, automatic initialization, gravity and no extra asteroid perturbers or MPC orbit. Different weights and force models give different residuals. PyRoOrb retained all 19 measurements in each case.

In archive-only-29.csv each fit uses only nine archive measurements to predict ten ITF positions. Jupiter Fitter starts on the joint branch. PyRoOrb gets no starting state. The two programs give the following radial RMS errors in arcseconds.

| Candidate | Jupiter Fitter, archive predicting ITF | PyRoOrb, archive predicting ITF | PyRoOrb, all 19 fitted |
| --- | ---: | ---: | ---: |
| MLJ05 | 0.515 | 0.319 | 0.251 |
| JQ-6FCE8A2D18 | 0.369 | 0.501 | 0.256 |

The archive searches used ITF predictions and subsequent refinements. This reverse test checks consistency after selection. A blind search would address a different question. The original ten-position fits alone predict the archive with 15.75″ and 83.72″ RMS respectively. The long gaps and the freedom to search within a large error region both matter.

### MLJ05

Six positions of j17E18b and four of j1c044a link to nine measurements from 24 exposures at CFHT, Subaru and Blanco. The 2003 search used the 9 and 25 February fields. Five of 5,000 shifted trajectories reached or exceeded the joint score in the difference images. The 9 February field contains a nearby stationary source. I checked 6 February separately. The control fraction is local to those fields and that search.

For the 11 March 2005 Subaru stack the middle exposure needed a roughly 5.4″ plate correction determined from field stars. On 26 March 2017 I kept one position from DECam 633787 and 633790. The earlier pair served as background frames only. Seven DECam exposures on 5 July 2019 contribute one position. Removing that season predicts it to 0.368″. The remaining three measurements are individual HSC exposures.

The 2003 season is the most sensitive test. Removing its three positions gives 2.186″ RMS with the common starting errors, 1.571″ with individual archive errors and 0.699″ when using the PyRoOrb coordinate errors in Jupiter Fitter with its own floor and group rule. PyRoOrb itself gives 0.507″. On the fit without 2003, PyRoOrb flags nightly east offsets near +0.28″ and −0.36″ in 2017. The 2024 holdout gives 1.502″ in the common-error solution. All three early nights remain in the joint fit. An additional season would help test the extrapolation.

### JQ-6FCE8A2D18

Four positions of j4c0041 and six of j2116c1 and j3116c4 link to nine CFHT measurements from 42 r-band frames. I found the moving source on 5 August 2011 about 62.6″ from the ITF prediction, within a formal major axis of about 112″. Fitting those two positions with the ITF data led to checks in February 2003 and July 2010. The fitted positions lay 0.41–0.55″ and 0.81–0.95″ from these predictions. The separate July 12 stacks use disjoint sets of exposures.

A stationary source affected 24 December 2003, so I excluded that night. On 25 December a three-frame stack gave a free centroid about 0.95″ from the earlier 17-position forecast. The later leave-one-season test in the table refits 18 positions and gives 0.822″. The seasons in February and December 2003 are separated by more than 140 days. A streak affects MPC row 353416784. The published set keeps the original measurement. An alternative short linkage uses the same six January 2026 positions. Those points cannot count as independent support for two objects.

### Checks on the additions

On 29 December all 20 MPC IDs still had ITF status in the replica. For the 66 archival exposures I found no duplicate within 15 seconds and 10″ per sky coordinate of the expected direction. I also propagated both joint solutions to the stations and times of 1,209 positions from 47 candidates in the [Jovian Moon Hunt snapshot](https://github.com/thunkii/jovian-moon-hunt/tree/1a1dd6e341f87d725963c3a892c59bbf8ac8d865). The nearest separations were 382.26″ for MLJ05 and 227.39″ for JQ-6FCE8A2D18. This comparison covers those published positions, with no guarantee against a different branch or unpublished work. I welcome independent orbit checks and remeasurements.

I also propagated the two orbits to observations behind the SkyDex field-proximity flags. For 95 positions in James Mifflin’s four-linkage tables the nearest separations were 1,744″ and 3,340″, respectively. For 108 positions in the two Kuiper belt recoveries the minima were 5,064″ and 15,225″. The additional flag concerns the fixed star EPIC 212761920 and a transit search. Across 286 positions from our earlier Jovian candidates the minimum was 457″. No shared position emerged in these tests.

## Two additions on 26 December 2026

The [first release](https://github.com/dexes-org/skydex/tree/dc1167ddd431f2e94473910ba5280b05d4ddadf5/findings/code/moonsearch-iii-jupiter-2003-2026) contained four orbits and 88 positions. The additional 59 positions extend the same study. They contribute 21 ITF measurements and 38 archival positions on 102 exposures. The earlier orbit solutions, measurements and gallery are unchanged. The two new fits use the original ITF directions and a 0.35″ input uncertainty per axis where no errors were reported. The archive r magnitudes are approximate Pan-STARRS r estimates. The exposure table gives the physical filters.

### JD-30932A4A89-B

A trial nine-position linkage missed two DECam detections in August 2021 by 7.22″ and 6.09″. The eight ITF positions of branch B, j1c0091 and j1c004a, predicted them within 0.51″ and 0.77″. Only the stronger detection entered the fit. The eight-point orbit alone extrapolates poorly. The March 2017 source was displaced by about 65″ along the long axis of the search region. Positions from 24 and 26 March guided the checks on 23 and 25 March.

We retained 29 individual archival measurements with local signal to noise of at least three. After the first joint fit we excluded CFHT exposure 1215139p because two other images showed a positive residual at the same sky position. Including the suspect frame gives 0.260″ RMS over 38 measurements. Requiring signal to noise of at least four leaves 30 measurements including the ITF and gives 0.240″ RMS. In archive-predictions.csv the fit to the 29 image positions predicts all eight ITF measurements with a maximum error of 0.446″. The gallery crosses use a different diagnostic, omitting the whole season shown.

### J-F303DF

[Aditya Singh’s control list](https://github.com/adonis-singh/jovian-candidate/blob/2c2b949a491a0e079781d909b279dd99570ab9bb/orbit/controls.json#L14) already paired j4c013a and j2139c2. The additional 2011 ITF track as02c2b contributes five positions. Four lack reported magnitudes. Each of nine moving stacks contributes one measurement at a weighted epoch. See exposure-weights.csv for the 73 constituent exposures.

In early-predictions.csv the 19-position solution predicts three CFHT positions before they entered the fit. Three of the fourteen images from 8 July 2010 had already been inspected. We checked the remaining eleven separately before measuring the complete stack. On 12 July the two split peaks agree to 0.19″, although the signal is weak in one half. The 26 February 2003 stack has only three exposures. The result for 10 July 2010 depended on the reference sky, so we excluded that night and other weak 2003 trials. Motion alignment, reuse of the selected branch and inspection of multiple search regions limit independence. We have no calibrated survey-wide false-positive rate.

## JW-56EA46 and the gallery

The forecast in forecast.csv used 16 ITF positions and 13 previously measured archival positions, including other dates in 2017. The seven Subaru positions entered only after prediction. Two Suprime-Cam measurements on 11 March 2005 extend the sampling between the CFHT seasons. One requires separation from a stationary source. A third image supplied no fitted position.

Five Hyper Suprime-Cam exposures on 24 February 2017 span 114.78 minutes. The observed displacement was −18.685″ east and +9.808″ north. The forecast was −18.728″ and +9.803″. The vector difference was 0.044″ and the five prediction residuals give 0.137″ radial RMS. Two exposure times agree with station 568 observations 355157110 and 355157111 to within 0.5 seconds. I replaced those rows to avoid counting the exposures twice.

The gallery shows the same 25.6″ field centred at RA 199.9269703°, Dec −6.8576479° in all five exposures. Each is a 290 s HSC-r2 observation from programme o17231. The images show the response to a stellar profile trailed at the expected motion on a common local noise scale. Blank strips mark unavailable pixels. The fourth exposure is near a detector edge. The crosshairs mark freely measured centres. The coordinates on SkyDex refer to the first image. The filtered values alone do not give a detection probability.

### External comparison

[Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt/blob/b4fade6e5bb8a3e226aeae74723f3823259581b3/SOURCES.md#L59-L65) lists JW-56EA46 as j17E21a, J-C1C88A as j4c3seb, JW-2D4E47 as j4c1201 and JD-E853F0683D as j005c3. The catalogue includes the original 88 positions. These shared positions provide no independent test.

In comparison.csv each line number refers to their [archived W84 measurements](https://github.com/thunkii/jovian-moon-hunt/blob/b4fade6e5bb8a3e226aeae74723f3823259581b3/catalog/multi_opp_moons_astrometry.mpc#L20902-L20916). The separations use the unchanged 36-position solution. Six timestamps on 24 and 26 March come within 1.2 s of frames in two of our DECam stacks. Treat these as possible repeated exposures. The other three dates are absent from the fitted data. Selection of these positions by another catalogue may also depend on orbital predictions. All nine remain outside our solution.

## Other tests

- J-C1C88A. The 2003 CFHT measurements helped locate the 2005 Subaru source. The retrospective ITF-only orbit alone misses the archive positions by 156.5″ RMS. Searches in the wider uncertainty region followed inspection of the field. With all of 2021 omitted the prediction RMS is 0.536″. Nightly offsets persist with different force models. I retained all 18 positions.
- JW-2D4E47. The 2017 formal one-sigma semiaxes from eight ITF points were about 94″ and 7.9″. Five HSC positions at a common offset favour the same source across the sequence. The extended orbit then predicts the two 2016 positions to within 0.38″ each. Both December 2024 nights use j1c009a. The nearby j1c009c track remains separate.
- JD-E853F0683D. The 2017 Subaru and DECam measurements test the ITF orbit within a known season. Excluding the entire 2017 season leaves only two seasons. Additional dates would be particularly valuable here.

## Identification checks

On 26 December I compared the first 147 directions against nominal satellite predictions from 115 JPL, 107 MPC and 36 local orbits. These lists overlap. The closest nominal separation was 102.7″. For the first gallery exposure, a SkyBoT query centred on the measured direction at Subaru returned (454158) at 23.54″ separation. Nearby stationary sources in NED do not follow the moving sequence.

SkyDex flagged two nearby fields at other epochs. I predicted each orbit at the dates and stations of the compared observations. The closest separations from the tabulated measurements in [James Mifflin’s four linkages](https://skydex.org/jupiter-itf-2011-2026) and the [two Kuiper belt recoveries](https://skydex.org/two-rubin-outer-classical-kbo-decam-recoveries) were 505.9″ and 1144.0″ respectively. The wider comparison also included Jovian Moon Hunt and Aditya Singh’s published measurements. The four shared records are listed above. For the two additions I also checked [JML001](https://skydex.org/u1-jovian-link). Its nearest listed position was over 1,298″ away. For each of the 102 added archival exposures, the MPC snapshot returned no entry within 15 s and 10″ per tangent-plane axis of the fitted position. Uncertain and unpublished orbits can escape these checks. We welcome independent measurements and new observing epochs.

## Credit

Anton Sibilev with OpenAI Codex. Credit the original MPC contributors, the observing teams, CFHT and CADC, the Víctor M. Blanco 4 m Telescope and DECam at CTIO, NOIRLab, Gaia DR3 and Pan-STARRS1 DR2. See the [project acknowledgements](https://sso.fullnode.pro/n-sats/#sources) for the archive credits. Based in part on data collected at Subaru Telescope and obtained from the SMOKA, which is operated by the Astronomy Data Center, National Astronomical Observatory of Japan.

## JUL0005 CFHT images

Can you find the same moving source on both nights without using an ephemeris? Record the positions and rates of any candidates before comparing them with [the three July measurements](https://sso.fullnode.pro/n-sats/jul0005/#frame-T01). If you use motion-aligned stacks, try splitting each night and checking nearby sky at the same rate.

These are the 16 CFHT/MegaCam exposures used in the fit. The choice of detectors and exposures narrows the search. A fresh reduction tests the detections on these images. It cannot measure the false-positive rate of the wider search. Astrometry from a night outside the published observations would give a separate test.

The links go directly to the [Canadian Astronomy Data Centre](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/). **CCD** retrieves a full 2112 × 4644 detector as a FITS file (about 20 MB). **Mosaic** retrieves the entire calibrated exposure (about 330 MB). Both links use the same pixels for that detector. Choose one per exposure. Times are mid-exposure UTC.

### 8 July 2010 UTC

| Product | Midpoint UTC | Seconds | CCD | Mosaic |
| --- | --- | ---: | --- | ---: |
| 1214580p | 12:22:40.186 | 180.092 | [ccd12](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214580p.fits.fz?cutout=%5B13%5D%5B1%3A2112%2C1%3A4644%5D) | [335 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214580p.fits.fz) |
| 1214582p | 12:30:16.730 | 180.052 | [ccd12](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214582p.fits.fz?cutout=%5B13%5D%5B1%3A2112%2C1%3A4644%5D) | [335 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214582p.fits.fz) |
| 1214584p | 12:37:55.611 | 180.075 | [ccd12](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214584p.fits.fz?cutout=%5B13%5D%5B1%3A2112%2C1%3A4644%5D) | [335 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214584p.fits.fz) |
| 1214586p | 12:45:34.226 | 180.064 | [ccd12](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214586p.fits.fz?cutout=%5B13%5D%5B1%3A2112%2C1%3A4644%5D) | [336 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214586p.fits.fz) |
| 1214588p | 12:53:13.232 | 180.060 | [ccd12](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214588p.fits.fz?cutout=%5B13%5D%5B1%3A2112%2C1%3A4644%5D) | [336 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214588p.fits.fz) |
| 1214590p | 13:00:49.517 | 180.072 | [ccd12](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214590p.fits.fz?cutout=%5B13%5D%5B1%3A2112%2C1%3A4644%5D) | [335 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214590p.fits.fz) |
| 1214592p | 13:08:28.828 | 180.055 | [ccd12](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214592p.fits.fz?cutout=%5B13%5D%5B1%3A2112%2C1%3A4644%5D) | [335 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1214592p.fits.fz) |

### 12 July 2010 UTC

| Product | Midpoint UTC | Seconds | CCD | Mosaic |
| --- | --- | ---: | --- | ---: |
| 1215116p | 12:26:40.623 | 180.064 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215116p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [324 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215116p.fits.fz) |
| 1215124p | 12:59:45.522 | 180.058 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215124p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [323 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215124p.fits.fz) |
| 1215126p | 13:07:35.679 | 180.063 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215126p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [323 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215126p.fits.fz) |
| 1215127p | 13:11:24.334 | 180.059 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215127p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [323 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215127p.fits.fz) |
| 1215129p | 13:19:01.420 | 180.050 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215129p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [322 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215129p.fits.fz) |
| 1215130p | 13:22:49.658 | 180.056 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215130p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [322 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215130p.fits.fz) |
| 1215135p | 13:41:51.633 | 180.058 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215135p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [321 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215135p.fits.fz) |
| 1215141p | 14:04:45.382 | 180.052 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215141p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [320 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215141p.fits.fz) |
| 1215151p | 14:42:51.778 | 180.072 | [ccd06](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215151p.fits.fz?cutout=%5B7%5D%5B1%3A2112%2C1%3A4644%5D) | [325 MB](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1215151p.fits.fz) |

Source check on 31 December 2026. The product identifiers, sizes and archive checksums match all 16 mosaics used in this study. I compared the decoded pixels of 1214580p (ccd12) and 1215116p (ccd06) with the archive cutouts. Both arrays matched exactly.
