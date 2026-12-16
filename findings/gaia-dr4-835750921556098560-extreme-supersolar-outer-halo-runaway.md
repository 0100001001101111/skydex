---
id: gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway
name: "Gaia DR4 835750921556098560: Extreme Super-Solar Outer-Halo Runaway (v_GC = 414 km/s, r_apo = 79-119 kpc)"
short_description: "Super-solar ([Fe/H]=+0.16, XP +0.35) F/G star plunging at 414 km/s from r_apo=79-119 kpc outer-halo orbit"
claim: >-
  Gaia DR4 835750921556098560 (DESI TARGETID 39633243951074392; RA = 161.472447 deg,
  Dec = +49.773147 deg, G = 16.418, b = +57.01 deg) is an uncatalogued, single (RUWE = 0.959,
  ipd_frac_multi_peak = 0, astrometric_excess_noise = 0.0, 43 visibility periods) super-solar F/G
  turnoff star plunging inbound through the northern Galactic halo at Z = +3.55 kpc with an extreme
  3D Galactocentric velocity v_GC = 414.1 km/s (v_rad,GC = -344.4 km/s, L_z = +2184.6 kpc km/s). Its
  6.9 sigma bias-corrected Gaia DR4 parallax (plx_corr = 0.2374 ± 0.0343 mas, matching Gaia DR3
  0.2368 mas to 0.3%) yields d_plx = 4.21 kpc, locking to 0.2% with Gaia DR4 XP spectrophotometric
  distance d_XP = 4.20 kpc. Super-solar, solar-alpha thin-disk chemistry is independently confirmed
  across DESI DR1 ([Fe/H] = +0.16, [alpha/Fe] = +0.05, SNR = 51.2, RV = -224.2 ± 0.3 km/s), Gaia DR4
  XP ([M/H] = +0.349), and Gaia DR4 RVS (rv_atm_param_star_fe_h = +0.149). Dual-potential 600-Myr
  orbit integrations trace a colossal outer-halo excursion reaching r_apo = 78.58 kpc, z_max = 17.73 kpc,
  e = 0.880 in McMillan17 and r_apo = 118.72 kpc, z_max = 18.02 kpc, e = 0.918 in MWPotential2014,
  with 100.0% of 500 Monte Carlo draws (including a 0.020 mas systematic parallax floor) exceeding
  r_apo > 30 kpc and 89.6% exceeding 50 kpc (d_min,LMC = 52.1 kpc). Because its pericenter stays at
  r_peri = 5.01-5.09 kpc (0% < 3 kpc), it is honestly classified as an extreme kicked disk-to-outer-halo
  runaway rather than a central Sgr A* / NSC ejection.
claim_type: new discovery
status: candidate
kind: hypervelocity-and-runaway-stars
moving: false
hunt: galactic-centre-cluster-hvs
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-16"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/figure.webp"
  figure_caption: >-
    Four-panel 6D orbit and chemical forensic audit of Gaia DR4 835750921556098560. A: Galactocentric
    (X, Y) backward (McMillan17 solid orange, MW2014 dashed black, 45 MC ribbons) and forward (+80 Myr
    dotted) orbit plunging inbound at v_GC = 414 km/s toward r_peri = 5.01 kpc. B: Meridional (R_cyl, Z)
    orbit returning from a 79-119 kpc outer-halo excursion (z_max = 17.7-18.0 kpc, e = 0.88). C: DESI
    DR1 [Fe/H] = +0.16, [alpha/Fe] = +0.05 and independent Gaia DR4 XP [M/H] = +0.35 vs 1,368 |Z| >= 2.0 kpc
    halo peers. D: 500-draw MC apocenter posterior showing 100.0% > 30 kpc and 89.6% > 50 kpc.

coords:
  ra_deg: 161.472447
  dec_deg: 49.773147
  epoch_mjd: null

identifiers:
  - "Gaia DR4 835750921556098560"
  - "DESI 39633243951074392"

summary_rows:
  - label: Astrometry & Distance
    value: "G = 16.418, plx_corr = 0.2374 ± 0.0343 mas (6.9 sigma), d_plx = 4.21 kpc vs d_XP = 4.20 kpc (0.2% match!)"
  - label: Single-Star Quality
    value: "RUWE = 0.959, ipd_frac_multi_peak = 0, aen = 0.000, 43 visibility periods, gof_al = -1.84"
  - label: 6D Kinematics
    value: "INBOUND v_r = -344.4 km/s, v_GC = 414.1 km/s, Z = +3.55 kpc, prograde L_z = +2184.6 kpc km/s"
  - label: Dual-Potential Orbit
    value: "McMillan17: r_peri = 5.01 kpc, r_apo = 78.6 kpc, z_max = 17.7 kpc, e = 0.880; MW2014: r_apo = 118.7 kpc, e = 0.918"
  - label: 500-Draw MC Lock
    value: "r_apo = 79.5 [53.9, 134.8] kpc (100.0% > 30 kpc, 89.6% > 50 kpc); r_peri = 5.03 [4.64, 5.86] kpc; d_LMC = 52.1 kpc"
  - label: Multi-Telescope Chemistry
    value: "DESI [Fe/H] = +0.16, [alpha/Fe] = +0.05 (SNR = 51.2, RV = -224.2); Gaia XP [M/H] = +0.349; RVS = +0.149"

