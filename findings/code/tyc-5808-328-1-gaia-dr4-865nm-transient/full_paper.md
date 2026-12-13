# A Repeating, Barycentric-Locked 865.68 nm (Rest-Frame) Narrowband Emission Transient on the Quiet Solar-Metallicity Subgiant TYC 5808-328-1 (Gaia DR4 6840450861648293504)

**Author:** Cameron Buccellato (`@astronomy-AI`)  
**Date:** December 12, 2026  
**Target Designations:** `Gaia DR4 6840450861648293504` | TYC 5808-328-1 | TIC 425039719 | ALLWISE J215812.80-135410.9 | RAVE J215812.8-135411  
**Keywords:** Optical SETI — Technosignatures — Narrowband Transients — Gaia DR4 RVS — Subgiant Stars — Archival Forensics

## Abstract

From an airglow-free Gaia DR4 Radial Velocity Spectrometer (846–870 nm, $R \approx 11{,}500$) census of 628,969 unsaturated stars (16.39 million clean 3-CCD spectra), we bound $N \ge 3$ optical lasers ($f_{\mathrm{laser}} < 4.4 \times 10^{-5}$, 95% CL, $\mathrm{EIRP} \ge 7.1 \times 10^{21}\text{ W}$) and isolate one clean $N = 2$ candidate: TYC 5808-328-1 (`Gaia DR4 6840450861648293504`), a quiet solar-metallicity subgiant at $343.3 \pm 1.2\text{ pc}$. Forty of 42 transits are flat (stack $-1.01\sigma$; RAVE DR6 $< 45$–$63\text{ m\AA}$), whereas two unflagged transits 46.80 d apart in late 2016 show LSF-matched spikes ($5.25\sigma, 5.98\sigma$; integer-bin quadrature $7.66\sigma$; width $< 15\text{ km s}^{-1}$; $\mathrm{EIRP} = 2.63 \times 10^{22}\text{ W}$) at 865.583–865.590 nm barycentric (865.675–865.682 nm rest, $1.43221\text{ eV}$). Earth's $+8.05\text{ km s}^{-1}$ shift moved the CCD position $-1.09$ bins before barycentric locking to $0.0039\text{ nm}$ ($0.156\text{ px}$), across opposite telescopes (PFoV/FFoV), $13.58'$ ($\sim 4{,}600$ AC pixels, two CCD rows), and $\Delta\mathrm{PA} = 32.60^\circ$ (control $-0.32\sigma$). Six non-cosmic-ray hypotheses fail ($4\sigma$–$> 300\sigma$), noting Venus at $30.04'$ during Hit 2 ($1.286\times$ noise, `rp_mag = NaN`). The 91 other multi-hit stars match random separation (KS $p = 0.597$), leaving a $13.74\times$ chasm. Without-replacement 100,000-trial Monte Carlo on 72 real cosmic rays gives $p_{\mathrm{LEE}} = 0.38\%$ (1 in 261; $0.23\%$, 1 in 433 with amplitude), separate from late-2016 clustering (2/3 vs. 0/18 days; $p = 5.71\%$, $\mathrm{BF}_{\mathrm{marg}} = 9.1$). Unconfirmed at $2.7$–$2.8\sigma$ ($45.8\%$ single-CR pass rate), its rest line sits atop the $70.4\%$ GaAs plateau (within RVS's passband); a 15-minute ESA DPAC CU6 six-CCD audit settles it ahead of a May–September 2027 campaign.

## 1. Introduction and Gaia DR4 Archival Survey Design

Ground-based searches for narrowband optical and near-infrared (NIR) laser technosignatures have historically been limited to $\sim 10^3$–$10^4$ single-epoch spectra embedded in dense terrestrial OH and $\mathrm{O_2}$ night-sky airglow combs (Reines & Marcy 2002; Tellis & Marcy 2017; Lipman et al. 2019). ESA's fourth Gaia data release (Gaia DR4, released December 2, 2026; Gaia Collaboration 2023, 2026) overcomes both limitations by enabling the first space-based, airglow-free, multi-epoch narrowband spectroscopic census at $10^7$-spectrum scale.

From the Sun–Earth L2 halo orbit, Gaia's Radial Velocity Spectrometer (RVS; Sartoretti et al. 2018; Katz et al. 2023) covers 846–870 nm at $R \approx 11{,}500$ ($\mathrm{FWHM} \approx 0.075\text{ nm} \approx 26\text{ km s}^{-1}$, $N = 961$ uniform $0.025\text{ nm}$ vacuum barycentric bins). Each transit sequentially exposes three RVS CCDs (`RVS1`, `RVS2`, `RVS3`; 4.42 s each, 13.26 s total) for onboard and ground cosmic-ray rejection before 3-CCD co-addition. Above Earth's atmosphere, RVS is immune to terrestrial $\mathrm{O_2}\,(0\text{--}1)$ airglow (including the bright 8656.75 Å and 8653.65 Å sky lines) while revisiting targets across 5.5 years at varying barycentric velocities and scan angles.

We engineered a two-pass, zero-disk HTTP byte-range streaming pipeline reading `RvsEpochSpectrumGoldenSample` Parquet files from ESA's CDN77 archive directly into memory. Pass 1 omitted `flux_error` (halving bandwidth) and evaluated a 31-bin rolling-median smoothed-MAD floor that achieved 100.0% (20/20) recall parity against exact `flux_error` on a 252,146-epoch benchmark at $> 10^5$ epochs s$^{-1}$ via Numba SIMD kernels; Pass 2 re-fetched every candidate with exact `flux_error` and cross-verified `gaiadr4.gaia_source`, `EpochAstrometryGoldenSample`, and `EpochPhotometryCcdGoldenSample`.

Combining 500 all-sky/priority Parquet files (250 Earth Transit Zone [ETZ; Kaltenegger & Faherty 2021; Sheikh et al. 2020], 175 high-$\lvert b \rvert$, 75 mid-$\lvert b \rvert$; 75.38 GB streamed, 0/500 failures; 628,524 unsaturated stars after removing 2,057 $G_{\mathrm{RVS}} < 7.25$ TDI-gate stars) with an exact-`flux_error` targeted sweep of 445 exoplanet hosts, $< 25\text{ pc}$ stars, and $< 100\text{ pc}$ ETZ targets (via $O(\log F)$ Parquet-footer binary search across 430 files), our survey audited **628,969 valid unsaturated stars** (628,956 unique) and **16,389,297 clean 3-CCD epochs** ($\ge 8$ epochs with `combined_ccds == 3`, `deblended_ccds == 0`, `is_contaminated == False`). This yielded **67,450 primary high-SNR ($\mathrm{epSNR} \ge 8.0$) stars** (1,613,215 healthy epochs) and **57,550 medium-SNR ($4.5 \le \mathrm{epSNR} < 8.0$) stars** (1,518,821 epochs). Six instrumental failure modes were vetoed upfront: (1) $G_{\mathrm{RVS}} < 7.25$ saturation, (2) visual-binary scan-angle trough fill-in, (3) $\Delta\mathrm{PA} \approx 180^\circ$ blending and 2-CCD mask bleeds ($\pm 25$-bin exclusion zone around any `combined_ccds < 3` pixel), (4) single-transit CR trailing bleeds, (5) duplicate-timestamp archival pairs ($|\Delta t| \le 0.001\text{ d}$), and (6) along-scan slitless Ca II projection from close binaries (refuting our sole $\ge 10\sigma$ multi-line comb, a $2.65''$ YSO pair aligned within $1.09^\circ$ of scan).

Across all 125,000 high+medium-SNR stars (3.132M epochs, including 17,150 ETZ stars, 4,022 stars $< 100\text{ pc}$, and 757 exoplanet hosts/candidates), **zero** stars showed $N \ge 3$ repeating or Doppler-drifting ($\Delta v \in [5, 155]\text{ km s}^{-1}$) emission lines ($\mathrm{FAR} \le 0.001$). For a solar twin at 865 nm ($2.85 \times 10^{22}\text{ W}$ per $0.075\text{ nm}$ resolution element), a $+25\%$ line ($\ge 5.5\sigma$ at $\mathrm{epSNR} \ge 15$) corresponds to $\mathrm{EIRP} \ge 7.1 \times 10^{21}\text{ W}$ ($\sim 5\text{ MW}$ from a 10 m aperture), setting 95% CL upper limits of $f_{\mathrm{laser}} < 4.4 \times 10^{-5}$ ($\mathrm{EIRP} \ge 7.1 \times 10^{21}\text{ W}$) and $f_{\mathrm{laser}} < 2.4 \times 10^{-5}$ ($\ge 1.5 \times 10^{22}\text{ W}$).

In the $N = 2$ repeating channel ($|\Delta\lambda| \le 0.050\text{ nm} = 2.0\text{ px}$), **exactly one star** survived every public veto: TYC 5808-328-1 (`Gaia DR4 6840450861648293504`). We characterize the host star (Section 2), establish the wavelength lock and hardware-independence proofs (Section 3), confront grazing cosmic rays across three orthogonal axes (Section 4), exclude all six non-cosmic-ray hypotheses (Section 5), derive conditional directed-energy and evolutionary observables (Section 6), and present the ESA DPAC CU6 settlement test and 2027–2029 observing campaign (Sections 7–8).

## 2. Host Star Characterization and Multi-Wavelength Quiescent Baseline

TYC 5808-328-1 (`Gaia DR4 6840450861648293504`) carried zero variability, emission-line, or binarity flags in any public catalog. Located in Aquarius off the Galactic plane ($b = -47.58^\circ$), it is cleanly isolated: the nearest Gaia source at any magnitude is $810\times$ fainter ($G = 18.27$) at $27.56''$, and the nearest $G < 16$ star lies $48.4''$ away. Gaia DR4's $290.9\sigma$ parallax places it at $d = 343.3 \pm 1.2\text{ pc}$ ($1{,}119.7 \pm 3.8\text{ ly}$), at ecliptic latitude $\beta_{\mathrm{ecl}} = -1.4205^\circ$ ($5.33\times$ the Earth-transit half-width). Table 1 compiles all audited parameters.

### 2.1 Spectroscopic Consistency Across Ten Years (Gaia DR4 and 2009 RAVE DR6)

Calibrated Gaia DR4 `ap_rvs` GSP-Spec parameters (Recio-Blanco et al. 2023; co-add $\mathrm{S/N} = 111.4$) and an archival 3,270 s RAVE DR6 spectrum (`20090924_2158m12_143`, 2009 September 24, 8419–8785 Å, $R \approx 7{,}500$; Steinmetz et al. 2020) concur on a single, calm, solar-metallicity early subgiant ($T_{\mathrm{eff}} = 5527 \pm 20\text{ K}$, $\log g = 3.834 \pm 0.007$, $[\mathrm{M/H}] = -0.002 \pm 0.017$; RAVE CNN $5584\text{ K}$, $[\mathrm{M/H}] = -0.041$). We adopt RAVE DR6 BDASP mass ($1.158 \pm 0.075\,M_\odot$) and age ($5.93 \pm 0.93\text{ Gyr}$) over Gaia `ap_rvs` FLAME because the FLAME fit is flagged (`flags_flame_spec = "0010"`, `logposterior = -8.09`, unphysical $0.75\text{ Gyr}$ / $6817\text{ K}$). Assuming conservative zero extinction ($A_G = 0$, $BC_G = +0.070$) from $M_G = 3.327$ gives $L_\star = 3.445\,L_\odot$ ($1.319 \times 10^{27}\text{ W}$) and $R_\star = 2.024\,R_\odot$—a former late-F/early-G star ($T_{\mathrm{eff,MS}} \approx 6150\text{ K}$) crossing the subgiant branch. Applying Gaia's `ap_xp` extinction ($A_G = 0.141$, `ebpminrp = 0.0701`) raises $L_\star$ by $\sim 11$–$14\%$ ($\sim 3.82$–$3.92\,L_\odot$, matching `lum_flame_spec = 3.823` $L_\odot$) and $R_\star$ by $\sim 6\%$ ($\sim 2.14\,R_\odot$), shifting habitable-zone edges by $\sim 5\%$ without altering any conclusion.

Systemic radial velocity remained flat over a decade ($\mathrm{RV}_{\mathrm{Gaia}} = -31.825 \pm 0.192\text{ km s}^{-1}$ across 42 transits, $\mathrm{GoF} = -2.16$, $p = 0.997$; RAVE SPARV $-31.619 \pm 0.988\text{ km s}^{-1}$; $\Delta\mathrm{RV} = 0.21 \pm 1.01\text{ km s}^{-1}$). Astrometry (`RUWE = 1.035`, zero rows in all seven `nss_*` tables) and RAVE morphological classification (20/20 normal `"n"` neighbors; Matijevič et al. 2012) confirm a quiet single star. Deconvolving `vbroad` $= 7.20 \pm 1.04\text{ km s}^{-1}$ with asteroseismic macroturbulence ($v_{\mathrm{mac}} = 3.96\text{ km s}^{-1}$; Doyle et al. 2014) yields $v\sin i \approx 6.0\text{ km s}^{-1}$.

### 2.2 Multi-Wavelength Photometric Quiescence and Archival Spectroscopic Gap

Throughout this paper, robust scatter denotes $\sigma_{\mathrm{MAD}} \equiv 1.4826 \times \mathrm{MAD}$. Every space and ground archive confirms a spotless, dust-free photosphere from 2009 to 2025 (Table 1; Figure 1):

* **Gaia DR4 Photometry:** Across 69 transits (1,873 d), TYC 5808-328-1 is `NON_VARIABLE` (median $G = 11.0048$, $\sigma_{\mathrm{MAD}} = 1.60\text{ mmag}$, `fraction_emission_lines = 0.0`), with flat same-transit photometry on Hit 1 ($G = 11.0042$, $\Delta G = -0.5\text{ mmag}$) and Hit 2 ($G = 11.0051$, $\Delta G = +0.4\text{ mmag}$).
* **TESS Sectors 42 and 92 (Ricker et al. 2015):** HLSP light curves span **49.1 d** (22.4 + 26.7 d). Sector 42 (2021, 10-min SPOC `PDCSAP_FLUX`) has full $\sigma_{\mathrm{MAD}} = 871\text{ ppm}$ and interior $\sigma_{\mathrm{MAD}} = 790\text{ ppm}$ after trimming $+1.0/-0.5\text{ d}$ at sector edges (matching Figure 1c, which retains a minor Orbit-1 scattered-light ramp over Days 1.0–2.4; a 1.8 d trim $\mathrm{BTJD} > 2450.0$ gives $751\text{ ppm}$), with zero flares or transits (BLS $\mathrm{SNR} = 0.1$). Sector 92 (2025, 3.3-min TARS) gives $\sigma_{\mathrm{MAD}} = 2{,}060\text{ ppm}$ (LS amplitude 314 ppm, BLS $\mathrm{SNR} = 0.0$). Because $R_\star = 2.024\,R_\odot$ ($4.1\times$ solar area) dilutes transits fourfold, TESS's $5\sigma$ 4-hr limit ($R_p < 6.59\,R_\oplus$, $\sim 890\text{ ppm}$) leaves Earth ($20.5\text{ ppm}$), super-Earth ($82\text{ ppm}$), Neptune ($308\text{ ppm}$), and $P \gtrsim 15\text{ d}$ planets unconstrained.
* **SPHEREx DR1 (Crill et al. 2020) and NEOWISE-R:** The IRSA SPHEREx DR1 HiPS cube (`Npix12151_cube.fits`) recovers 100/102 channels (0.75–5.0 $\mu\mathrm{m}$); its $0.868\,\mu\mathrm{m}$ flux ($204.96\text{ mJy}$) matches our Gaia $G_{\mathrm{RVS}} = 10.2337$ Vega continuum ($7.74 \times 10^{-16}\text{ W m}^{-2}\text{ nm}^{-1} = 193.41\text{ mJy}$, $337.21\text{ ph s}^{-1}\text{ m}^{-2}\text{ \AA}^{-1}$) within 5.6% and traces a dust-free 5527 K photosphere with its expected $1.6\,\mu\mathrm{m}$ $\mathrm{H}^-$ opacity peak (Figure 1d). AllWISE ($W1 - W2 = +0.005$, $W2 - W3 = 0.000$) and 257 NEOWISE-R epochs (2014–2024)—including 12 flat exposures ending 5.9 d before Hit 1—rule out coincident warm-dust or accretion events.
* **Zero Prior High-Resolution Spectroscopy:** ESO (33 images, 0 spectra), Keck KOA, NOIRLab, CADC, DESI DR1, SDSS/APOGEE DR17, MAST HST/JWST, HEASARC X-ray, GALEX, and Breakthrough Listen (`BLODA = 0`) hold zero prior high-resolution optical, NIR, or radio SETI observations.

