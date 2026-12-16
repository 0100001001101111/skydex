---
id: gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway
name: "Gaia DR4 1553105052348786176: Super-Solar Disk-to-Outer-Halo Runaway (r_apo = 38-51 kpc)"
short_description: "Super-solar ([Fe/H]=+0.24, XP +0.30) F/G star returning from r_apo=38-51 kpc outer-halo orbit at 368 km/s"
claim: >-
  Gaia DR4 1553105052348786176 (DESI TARGETID 2305843020781584716; RA = 200.669890 deg,
  Dec = +49.115946 deg, G = 15.700, b = +67.20 deg) is an uncatalogued, single (RUWE = 1.013,
  ipd_frac_multi_peak = 0, astrometric_excess_noise = 0.0, 54 visibility periods) super-solar F/G
  turnoff star with an 18.3 sigma bias-corrected Gaia DR4 parallax (d_plx = 2.87 kpc, matching Gaia
  DR4 XP d_XP = 2.79 kpc to 2.8% and DR3 parallax to 2%) currently plunging inbound through the
  northern halo at Z = +2.67 kpc with v_GC = 367.6 km/s (v_rad,GC = -317.7 km/s, L_z = +1479.8 kpc km/s).
  DESI DR1 optical spectroscopy (RV = -120.3 ± 0.3 km/s, consistent within 1 sigma with 67-transit Gaia
  DR4 mean RV = -130.5 ± 10.6 km/s; [Fe/H] = +0.24, [alpha/Fe] = +0.04, SNR = 42.9), Gaia DR4 XP
  ([M/H] = +0.303), and Gaia DR4 RVS (rv_atm_param_star_fe_h = +0.174) triple-confirm super-solar,
  solar-alpha thin-disk chemistry (top 6.1% of |Z| >= 2.0 kpc halo peers). Dual-potential orbit
  integrations yield a highly eccentric (e = 0.838-0.871) outer-halo loop reaching r_apo = 38.35 kpc,
  z_max = 12.61 kpc (McMillan17) to r_apo = 50.57 kpc, z_max = 13.85 kpc (MWPotential2014), with
  91.4% of 500 MC draws exceeding r_apo > 30 kpc and d_min,LMC = 39.0 kpc. Because its pericenter
  remains at r_peri = 3.38-3.48 kpc (0% < 3 kpc), we classify it honestly as a violently kicked
  inner/mid-disk-to-outer-halo runaway rather than a central Sgr A* / NSC ejection.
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
  figure: "findings/assets/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/figure.webp"
  figure_caption: >-
    Four-panel 6D orbit and chemical forensic audit of Gaia DR4 1553105052348786176. A: Galactocentric
    (X, Y) backward (McMillan17 solid purple, MW2014 dashed black, 45 MC ribbons) and forward (+80 Myr
    dotted) orbit plunging inbound at v_GC = 368 km/s toward r_peri = 3.38 kpc. B: Meridional (R_cyl, Z)
    orbit returning from r_apo = 38.4-50.6 kpc (z_max = 12.6-13.9 kpc, e = 0.84). C: DESI DR1
    [Fe/H] = +0.24, [alpha/Fe] = +0.04 and Gaia DR4 XP [M/H] = +0.30 vs 1,368 |Z| >= 2.0 kpc halo peers.
    D: 500-draw MC apocenter posterior showing 91.4% > 30 kpc.

coords:
  ra_deg: 200.669890
  dec_deg: 49.115946
  epoch_mjd: null

identifiers:
  - "Gaia DR4 1553105052348786176"
  - "DESI 2305843020781584716"

summary_rows:
  - label: Astrometry & Distance
    value: "G = 15.700, plx_corr = 0.3484 ± 0.0191 mas (18.3 sigma), d_plx = 2.87 kpc vs d_XP = 2.79 kpc (2.8% match)"
  - label: Single-Star Quality
    value: "RUWE = 1.013, ipd_frac_multi_peak = 0, aen = 0.000, 54 visibility periods, gof_al = +0.54"
  - label: 6D Kinematics
    value: "INBOUND v_r = -317.7 km/s, v_GC = 367.6 km/s, Z = +2.67 kpc, prograde L_z = +1479.8 kpc km/s"
  - label: Dual-Potential Orbit
    value: "McMillan17: r_peri = 3.38 kpc, r_apo = 38.4 kpc, z_max = 12.6 kpc, e = 0.838; MW2014: r_apo = 50.6 kpc, e = 0.871"
  - label: 500-Draw MC Lock
    value: "r_apo = 38.0 [31.7, 48.7] kpc (91.4% > 30 kpc); r_peri = 3.39 [3.37, 3.46] kpc; d_LMC = 39.0 kpc"
  - label: Multi-Telescope Chemistry
    value: "DESI [Fe/H] = +0.24, [alpha/Fe] = +0.04 (SNR = 42.9, RV = -120.3); Gaia XP [M/H] = +0.303; RVS = +0.174 (RV = -130.5 ± 10.6)"