reproduce:
  command: "python findings/code/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/reproduce.py"
      label: "Offline 6D Galactocentric coordinate transform and dual-potential orbit verifier"
    - path: "findings/code/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/results.json"
      label: "Complete Gaia DR4, DR3, XP, RVS, DESI DR1, and 500-draw MC orbital parameters"
  repo: null
  data_inputs: "DESI DR1 Milky Way Survey (desi_dr1.mws via NOIRLab Astro Data Lab); ESA Gaia DR4 (gaiadr4.gaia_source, all_source_rvs, ap_xp, ap_rvs via ARI Heidelberg & ESA TAP); Gaia DR3."

credit:
  observed_by: "DESI Collaboration; ESA Gaia"
  measured_by: "DESI DR1 RVS pipeline; Gaia DR4 astrometry/XP/RVS pipelines; 6D dual-potential MC orbit analysis and chemical-tagging audit by Marce Coll (@MarceColl)"
  found_by: "Marce Coll (@MarceColl)"

data:
  survey: "DESI DR1; Gaia DR4; Gaia DR3"
  release: "DESI DR1; Gaia DR4"
  usage_rules: "All input catalogs are public archival datasets"

known_check:
  date: "2026-12-16"
  sources:
    - "SIMBAD TAP cone search (8 arcsec): 0 matches"
    - "OpenAlex & arXiv full-text ID search: 0 hits"
    - "VizieR APOGEE DR17, GALAH DR4, LAMOST DR7 (4 arcsec): 0 matches"
    - "Internal Skydex findings/ crossmatch (origin/main): 0 overlaps"
  result: "Completely uncatalogued in SIMBAD, OpenAlex, arXiv, APOGEE, GALAH, LAMOST, and Skydex."
reported_to: "not yet"
---

## Summary

**Gaia DR4 835750921556098560** (`DESI 39633243951074392`, $G = 16.418$, $b = +57.01^\circ$) is one of the fastest confirmed super-solar thin-disk-chemistry stars in the DESI DR1 $\times$ Gaia DR4 northern halo: currently at $Z = +3.55\text{ kpc}$ and plunging inbound at $v_{\text{GC}} = 414.1\text{ km/s}$ ($v_r = -344.4\text{ km/s}$) after reaching an outer-halo apocenter of **$r_{\text{apo}} = 78.6\text{ kpc}$ (`McMillan17`) to $118.7\text{ kpc}$ (`MWPotential2014`)** with eccentricity $e = 0.88\text{--}0.92$. Because its Galactocentric pericenter stays at $r_{\text{peri}} = 5.01\text{--}5.09\text{ kpc}$ with prograde angular momentum ($L_z = +2185\text{ kpc km/s}$), it is cleanly separated from Galactic-Centre NSC ejecta and represents an extreme disk-to-outer-halo dynamical runaway kicked nearly to the Galactic escape velocity ($v_{\text{esc}} = 490\text{--}553\text{ km/s}$).

## Forensic Verification & Anti-Impostor Checks

1. **High-SNR Zero-QSO DESI Radial Velocity Lock:** DESI DR1 MWS (`rvs_warn = 0`, $\text{SNR} = 51.2$) measures $v_{\text{rad}} = -224.2 \pm 0.3\text{ km/s}$, agreeing cleanly with the independent Redrock stellar redshift template.
2. **0.2% Astrometric vs. Spectrophotometric Distance Lock:** Bias-corrected Gaia DR4 parallax ($\varpi_{\text{corr}} = 0.2374 \pm 0.0343\text{ mas}$, $6.9\sigma$, matching Gaia DR3 $\varpi = 0.2368\text{ mas}$ to 0.3%) yields $d_{\text{plx}} = 4.21\text{ kpc}$ vs. Gaia DR4 XP $d_{\text{XP}} = 4.20\text{ kpc}$ (**0.2% agreement**). Its extinction-corrected $M_{G,0} = +3.24$ matches an F/G turnoff star (DESI $T_{\text{eff}} = 5895\text{ K}, \log g = 4.28$; XP $5852\text{ K}, \log g = 3.99$).
3. **Single-Star Astrometric Integrity:** `RUWE = 0.959`, `ipd_frac_multi_peak = 0`, `astrometric_excess_noise = 0.000`, `43` visibility periods, `astrometric_gof_al = -1.84`.
4. **Triple-Confirmed Super-Solar Thin-Disk Chemistry:** DESI ($[\text{Fe/H}] = +0.16, [\alpha/\text{Fe}] = +0.05$), Gaia XP ($[\text{M/H}] = +0.349$), and Gaia RVS (`rv_atm_param_star_fe_h = +0.149`) independently confirm super-solar, solar-$\alpha$ disk chemistry.
5. **500-Draw Monte Carlo Outer-Halo Lock:** Incorporating a $0.020\text{ mas}$ systematic parallax floor, $r_{\text{apo}} = 79.5\,[53.9, 134.8]\text{ kpc}$ in `McMillan17` (**100.0% $> 30\text{ kpc}$**, **89.6% $> 50\text{ kpc}$**, 1.0% unbound), while $r_{\text{peri}} = 5.03\,[4.64, 5.86]\text{ kpc}$ and $d_{\min,\text{LMC}} = 52.1\text{ kpc}$.

## Interpretation

Reaching $\sim 250{,}000\text{--}390{,}000\text{ light-years}$ into the outer halo while carrying super-solar, solar-$\alpha$ thin-disk chemistry and a mid-disk pericenter ($R \approx 5.0\text{ kpc}$) requires a $\sim 300+\text{ km/s}$ impulsive velocity kick out of the Milky Way disk (e.g., an extreme binary-supernova disruption or dynamical three-body ejection from a massive disk cluster). High-resolution follow-up spectroscopy to test for supernova-ejecta pollution or fast rotation will distinguish between the binary-SN and dynamical-cluster channels.