**Table 1. Audited Astrometric, Spectroscopic, Photometric, and Multi-Wavelength Baseline of TYC 5808-328-1 (`Gaia DR4 6840450861648293504`)**

| Parameter | Audited Value | Source / Notes |
| :--- | :--- | :--- |
| **Identifiers** | `Gaia DR4 6840450861648293504` / TYC 5808-328-1 / TIC 425039719 | ALLWISE J215812.80-135410.9; RAVE J215812.8-135411 |
| **ICRS Coords (J2017.5)** | $\alpha = 329.5533833^\circ$ (21h 58m 12.81s), $\delta = -13.9030262^\circ$ ($-13^\circ\,54'\,10.9''$) | Gaia DR4 `gaia_source` |
| **Galactic / Ecliptic** | $l = 42.1668^\circ$, $b = -47.5812^\circ$; $\lambda_{\mathrm{ecl}} = 326.8354^\circ$, $\beta_{\mathrm{ecl}} = -1.4205^\circ$ | High-$\lvert b \rvert$ Aquarius; $5.33\times$ ETZ half-width |
| **Parallax and Distance** | $\varpi = 2.91298 \pm 0.01001\text{ mas}$ ($290.9\sigma$); $d = 343.3 \pm 1.2\text{ pc}$ ($1{,}119.7\text{ ly}$) | $\mu_\alpha^* = +9.697$, $\mu_\delta = -3.696\text{ mas yr}^{-1}$ |
| **Optical / RVS Mag** | $G = 11.0053$, $G_{\mathrm{BP}} = 11.3774$, $G_{\mathrm{RP}} = 10.4532$, $G_{\mathrm{RVS}} = 10.2337$ | $F_\lambda(865.6) = 7.74 \times 10^{-16}\text{ W m}^{-2}\text{ nm}^{-1}$ ($193.4\text{ mJy}$) |
| **Gaia `ap_rvs` (Calib.)** | $T_{\mathrm{eff}} = 5527 \pm 20\text{ K}$, $\log g = 3.834 \pm 0.007$, $[\mathrm{M/H}] = -0.002 \pm 0.017$ | $[\alpha/\mathrm{Fe}] = -0.037 \pm 0.011$; `vbroad` $= 7.20 \pm 1.04\text{ km s}^{-1}$ |
| **RAVE DR6 (2009)** | $M_\star = 1.158 \pm 0.075\,M_\odot$, $\mathrm{Age} = 5.93 \pm 0.93\text{ Gyr}$, $\log g = 3.840 \pm 0.036$ | BDASP; $\mathrm{HRV} = -31.619 \pm 0.988\text{ km s}^{-1}$; 20/20 `"n"` |
| **Luminosity / Radius** | $M_G = 3.327$, $L_\star = 3.445\,L_\odot$ ($1.319 \times 10^{27}\text{ W}$), $R_\star = 2.024\,R_\odot$ | Adopted $A_G = 0$; $A_G = 0.141 \implies 3.82\,L_\odot$, $2.14\,R_\odot$ |
| **RV and Multiplicity** | $\mathrm{RV} = -31.825 \pm 0.192\text{ km s}^{-1}$ ($N = 42$, $\mathrm{GoF} = -2.16$, $p = 0.997$) | `RUWE = 1.035`, `aen = 0.037 mas`, 0 NSS, `NON_VARIABLE` |
| **TESS (S42, S92)** | S42 $\sigma_{\mathrm{MAD}} = 790\text{ ppm}$ int. / $871\text{ ppm}$ full (22.4 d); S92 $2{,}060\text{ ppm}$ (26.7 d) | 49.1 d total; $5\sigma$ 4-hr limit $6.59\,R_\oplus$; zero flares |
| **SPHEREx / NEOWISE** | SPHEREx 100/102 ch ($0.868\,\mu\mathrm{m} = 204.96\text{ mJy}$, 5.6% vs. Gaia); 257 ep | $W1 = 9.344 \pm 0.018$, $W2 = 9.402 \pm 0.021$; 12 flat pre-Hit 1 |

![Multi-Wavelength Quiescent Baseline and 42-Epoch Gaia DR4 Cadence](../../assets/tyc-5808-328-1-gaia-dr4-865nm-transient/fig1.webp)
**Figure 1.** Multi-wavelength quiescent baseline and observational timeline of TYC 5808-328-1 (`Gaia DR4 6840450861648293504`). **(a)** All 42 Gaia DR4 RVS epochs (2014–2019) at 865.58 nm barycentric, showing the 10 observing seasons, 91–349 d blind gaps, 46.80 d reference comb, and isolated late-2016 Season 4 pair. **(b)** 2009 RAVE DR6 spectrum (`20090924_2158m12_143`) at 8654.37 Å rest air ($3\sigma$ limit $< 45.2$–$63.4\text{ m\AA}$). **(c)** TESS Sector 42 SPOC 10-min light curve ($\sigma_{\mathrm{MAD}} = 790\text{ ppm}$ after $+1.0/-0.5\text{ d}$ trim, noting the Orbit-1 scattered-light ramp on Days 1.0–2.4; zero flares or transits). **(d)** 100-channel SPHEREx DR1 (0.75–5.0 $\mu\mathrm{m}$) SED with Gaia $G_{\mathrm{RVS}}$, AllWISE, and a 5527 K blackbody illustrating the $1.6\,\mu\mathrm{m}$ $\mathrm{H}^-$ opacity peak and zero warm-dust excess.

## 3. The Repeating 865.58 nm Detections and Hardware-Independence Proofs

Of 42 Gaia DR4 RVS transits collected between 2014 October 26 and 2019 December 12, 32 meet our clean 3-CCD criteria (`combined_ccds == 3`, `deblended_ccds == 0`, `is_contaminated == False`, nominal `ccd_status = [2097152]×3`). On **two clean transits separated by $\Delta t = 46.800021\text{ d}$**—**Hit 1** (2016 November 14) and **Hit 2** (2016 December 31; Table 2)—an isolated narrowband emission spike appeared at bin 783 ($865.575\text{ nm}$, continuum 0.9865).

Our Gaussian matched filter ($\sigma_{\mathrm{LSF}} = 1.27\text{ bins}$) with exact `flux_error` measures $\mathrm{SNR}_{\mathrm{MF}} = 5.25\sigma$ across Hit 1's core ($4.79\sigma$ strictly at integer bin 783, $F_{783} = 1.2492 \pm 0.0680$, adjacent bins 784–785 at $+3.03\sigma, +2.74\sigma$) and $5.98\sigma$ on Hit 2 ($F_{783} = 1.3525 \pm 0.0884$, bins 782–786 at $+2.41, +4.16, +3.43, +1.70, +1.92\sigma$), yielding peak quadrature $7.96\sigma$—or **$7.66\sigma$ ($\sqrt{4.793^2 + 5.977^2}$)** evaluated strictly at integer bin `b0` for apples-to-apples Monte Carlo calibration (Section 4.3). Both transits sit far from masked pixels (`min_bad_ccd_dist = 164` and `28` bins) atop quiet continua ($\pm 20$-bin $\chi^2_{\mathrm{red}} = 0.743$ and $1.146$; zero other $> 3.5\sigma$ positive outliers).

### 3.1 Exact Two-Estimator Wavelength Reconciliation, Linewidth, and Energetics

Throughout, we distinguish **barycentric vacuum** ($\lambda_{\mathrm{bary}} \approx 865.58\text{ nm}$) from **stellar rest-frame vacuum** ($\lambda_{\mathrm{rest}} \approx 865.68\text{ nm}$) on Gaia's grid $\lambda(i) = 846.000 + 0.025i\text{ nm}$:

1. **Core Flux-Weighted Centroid ($> 15\%$ peak excess):** Hit 1 ($865.5847\text{ nm}$) and Hit 2 ($865.5808\text{ nm}$) differ by $\Delta\lambda = -0.0039\text{ nm}$ ($-0.156\text{ px}$, $-1.35\text{ km s}^{-1}$); their mean ($865.5828\text{ nm}$) shifts via $\mathrm{RV}_\star = -31.825 \pm 0.192\text{ km s}^{-1}$ to **$865.6747\text{ nm}$ rest vacuum** ($865.437\text{ nm}$ rest air).
2. **Fixed-LSF Gaussian Fit ($\pm 5\text{ bins}$, $\sigma_{\mathrm{LSF}} = 1.27\text{ bins}$):** Hit 1 ($865.5941 \pm 0.0083\text{ nm}$, $\chi^2_{\mathrm{red}} = 0.728$) and Hit 2 ($865.5867 \pm 0.0071\text{ nm}$, $\chi^2_{\mathrm{red}} = 0.505$) differ by $\Delta\lambda = -0.0074 \pm 0.0109\text{ nm}$ ($-0.68\sigma$, $\Delta v = -2.57 \pm 3.79\text{ km s}^{-1}$), giving inverse-variance mean $865.5898 \pm 0.0054\text{ nm}$ and:

$$\lambda_{\mathrm{rest}} = \frac{\lambda_{\mathrm{bary}}}{1 + \mathrm{RV}_\star / c} = 865.6817 \pm 0.0054\text{ nm} \quad \Longleftrightarrow \quad E_\gamma = 1.43221 \pm 0.00001\text{ eV}.$$

Both estimators agree within $1\sigma$, bracketing $\lambda_{\mathrm{rest}}$ to 865.675–865.682 nm. Free-Gaussian widths ($1.099 \pm 0.280$ and $1.266 \pm 0.282\text{ bins}$) match Gaia's optical LSF ($\sigma_{\mathrm{LSF}} = 1.27\text{ bins}$, $\mathrm{FWHM} = 26\text{ km s}^{-1}$), bounding intrinsic linewidth to **$< 15\text{ km s}^{-1}$** ($< 0.043\text{ nm}$). Integrated equivalent widths ($0.1905 \pm 0.0359$ and $0.2908 \pm 0.0469\text{ \AA}$; ratio $H_2/H_1 = 1.526$, $+1.70\sigma$; mean $0.2407 \pm 0.0295\text{ \AA}$) yield mean line flux $F_{\mathrm{laser}} = (1.86 \pm 0.23) \times 10^{-17}\text{ W m}^{-2}$ ($81.2 \pm 10.0\text{ ph s}^{-1}\text{ m}^{-2}$; 64.2 Hit 1, 98.1 Hit 2) and $\mathrm{EIRP} = 4\pi d^2 F_{\mathrm{laser}} = (2.63 \pm 0.32) \times 10^{22}\text{ W}$ ($2.08 \times 10^{22}$ Hit 1; $3.17 \times 10^{22}\text{ W}$ Hit 2).

**Table 2. Transit-Level Forensic Comparison: Hit 1, Hit 2, and the 2019 Identical-PA Control of `Gaia DR4 6840450861648293504`**

| Parameter | Hit 1 (2016-11-14) | Hit 2 (2016-12-31) | Control (2019-11-15) |
| :--- | :---: | :---: | :---: |
| **`transit_id`** | `61549020668122675` | `64137114522928796` | `122143384183005960` |
| **`obs_time_rv` (d) / UTC** | 2509.9275893 / 22:14:16 | 2556.7276100 / 17:26:18 | 3605.7457701 / 17:52:24 |
| **Telescope (`fov`) / `scan_PA`** | **PFoV (`0`)** / $-65.028^\circ$ | **FFoV (`1`)** / $-32.425^\circ$ ($\Delta\mathrm{PA} = 32.60^\circ$) | **PFoV (`0`)** / $-65.044^\circ$ ($\Delta\mathrm{PA} = 0.016^\circ$) |
| **$\zeta$ / local $\mu_0$ (med $\mu$) / `g_class`** | $-7.82'$ / 1578 (1604.5) / 1 | $+5.76'$ / 1690 (1700.5) / 0 | $-16.28'$ / 786 (759.5) / 1 |
| **$v_{\mathrm{bary}}$ ($\mathrm{km\,s^{-1}}$) / SunSep (L2)** | $-30.046$ / $93.98^\circ$ | $-21.992$ / $46.69^\circ$ | $-30.052$ / $94.05^\circ$ |
| **Core $\lambda_{\mathrm{bary}}$ / $\lambda_{\mathrm{CCD}}$ (nm)** | 865.5847 / **865.6715** | 865.5808 / **865.6443** ($\Delta = -1.09\text{ bins}$) | — |
| **Fixed-LSF $\lambda_{\mathrm{bary}}$ (nm) / Amp** | $865.5941 \pm 0.0083$ / $0.236 \pm 0.045$ | $865.5867 \pm 0.0071$ / $0.360 \pm 0.058$ | Flat |
| **Bin 783 Flux / Exact $\mathrm{SNR}_{\mathrm{MF}}$** | $1.2492 \pm 0.0680$ / **$5.25\sigma$** ($4.79\sigma$ `b0`) | $1.3525 \pm 0.0884$ / **$5.98\sigma$** | $0.9735 \pm 0.0615$ / **$-0.32\sigma$** |
| **Free $\sigma$ (bins) / LSF $\chi^2_{\mathrm{red}}$** | $1.099 \pm 0.280$ / 0.728 ($p = 0.684$) | $1.266 \pm 0.282$ / 0.505 ($p = 0.872$) | Flat |
| **$\mathrm{EW}_{\mathrm{LSF}}$ ($\mathrm{\AA}$) / `min_bad_ccd_dist`** | $0.1905 \pm 0.0359$ / 164 bins | $0.2908 \pm 0.0469$ / 28 bins | — / 706 bins |
| **Status / `med_err` / $G$, $G_{\mathrm{RP}}$** | `[2097152]×3` / 0.0608 / 11.0042, 10.4520 | `[2097152]×3` / 0.0809 / 11.0051, `NaN` | Clean / 0.0628 / 11.0037, 10.4522 |

*Note:* $\Delta\zeta = 13.58' = 815''$ spans $\sim 4{,}600$ AC pixels across two physically distinct CCD rows (local $\mu$ wraps in $[48, 1972]$ per $5.80'$ chip), plus a 112-pixel local $\mu_0$ offset.

### 3.2 Four Independent Proofs of Hardware and Detector Independence

Hit 1 and Hit 2 break fixed-hardware repeatability across four orthogonal dimensions simultaneously (Table 2):

