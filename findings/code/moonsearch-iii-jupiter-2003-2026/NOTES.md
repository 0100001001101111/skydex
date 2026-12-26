# MoonSearch III · 26 December 2026

## Reading the release

The [four candidate pages](https://sso.fullnode.pro/n-sats/#moonsearch-iii) show the images, comparison fields, residuals and links to interactive PyRoOrb fits. The [methods and acknowledgements](https://sso.fullnode.pro/n-sats/methods/#dec26) describe the measurements. The local labels carry no official designation or discovery priority.

Use catalog.csv as the index. Its 88 positions include 49 from the MPC Isolated Tracklet File and 39 measured in archival images. There are 37 candidate and UTC date combinations across 26 dates. Six measurements combine exposures at the expected motion. Each stack contributes one position. Two single exposures replace ITF measurements. The release includes 80 magnitudes. Missing values are unknown, including the blended 8 February 2003 stack for J-C1C88A. Treat archive magnitudes as approximate, often tied to Pan-STARRS1 r even for other instrumental filters. Colour, faint-source selection and blending can dominate the quoted random errors.

- Each ADES 2022 PSV contains the measured directions and available errors for one object. Join it to observations.csv by candidate and UTC. The original ITF labels appear in trkSub. The ITF record identifiers and observing stations distinguish individual measurements. The archive labels identify local measurements.
- In exposures.csv join candidate and measurement to candidate and id. Read frame as text. Each row names one constituent image. The same telescope visit can record more than one candidate. Use the listed frame IDs to retrieve the observations from [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/), [NOIRLab](https://astroarchive.noirlab.edu/) or [SMOKA](https://smoka.nao.ac.jp/).
- In observations.csv use fit_RA_deg and fit_Dec_deg for numerical residuals. Eight USNO-A2 positions of JW-56EA46 include the EFCC18 catalogue correction in these columns. The ADES files retain the measured directions. East means ΔRA cos(Dec). North means ΔDec. Residuals are observed minus calculated in arcseconds.
- Use effective_sigma_E_as, effective_sigma_N_as and fit_corr for the joint solution. Effective errors already include a 0.20″ floor per axis and a factor of √(N/3) for groups larger than three with successive gaps up to 12 hours. A centroid error describes the measurement, while an adopted error also allows for unmodelled effects. The web comparison uses diagonal uncertainties.
- In orbits.json the states are heliocentric ICRS at the indicated JD TDB, in au and au/day. Covariance matrices follow x, y, z, vx, vy, vz. The osculating elements refer to the Jupiter system barycentre in the J2000 ecliptic. Jupiter Fitter uses DE440, Jupiter J2 and J4, Io, Europa, Ganymede, Callisto, Himalia and Amalthea. An independent fit can differ with model, initial state and weighting.
- Compute radial RMS as the square root of the unweighted mean of east squared plus north squared. In seasons.csv a gap exceeding 140 days starts a new season. Each test refits the retained data and predicts the omitted positions on the selected branch. The ITF-only refits in the table are retrospective. The original searches sometimes used additional observations. Formal uncertainties condition on the selected orbit and model. Neither test measures the global rate of chance associations.

## JW-56EA46 and the gallery

The forecast in forecast.csv used 16 ITF positions and 13 previously measured archival positions, including other dates in 2017. The seven Subaru positions entered only after prediction. Two Suprime-Cam measurements on 11 March 2005 extend the sampling between the CFHT seasons. One requires separation from a stationary source. A third image supplied no fitted position.

Five Hyper Suprime-Cam exposures on 24 February 2017 span 114.78 minutes. The observed displacement was −18.685″ east and +9.808″ north. The forecast was −18.728″ and +9.803″. The vector difference was 0.044″ and the five prediction residuals give 0.137″ radial RMS. Two exposure times agree with station 568 observations 355157110 and 355157111 to within 0.5 seconds. I replaced those rows to avoid counting the exposures twice.

The gallery shows the same 25.6″ field centred at RA 199.9269703°, Dec −6.8576479° in all five exposures. Each is a 290 s HSC-r2 observation from programme o17231. The images show the response to a stellar profile trailed at the expected motion on a common local noise scale. Blank strips mark unavailable pixels. The fourth exposure is near a detector edge. The crosshairs mark freely measured centres. The coordinates on SkyDex refer to the first image. The filtered values alone do not give a detection probability.

### External comparison

[Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt/blob/b4fade6e5bb8a3e226aeae74723f3823259581b3/SOURCES.md#L59-L65) lists JW-56EA46 as j17E21a, J-C1C88A as j4c3seb, JW-2D4E47 as j4c1201 and JD-E853F0683D as j005c3. The catalogue includes the 88 positions above. These shared positions provide no independent test.

In comparison.csv each line number refers to their [archived W84 measurements](https://github.com/thunkii/jovian-moon-hunt/blob/b4fade6e5bb8a3e226aeae74723f3823259581b3/catalog/multi_opp_moons_astrometry.mpc#L20902-L20916). The separations use the unchanged 36-position solution. Six timestamps on 24 and 26 March come within 1.2 s of frames in two of our DECam stacks. Treat these as possible repeated exposures. The other three dates are absent from the fitted data. Selection of these positions by another catalogue may also depend on orbital predictions. All nine remain outside our solution.

## Other tests

- J-C1C88A. The 2003 CFHT measurements helped locate the 2005 Subaru source. The retrospective ITF-only orbit alone misses the archive positions by 156.5″ RMS. Searches in the wider uncertainty region followed inspection of the field. With all of 2021 omitted the prediction RMS is 0.536″. Nightly offsets persist with different force models. I retained all 18 positions.
- JW-2D4E47. The 2017 formal one-sigma semiaxes from eight ITF points were about 94″ and 7.9″. Five HSC positions at a common offset favour the same source across the sequence. The extended orbit then predicts the two 2016 positions to within 0.38″ each. Both December 2024 nights use j1c009a. The nearby j1c009c track remains separate.
- JD-E853F0683D. The 2017 Subaru and DECam measurements test the ITF orbit within a known season. Excluding the entire 2017 season leaves only two seasons. Additional dates would be particularly valuable here.

## Identification checks

I compared the 88 directions against nominal satellite predictions from 115 JPL, 107 MPC and 36 local orbits. These lists overlap. The closest nominal separation was 126.5″. For the first gallery exposure, a SkyBoT query centred on the measured direction at Subaru returned (454158) at 23.54″ separation. Nearby stationary sources in NED do not follow the moving sequence.

SkyDex flagged two nearby fields at other epochs. I predicted each orbit at the dates and stations of the compared observations. The closest separations from the tabulated measurements in [James Mifflin’s four linkages](https://skydex.org/jupiter-itf-2011-2026) and the [two Kuiper belt recoveries](https://skydex.org/two-rubin-outer-classical-kbo-decam-recoveries) were 505.9″ and 1144.0″ respectively. The wider comparison also included Jovian Moon Hunt and Aditya Singh’s published measurements. The four shared records are listed above. Uncertain and unpublished orbits can escape these checks. We welcome independent measurements and new observing epochs.

## Credit

Anton Sibilev with OpenAI Codex. Credit the original MPC contributors, the observing teams, CFHT and CADC, the Víctor M. Blanco 4 m Telescope and DECam at CTIO, NOIRLab, Gaia DR3 and Pan-STARRS1 DR2. See the [project acknowledgements](https://sso.fullnode.pro/n-sats/#sources) for the archive credits. Based in part on data collected at Subaru Telescope and obtained from the SMOKA, which is operated by the Astronomy Data Center, National Astronomical Observatory of Japan.
