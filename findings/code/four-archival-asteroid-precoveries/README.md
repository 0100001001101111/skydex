# Four archival precovery candidates

B. Tossell · Parallax · 24 December 2026

These are new measurements on public exposures of four known objects. The 34 positions went to the MPC on 23 December. The public observation lists at the time of review contained 29, 14, 95 and 48 reference observations for 2024 LB13, 2021 EK53, 2026 KB3 and 2026 HT respectively. None of the additional measurements appeared there. We make no claim about acceptance, priority or discovery credit.

Start with [archive-notes.md](archive-notes.md), [archive-evidence.csv](archive-evidence.csv) and [archive-controls.csv](archive-controls.csv). Run `python3 verify-archive.py` for the image inventory, control-count arithmetic and coverage flags. The code cannot validate image detections independently.

* **2024 LB13.** The 2013 DECam pair is ambiguous alone. Adding the 2016 Subaru track to the 29 public measurements in the original weighted fit reduced the projected major-axis uncertainty at the earlier pair from about 151″ to 7.4″. The measured pair was about 1.9″ from that forecast. That model and statistic differ from the equal-weight maximum single-position error in this report. A broader search and a separate straight-line test did not clear their controls. Original observer names cannot be certified from initials alone.
* **2021 EK53.** The first pair measured motion over 896.84 seconds. The displacement vector differed from the prediction by 0.164″. Image subtraction and trail profiles favored motion. The comparison that failed against a stationary source is retained. A second, weaker night was left out of the proposal.
* **2026 KB3.** Six distinct public ZTF alerts from other exposures may already span most of the proposed interval. Five of the 16 individual measurements missed the 1% comparison threshold. The two nights with inadequate stationary controls have 155 and 339 usable comparisons. A search based on one survey plus the published positions predicted the other survey within 2.14″ in the original weighted calculation.
* **2026 HT.** All three nights passed the moving and stationary comparison tests, but seven of eight individual images missed the rank threshold. A different, earlier public alert is excluded. A fit to a sequence can look good even if some positions follow unrelated background structure. Rechecking the individual exposures matters.

For these two faint cases the original uncertainty stress test allowed a shared 0.5″ station-night error. The worst omitted-night separations were 2.145″ and 1.735″, respectively. See the per-image columns for that calculation. The summary and date-omission tables use a separate equal-weight fit for reproducibility.

Reference rows are from the MPC observation service. The comparison fit assigns a common 1″ working scale in each coordinate, so every position has equal weight. The measurement uncertainties apply to the image reduction and do not enter this particular diagnostic.


## Reading the orbit checks

[summary.csv](summary.csv) reports the two spans, the number of observations and root mean square error per coordinate from all 220 positions. [date-omissions.csv](date-omissions.csv) gives the largest angular error for each added date after all observations on that date were removed and the rest refitted. The trials started from the selected solution. The archive table gives diagnostics from the original weighted checks separately.

The fit used topocentric directions with geometric light time, planetary and lunar perturbations from [JPL DE440s](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp) and the leading solar relativistic term. Plot orbits show the shapes of the fitted osculating ellipses. Exact positions awaiting validation are omitted from the public attachments. The orbit test is a reported result. The exposure list enables independent measurement of the original data. Use the table verifier only to check the published inventory and ranks.

## Sources and credit

The [Minor Planet Center](https://docs.minorplanetcenter.net/mpc-ops-docs/faqs/) provides survey astrometry with support from NASA's Planetary Defense Coordination Office through grant 80NSSC22M0024 and University of Maryland–SAO subaward 106075-Z6415201, with additional computing support from the Tamkin Foundation. Survey and reporting credit stays with the original observatories.

To check the designated records, request ADES_DF for each designation from the [MPC observations service](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/get-obs/). The latest comparison here was at 22:19 UTC on 24 December 2026. The time span is the elapsed UTC calendar interval in days between the earliest and latest observations, using 365.25 days per Julian year.

* [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) supplied the Blanco 4 m DECam images. NSF's NOIRLab is operated by AURA under cooperative agreement with the US National Science Foundation. We acknowledge the US Department of Energy's role in constructing DECam and the original observing programs listed in the exposure table.
* This research is based in part on data collected at the Subaru Telescope, which is operated by the National Astronomical Observatory of Japan. [Hyper Suprime-Cam Legacy Archive](https://hscla.mtk.nao.ac.jp/doc/acknowledgement-hscla2020/) processing and distribution relied on Subaru and NAOJ's data center, the Rubin software project and Pan-STARRS 1 reference data. We acknowledge the significance of Maunakea to Native Hawaiians and the opportunity to use these observations. See Tanaka et al. (2021), Jurić et al. (2017) and Ivezić et al. (2019).
* Based on observations obtained with the Samuel Oschin 48-inch Telescope at the Palomar Observatory as part of the Zwicky Transient Facility project. [ZTF Phase I](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr13/src/dr13.html) had support from NSF AST-1440341 and the ZTF partners listed in the release notes. We acknowledge the Caltech Optical Observatories, IPAC and University of Washington operations teams. [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) operates at Caltech under contract with NASA.
* We thank the University of Hawaiʻi's NASA-funded ATLAS survey, the [NASA Planetary Data System Small Bodies Node](https://pdssbn.astro.umd.edu/data_sb/missions/atlas/index.shtml) and the teams operating its telescopes. See [Tonry et al. (2018)](https://doi.org/10.1088/1538-3873/aabadf).
* The stellar calibration uses ESA's [Gaia mission](https://www.cosmos.esa.int/web/gaia), with data processed by the Gaia Data Processing and Analysis Consortium under the Gaia Multilateral Agreement and support from its participating national institutions.

B. Tossell (Parallax) prepared this analysis with help from AI agents including Codex. Contributions to the report and derived tables are CC BY 4.0. Code is MIT. Original data and third-party publications remain subject to their own terms.