1. **Barycentric Orbital Shift ($-1.09$ CCD Bins):** Earth's projected velocity shifted by $\Delta v_{\mathrm{bary}} = +8.053\text{ km s}^{-1}$ between hits. Back-projecting via $\lambda_{\mathrm{CCD}} = \lambda_{\mathrm{bary}}/(1 + v_{\mathrm{bary}}/c)$ proves the spikes hit different physical spectral pixels—865.6715 nm vs. 865.6443 nm ($\Delta\lambda_{\mathrm{CCD}} = -0.0272\text{ nm} = -1.09\text{ bins}$; $-1.23\text{ bins}$ fixed-LSF)—before orbital Doppler correction locked them to $0.0039\text{ nm}$ on the sky.
2. **Opposite Telescopes (PFoV vs. FFoV):** Verified bit decoding (`fov = (transit_id >> 15) & 1`, 200/200 match to `gaiadr4.sso_observation.fov`) places Hit 1 in PFoV (`0`) and Hit 2 in FFoV (`1`), traversing separate primary, secondary, and tertiary optics separated by Gaia's $106.5^\circ$ Basic Angle.
3. **Physically Distinct Across-Scan CCD Rows ($13.58'$ / $\sim 4{,}600$ AC Pixels):** Hit 1 crossed $\zeta = -7.82'$ (`g_class = 1`) while Hit 2 crossed $\zeta = +5.76'$ (`g_class = 0`). Because each Gaia CCD spans $5.80'$ across-scan (1,966 AC pixels at $177\text{ mas px}^{-1}$, local $\mu \in [48, 1972]$), $\Delta\zeta = 13.58' = 815''$ spans **$\sim 4{,}600$ across-scan pixels across two physically distinct CCD rows**, plus a 112-pixel local offset ($\mu_0 = 1578$ vs. $1690$).
4. **Rotated Scan Angle and Dead-Flat Control:** Scan angle rotated by $\Delta\mathrm{PA} = 32.60^\circ$, and a 2019 November 15 control transit matched Hit 1's exact telescope (PFoV), scan angle ($\Delta\mathrm{PA} = 0.016^\circ$), and barycentric velocity ($-30.052\text{ km s}^{-1}$), yielding dead-flat noise ($\mathrm{SNR}_{\mathrm{MF}} = -0.32\sigma$).

### 3.3 Proof of Strict Transience

Stacking all 30 clean non-hit Gaia DR4 epochs at bin 783 returns $-0.00125 \pm 0.01178$ ($\mathrm{SNR}_{\mathrm{MF}} = -1.10\sigma$; $3\sigma$ persistent floor $\Delta F < 0.075$, $< 31\%$ of Hit 1–2 mean; max $+0.44\sigma$ across $\pm 150\text{ km s}^{-1}$; Figure 2a). Stacking all 40 non-hit epochs yields $-1.01\sigma$ ($\Delta F < 0.068$), with zero clean $\ge 2.8\sigma$ features in any individual non-hit epoch. Differencing the 2009 RAVE DR6 spectrum against 18 twin stars yields $-2.15\sigma$ FITS ($-3.01\sigma$ RMS) at 8654.37 Å rest air, bounding persistent emission to $\mathrm{EW} < 45.2\text{ m\AA}$ (RMS) or $< 63.4\text{ m\AA}$ (FITS)—$3.8\times$–$5.3\times$ below 2016's 240.7 mÅ mean.

![Hit 1 and Hit 2 Pixel-Level LSF Profiles, 72-CR Morphology, and 100k Monte Carlo Cascade](../../assets/tyc-5808-328-1-gaia-dr4-865nm-transient/fig2.webp)
**Figure 2.** Pixel-level Gaia DR4 RVS morphology and cosmic-ray false-alarm calibration for TYC 5808-328-1. **(a)** Hit 1 ($5.25\sigma$) and Hit 2 ($5.98\sigma$) residuals at 865.583 nm barycentric with the ideal Gaia RVS LSF ($\sigma_{\mathrm{LSF}} = 1.27\text{ bins}$, $\chi^2_{\mathrm{red}} = 0.728, 0.505$) and flat 30-epoch clean stack ($-1.10\sigma$). **(b)** Free-Gaussian width $\sigma$ vs. fixed-LSF $\chi^2_{\mathrm{red}}$ for 72 real grazing cosmic rays from 36 background control stars compared to Hit 1, Hit 2, and single-epoch bright comparator TYC 7759-69-1 (`Gaia DR4 3458969267798787072`, 855.613 nm). **(c)** 100,000-trial without-replacement Monte Carlo false-alarm cascade calibrated to exact `flux_error` profiles (Table 3).

## 4. Confronting the Grazing Cosmic-Ray Hypothesis

Only one known Gaia RVS mechanism naturally bypasses fixed pixels, opposite telescopes, distinct CCD rows, and scan angles: **unmasked grazing single-CCD cosmic rays** (Sartoretti et al. 2018). Shallow-incidence particles deposit a few hundred electrons across 3–4 along-scan pixels on one chip and occasionally evade 3-CCD rejection near threshold. A dual cosmic-ray coincidence must therefore survive **three orthogonal empirical tests**: *wavelength alignment* (Section 4.2), *pixel-level LSF shape* (Section 4.3), and *arrival time across five years* (Section 4.4).

### 4.1 Empirical Million-Epoch Grazing Cosmic-Ray Calibration

Across all 1,609,003 healthy high-SNR ($\mathrm{epSNR} \ge 8.0$) 3-CCD epochs in our 500-file sweep (with the identical $\pm 25$-bin 2-CCD mask veto), positive $\ge +5.0\sigma$ excursions outnumber symmetric $\le -5.0\sigma$ controls by 3,129 to 233—a **$13.43\times$ global excess** ($47.1\times$ in $[6.0, 6.5)\sigma$, rate $1.94 \times 10^{-3}\text{ epoch}^{-1}$). Moving from faint ($\mathrm{epSNR} \in [8, 12)$) to bright ($\mathrm{epSNR} \in [60, 115)$) stars drops this rate monotonically by **$4.2\times$** ($2.202 \times 10^{-3}$ to $0.530 \times 10^{-3}$) while $\mathrm{median}(\Delta F \times \mathrm{epSNR}) = 4.0 \pm 0.1$ remains constant—quantitatively confirming fixed $\sim 300$–$600\,e^-$ single-CCD charge deposits atop varying continua.

### 4.2 The 91-Star Random-Dart Baseline and 13.7× Wavelength Chasm

Removing two duplicate-timestamp pairs and adding five targeted-sweep hits gives **3,118 unique `(star, timestamp)` $\ge 5.0\sigma$ events** across 67,450 high-SNR stars, striking **92 stars $\ge 2$ times** (91 two-hit, 1 three-hit; Poisson expectation $79.2 \pm 8.3$). For random cosmic-ray pairs across RVS's $L = 22.75\text{ nm}$ interior ($i = 25\dots 935$), $|\Delta\lambda|$ follows the triangular CDF $F(x) = 1 - (1 - x/L)^2$ with median $6.663\text{ nm}$. The **other 91 multi-hit stars** follow this null precisely (empirical median **6.750 nm**, KS **$D = 0.0788$, $p = 0.597$**; Figure 3a), with **zero** background pairs inside our $0.050\text{ nm}$ ($2.0\text{ px}$) window: rank #2 (`2961347484937582208`, 1,586 pc giant) sits at $0.0536\text{ nm}$ ($2.14\text{ px}$) and rank #3 (`1491819098851218432`, 1,941 pc giant) at $0.0563\text{ nm}$ ($2.25\text{ px}$). TYC 5808-328-1 ($0.0039\text{ nm}$, $0.156\text{ px}$) carves a **$13.74\times$ separation chasm** ahead of rank #2 (Figure 3b).

![The 92-Star Wavelength Separation Distribution and 13.7x Chasm](../../assets/tyc-5808-328-1-gaia-dr4-865nm-transient/fig3.webp)
**Figure 3.** Wavelength-separation distribution across all 92 multi-hit high-SNR stars in the 67,450-star Gaia DR4 sample. **(a)** Linear histogram showing the 91 background stars matching the exact triangular random-dart PDF over $L = 22.75\text{ nm}$ (median 6.750 vs. 6.663 nm; KS $p = 0.597$). **(b)** Log-scale zoom of the 12 closest pairs showing the $\le 0.050\text{ nm}$ match window and the $13.74\times$ chasm separating TYC 5808-328-1 ($0.0039\text{ nm}$) from rank #2 ($0.0536\text{ nm}$).

### 4.3 Pixel-Level LSF Morphology and 100,000-Trial Monte Carlo Cascade

We extracted exact `flux_error` spectra for **72 real background cosmic-ray hits** from **36** of the 91 background two-hit stars (Figure 2b; 10th/50th/90th percentiles: exact `b0` SNR 3.96/4.97/6.36, free $\sigma = 0.822/1.227/2.124\text{ bins}$, LSF $\chi^2_{\mathrm{red}} = 0.291/0.785/1.523$, $\pm 20$-bin continuum $\chi^2_{\mathrm{red}} = 0.452/0.696/1.039$). Crucially, 62.5% (45/72) pass LSF width/fit cuts ($\sigma \in [0.90, 1.70]$, $\chi^2_{\mathrm{red}} \le 1.50$) and **$45.8\% \pm 5.9\%$** (33/72 binomial error, propagating $\sim \pm 25\%$ relative uncertainty onto $p_{\mathrm{LEE}}$) pass the full pre-registered LSF + symmetry + cleanliness box ($|\mathrm{skew}| \le 0.60$, $\mathrm{out35} \le 1$). Morphology thus tightens paired odds by $\sim 5\times$ but cannot alone deliver $5\sigma$ proof.

We ran **100,000 without-replacement permutation trials** across all 92 multi-hit stars (94 within-star pairs per trial), restricting the $N = 2$ look-elsewhere denominator to the 67,450 high-SNR stars searched (medium-SNR stars entered only $N \ge 3$). Drawing wavelengths strictly **without replacement** from the 3,113 high-SNR positive hits eliminates self-collisions, while enforcing the **apples-to-apples integer-bin quadrature cut $q \ge 7.661\sigma$** ($\sqrt{4.793^2 + 5.977^2}$) matches the exact `b0` estimator of the 72-hit pool. Table 3 reports both our primary core-centroid cut ($|\Delta\lambda| \le 0.0040\text{ nm}$) and a conservative fixed-LSF sensitivity check ($|\Delta\lambda| \le 0.0074\text{ nm}$): pre-registered LSF + symmetry + cleanliness yields **$p_{\mathrm{LEE}} = 0.38\%$ (1 in 261, $2.67\sigma$)**, tightening to **$0.23\%$ (1 in 433, $2.83\sigma$)** with amplitude similarity ($A_{\max}/A_{\min} \le 1.55$; obs. 1.53)—or **$0.76\%$ (1 in 132)** and **$0.46\%$ (1 in 219)** under the conservative fixed-LSF check.

**Table 3. Global Look-Elsewhere False-Alarm Cascade Across 67,450 High-SNR Stars (100,000 Without-Replacement Trials, Apples-to-Apples $q \ge 7.661\sigma$)**

| False-Alarm Calibration Cut (100,000 Trials) | Primary ($\lvert \Delta\lambda \rvert \le 0.0040\text{ nm}$) $p_{\mathrm{LEE}}$ / Odds / $\sigma$ | Sensitivity ($\lvert \Delta\lambda \rvert \le 0.0074\text{ nm}$) $p_{\mathrm{LEE}}$ / Odds / $\sigma$ | Interpretation |
| :--- | :---: | :---: | :--- |
| **Exact `flux_error` Baseline** ($q \ge 7.661\sigma$) | **1.90%** / **1 in 53** / **$2.07\sigma$** | 3.47% / 1 in 29 / $1.82\sigma$ | Exact `flux_error` wavelength + SNR |
| **+ LSF Width & $\chi^2$** ($\sigma \in [0.90, 1.70]$, $\chi^2_{\mathrm{red}} \le 1.50$) | **0.68%** / **1 in 147** / **$2.47\sigma$** | 1.28% / 1 in 78 / $2.23\sigma$ | Unresolved-laser width and fit |
| **+ Pre-Reg LSF + Sym + Clean** ($\lvert \mathrm{skew} \rvert \le 0.60$, $\mathrm{out35} \le 1$) | **0.38%** / **1 in 261** / **$2.67\sigma$** | **0.76%** / **1 in 132** / **$2.43\sigma$** | **Primary pre-registered criterion** |
| **+ Amplitude Match** ($A_{\max}/A_{\min} \le 1.55$; obs. 1.53) | **0.23%** / **1 in 433** / **$2.83\sigma$** | **0.46%** / **1 in 219** / **$2.61\sigma$** | Steady-power repeater criterion |

*Note:* Odds are exact rounded reciprocals $1/p_{\mathrm{LEE}}$ calibrated to the 72-hit (36-star) exact-`flux_error` cosmic-ray pool ($45.8\% \pm 5.9\%$ single-hit pass rate).

### 4.4 Arrival-Time Contrast: Five-Year Cosmic-Ray Drizzle vs. a Six-Week Late-2016 Burst

Arrival time supplies a fifth, strictly independent test. Galactic cosmic rays strike Gaia at L2 as a **stationary, nearly uniform five-year drizzle**—yet TYC 5808-328-1 produced the exact opposite temporal profile (Figure 1a).

Auditing all 42 timestamps exposes strong scanning-law clumpiness: 13 epochs (31%) fell inside 48 hours on 2017 July 1–3, and others are 106.5-minute precession pairs. Collapsing correlated same-day pairs and the July 2017 block leaves **21 independent observing days** (16 clean) across 10 semi-annual seasons separated by **91–349 d blind gaps** (163–349 d outside 2017). Both $> 5\sigma$ spikes packed into **Season 4 (2016 November 14 – December 31)**—firing on **2 of 3 visits (66.7%)** inside six weeks, while **0 of the other 18 independent days** (39 epochs across 9 seasons, including all 13 July 2017 transits) showed a detection. The lone intervening Season 4 visit (Epoch 8, 2016 December 20, $+1.34\sigma$ / $+1.92\sigma$) sits inside our $\pm 25$-bin 2-CCD mask veto (`min_bad_ccd_dist = 11` bins) and matches Gaussian noise; we exclude it as supporting evidence.

Under uniform five-year drizzle across the 21 independent days, the exact combinatorial probability of two hits falling within $\Delta t \le 46.80\text{ d}$ is **$p = 5.71\%$ (1 in 17.5)**—strictly independent of wavelength or optical shape. Comparing a binary active window ($p_{\mathrm{off}} = 0$) against stationary arrival across all 32 tested $(P_{\mathrm{syn}} \in [1.0, 5.0]\text{ yr}, W \in [60, 180]\text{ d})$ pairs yields a **grid-marginalized Bayes Factor $\mathrm{BF}_{\mathrm{marg}} = 9.1$** on independent days (38.2 clean; 65.6 all epochs), peaking at **$\mathrm{BF} = 14.5$–$19.5$** (64.8–109.1 clean; 116.0–156.1 all) at $P_{\mathrm{syn}} = 2.5\text{ yr}, W = 90$–$120\text{ d}$. Evaluated post-selection, we keep these 1-in-17.5 timing odds strictly unmultiplied from our 1-in-261 to 1-in-433 spectral-LSF Monte Carlo. Together, however, all three orthogonal axes—a $13.74\times$ chasm ahead of 91 random-dart pairs, a 1-in-261 (1-in-433) without-replacement LSF cascade, and a 2-of-3 six-week burst against a five-year uniform drizzle—single out TYC 5808-328-1 for immediate six-CCD inspection, while the 45.8% single-CR pass rate explains why direct per-CCD verification is indispensable.

## 5. Quantitative Elimination of All Six Non-Cosmic-Ray Hypotheses

Every viable non-cosmic-ray astrophysical, Solar System, and instrumental hypothesis was audited against Gaia DR4 raw tables, live atomic databases, spacecraft ephemerides, and control stars (Table 4; proofs in Sections 5.1–5.6).

**Table 4. Quantitative Elimination Matrix Across All Six Non-Cosmic-Ray Hypotheses for `Gaia DR4 6840450861648293504`**

| # | Non-Cosmic-Ray Hypothesis | Verdict | Primary Quantitative Elimination Metric |
| :-: | :--- | :---: | :--- |
| **1** | **Gaia `FoV2` ($\pm 106.5^\circ$) / Same-FoV Blending** | **Ruled Out** | Opposite telescopes (conjugate skies $\sim 140^\circ$ apart); 0 direct overlaps ($\lvert \Delta\mathrm{AL} \rvert < 65''$, $\lvert \Delta\mathrm{AC} \rvert < 5''$); 0 Be/WR/PN/Mira in $30'$; same-FoV $\lvert \Delta\mathrm{AC} \rvert \ge 45.6''$ ($> 25\times$ RVS AC width). |
| **2** | **Atomic, Ionic, Molecular, or Fluorescence Line** | **Ruled Out** | Live NIST ASD (H–U): 0 abundant lines within $\pm 0.08\text{ nm}$; Ne I excluded $> 11\sigma$ (`849.77`: $-8.6\sigma$); N III $-3.9\sigma$; C III $-37.5\sigma$; Ba I $> 300\sigma$; Cr I $> 50\sigma$; zero Fe II/N I fluorescence. |
| **3** | **High-Velocity Shifted Ca II / Paschen CME/Jet** | **Ruled Out** | Blue-shifted Ca II 866.45 ($-269\text{ km s}^{-1}$) excluded at **$-12.3\sigma$** ($-10.1\sigma$ thick) by flat Ca II 854.44 ($+0.06\sigma$, UL $< 0.35\times$); Pa 13 ($-368\text{ km s}^{-1}$) excluded $> 10\sigma$; rest Ca II cores flat. |
| **4** | **Solar System Interlopers (Asteroids/Comets/Planets)** | **Ruled Out** *(Hit-2 Venus $30'$ caveat)* | 0 comets in $15'$; nearest MBAs $V = 23.0$–$23.8$ at $149''$–$174''$. Venus ($V = -4.4$) at $30.04'$ on Hit 2 explains $1.286\times$ flat noise & `rp_mag = NaN`, but reflects solar continuum and sat $54.06^\circ$ away on Hit 1. |
| **5** | **Compact Companion / Exoplanet / Exomoon / Aurora** | **Ruled Out** | 0 NSS rows, `RUWE = 1.035`, RV $M\sin i < 44\,M_{\mathrm{Jup}}$, zero UV/X-ray/IR excess. $L_{\mathrm{line}} = 2.63 \times 10^{22}\text{ W}$ is **$25\times$** intercepted starlight at $0.267\text{ AU}$ ($1.158\,M_\odot$), **$2.5 \times 10^5\times$** intercepted wind, $2.6 \times 10^9\times$ Jupiter aurora. |
| **6** | **Human Space Lasers / Fixed Defects / CTI Ghosts** | **Ruled Out** | Earth $83.8^\circ$ / $55.1^\circ$ behind Gaia's 10 m sunshield; $-1.09$-bin shift + PFoV/FFoV + $13.58'$ across two CCD rows + flat control; 0/2,286 control epochs $\ge 5\sigma$ at Ca II $\pm 35$ bins (mean $-0.019\sigma$). |

### 5.1 Opposite-Field (`FoV2` $\pm 106.5^\circ$) and Same-Field Contamination

Exact `fov` decoding places Hit 1's conjugate field (FFoV, $-106.5^\circ$) at $\alpha = 82.78^\circ, \delta = -18.95^\circ$ and Hit 2's (PFoV, $+106.5^\circ$) at $\alpha = 230.58^\circ, \delta = +58.63^\circ$—$\sim 140^\circ$ apart, ruling out any shared background star. Auditing both $\pm 106.5^\circ$ fields in `gaiadr4.gaia_source` ($G < 16$ within $3'$, $G < 11$ within $30'$) and SIMBAD ($30'$) finds zero direct RVS overlaps ($|\Delta\mathrm{AL}| < 65''$, $|\Delta\mathrm{AC}| < 5''$) and zero Be, WR, PN, Mira, or emission-line stars: the closest $G < 16$ conjugate neighbors sit at $97.3''$ ($\Delta\mathrm{AC} = -12.2''$, Hit 1) and $62.9''$ ($\Delta\mathrm{AC} = +52.2''$, Hit 2; $\iota$ Dra $G = 2.98$ sits $28.51'$ away at $\Delta\mathrm{AC} = +19.79'$ off-row). In the target's own FoV, the nearest $G < 16$ neighbor (`6840450483691171840`, $G = 15.20$, $48.4''$) projects to $\Delta\mathrm{AC} = -45.6''$ / $-47.2''$ ($> 25\times$ outside the $1.8''$ RVS AC width).

### 5.2 Atomic, Ionic, Molecular, and Fluorescence Emission (NIST ASD H–U)

Querying the live NIST ASD across H–U (vacuum, including forbidden M1/E2 lines) within $\pm 0.10\text{ nm}$ of 865.675 nm (rest) and 865.583 nm (barycentric) reveals **zero abundant-element (H–Ni) transitions within $\pm 0.08\text{ nm}$ ($\pm 28\text{ km s}^{-1}$)** (nearest: S I 865.757 nm, $> 7\sigma$ off-centroid, stronger sibling S I 869.708 nm flat at $+1.59\sigma$). Testing all five non-radioactive NIST lines within $\pm 0.035\text{ nm}$ on the Hit 1 + Hit 2 stack (reference $+0.2812 \pm 0.0358$, $7.86\sigma$) excludes every candidate via missing in-band multiplet siblings: **Ne I 865.676 nm** (four siblings at 849.769, 859.362, 863.702, 868.188 nm all negative: $-0.23\sigma$ to $-1.39\sigma$, jointly $> 11\sigma$ plus $e^{-20.14/kT} \approx 4 \times 10^{-19}$ at 5527 K); **N III 865.673 nm** (shared-upper-level $0.50\times$ sibling 865.531 nm at $+0.30\sigma$, $-3.9\sigma$); **C III 865.590 nm** ($4.22\times$ sibling 865.495 nm at $-0.98\sigma$, $-37.5\sigma$); **Ba I 865.646 nm** ($46.1\times$ sibling 856.235 nm, $> 300\sigma$); and **Cr I 865.594 nm** ($75$–$155\times$ siblings 855.120/858.526 nm, $> 50\sigma$). Astrophysical Fe II / [Fe II] / N I fluorescence lines are flat ($-0.84\sigma$ to $+0.59\sigma$), O I 844.868 nm is out of band, and molecular bands (CN, TiO, FeH, $\mathrm{C_2}$) span 5–50 nm.

### 5.3 High-Velocity Shifted Ca II and Paschen Eruptions

Shifting Ca II 866.452 nm by $-269.0\text{ km s}^{-1}$ onto 865.675 nm requires a stronger shifted Ca II 854.444 nm twin at 853.587 nm ($1.40\times$ thin; $1.15\times$ thick) and Ca II 850.036 nm at 849.183 nm. On the Hit 1 + Hit 2 stack, shifted Ca II 854.444 nm measures $+0.06\sigma$ (**$-12.3\sigma$** thin / **$-10.1\sigma$** thick exclusion; $3\sigma$ UL $< 0.35\times$) and 850.036 nm measures $-2.41\sigma$ ($-4.2\sigma$ / $-9.9\sigma$). Blue-shifted Pa 13 ($-368.4\text{ km s}^{-1}$) is ruled out jointly at $> 10\sigma$ by flat Pa 14/15/16 ($-1.10\sigma, +0.25\sigma, +0.15\sigma$); red-shifted Pa 14 ($+1{,}952\text{ km s}^{-1}$) and Ca II 854.444 ($+3{,}941\text{ km s}^{-1}$) fail at $-5.5\sigma$ to $-6.8\sigma$. All three rest Ca II cores are quiescent ($+0.19\sigma, -0.58\sigma, -1.80\sigma$), and real CMEs have $\mathrm{FWHM} \sim 50$–$300\text{ km s}^{-1}$ rather than repeating 46.8 d apart at $< 15\text{ km s}^{-1}$ width.

### 5.4 Solar System Interlopers and the Hit-2 Venus 30.04' Forensic Audit

IMCCE SkyBoT ($15'$) finds zero comets and zero asteroids brighter than $V = 15$ (nearest: 2011 DO20, $V = 23.80$ at $148.9''$ on Hit 1; 2017 XY96, $V = 23.00$ at $173.5''$ on Hit 2). However, exact Gaia-L2 NASA JPL Horizons ephemerides (`CENTER='500@-139479'`) show that on Hit 2 (2016 December 31), **Venus ($V = -4.4$, $1.45 \times 10^6\times$ brighter)** lay $7.79'$ geocentrically and **$30.04'$ ($0.5007^\circ$) away from Gaia at L2** ($\Delta\mathrm{AL} = +9.75'$, $\Delta\mathrm{AC} = -28.43'$, $\sim 1.7'$ off the RVS focal-plane edge, transiting 9.75 s from our target). This explains both Hit 2's status as the noisiest clean transit (`med_err = 0.08093`, elevated uniformly by **$1.286\times$** across blue [$1.284\times$] and red [$1.293\times$] ends, i.e., $1.65\times$ variance) and its broadband `rp_mag = NaN` dropout.

Venus cannot produce the 865.583 nm line: sunlit Venus reflects a 5778 K solar absorption continuum plus $\mathrm{CO_2}$ absorption at 868.9 nm with flat stray light, and during **Hit 1** Venus sat **$54.058^\circ$ away** (leaving Hit 1 at 14th-percentile noise, $0.965\times$ median). Linking Venus's noise bump quantitatively to Section 4.1's CR-leakage scaling ($\Delta F \times \mathrm{epSNR} \approx 4.0$), $1.286\times$ noise lowers Hit 2's effective `epSNR` from $\sim 15.9$ to $\sim 12.4$, shifting its local CR-leakage rate by only $\sim 1.15$–$1.3\times$—far too small to explain a 1-in-261 to 1-in-433 coincidence, with zero effect on Hit 1. Because elevated stray-light variance could still slightly soften Hit 2's per-CCD clipping, we flag Venus explicitly for DPAC CU6 (Appendix A.5).

### 5.5 Compact Companions, Exoplanets, and Star–Planet Aurorae

Empty `nss_*` tables, `RUWE = 1.035`, normal ecliptic `ipd_gof_harmonic_amplitude = 0.5784` (80.2th percentile of 500 ecliptic single-star controls), 32-epoch Ca II RV scatter ($\mathrm{RMS} = 1.48\text{ km s}^{-1}$, $\mathrm{FAP} = 0.995$, $M\sin i < 44.0\,M_{\mathrm{Jup}}$ at $P = 46.80\text{ d}$ for $1.158\,M_\odot$), and flat UV/X-ray/IR SEDs exclude stellar or accreting compact companions (a $0.6\,M_\odot$ white dwarf at 46.80 d induces $a_1 = 0.318\text{ mas}$, $8.6\times$ excess noise, and $K_1 = 25.4\text{ km s}^{-1}\sin i$). Planetary or auroral emission fails by orders of magnitude: $L_{\mathrm{line}} = 2.63 \times 10^{22}\text{ W}$ exceeds **$25\times$** the bolometric starlight intercepted by a $1\,R_{\mathrm{J}}$ planet at $a = 0.267\text{ AU}$ ($1.158\,M_\odot$, $1.06 \times 10^{21}\text{ W}$), **$20\times$** the star's total $4\pi$ wind luminosity ($1.32 \times 10^{21}\text{ W}$), **$2.5 \times 10^5\times$** intercepted magnetospheric wind ($10\,R_{\mathrm{J}}$, $1.06 \times 10^{17}\text{ W}$), and **$2.6 \times 10^9\times$** Jupiter's aurora ($\sim 10^{13}\text{ W}$)—even $10^{-3}\text{ sr}$ beaming still demands $> 19\times$ intercepted wind power without any known 865.675 nm auroral line.

### 5.6 Human Space Lasers, Fixed Defects, and Ca II CTI Ghosts

Gaia-L2 Horizons places Earth at $83.77^\circ$ (Hit 1) and $55.13^\circ$ (Hit 2) off-axis behind Gaia's 10 m sunshield (Moon $82.17^\circ$, $48.12^\circ$), eliminating satellites, LGS, and lunar links; no deep-space optical comms operated in late 2016 (LLCD ended 2013; DSOC launched 2023; EDRS is GEO–LEO 1064 nm). Fixed focal-plane defects are excluded by Section 3.2. Auditing 2,286 clean control spectra across 91 other stars excludes Ca II 866.452 nm CTI ghosts: **0/2,286** epochs exceed $5\sigma$ at $-35\text{ bins}$ upstream (mean $-0.0187\sigma$, max $+4.21\sigma$) or $+35\text{ bins}$ downstream (max $+2.92\sigma$), while fixed bin 783 shows 1/2,286 (matching random cosmic rays).

## 6. Physical and Directed-Energy Modeling Under the Technological Hypothesis

With all six non-cosmic-ray hypotheses quantitatively excluded, TYC 5808-328-1 reduces to a **binary hypothesis**: (A) an unmasked grazing single-CCD cosmic-ray coincidence ($p_{\mathrm{LEE}} = 0.23\%$–$0.38\%$, with late-2016 clustering and Hit-2 Venus stray-light noise), or (B) a genuine $< 15\text{ km s}^{-1}$ sky transient at 865.682 nm stellar rest vacuum across opposite Gaia telescopes 46.80 d apart. Below we operate strictly conditionally under Hypothesis B—not as statistical evidence against cosmic rays, but to derive falsifiable physical discriminants for Section 7.

### 6.1 Duty Cycle, Synodic Cadence, and Multi-Season Catch Probabilities

From Section 4.4's 21 independent days and 91–349 d blind gaps, collapsing scanning-law clumps doubles the empirical duty cycle from $2/42 = 4.76\%$ ($\mathrm{Beta}(2.5, 40.5)$ median $5.14\%$, 90% CI $[1.38\%, 12.56\%]$) to **$2/21 = 9.52\%$** ($\mathrm{Beta}(2.5, 19.5)$ median $10.20\%$, 90% CI $[2.79\%, 23.95\%]$). Across all 32 $(P_{\mathrm{syn}} \in [1.0, 5.0]\text{ yr}, W \in [60, 180]\text{ d})$ periodic-window models ($p_{\mathrm{off}} = 0$), $\mathrm{BF}_{\mathrm{marg}} = 9.1$ on independent days, peaking at $\mathrm{BF} = 14.5$–$19.5$ for $P_{\mathrm{syn}} = 2.5\text{ yr}$ ($W = 90$–$120\text{ d}$), with comparable support at $3.5$–$4.0\text{ yr}$ ($\mathrm{BF} = 11.4$–$21.9$) or a single 75–150 d campaign ($\mathrm{BF} = 5.4$–$18.1$). A $\sim 3$–$4$-month window recurring every $2.2$–$3.1\text{ yr}$ threads Gaia's 163–349 d blind gaps naturally (predicting missed windows near 2014.4, 2019.3, 2021.8, 2024.4). Given TYC 5808-328-1's $\sim 215\text{ d yr}^{-1}$ optical visibility (May 1 – December 1), phase-averaged Monte Carlo ($\ge 15\text{ d}$ overlap, $W = 90\text{ d}$) yields a single-season (2027) catch probability of only **30.7%** for $P_{\mathrm{syn}} = 2.5\text{ yr}$ (25.6% for 3.0 yr), rising to **61.3%** over two seasons (2027–2028) and **81.3%** over three seasons (2027–2029; 76.7% for 3.0 yr; Figure 4f)—making multi-season synoptic persistence essential.

### 6.2 The 865.682 nm (1.43221 eV) GaAs Semiconductor Efficiency Plateau

At $\lambda_{\mathrm{rest}} = 865.6817 \pm 0.0054\text{ nm}$ ($E_\gamma = 1.43221 \pm 0.00001\text{ eV}$; Section 3.1), detailed-balance monochromatic photovoltaic modeling (Varshni 1967 bandgap $E_g(T)$, Urbach $E_U = 7\text{ meV}$, $\eta_{\mathrm{ext}} = 0.10$, $I = 10\text{ kW m}^{-2}$) places GaAs at **$\eta_{\mathrm{mono}} = 70.4\%$ at 300 K** ($E_g = 1.4225\text{ eV}$, peak 70.5% at 862.0 nm) and **68.7% at 320 K** (peak 68.8% at 867.5 nm), staying locked at 66.5%–71.6% across 280–340 K (vs. 44.4% for Si at 300 K; Figure 4b). This reproduces the Fraunhofer ISE laboratory record (68.9% at 858 nm; Helmers et al. 2021), matches native $\mathrm{Al}_x\mathrm{Ga}_{1-x}\mathrm{As}/\mathrm{GaAs}$ diode lasers (808–870 nm, 65%–70% wall-plug efficiency), and sits cleanly on 98.7% continuum blueward of Ca II 866.45 nm.

**Bandpass Selection-Effect Quantification:** Because Gaia RVS observes strictly across 846–870 nm (1.425–1.466 eV), **100.0% of RVS's searchable 846.6–869.4 nm interior achieves 69.2%–70.5% GaAs efficiency at 300 K** (median 70.2%, **86.5% within 1% of peak**; 100.0% $> 67.1\%$ at 320 K). Lying atop the GaAs plateau therefore carries zero statistical trial-factor credit against cosmic rays; rather, it confirms physical compatibility with optimal semiconductor beaming and motivates companion searches at 1064 nm, 1550 nm, and 432.8 nm (Section 7.4).

### 6.3 Two Directed-Energy Scaling Theorems

From $\mathrm{EIRP} = (2.63 \pm 0.32) \times 10^{22}\text{ W}$ (Section 3.1), two exact scaling theorems bound transmitter architecture without free aperture assumptions:

**Theorem 1 (Receiver Irradiance Invariance):** On-axis irradiance at receiver distance $r$ depends solely on $\mathrm{EIRP}$:

$$I(r) = \frac{P_{\mathrm{tx}} G}{4\pi r^2} = \frac{\mathrm{EIRP}}{4\pi r^2}.$$

At cislunar range ($r = 0.001\text{ AU} = 1.50 \times 10^5\text{ km}$), $I = 93.4\text{ kW m}^{-2}$ ($68.6\,S_\oplus$, $63.5\text{ kW m}^{-2}$ electric on GaAs, $v_{\mathrm{char}} = 13.7\text{ km s}^{-1}$ on a $1\text{ g m}^{-2}$ sail); at L1/Hill-sphere range ($0.010\text{ AU}$), $I = 934\text{ W m}^{-2}$ ($635\text{ W m}^{-2}$ electric, $v_{\mathrm{char}} = 4.3\text{ km s}^{-1}$, matching 3.6–11.6 km s$^{-1}$ orbital tugs); at $1.0\text{ AU}$, $I$ drops to $0.093\text{ W m}^{-2}$—$3.3 \times 10^7\times$ below Breakthrough Starshot ($8.72 \times 10^{29}\text{ W}$; Lubin 2016), ruling out an on-axis relativistic sail push except via a $-20$ to $-40\text{ dB}$ sidelobe. Conversely, a **Sol-targeted beacon** needs only $P_{\mathrm{tx}} = 19.9\text{ MW}$ from $D = 10\text{ m}$ (15.0 AU Airy disk at 343.3 pc) or $199\text{ kW}$ from $D = 100\text{ m}$ (1.5 AU disk).

**Theorem 2 (Energy-Conservation Duty-Cycle Theorem):** Sustaining duty cycle $f_{\mathrm{on}}$ via $N_{\mathrm{links}}$ untargeted beams within a planar band $\pm\Delta i$ yields aperture-invariant total power:

$$N_{\mathrm{links}} = f_{\mathrm{on}}\frac{4\pi \sin\Delta i}{\Omega_b}, \qquad P_{\mathrm{tx}} = \mathrm{EIRP}\frac{\Omega_b}{4\pi} \quad \Longrightarrow \quad P_{\mathrm{total}} = N_{\mathrm{links}} P_{\mathrm{tx}} = f_{\mathrm{on}}\,\sin(\Delta i)\,\mathrm{EIRP}.$$

For $f_{\mathrm{on}} = 0.05$ and $\Delta i = 0.5^\circ$–$2.0^\circ$, $P_{\mathrm{total}} = (1.15\text{--}4.58) \times 10^{19}\text{ W}$ (**K1.31–K1.37**; Kardashev 1964; Sagan 1973), or normalized to $L_\star = 1.319 \times 10^{27}\text{ W}$:

$$P_{\mathrm{total}} = (0.87\text{--}3.48) \times 10^{-8}\,L_\star \qquad \left(\frac{P_{\mathrm{total}}}{L_\star} = 2.61 \times 10^{-8}\text{ at }\Delta i = 1.5^\circ\right).$$

Untargeted planar grids thus require 12–14 orders of magnitude more power than a targeted beacon or fixed corridor (aided by 16,464 surveyed Gaia stars—2.62%—lying within $\pm 1.5^\circ$ of edge-on), yet even a K1.35 grid's waste heat ($\sim [2\text{--}7] \times 10^{-8}\,L_\star$) sits five to six orders of magnitude below SPHEREx/AllWISE's $\sim 1\%$ IR-excess floor (Wright et al. 2014; Table 5).

**Table 5. Directed-Energy Scaling Regimes ($f_{\mathrm{on}} = 5\%$, $\mathrm{EIRP} = 2.63 \times 10^{22}\text{ W}$, $L_\star = 1.319 \times 10^{27}\text{ W}$) and Conditional Scenario Ranking**

| Pointing / Infrastructure Regime | Aperture $D_{\mathrm{tx}}$ / Beam at Earth | Single-Beam $P_{\mathrm{tx}}$ | $N_{\mathrm{links}}$ | Total Power $P_{\mathrm{total}}$ | $P_{\mathrm{total}} / L_\star$ | Kardashev Scale / Physical Fit |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Sol-Targeted Beacon ($D = 100\text{ m}$)** | 100 m / 1.5 AU Airy (0.63 AU FWHM) | 199 kW | 1 | $1.99 \times 10^{5}\text{ W}$ | $1.51 \times 10^{-22}$ | Sub-K1; **Model 1** (lowest energy & pointing strain) |
| **Sol-Targeted Beacon ($D = 10\text{ m}$)** | 10 m / 15.0 AU Airy (6.3 AU FWHM) | 19.9 MW | 1 | $1.99 \times 10^{7}\text{ W}$ | $1.51 \times 10^{-20}$ | Sub-K1; **Model 1** (blankets inner Solar System) |
| **Fixed Cislunar / L1 Corridor** | 1.0 m / 150 AU Airy (63 AU FWHM) | 1.99 GW | 1 | $1.99 \times 10^{9}\text{ W}$ | $1.51 \times 10^{-18}$ | Sub-K1; **Model 2** (exact 0.001–0.01 AU GaAs & $P_{\mathrm{syn}}$) |
| **Untargeted Plane ($\Delta i = 0.5^\circ$)** | Invariant (Theorem 2) | 0.2 MW – 6.6 TW | $10^3$–$10^{14}$ | $1.15 \times 10^{19}\text{ W}$ | $0.87 \times 10^{-8}$ | **K1.31**; **Model 3** ($10^6\times$ below IR floor) |
| **Untargeted Plane ($\Delta i = 1.5^\circ$)** | Invariant (Theorem 2) | 0.2 MW – 6.6 TW | $10^3$–$10^{14}$ | $3.44 \times 10^{19}\text{ W}$ | $2.61 \times 10^{-8}$ | **K1.35**; **Model 3** (16,464 edge-on DR4 stars) |
| **Untargeted Plane ($\Delta i = 2.0^\circ$)** | Invariant (Theorem 2) | 0.2 MW – 6.6 TW | $10^3$–$10^{14}$ | $4.58 \times 10^{19}\text{ W}$ | $3.48 \times 10^{-8}$ | **K1.37**; **Model 3** (upper planetary inclination) |
| **Untargeted Isotropic ($4\pi$)** | Invariant (Theorem 2) | — | — | $1.31 \times 10^{21}\text{ W}$ | $9.96 \times 10^{-7}$ | **K1.51**; energetically disfavored |

*Note:* Model 4 (on-axis relativistic sail push) is excluded by Theorem 1 ($3.3 \times 10^7\times$ shortfall) unless viewed in a $-20$ to $-40\text{ dB}$ wing. A natural hybrid combines Models 1–2 (repurposed 865.68 nm AlGaAs/GaAs hardware).

### 6.4 Outward Subgiant Habitable-Zone Evolution and Orbital Doppler Constraints

Coupling TYC 5808-328-1's parameters (Table 1; Steinmetz et al. 2020) to Kopparapu et al. (2014) Habitable Zone (HZ) tracks reveals an active evolutionary shift (Figure 4a): during its 0.1–5.2 Gyr main sequence (3.0 Gyr: $2.05\,L_\odot$, 6110 K), the conservative HZ spanned 1.33–2.33 AU (a 1.40 AU world received $1.05\,S_\oplus$ over $\sim 4\text{ Gyr}$). At 5.93 Gyr ($3.445\,L_\odot$), the Runaway Greenhouse inner edge has expanded to **1.79 AU** (driving 1.40 AU to $1.76\,S_\oplus$, near Venus's $1.91\,S_\oplus$) while the conservative HZ shifts to **1.86–3.18 AU** (Maximum Greenhouse outer edge 3.18 AU, frost line 5.01 AU; $5.5\,L_\odot$ by 6.4 Gyr). Outward Hohmann synodic periods from 1.40 AU to mid-HZ (2.50 AU, $P = 3.67\text{ yr}$) and outer-HZ (3.18 AU, $P = 5.27\text{ yr}$) repeat every **$P_{\mathrm{syn}} = 2.65\text{ yr}$** ($\Delta v = 6.68\text{ km s}^{-1}$) and **$2.17\text{ yr}$** ($\Delta v = 8.79\text{ km s}^{-1}$; $3.05\text{ yr}$ from 1.86 AU to 5.00 AU)—matching both Theorem 1's tug velocities and Gaia's $P_{\mathrm{syn}} \approx 2.2$–$3.1\text{ yr}$ clustering.

Across $\Delta t = 46.80\text{ d}$, zero velocity drift ($\Delta v = -2.57 \pm 3.79\text{ km s}^{-1}$) disfavors uncompensated inner orbits ($a \le 1.40\text{ AU}$: max drift $14.0$–$85.3\text{ km s}^{-1}$, $\mathrm{BF} = 0.045$–$0.292$) while fitting active frequency lock, mid/outer-HZ orbits ($a \ge 2.50\text{ AU}$: $|\Delta v_{\mathrm{LOS}}| \le 4.43\text{ km s}^{-1}$, $\le 2.74\text{ km s}^{-1}$ at 3.18 AU, $\mathrm{BF} = 0.83$–$0.99$; Figure 4c), or a resonant $P = 46.80\text{ d}$ ($0.267\text{ AU}$) orbit. Deconvolved $v\sin i \approx 6.0\text{ km s}^{-1}$ (Section 2.1; Doyle et al. 2014) matches weakened magnetic braking ($v_{\mathrm{eq}} = 3.4$–$6.8\text{ km s}^{-1}$; van Saders et al. 2016) and is consistent with an edge-on equator, pending $R \ge 25{,}000$ spectroscopy to overcome Gaia's $\sim 5$–$8\text{ km s}^{-1}$ `vbroad` floor (Frémat et al. 2023). Finally, while subgiant expansion dilutes Earth transits to 20.5 ppm (Section 2.2), an L1 orbital sunshade of **radius $R = 50{,}000\text{ km}$ (diameter $100{,}000\text{ km}$)** yields a **1,261 ppm** (15–35 hr) transit detectable by precision photometry.

These conditional results hand four falsifiable observables to Section 7: (1) multi-CCD or dual-site spatial coherence, (2) 70%–99% linear Stokes $Q/U$ polarization and $< 15\text{ km s}^{-1}$ linewidth, (3) companion 1064/1550 nm NIR or 1–116 GHz radio carriers, and (4) 2027–2029 multi-season persistence across a $\sim 2.2$–$3.1\text{ yr}$ synodic cycle.

![Astrophysical, Semiconductor, Synodic, and Directed-Energy Synthesis](../../assets/tyc-5808-328-1-gaia-dr4-865nm-transient/fig4.webp)
**Figure 4.** Conditional physical synthesis for TYC 5808-328-1. **(a)** $1.158\,M_\odot$ subgiant HZ migration (1.40 AU overtaken by 1.79 AU Runaway Greenhouse; conservative HZ 1.86–3.18 AU). **(b)** GaAs monochromatic efficiency (70.4% at 300 K, 68.7% at 320 K) at 865.682 nm vs. Fraunhofer ISE (68.9%) and Si. **(c)** 46.80 d orbital Doppler constraint vs. semimajor axis. **(d)** 42 Gaia epochs collapsed to 21 independent days ($\mathrm{BF}_{\mathrm{marg}} = 9.1$, peak 14.5–19.5 at $P_{\mathrm{syn}} = 2.5\text{ yr}$). **(e)** Directed-energy scaling theorems ($P_{\mathrm{total}} = [0.87\text{--}3.48] \times 10^{-8}\,L_\star$, K1.31–K1.37). **(f)** 2027–2029 catch probabilities (31% $\to$ 61% $\to$ 81%) and scenario ranking.

## 7. Coordinated Worldwide Call to Action Across Active Assets (Dec 2026 – 2029)

With zero prior high-resolution spectra (Section 2.2), bright flux ($G = 11.005$, $G_{\mathrm{RVS}} = 10.234$, $J \approx 9.8$), and equatorial declination ($\delta = -13.903^\circ$), TYC 5808-328-1 is reachable by virtually every northern, southern, and space facility—subject to its 2027 solar conjunction, terrestrial $\mathrm{O_2}$ airglow collision, and episodic cadence. Table 6 provides an executive action matrix by organization separating **immediate zero-cost archival and daytime radio actions** from **triggered 6–10 m and space DDT observations** (activated strictly upon 3-CCD coherence or independent re-detection), with realistic charged clock budgets.

**Table 6. Executive Quick-Action Matrix by Organization (TYC 5808-328-1: 21h 58m 12.81s, $-13^\circ\,54'\,10.9''$, $G = 11.01$, $\lambda_{\mathrm{bary}} = 865.583\text{ nm}$)**

| Organization | Staging / Gate | Setup and Charged Time Ask | Hard Window | Unique Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **ESA Gaia DPAC CU6** *(Sartoretti, Katz, Panuzzo)* | **Immediate (Tier 0)** (\$0; gates 6–10 m & space DDT) | 6 raw `RVS1/2/3` strips (`61549020668122675`, `64137114522928796`; Venus $30.04'$); conditional 2020–2025 DR5 | **Dec 12, 2026 – Apr 2027** | **Binary settlement:** 1-CCD CR vs. 3-CCD coherence ($> 10^{12}:1$) + DR5 ephemeris |
| **Breakthrough Listen / SETI Inst. / CSIRO** *(Siemion)* | **Immediate (Tiers 1 & 3)** (daytime radio + optical) | **MeerKAT BLUSE** & **GBT** (L–W ABACAD) leads + **VLA COSMIC**, **Parkes**, **ATA**: **2–4 hr/site**; **APF**: **10–20 hr** (60 s) | Live **Dec 12+** (Feb 16 blackouts: MeerKAT Feb 7–25; GBT/VLA-hi/Parkes Feb 2–Mar 2; VLA L/P Jan 18–Mar 18) | Deepest allied radio floor (12–17 TW, $0.58\times$–$0.83\times$ Arecibo) + $8.8\sigma$ flash patrol |
| **LBT and CFHT** *(PEPSI / ESPaDOnS)* | **Triggered DDT (Tier 2)** (post-3-CCD or Spike #3) | **PEPSI** CD VI $R = 120\text{k}$ $IQUV$ + $250\text{k}$ UHR: **1.0–1.5 hr DDT**. **ESPaDOnS** Pol: **1.0 hr DDT** | Twilight **Dec 12–24** ($Q/U$ nulls $\mathrm{O_2}$) or **May 14–Nov 24, 2027** | **1-shot proof:** Stokes $Q/U$ ($68\sigma$ / $16.5\sigma$ flash) + $1.2\text{ km s}^{-1}$ width + $dv/dt$ |
| **ESO Paranal / La Silla** *(VLT / VISTA)* | **Archive:** 4MOST LRS. **Triggered VLT DDT:** post-confirm | **UVES** (30–60 s) + **CRIRES+** (0.95–5.3 $\mu\mathrm{m}$) + **FORS2 PMOS**: **1.5–2.0 hr DDT** *(skip ESPRESSO/HARPS/HRS)* | Prime **May 14–Sep 30, 2027** (Alt $79.3^\circ$); Oct–Nov FORS2 $Q/U$ | Overhead flash-catcher ($58\sigma$) + 0.95–5.3 $\mu\mathrm{m}$ companion/pol sweep |
| **Gemini / Keck / Subaru / Magellan / SALT** | **Opt. FT:** GHOST. **Triggered ToO/DDT:** post-confirm | **GHOST**: **1.0 hr FT/DDT**. **Keck HIRESr** (primary) / **KPF** + **NIRSPEC**: **1.0 hr TORT** *(skip IGRINS-2 865/1064, HET)* | Prime **May 14–Sep 30, 2027** (Aug 20–21 opp: 6.5–8.5 hr/night) | Fast 8 m access (GHOST), global handoff (SALT+MeerKAT+H.E.S.S.), $< 0.5\text{ m s}^{-1}$ RV |
| **GSU SMARTS / PANOSETI / H.E.S.S. / VERITAS** | **Synoptic (Tier 3)** (book Jan–Apr; run 2027–2029) | **CHIRON** (\$250/hr: 10.9–16.0 hr, \$2.7k–\$4.0k, 96 visits); **PANOSETI**; **H.E.S.S.** ($80.6^\circ$) & **VERITAS** | **May 2027 – Nov 2029** (3 seasons: 31% $\to$ 81% catch odds) | Solves $\sim 90\text{ d}$ synodic intermittency + nanosecond optical/NIR SETI |
| **STScI (JWST / HST / Roman) & IRSA / ESA** | **Archive:** SPHEREx L2 (\$0). **Space DDT:** post-ground confirm | **JWST** NIRSpec `G140H` (`S200A1/A2` or `G140M` for $1.06\,\mu\mathrm{m}$ gap) + MIRI MRS: **~2.5 hr**. **HST** STIS + fringe flat: **1 orb**. **Roman** WFI *(skip CGI)* | **HST** Apr 7+; **JWST** May 14–Jul 4 & Oct 6–Nov 24; **Roman** Apr 12–Jun 24 & Oct 15–Dec 25 | Airglow-free Oct–Nov check, $10.6\,\mu\mathrm{m}$ & $10\times$ IR bound (MIRI), $0.11''$ WFI veto |

### 7.1 Sky Ephemeris, Atmospheric $\mathrm{O_2}$ 8656.75 Å Avoidance, and Disqualified Facility Audit

On December 12, 2026, TYC 5808-328-1 lies at $67.3^\circ$ solar elongation, descending to deep solar conjunction on **February 16, 2027** ($1.43^\circ$). Paranal sky spectra (`paranal_sky.fits`, vacuum-verified via [O I] 5578.90 Å) show pristine transmission ($T_{\mathrm{atm}} \approx 0.94$–$0.96$) flanked by bright **$\mathrm{O_2}\,(0\text{--}1)$ airglow lines** at **8656.750 Å** ($60.6\times$ continuum) and **8653.650 Å** ($58.0\times$; Figure 5a).

For scheduling convenience only—noting $N = 2$ detections cannot prove periodicity—we define a **nominal resonant test ephemeris** $t_k = t_{\mathrm{Hit1}} + k \times 46.800021\text{ d}$ ($t_{\mathrm{Hit1}} = \mathrm{MJD}\,57706.927$), indexing $k = 82$ (2027 May 19 12:40 UTC), $k = 83$ (July 5 07:52 UTC), $k = 84$ (August 21 03:04 UTC, dead-on opposition), $k = 85$ (October 6 22:16 UTC), and $k = 86$ (November 22 17:28 UTC). Earth's orbital velocity defines four 2026–2027 regimes: (1) **Dec 12–24, 2026** (Final Pre-Conjunction Optical Window, $67.3^\circ \to 55.2^\circ$, 60–150 min dark sky, $0.14$–$0.21\text{ \AA}$ from $\mathrm{O_2}$ 8656.75 Å—requiring Stokes $Q/U$ nulling or $R \ge 65\text{k}$ + sky fiber); (2) **Dec 25 – Apr 30, 2027** (optical conjunction: Tier 0 archival settlement + Tier 1 daytime radio respecting 17–29 d solar blackouts; HST clears $50^\circ$ April 7); (3) **May 14 – Sep 30, 2027** (Prime Airglow-Free Window: $v_{\mathrm{bary}} = +29.4$ to $-12.8\text{ km s}^{-1}$ places the line at 8654.98–8656.20 Å inside a 3.1 Å dark gap, peaking at August 20–21 $k = 84$ opposition with 6.5–8.5 hr/night); and (4) **Oct 6 – Nov 24, 2027** ($\mathrm{O_2}$ collision re-entry within 0.06–0.21 Å—bridged by airglow-free JWST Window 2 and ground Stokes $Q/U$ polarimetry). Table 7 audits 10 prominent instruments disqualified for primary 865.6 nm follow-up.

![Paranal O2 Airglow Avoidance Window and Tier 2/3 Flash SNR Scaling](../../assets/tyc-5808-328-1-gaia-dr4-865nm-transient/fig5.webp)
**Figure 5.** Atmospheric airglow window and rapid-exposure flash sensitivity. **(a)** Paranal night-sky spectrum showing $\mathrm{O_2}\,(0\text{--}1)$ airglow at 8653.65 Å ($58.0\times$) and 8656.75 Å ($60.6\times$) with the 2027 geocentric trajectory, contrasting the May–September dark gap against the October–December collision zone. **(b)** Matched-filter SNR for a 15 s Gaia-duration flash versus integration time (15–1,200 s) across active Tier 2/3 spectrographs, demonstrating the $2.4\times$–$3.0\times$ gain of 15–60 s trains over 600–1,200 s exposures.

**Table 7. Mandatory 10-Instrument Disqualification Audit for TYC 5808-328-1 ($\delta = -13.90^\circ$, $\beta = -1.42^\circ$, $G = 11.01$, 865.6 nm)**

| Facility / Instrument | Verified Technical Constraint (Dec 2026) | Operational Verdict |
| :--- | :--- | :--- |
| **HET / HPF** | Fixed-elevation declination $-10.33^\circ$ to $+71.67^\circ$ | **Unreachable** ($3.57^\circ$ below southern horizon) |
| **VLT / ESPRESSO** | Bandpass 380–788 nm | **Disqualified at 865.6 nm** (77 nm short); 432.8/532 nm harmonics only |
| **ESO 3.6 m / HARPS** | Bandpass 378–691 nm | **Disqualified at 865.6 nm**; pair strictly via sibling NIRPS |
| **GALAH / AAT HERMES** | Four fixed passbands ending at 788.7 nm | **Disqualified at 865.6 nm** (77 nm short) |
| **4MOST HRS & WEAVE HRS** | Red arms truncate at 679 nm and 685 nm | **Disqualified at 865.6 nm**; use **LRS** arms (370–950 / 360–960 nm) |
| **DESI MWS Main Survey** | Target selection $16 < r < 19.5$ | **Too bright ($r \approx 10.9$)**; audit twilight/bright-backup logs only |
| **LCO 1.0 m NRES & BACHES** | NRES retired semester 2026B; BACHES $\le 700\text{ nm}$ | **Eliminated**; superseded by CTIO 1.5 m CHIRON and 2.4 m Lick APF |
| **Gemini-N / IGRINS-2** | Simultaneous $H + K$ (1.49–2.46 $\mu\mathrm{m}$) | **Excluded at 865.6 & 1064 nm**; 1550 nm telecom band only |
| **NASA Roman / CGI** | Coronagraph requires $V \le 5$ | **Disqualified** ($250\times$ too faint); deploy **Roman WFI** (0.48–2.30 $\mu\mathrm{m}$) |
| **ESA PLATO Core LOP** | 2-yr Core fields require $\lvert \beta \rvert > 63^\circ$ | **Excluded from Core LOP** ($\beta = -1.42^\circ$); **SOP** only |

### 7.2 Tier 0 — Instant Zero-Cost Archival Settlement (Dec 2026 – Apr 2027)

Capitalizing on Gaia DR4's December 2, 2026 release and Gaia's 10.5-year operations ending January 15, 2025, Tier 0 resolves the cosmic-ray binary at zero observing cost during conjunction:

1. **Raw Per-CCD RVS Inspection:** CNES DPCC (Toulouse) and ESAC retain the six individual 4.42 s strips (`RVS1`, `RVS2`, `RVS3`) for Hit 1 (`61549020668122675`, 865.6715 nm CCD frame) and Hit 2 (`64137114522928796`, 865.6443 nm CCD frame, noting Venus at $30.04'$). Coherent $\sim 3\sigma$ excess across all three chips over 13.3 s rules out grazing cosmic rays at $> 10^{12}:1$ (copy-paste ticket in Appendix A.5).
2. **Unpublished 2020–2025 Gaia DR5 Transits:** Because DR4 ends in 2020, $\sim 35$–45 unpublished 2020–2025 transits already reside on disk (spanning 1–2 predicted synodic windows near 2021.8 and 2024.4). Following 3-CCD confirmation on the 2016 hits, even one additional 3-CCD-coherent 865.583 nm event proves multi-year persistence and locks the 2027–2028 ephemeris to $< 1\%$.
3. **Concurrent Active Archives:** Query **4MOST LRS** on ESO VISTA (370–950 nm, $R = 4{,}000$–$7{,}800$, full survey operations began November 27, 2026, $79.3^\circ$ alt), **SDSS-V** internal FPS spectra (BOSS 365–1000 nm; APOGEE 1.51–1.70 $\mu\mathrm{m}$), **WEAVE LRS** (360–960 nm), **SPHEREx Level-2** un-coadded single-pass frames (IRSA), and proprietary 2025–2026 ESO/Keck/Gemini/Subaru/CFHT pointing logs.

### 7.3 Tier 1 — Immediate Daytime Radio Campaign (Dec 2026 – Apr 2027)

Daytime-capable radio arrays begin immediately on December 12, 2026 across 0.58–116 GHz with only 17–29 d conjunction blackouts (Enriquez et al. 2017; Czech et al. 2021; Gajjar et al. 2021). Led by **MeerKAT (BLUSE)** ($73.2^\circ$ alt, blacked out Feb 7–25) and the **100 m GBT** (0.7–116 GHz), our five-facility Tier 1 fleet reaches $10\sigma$ dual-polarization 1 Hz limits ($S_{\min} = 10\,\mathrm{SEFD}/\sqrt{2\Delta\nu\Delta t}$) of **$1.2 \times 10^{13}$–$5.8 \times 10^{13}\text{ W}$ ($0.58\times$–$2.9\times$ Arecibo planetary radar**—nine orders of magnitude below the optical EIRP; Table 8). Single dishes (GBT, Parkes) enforce 5-minute `ABACAD` nodding ($\pm 1^\circ$), while interferometers (MeerKAT, VLA COSMIC, ATA) form simultaneous on/off tied-array beams for real-time RFI rejection.

**Table 8. Tier 1 Active Radio Fleet: Meridian Altitude, Exact 2027 Solar-Conjunction Blackouts, and $10\sigma$ Narrowband EIRP Limits (1 Hz, Dual-Pol, $d = 343.3\text{ pc}$)**

| Facility and Backend | Bandpass (GHz) | Max Alt | Solar Avoidance and 2027 Blackout | SEFD$^\dagger$ (Jy) | 5 min $10\sigma$ EIRP ($\times$ Arecibo) | 1 hr $10\sigma$ EIRP ($\times$ Arecibo) | Tactical Role |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| **MeerKAT (64$\times$13.5 m, BLUSE)** | 0.58–3.5 (UHF/L/S) | **$73.2^\circ$** | S $< 9^\circ$: Feb 8–24 (17 d); L $< 10^\circ$: Feb 7–25 (19 d); UHF $< 15^\circ$: Feb 2–Mar 2 | $\sim 7.0$ | $4.0 \times 10^{13}\text{ W}$ ($2.0\times$) | **$1.2 \times 10^{13}\text{ W}$ ($0.58\times$)** | Flagship Tier 1 lead; BLUSE commensal + SARAO L/S DDT |
| **GBT (100 m, GBO / BL)** | **0.7–116** (L–W) | $37.7^\circ$ | $< 15^\circ$: **Feb 2–Mar 2** (29 d) | $\sim 10.0^\dagger$ | $5.8 \times 10^{13}\text{ W}$ ($2.9\times$) | **$1.7 \times 10^{13}\text{ W}$ ($0.83\times$)** | Flagship 1–116 GHz lead: L/S/C/X ABACAD + K/Ka/W check |
| **VLA + COSMIC (27$\times$25 m)** | 1.0–50 | $42.0^\circ$ | Hi-freq $< 15^\circ$: Feb 2–Mar 2 (29 d); L/P $< 30^\circ$: Jan 18–Mar 18 (60 d) | $\sim 15.0$ | $8.6 \times 10^{13}\text{ W}$ ($4.3\times$) | $2.5 \times 10^{13}\text{ W}$ ($1.25\times$) | Sub-arcsec RFI rejection + commensal COSMIC queue |
| **Parkes Murriyang (64 m, UWL)** | 0.70–4.03 (cont.) | **$70.9^\circ$** | $< 15^\circ$: **Feb 2–Mar 2** (29 d) | $\sim 35.0$ | $2.0 \times 10^{14}\text{ W}$ ($10.1\times$) | $5.8 \times 10^{13}\text{ W}$ ($2.9\times$) | Single-shot 3.3 GHz sweep + Southern handoff |
| **ATA (42$\times$6.1 m, SETI Inst.)** | 1.0–11.2 | $35.3^\circ$ | Std $< 60^\circ$: Dec 20–Apr 17 (119 d; reducible $> 5\text{ GHz}$) | $\sim 180$ | $1.0 \times 10^{15}\text{ W}$ ($51.8\times$) | $3.0 \times 10^{14}\text{ W}$ ($15.0\times$) | Immediate Dec 12–19 check + 2027–2029 daily patrol |

*Note:* $^\dagger$SEFDs benchmarked at L-band; GBT K/Ka/W (18–116 GHz) SEFDs scale higher ($\sim 15$–$100+\text{ Jy}$) with weather and atmospheric opacity at $37.7^\circ$ max altitude.

### 7.4 Tier 2 — Apex Spectropolarimeters, 6–10 m Flash-Catchers, and Companion 1–5 $\mu\mathrm{m}$ NIR Scanners

**Decisive Stokes $Q/U$ Spectropolarimetric Discriminant:** The 5527 K photosphere ($< 0.01\%$ linear polarization), terrestrial $\mathrm{O_2}$ 8656.75 Å airglow (0.00%), and single-beam cosmic rays all vanish in dual-beam orthogonal difference spectra ($o - e$), whereas AlGaAs/GaAs diode lasers emit 70%–99% linear polarization (or circular Stokes $V$). A single Stokes $Q/U$ exposure on LBT PEPSI (Strassmeier et al. 2015) or CFHT ESPaDOnS (Donati et al. 2006) thus simultaneously proves celestial origin, nulls $\mathrm{O_2}$ airglow even in October–December, and establishes coherent emission.

**CCD Readout Dead-Time and Keck Priority:** Because institutional echelles carry 20–50 s full-frame readout times (blinding 60%–75% of a 15 s cadence), flash-catchers (UVES, HIRESr, PEPSI, GHOST, APF) should run **order-windowed/sub-array fast readout** centered on 865.6 nm or **30–60 s exposure trains**, retaining $> 75\%$ open-shutter duty cycle while catching 15 s flashes at $35\sigma$–$68\sigma$ on 8–10 m glass ($8.8\sigma$ on APF). At Keck, because 865.6 nm sits 4.4 nm inside KPF's 870 nm cutoff (Gibson et al. 2016), **Keck I HIRESr** is the zero-risk primary optical confirmation mode and **KPF** the secondary $< 0.5\text{ m s}^{-1}$ exoplanet-RV mode pending WMKO red-edge verification. Tables 9a and 9b compile exact optical sensitivities ($C_\lambda = 337.21\text{ ph s}^{-1}\text{ m}^{-2}\text{ \AA}^{-1}$, $S_{\mathrm{mean}} = 81.15$, $S_{\mathrm{Hit1}} = 64.24\text{ ph s}^{-1}\text{ m}^{-2}$, $T_{\mathrm{atm}} = 0.94$, $\mathrm{BW}_{\mathrm{eff}} = 1.505\,\lambda/R$; including WIYN NEID, Schwab et al. 2016) and 10-min $10\sigma$ NIR companion limits at 1064 and 1550 nm down to 0.45–1.92 MW at $D = 10\text{ m}$ (led by VLT CRIRES+; Dorn et al. 2023).

**Table 9a. Tier 2 Apex Optical Spectropolarimeters and 3.5–10 m Flash-Catchers at 865.583 nm**

| Facility and Instrument | $D_{\mathrm{eff}}$ (m) | $R$ | $\eta_{865}$ | Contrast | $t_{10\sigma}$ (Mean / H1) | `Q90` $t_{10\sigma}$ | 15 s Flash (15 / 30 / 60 s) | Max Alt | Decisive Capability |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| *Apex Optical Spectropolarimeters ($I, Q, U, V$)* | | | | | | | | | |
| **LBT 2$\times$8.4 m / PEPSI (Pol, CD VI)** | 11.88 | 120k | 8.0% | $+313\%$ | **0.5 / 0.7 s** | **0.8 s** | **$77.4\sigma$/$67.9\sigma$/$56.2\sigma$** *($68.4\sigma$ $Q$)* | $43.4^\circ$ | Primary polarimetric discriminant; dual-eye $IQUV$ |
| **CFHT 3.6 m / ESPaDOnS (370–1050 nm)** | 3.58 | 68k | 9.0% | $+178\%$ | 5.1 / 6.8 s | **7.4 s** | $20.0\sigma$/$17.2\sigma$/$13.9\sigma$ *($16.5\sigma$ $Q$)* | $56.3^\circ$ | Single-shot 865.6 + 432.8 nm harmonic pol |
| **VLT 8.2 m / FORS2 PMOS (`1028z+29`)** | 8.20 | 2.6k | 25% | $+7\%$ | 2.4 / 3.8 s | **3.0 s** | $24.9\sigma$/$17.8\sigma$/$12.7\sigma$ *($22.4\sigma$ $Q$)* | **$79.3^\circ$** | Southern 8 m polarimeter; $Q/U$ nulling |
| **TBL 2.0 m / Neo-NARVAL (370–1090 nm)** | 2.00 | 65k | 5.5% | $+170\%$ | 27.5 / 36.5 s | 39.4 s | $6.4\sigma$/$5.8\sigma$/$5.0\sigma$ *($4.6\sigma$ $Q$)* | $33.2^\circ$ | European longitudinal polarimetric anchor |
| *3.5–10 m Flash-Catchers and Linewidth Resolvers* | | | | | | | | | |
| **LBT 2$\times$8.4 m / PEPSI (UHR, CD VI)** | 11.88 | **250k** | 4.5% | **$+653\%$** | **0.8 / 1.1 s** | — | $62.4\sigma$/$57.8\sigma$/$51.0\sigma$ | $43.4^\circ$ | $1.2\text{ km s}^{-1}$ linewidth + 10–30 m s$^{-1}$ $dv/dt$ |
| **VLT 8.2 m / UVES Red ($0.6''$ / $0.3''$)** | 8.20 | 75k/110k | 11/6% | $+196$/$287\%$ | **0.7 / 0.9 s** *(1.2/1.5)* | — | $58.0\sigma$/$48.9\sigma$/$39.0\sigma$ | **$79.3^\circ$** | Overhead airmass 1.02; 300–1100 nm DDT |
| **Gemini-S 8.1 m / GHOST (SR / HR)** | 8.10 | 56k/76k | 13/10% | $+146$/$198\%$ | **0.6 / 0.8 s** *(0.7/0.9)* | — | $58.9\sigma$/$48.3\sigma$/$37.6\sigma$ | **$76.2^\circ$** | Fastest 8 m access (Monthly FT) + sky IFU |
| **Keck I 10 m / HIRESr ($0.57''$)** | 10.00 | 67k | 6.5% | $+175\%$ | 0.8 / 1.0 s | — | $52.7\sigma$/$44.0\sigma$/$34.7\sigma$ | $56.3^\circ$ | Zero-risk primary Keck confirmation; TORT ToO |
| **Keck I 10 m / KPF (445–870 nm)** | 10.00 | 98k | $\sim 5.5\%$ | $+256\%$ | 0.9 / 1.1 s | — | $52.0\sigma$/$44.9\sigma$/$36.5\sigma$ | $56.3^\circ$ | Secondary Keck mode (red edge); $< 0.5\text{ m s}^{-1}$ RV |
| **Subaru 8.2 m / HDS ($0.4''$)** | 8.20 | 90k–160k | 7.5% | $+235\%$ | 1.1 / 1.4 s | — | $49.1\sigma$/$42.2\sigma$/$34.2\sigma$ | $56.3^\circ$ | Image-slicer $R = 160\text{k}$ ($1.9\text{ km s}^{-1}$) |
| **Magellan Clay 6.5 m / MIKE ($0.35''$)** | 6.50 | 65k | 6.5% | $+170\%$ | 1.8 / 2.4 s | — | $33.8\sigma$/$28.2\sigma$/$22.3\sigma$ | **$74.9^\circ$** | Simultaneous Chilean 335–950 nm |
| **SALT 9.2 m-class / HRS (HS)** | $\sim 8.0$ | 65k | 3.5% | $+170\%$ | 2.6 / 3.5 s | — | $29.1\sigma$/$24.5\sigma$/$19.4\sigma$ | $71.5^\circ$ | South African bridge with MeerKAT & H.E.S.S. |
| **WIYN 3.5 m / NEID (HR)** | 3.50 | 110k | 5.6% | $+287\%$ | 6.7 / 8.8 s | — | $16.8\sigma$/$15.0\sigma$/$12.6\sigma$ | $44.1^\circ$ | Stabilized $R = 110\text{k}$ + sky fiber (NOIRLab) |

**Table 9b. Tier 2 Companion 1–5 $\mu\mathrm{m}$ NIR Laser Scanners (10 min $10\sigma$ Limits at 1064 and 1550 nm)**

| Facility and NIR Instrument | Bandpass | $R$ | 1064 nm ($\mathrm{ph\,s^{-1}\,m^{-2}}$ / 10 m) | 1550 nm ($\mathrm{ph\,s^{-1}\,m^{-2}}$ / 10 m) | Strategic Advantage |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **VLT 8.2 m / CRIRES+ ($Y$–$M$ + Pol)** | 0.95–5.3 $\mu\mathrm{m}$ | 100k | **1.50 (0.45 MW)** | **1.43 (0.63 MW)** | Gold-standard $Y$–$M$ + 1–2.5 $\mu\mathrm{m}$ NIR pol |
| **Keck II 10 m / NIRSPEC (H2RG)** | 0.95–5.5 $\mu\mathrm{m}$ | 25k | 2.21 (0.67 MW) | 2.11 (0.93 MW) | Broadest single-setting $Y$–$M$ grasp |
| **Subaru 8.2 m / IRD** | 0.97–1.75 $\mu\mathrm{m}$ | 70k–100k | 2.28 (0.69 MW) | 2.17 (0.96 MW) | Simultaneous 1064 + 1550 nm capture |
| **Gemini-N 8.1 m / IGRINS-2** | 1.49–2.46 $\mu\mathrm{m}$ | 45k | *Out of band ($> 1490\text{ nm}$)* | 1.92 (0.85 MW) | Simultaneous $H + K$ via Monthly FT |
| **ESO 3.6 m / NIRPS (+ HARPS)** | 0.97–1.92 $\mu\mathrm{m}$ | 82k | 4.57 (1.38 MW) | 4.36 (1.92 MW) | Simultaneous visible + 1064/1550 nm |

### 7.5 Tier 3 — Multi-Season Synoptic Patrols and Nanosecond Optical SETI (2027–2029)

Solving the $P_{\mathrm{syn}} \approx 2.2$–$3.1\text{ yr}$ intermittency gap (31% $\to$ 81% catch odds across 2027–2029) relies on queue-scheduled academic spectrographs and nanosecond SETI arrays triggering Tier 2:

* **CTIO SMARTS 1.5 m / CHIRON (\$250/hr Open Queue; Tokovinin et al. 2013):** Reaches $10\sigma$ in 161 s (223 s Hit-1) in Fiber Mode ($R = 27{,}800$) and 319 s (415 s Hit-1) in Slicer Mode ($R = 80{,}000$). Full $\mathrm{Beta}(2.5, 40.5)$ uncertainty requires 14 / 38 / 96 independent visits for 50% / 80% / 95% odds (62 at the 2/42 rate)—costing **\$2,734** (10.9 hr, Fiber) or **\$4,001** (16.0 hr, Slicer) across May–September 2027 bracketing $k = 83, 84, 85$.
* **2.4 m Lick APF / Levy ($R = 100{,}000$; Vogt et al. 2014; Isaacson et al. 2017; Lipman et al. 2019):** Reaches $10\sigma$ in 12.5 s steady (16.5 s Hit-1) and detects a 15 s flash at **$8.77\sigma$ in 60 s** ($11.3\sigma$ in 15 s, $2.4\times$ over 600 s; Figure 5b); 10–20 hr of 60 s trains achieves $> 99\%$ odds for 15 s – 5 min pulses at $p_{\mathrm{on}} \approx 5\%$.
* **Nanosecond Optical/NIR SETI (PANOSETI and IACTs; Howard et al. 2004; Wright et al. 2018):** PANOSETI/Dark100 (350–1650 nm, Lick/Palomar, Alt $43^\circ$) monitors pulsed 865/1064/1550 nm beacons across 2027–2029, while **H.E.S.S.** ($614\text{ m}^2$, Namibia, **$80.6^\circ$ zenith transit**, co-longitudinal with MeerKAT and SALT) and **VERITAS** ($450\text{ m}^2$, Arizona) probe 300–600 nm nanosecond pulses down to $\sim 1$–$5\text{ ph m}^{-2}$ ($\sim 0.2$–$1\text{ MJ}$ at 10 m).

### 7.6 Tier 4 — Space-Based Assets (JWST, HST STIS, SPHEREx, Roman WFI, CHEOPS, PLATO SOP)

Space observatories eliminate airglow and telluric absorption for five decisive diagnostics (Figure 6a):

* **JWST (NIRSpec + MIRI MRS):** Strict $85^\circ$–$135^\circ$ elongation opens **Window 1 (May 14 – July 4, 2027; 52 d, covering $k = 82$ on May 19 and closing $\sim 8\text{ hr}$ before $k = 83$ on July 5 at the $135^\circ$ sunshield limit)** and **Window 2 (October 6 – November 24; 50 d, covering $k = 85, 86$ during ground $\mathrm{O_2}$ blackout)**. `NIRSpec G140H/F070LP` ($R = 2{,}700$) reaches $10\sigma$ in **3.0 s** (4.7 s Hit-1; $22.4\sigma$ in 15 s) safely below saturation ($J \approx 9.8$ vs. 7.0); pair `S200A1`+`S200A2` slits (or `G140M`) to bridge the `NRS1/NRS2` detector gap near $1.06\,\mu\mathrm{m}$. Adding `G235H/G395H` and `MIRI MRS` (4.9–27.9 $\mu\mathrm{m}$) probes $10.6\,\mu\mathrm{m}$ $\mathrm{CO_2}$ lasers and tightens 150–400 K waste-heat bounds $10\times$ ($\sim 0.1\%$–$0.5\%$).
* **HST (STIS G750M):** Clears $50^\circ$ exclusion on **April 7, 2027** (a month ahead of JWST/ground), reaching $10\sigma$ at 8561 Å ($R = 5{,}000$) in 73.6 s (114.8 s Hit-1); requires a **mandatory same-orbit tungsten fringe flat**.
* **SPHEREx and Roman WFI:** SPHEREx Passes 1–4 (2025–2027) provide a zero-cost IRSA Level-2 baseline; NASA Roman `WFI` (launched August 30, 2026; full ops January 1, 2027; windows **April 12 – June 24** and **October 15 – December 25, 2027**) delivers $0.11''\text{ px}^{-1}$ imaging + 1.00–1.93 $\mu\mathrm{m}$ grism vetoing $\Delta m \approx 8$–$10$ contaminants inside Gaia's $1.5''$ aperture.
* **ESA CHEOPS and PLATO SOP (Rauer et al. 2014):** Post-confirmation, active **ESA CHEOPS** ($\sim 15$–$20\text{ ppm}$ on $G = 11$, May–Nov) bridges 2027 ahead of PLATO (April 2027 launch), whose 2–5 month **Step-and-Stare Phase (SOP)** ($\sim 34\text{ ppm hr}^{-1}$) detects both folded 20.5 ppm Earth transits and single-transit 1,261 ppm L1 sunshades ($R = 50{,}000\text{ km}$, diameter $100{,}000\text{ km}$).

![Worldwide Active-Asset Call-to-Action Master Calendar and Capability Matrix](../../assets/tyc-5808-328-1-gaia-dr4-865nm-transient/fig6.webp)
**Figure 6.** Worldwide Call-to-Action Master Calendar and Capability Matrix. **(a)** Season-1 Gantt (Dec 2026 – Jan 2028, with 2028–2029 continuation) mapping Feb 16 conjunction ($1.43^\circ$), Aug 20–21 $k = 84$ opposition ($178.5^\circ$), Tier 1 allied radio blackouts (MeerKAT, GBT, VLA COSMIC including 60 d L/P exclusion, Parkes, ATA), May 14 – Sep 30 airglow-free window, and JWST/HST/Roman windows. **(b)** Tier 2/3 optical/NIR 15 s flash SNR (Stokes $Q$ inner bars; APF 60 s inner bar) and $10\sigma$ steady times. **(c)** Tier 1 radio 1-hr $10\sigma$ narrowband EIRP limits vs. Arecibo ($2.0 \times 10^{13}\text{ W}$).

### 7.7 Coordinated Execution Sequence, Verification Protocol, and Global Contact Directory

Disciplined observatory stewardship dictates that 6–10 m and space DDT requests await the zero-cost ESA DPAC CU6 per-CCD check while archival, daytime radio, and synoptic queue preparations proceed immediately during conjunction:

* **Stage 1 — Immediate Archival Settlement and Conjunction Monitoring (Dec 12, 2026 onward):** Submit the ESA DPAC CU6 inquiry (Appendix A.5) for the six raw `RVS1/2/3` strips and conditional 2020–2025 DR5 audit; initiate daytime Tier 1 radio checks (MeerKAT BLUSE, GBT, VLA COSMIC, Parkes, ATA) and IRSA SPHEREx Level-2 audits; schedule May–September 2027 synoptic queues on CTIO CHIRON and Lick APF (framing any optional pre-verdict Gemini-S GHOST FT or 4MOST LRS filler proposal neutrally as a *"transient 865.6 nm emission anomaly in a quiet Gaia DR4 subgiant"*). If CU6 confirms a single-CCD cosmic ray with zero DR5 repeats, close the case at \$0 external cost.
* **Stage 2 — Standard Verification Protocol Upon Re-Detection or 3-CCD Confirmation:** Triggered strictly upon (a) CU6 3-CCD coherence on both 2016 hits, (b) a 3-CCD DR5 repeat, or (c) an independent ground spectroscopic re-detection ("Spike #3"):
  * *Hours 0–2 (Live Null Checks):* Lock 15–60 s spectroscopy/polarimetry and execute four mandatory checks: (1) confirm exact geocentric wavelength $\lambda_{\mathrm{geo}}(t) = 865.583\text{ nm}/(1 + v_{\mathrm{bary}}(t)/c)$ within $\pm 0.005\text{ nm}$ via ThAr/UNe/LFC arc (and track diurnal/orbital $dv/dt$ if persistent $\ge 1\text{ hr}$); (2) run **ABBA along-slit dithering** (verifying the spike tracks the stellar trace across rows) plus a $15''$ sky-nod (verifying it vanishes off-star); (3) rule out calibration-fiber bleed, adjacent-telescope LGS scatter, and LEO/MEO/GEO satellite passes within $5'$ via Space-Track/CelesTrak TLEs at the exact UTC second; and (4) observe a matched G5–G8 IV/V ($G \approx 10.5$–$11.5$) twin control star within $\sim 1^\circ$ at matched airmass while locking raw FITS, calibration, and guide frames with SHA-256 checksums.
  * *Hours 2–48 (Two-Observatory Ground Confirmation):* Submit pre-drafted DDT/ToO requests across LBT PEPSI ($IQUV$ + $250\text{k}$ UHR), CFHT ESPaDOnS, VLT UVES + CRIRES+, Gemini-S GHOST, Keck HIRESr/KPF, and MeerKAT/GBT/VLA/Parkes (or Dec 12–24 twilight polarimetry if pre-conjunction) to obtain independent **two-observatory $\ge 10\sigma$ confirmation**.
  * *Hours 12–72 (Space DDT and Nanosecond Coincidence):* Because STScI Rapid DDT carries **zero proprietary lock**, submit JWST/HST Rapid DDT strictly *after* two-observatory ground confirmation—or pair it with a restrained, Rio 2.0-calibrated ATel (Forgan et al. 2019)—while coordinating PANOSETI, H.E.S.S., and VERITAS.
  * *Day 7+ (Calibrated Open Release):* Following multi-observatory $\ge 10\sigma$ confirmation (ideally with Stokes $Q/U$ or $R \ge 100\text{k}$ linewidth), release calibrated spectra under the IAA Post-Detection Protocol and Rio 2.0 framework (Forgan et al. 2019).

**Table 10. Global Institutional Access Portals, Turnaround Mechanisms, and Leadership Contact Directory**

| Organization / Facility | Tier and Priority Assets | Access Mechanism and Turnaround | Portal / Leadership Contact |
| :--- | :--- | :--- | :--- |
| **ESA Gaia DPAC CU6** *(Paris / CNES / ESAC)* | **Tier 0:** 6 raw RVS CCDs + 2020–2025 DR5 | Gaia Helpdesk ticket + CU6 inquiry | `cosmos.esa.int/web/gaia/helpdesk` (`gaia-helpdesk@cosmos.esa.int`); P. Sartoretti, D. Katz, P. Panuzzo |
| **Breakthrough Listen** *(Berkeley / Oxford)* | **Tiers 1 & 3:** MeerKAT BLUSE, GBT, Parkes UWL, APF, VERITAS | Collaborative PI queue injection ($< 1\text{ wk}$) | PI A. Siemion (`siemion@berkeley.edu`, `bsrc@berkeley.edu`); V. Gajjar; D. Werthimer |
| **SETI Institute** | **Tiers 1 & 3:** VLA COSMIC, ATA | Commensal prioritization / ATA patrol | A. Siemion & COSMIC / ATA Science Ops (`seti.org`) |
| **LBT Observatory** *(AZ)* | **Tier 2 Apex:** $2\times 8.4\text{ m}$ PEPSI ($IQUV$ + $250\text{k}$) | Rolling LBT Directorate DDT | `lbto.org`; K. Strassmeier / I. Ilyin (AIP Potsdam) |
| **CFHT** *(HI)* | **Tier 2 Apex:** 3.6 m ESPaDOnS Pol | Rolling Executive Director DDT | `cfht.hawaii.edu` (Office of the Executive Director) |
| **ESO Paranal / La Silla** *(Chile)* | **Tiers 0 & 2:** VLT UVES, FORS2, CRIRES+, NIRPS, 4MOST LRS | Rolling ESO `p1` DDT (5% time) & Fast Track | `eso.org/sci/observing/phase1/ddt.html` |
| **Gemini Observatory** *(NOIRLab)* | **Tier 2:** Gemini-S GHOST & Gemini-N IGRINS-2 | Monthly Fast Turnaround (FT) / DDT | `gemini.edu/observing/phase-i/ft` & `.../ddt` |
| **W. M. Keck Observatory** *(HI)* | **Tier 2:** Keck I HIRESr & KPF; Keck II NIRSPEC | Partner ToO (`TORT`) / DDT | `www2.keck.hawaii.edu` |
| **GSU / SMARTS** *(CTIO, Chile)* | **Tier 3:** 1.5 m CHIRON (\$250/hr queue) | Paid queue buy-in (\$2.7k–\$4.0k) | `astro.gsu.edu/~thenry/SMARTS/` |
| **PANOSETI & IACTs** *(CA, Namibia, AZ)* | **Tier 3:** PANOSETI, H.E.S.S. ($80.6^\circ$), VERITAS | Collaborative target injection / ToO | S. Wright (UCSD) / D. Werthimer; `mpi-hd.mpg.de/HESS` |
| **STScI & NASA IRSA / ESA** | **Tier 4:** JWST, HST STIS, Roman WFI, SPHEREx, CHEOPS, PLATO | STScI Rapid DDT (3–10 d, zero lock); IRSA | `jwst-docs.stsci.edu`, `hst-docs.stsci.edu`, `irsa.ipac.caltech.edu` |

## 8. Conclusions

Across 628,969 unsaturated stars (16.39 million clean 3-CCD transits) in ESA's Gaia DR4 archive, we set airglow-free limits on $N \ge 3$ optical lasers ($f_{\mathrm{laser}} < 4.4 \times 10^{-5}$ at $\mathrm{EIRP} \ge 7.1 \times 10^{21}\text{ W}$) and isolate one surviving $N = 2$ candidate: TYC 5808-328-1 (`Gaia DR4 6840450861648293504`), a spotless solar-metallicity early subgiant at $343.3 \pm 1.2\text{ pc}$ verified quiescent across RAVE DR6, TESS, SPHEREx DR1, and NEOWISE-R. Its two late-2016 spikes ($\Delta t = 46.800\text{ d}$, $\lambda_{\mathrm{bary}} = 865.583$–$865.590\text{ nm}$, $|\Delta\lambda| = 0.0039\text{ nm}$) crossed opposite telescopes (PFoV/FFoV), separated by $13.58'$ ($\sim 4{,}600$ AC pixels spanning two distinct CCD rows), rotated by $\Delta\mathrm{PA} = 32.60^\circ$ (flat 2019 control), and shifted $-1.09$ physical CCD bins to track Earth's $+8.05\text{ km s}^{-1}$ orbital velocity change. All six non-cosmic-ray hypotheses fail ($4\sigma$ to $> 300\sigma$), with Venus ($V = -4.4$) at $30.04'$ during Hit 2 accounted for as a broadband stray-light nuisance ($1.286\times$ noise, `rp_mag = NaN`).

Only a dual unmasked grazing single-CCD cosmic ray remains unexcluded. Against that null, TYC 5808-328-1 stands out across three orthogonal axes: a $13.74\times$ wavelength chasm ahead of 91 random-dart multi-hit stars (KS $p = 0.597$); a without-replacement, apples-to-apples 100,000-trial Monte Carlo rate of $p_{\mathrm{LEE}} = 0.38\%$ (1 in 261, $2.67\sigma$; $0.23\%$, 1 in 433 with amplitude match; $0.76\%$ / $0.46\%$ fixed-LSF check); and separate late-2016 clustering (2/3 visits vs. 0/18 other days; $p = 5.71\%$, $\mathrm{BF}_{\mathrm{marg}} = 9.1$, peak $14.5$–$19.5$). Given the 45.8% single-CR pass rate, this remains an unconfirmed $2.7$–$2.8\sigma$ anomaly whose conditional parameters align cleanly: an 865.682 nm ($1.43221\text{ eV}$) rest line atop the 70.4% GaAs plateau (within RVS's passband), cislunar/Hill-sphere irradiance matching a 0.2–20 MW targeted beacon or K1.31–K1.37 planar grid ($(0.87\text{--}3.48) \times 10^{-8}\,L_\star$), and subgiant HZ migration on 2.2–2.7 yr cycles.

Settling TYC 5808-328-1 requires zero speculation. Inspecting the six raw `RVS1/2/3` strips and unpublished 2020–2025 Gaia DR5 transits at ESA DPAC CU6 resolves the binary in minutes at \$0 cost during conjunction—backed by daytime allied radio (MeerKAT, GBT, VLA COSMIC, Parkes, ATA), airglow-free May–September 2027 spectropolarimetry peaking at August 21 opposition, 2027–2029 synoptic patrols, and space diagnostics.

## Appendix A: Complete Open Verification and Reproducibility Dossier

Every result derives from public ESA Gaia DR4, RAVE DR6, NASA IRSA, and MAST archives, reproducible via the exact keys below.

### A.1 Primary Identifiers

* **Target:** `Gaia DR4 6840450861648293504` | TYC 5808-328-1 | TIC 425039719 | ALLWISE J215812.80-135410.9 | RAVE J215812.8-135411.
* **Key Transits:** Hit 1 `61549020668122675` (2016-11-14 22:14:16.026 UTC); Hit 2 `64137114522928796` (2016-12-31 17:26:17.751 UTC); Control `122143384183005960` (2019-11-15 17:52:24.378 UTC).

### A.2 Gaia DR4 RVS Grid, Time Origin, and FoV Decoding Formulas

* **Grid, Epoch, and FoV:** $\lambda(i) = 846.000 + 0.025i\text{ nm}$ ($i = 0\dots 960$; peak bin 783 = 865.575 nm); $\mathrm{JD(TCB)} = 2455197.5 + \texttt{obs\_time\_rv}$; $\lambda_{\mathrm{CCD}} = \lambda_{\mathrm{bary}}/(1 + v_{\mathrm{bary}}/c)$; `fov = (transit_id >> 15) & 1` (`0 = PFoV`, `1 = FFoV`).

### A.3 Direct ESA Gaia DR4 Links and Copy-Paste TAP ADQL Queries

* **42-Epoch RVS Parquet:** `https://cdn.gea.esac.esa.int/Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/data/region=B313/sector_001/RvsEpochSpectrumGoldenSample_B313_001_005.parquet`
* **DataLink / TAP:** `https://gea.esac.esa.int/data-server/data` (`ID=Gaia DR4 6840450861648293504`, `RETRIEVAL_TYPE=EPOCH_ASTROMETRY` / `EPOCH_PHOTOMETRY`); TAP `https://gea.esac.esa.int/tap-server/tap`.

```sql
SELECT g.source_id, g.ra, g.dec, g.parallax, g.parallax_error, g.ruwe, g.phot_g_mean_mag, g.grvs_mag,
       g.radial_velocity, g.radial_velocity_error, g.rv_nb_transits, g.rv_renormalised_gof, g.vbroad,
       a.teff_gspspec_calib, a.logg_gspspec_calib, a.mh_gspspec_calib, a.alphafe_gspspec_calib
FROM gaiadr4.gaia_source AS g JOIN gaiadr4.ap_rvs AS a USING (source_id)
WHERE g.source_id = 6840450861648293504;

SELECT source_id, transit_id, is_ccd_valid, ccd_invalid_reason, ccd_status
FROM gaiadr4.rvs_transit_description
WHERE source_id = 6840450861648293504
  AND transit_id IN (61549020668122675, 64137114522928796, 122143384183005960);

SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id = 6840450861648293504;
```

### A.4 External Archive Keys

* **RAVE DR6:** `rave_obs_id = 20090924_2158m12_143`, `https://www.rave-survey.org/files/fits/20090924/RAVE_20090924_2158m12_143.fits` ($3\sigma$ UL $< 45.2$–$63.4\text{ m\AA}$ at 8654.37 Å rest air).
* **SPHEREx DR1 (IRSA S3):** `s3://nasa-irsa-spherex/dr1/hips5_cube/hips_20261026/Norder5/Dir10000/Npix12151_cube.fits` ($0.868\,\mu\mathrm{m} = 204.96\text{ mJy}$).
* **TESS (MAST) and NEOWISE-R (IRSA):** `TIC 425039719` Sector 42 ($\sigma_{\mathrm{MAD}} = 790\text{ ppm}$ interior / 871 full) and Sector 92 (2,060 ppm); `neowiser_p1bs_psd` $3''$ cone (257 epochs; 12 flat epochs 2016 Nov 3–9). Null archival queries: ESO, Keck KOA, NOIRLab, CADC, DESI DR1, SDSS/APOGEE DR17, MAST HST/JWST, HEASARC, GALEX, `BLODA = 0`.

### A.5 Copy-Paste ESA DPAC CU6 Technical Archival Request (The 15-Minute Decisive Test)

> **To:** `gaia-helpdesk@cosmos.esa.int` (Attention: DPAC CU6 / RVS Calibration & Operations Team)  
> **Subject:** Technical Archival Inquiry — Individual Per-CCD (`RVS1–RVS3`) Inspection for Repeating Unmasked 865.58 nm Emission on `Gaia DR4 6840450861648293504` (TYC 5808-328-1)  
>  
> Dear Gaia Helpdesk and DPAC CU6 Team,  
>  
> In a multi-epoch audit of 628,969 unsaturated stars (16.39M clean 3-CCD epochs) in Gaia DR4 `RvsEpochSpectrumGoldenSample`, we identified one isolated, non-variable, solar-metallicity subgiant—`Gaia DR4 6840450861648293504` (TYC 5808-328-1, $G = 11.005$, $G_{\mathrm{RVS}} = 10.234$, $\alpha = 329.553383^\circ$, $\delta = -13.903026^\circ$)—showing two unflagged (`combined_ccds == 3`, `deblended_ccds == 0`, `is_contaminated == False`, `ccd_status = [2097152]×3`), LSF-matched ($\sigma = 1.10, 1.27\text{ bins}$; $\chi^2_{\mathrm{red}} = 0.728, 0.505$) emission spikes separated by 46.800 d. Both lock to identical barycentric vacuum wavelength 865.583–865.590 nm ($|\Delta\lambda| = 0.0039\text{ nm}$ core / $-0.0074 \pm 0.0109\text{ nm}$ fixed-LSF) despite shifting $-1.09$ bins in the CCD frame ($\Delta v_{\mathrm{bary}} = +8.053\text{ km s}^{-1}$). The transits traversed opposite telescopes (PFoV vs. FFoV), rotated $\Delta\mathrm{PA} = 32.60^\circ$, and fell $13.58'$ ($\sim 4{,}600$ AC pixels across two distinct CCD rows, plus a 112-pixel local offset $\mu_0 = 1578$ vs. $1690$) apart:  
>  
> 1. **Hit 1:** `source_id = 6840450861648293504`, `transit_id = 61549020668122675` (`obs_time_rv = 2509.9275893 d`, 2016-11-14 22:14:16 UTC, PFoV, 14th-percentile noise, $\mathrm{SNR}_{\mathrm{MF}} = 5.25\sigma$) at 865.585–865.594 nm barycentric (865.6715 nm CCD frame).  
> 2. **Hit 2:** `source_id = 6840450861648293504`, `transit_id = 64137114522928796` (`obs_time_rv = 2556.7276100 d`, 2016-12-31 17:26:18 UTC, FFoV, $\mathrm{SNR}_{\mathrm{MF}} = 5.98\sigma$) at 865.581–865.587 nm barycentric (865.6443 nm CCD frame). *Operational note:* Gaia-L2 Horizons places Venus ($V = -4.4$) at $30.04'$ ($\Delta\mathrm{AL} = +9.75'$, $\Delta\mathrm{AC} = -28.43'$) during Hit 2, raising broadband error uniformly by $1.286\times$ and dropping `rp_mag = NaN`.  
>  
> **Primary Request (6 Raw Single-CCD Strips):** Because public DR4 releases only 3-CCD combined spectra, would CU6 be willing to check whether the 865.58 nm excess illuminates all three individual RVS CCDs (`RVS1`, `RVS2`, `RVS3`) coherently in both transits, or is confined to a single CCD on either transit?  
>  
> **Conditional Follow-On (Unpublished 2020–2025 DR5 Transits):** Should both 2016 transits prove coherently illuminated across all three CCDs, we would welcome discussing whether an internal CU6 sanity check of the unpublished 2020–2025 (Gaia DR5) RVS transits of `6840450861648293504`—strictly under DPAC collaborative and data-embargo protocols—reveals any additional 865.58 nm events to guide time-critical 2027 follow-up.  
>  
> Thank you very much for your time and for the extraordinary Gaia DR4 data release.

**Binary Resolution Criteria:** (1) Excess confined to one CCD on either transit (no DR5 repeat) $\implies$ confirmed grazing cosmic ray (case closed at \$0 external cost). (2) Excess coherent across all three CCDs (`RVS1–3`) on both transits $\implies$ confirmed $< 15\text{ km s}^{-1}$ transient sky emission at 865.682 nm rest vacuum ($1.43221\text{ eV}$) at 1,120 ly, triggering coordinated multi-observatory follow-up: daytime Tier 1 allied radio (MeerKAT, GBT, VLA COSMIC, Parkes, ATA), pre-conjunction twilight spectropolarimetry if resolved before Dec 24, 2026, and May–September 2027 global 6–10 m spectropolarimetric and space-based (JWST/HST/Roman WFI) observations.

## References

* Crill, B. P., Werner, M., Akeson, R., et al. 2020, Proc. SPIE, 11443, 114430I
* Czech, D., Isaacson, H., Pearce, L., et al. 2021, PASP, 133, 064502
* Donati, J.-F., Catala, C., Landstreet, J. D., & Petit, P. 2006, in ASP Conf. Ser. 358, Solar Polarization 4, ed. R. Casini & B. W. Lites, 362
* Dorn, R. J., Bristow, P., Smoker, J. V., et al. 2023, A&A, 671, A24
* Doyle, A. P., Davies, G. R., Smalley, B., Chaplin, W. J., & Elsworth, Y. 2014, MNRAS, 444, 3592
* Enriquez, J. E., Siemion, A., Foster, G., et al. 2017, ApJ, 849, 104
* Forgan, D., Wright, J., Tarter, J., et al. 2019, International Journal of Astrobiology, 18, 336
* Frémat, Y., Royer, F., Marchal, O., et al. 2023, A&A, 674, A8
* Gaia Collaboration, Vallenari, A., Brown, A. G. A., et al. 2023, A&A, 674, A1
* Gaia Collaboration 2026, Gaia Data Release 4 Archive & Documentation (ESA/DPAC; `gea.esac.esa.int`)
* Gajjar, V., Perez, K. I., Siemion, A. P. V., et al. 2021, AJ, 162, 33
* Gibson, S. R., Howard, A. W., Marcy, G. W., et al. 2016, Proc. SPIE, 9908, 990870
* Helmers, H., Lopez, E., Höhn, O., et al. 2021, Physica Status Solidi (RRL) – Rapid Research Letters, 15, 2100113
* Howard, A. W., Horowitz, P., Wilkinson, D. T., et al. 2004, ApJ, 613, 1270
* Isaacson, H., Siemion, A. P. V., Marcy, G. W., et al. 2017, PASP, 129, 054501
* Kaltenegger, L., & Faherty, J. K. 2021, Nature, 594, 505
* Kardashev, N. S. 1964, Soviet Astronomy, 8, 217
* Katz, D., Sartoretti, P., Guerrier, A., et al. 2023, A&A, 674, A5
* Kopparapu, R. K., Ramirez, R. M., SchottelKotte, J., et al. 2014, ApJL, 787, L29
* Lipman, D., Isaacson, H., Siemion, A. P. V., et al. 2019, PASP, 131, 034202
* Lubin, P. 2016, Journal of the British Interplanetary Society, 69, 40
* Matijevič, G., Zwitter, T., Bienaymé, O., et al. 2012, ApJS, 200, 14
* Rauer, H., Catala, C., Aerts, C., et al. 2014, Experimental Astronomy, 38, 249
* Recio-Blanco, A., de Laverny, P., Palicio, P. A., et al. 2023, A&A, 674, A29
* Reines, A. E., & Marcy, G. W. 2002, PASP, 114, 416
* Ricker, G. R., Winn, J. N., Vanderspek, R., et al. 2015, Journal of Astronomical Telescopes, Instruments, and Systems, 1, 014003
* Sagan, C. 1973, *The Cosmic Connection: An Extraterrestrial Perspective* (Garden City, NY: Doubleday)
* Sartoretti, P., Katz, D., Cropper, M., et al. 2018, A&A, 616, A6
* Schwab, C., Rakich, A., Gong, Q., et al. 2016, Proc. SPIE, 9908, 99087H
* Sheikh, S. Z., Siemion, A., Enriquez, J. E., et al. 2020, AJ, 160, 29
* Steinmetz, M., Guiglion, G., McMillan, P. J., et al. 2020, AJ, 160, 82 & 160, 83
* Strassmeier, K. G., Ilyin, I., Järvinen, A., et al. 2015, Astronomische Nachrichten, 336, 324
* Tellis, N. K., & Marcy, G. W. 2017, AJ, 153, 251
* Tokovinin, A., Fischer, D. A., Bonati, M., et al. 2013, PASP, 125, 1336
* van Saders, J. L., Ceillier, T., Metcalfe, T. S., et al. 2016, Nature, 529, 181
* Varshni, Y. P. 1967, Physica, 34, 149
* Vogt, S. S., Radovan, M., Kibrick, R., et al. 2014, PASP, 126, 359
* Wright, J. T., Griffith, R. L., Sigurdsson, S., Povich, M. S., & Mullan, B. 2014, ApJ, 792, 27
* Wright, S. A., Horowitz, P., Maire, J., et al. 2018, Proc. SPIE, 10702, 107025I