reproduce:
  command: "python findings/code/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/reproduce.py"
      label: "Offline 6D Galactocentric coordinate transform and dual-potential orbit verifier"
    - path: "findings/code/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/results.json"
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

During our DESI DR1 $\times$ Gaia DR4 search for super-solar halo ejecta, **Gaia DR4 1553105052348786176** (`DESI 2305843020781584716`, $G = 15.700$, $b = +67.20^\circ$) stood out with an $18.3\sigma$ parallax ($d = 2.87\text{ kpc}$), super-solar thin-disk chemistry ($[\text{Fe/H}]_{\text{DESI}} = +0.24$, $[\text{M/H}]_{\text{XP}} = +0.303$, $[\alpha/\text{Fe}] = +0.04$), and an extreme Galactocentric velocity ($v_{\text{GC}} = 367.6\text{ km/s}$, $v_r = -317.7\text{ km/s}$) at $Z = +2.67\text{ kpc}$. Full 600-Myr backward and 180-Myr forward dual-potential orbit integration reveals it is returning from a massive **outer-halo excursion** ($r_{\text{apo}} = 38.4\text{--}50.6\text{ kpc}$, $z_{\max} = 12.6\text{--}13.9\text{ kpc}$, $e = 0.84\text{--}0.87$) while maintaining $r_{\text{peri}} = 3.38\text{--}3.48\text{ kpc}$ — diagnosing a violently kicked inner/mid-disk runaway rather than a central Sgr A* / NSC ejection.

## Forensic Verification & Anti-Impostor Checks

1. **Two-Telescope Radial Velocity & Zero-QSO Lock:** DESI DR1 MWS (`rvs_warn = 0`, $\text{SNR} = 42.9$) measures $v_{\text{rad}} = -120.3 \pm 0.3\text{ km/s}$ (matching Redrock), consistent within $0.96\sigma$ of Gaia DR4's independent 67-transit mean RVS velocity ($-130.5 \pm 10.6\text{ km/s}$).
2. **18.3$\sigma$ Parallax & 2.8% Spectrophotometric Distance Lock:** Bias-corrected Gaia DR4 parallax ($\varpi_{\text{corr}} = 0.3484 \pm 0.0191\text{ mas}$, DR3 $\varpi = 0.3414\text{ mas}$) gives $d_{\text{plx}} = 2.87\text{ kpc}$ vs. Gaia DR4 XP $d_{\text{XP}} = 2.79\text{ kpc}$ ($M_{G,0} = +3.38$, matching DESI $T_{\text{eff}} = 5962\text{ K}, \log g = 4.30$ and XP $5861\text{ K}, \log g = 4.05$).
3. **Clean Single-Star Astrometry:** `RUWE = 1.013`, `ipd_frac_multi_peak = 0`, `astrometric_excess_noise = 0.000`, `54` visibility periods, `astrometric_gof_al = +0.54`.
4. **Triple-Confirmed Super-Solar Thin-Disk Chemistry:** DESI ($[\text{Fe/H}] = +0.24, [\alpha/\text{Fe}] = +0.04$), Gaia XP ($[\text{M/H}] = +0.303$), and Gaia RVS (`rv_atm_param_star_fe_h = +0.174`) independently place it in the top 6.1% metallicity tail of 1,368 $|Z| \ge 2.0\text{ kpc}$ halo peers.
5. **Dual-Potential Orbit & Non-NSC Classification:** Across 500 MC draws (with $0.020\text{ mas}$ systematic floor), $r_{\text{apo}} = 38.0\,[31.7, 48.7]\text{ kpc}$ (**91.4% $> 30\text{ kpc}$**) in `McMillan17` ($50.6\text{ kpc}$ in `MWPotential2014`), while $r_{\text{peri}} = 3.39\,[3.37, 3.46]\text{ kpc}$ (0% $< 3\text{ kpc}$) and $d_{\min,\text{LMC}} = 39.0\text{ kpc}$.

## Interpretation

Flung onto an $e = 0.84\text{--}0.87$, $r_{\text{apo}} = 38\text{--}51\text{ kpc}$ halo orbit from an inner/mid-disk pericenter ($R \approx 3.4\text{ kpc}$), this super-solar F/G star exemplifies the extreme bound tail of dynamically kicked Galactic disk runaways (via binary-supernova disruption, dense-cluster dynamical ejection, or bar/satellite heating) now being resolved cleanly at $G \sim 16$ by DESI DR1 $\times$ Gaia DR4.
