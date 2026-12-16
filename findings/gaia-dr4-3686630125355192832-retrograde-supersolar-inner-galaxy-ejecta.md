---
id: gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta
name: "Gaia DR4 3686630125355192832: Retrograde Super-Solar Outbound Inner-Galaxy Halo Ejecta"
short_description: "Super-solar ([Fe/H]=+0.22) retrograde star outbound at Z=+3.84 kpc, traced to r_peri=1.50 kpc 18.5 Myr ago"
claim: >-
  Gaia DR4 3686630125355192832 (DESI TARGETID 2305843036677997360; RA = 199.987407 deg,
  Dec = -0.910447 deg, G = 16.552, b = +61.13 deg) is an uncatalogued, single (RUWE = 0.965,
  ipd_frac_multi_peak = 0, astrometric_excess_noise = 0.0) super-solar subgiant currently flying
  directly outbound through the northern Galactic halo at Z = +3.84 kpc (d_plx = 4.36 kpc at 5.7 sigma,
  independently matched by Gaia DR4 XP spectrophotometric distance d_XP = 4.23 kpc) with 3D
  Galactocentric speed v_GC = 329.0 km/s (v_rad,GC = +318.3 km/s) on a 99%-certain retrograde orbit
  (L_z = -423.6 kpc km/s; 500-draw MC [-603, -222]). Dual-potential 3D orbit integrations trace the
  star directly back into the inner Galactic core/bulge just 18.5 Myr ago: r_peri = 1.496 kpc
  (disk crossing at R = 2.20 kpc, 15.2 Myr ago; r_apo = 24.88 kpc, z_max = 14.98 kpc, e = 0.887) in
  McMillan17 and r_peri = 1.547 kpc (r_apo = 29.57 kpc, z_max = 17.86 kpc, e = 0.901) in
  MWPotential2014, with 93.0% of 500 Monte Carlo draws (including a 0.020 mas systematic parallax
  floor) achieving r_peri < 2.0 kpc (97.0% < 3.0 kpc) and d_min,LMC = 49.4 kpc. Super-solar,
  solar-alpha chemistry is independently corroborated across DESI DR1 optical spectroscopy
  ([Fe/H] = +0.22, [alpha/Fe] = -0.02, SNR = 24.3), Gaia DR4 XP ([M/H] = +0.150), and Gaia DR4 RVS
  (rv_atm_param_star_fe_h = +0.104), placing it in the top 6.1% metallicity tail of |Z| >= 2.0 kpc
  halo peers (median [Fe/H] = -0.53) and making it a strong DESI-faint-regime Nuclear Star Cluster /
  inner-bulge dynamical ejecta candidate.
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
  figure: "findings/assets/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/figure.webp"
  figure_caption: >-
    Four-panel 6D orbit and chemical forensic audit of Gaia DR4 3686630125355192832. A: Galactocentric
    (X, Y) backward (McMillan17 solid red, MW2014 dashed black, 45 MC ribbons) and forward (+80 Myr
    dotted) orbits showing direct outbound ejection across the inner 2 kpc core zone. B: Meridional
    (R_cyl, Z) trajectory launching steeply to Z = +3.84 kpc (z_max = 15.0-17.9 kpc, e = 0.89). C:
    DESI DR1 [Fe/H] = +0.22, [alpha/Fe] = -0.02 and independent Gaia DR4 XP [M/H] = +0.15 vs 1,368
    high-altitude (|Z| >= 2.0 kpc) Gaia DR4 RVS halo peers (median [Fe/H] = -0.53). D: 500-draw MC
    pericenter distribution (including 0.020 mas systematic parallax floor) showing 93.0% < 2 kpc.

coords:
  ra_deg: 199.987407
  dec_deg: -0.910447
  epoch_mjd: null

identifiers:
  - "Gaia DR4 3686630125355192832"
  - "DESI 2305843036677997360"

summary_rows:
  - label: Astrometry & Distance
    value: "G = 16.552, plx_corr = 0.2294 ± 0.0400 mas (5.7 sigma), d_plx = 4.36 kpc vs d_XP = 4.23 kpc (3% match)"
  - label: Single-Star Quality
    value: "RUWE = 0.965, ipd_frac_multi_peak = 0, aen = 0.000, 29 visibility periods, gof_al = -1.05"
  - label: 6D Kinematics
    value: "OUTBOUND v_r = +318.3 km/s, v_GC = 329.0 km/s, Z = +3.84 kpc, retrograde L_z = -423.6 kpc km/s (99% retro)"
  - label: Dual-Potential Orbit
    value: "McMillan17: r_peri = 1.50 kpc @ 18.5 Myr ago (e = 0.887, r_apo = 24.9 kpc, z_max = 15.0 kpc); MW2014: r_peri = 1.55 kpc"
  - label: 500-Draw MC Lock
    value: "r_peri = 1.27 [1.09, 1.48] kpc (0.020 mas plx floor); P(r_peri < 2 kpc) = 93.0%, P(< 3 kpc) = 97.0%, d_LMC = 49.4 kpc"
  - label: Multi-Telescope Chemistry
    value: "DESI [Fe/H] = +0.22, [alpha/Fe] = -0.02 (SNR = 24.3, Teff = 5467 K, logg = 4.05); Gaia XP [M/H] = +0.150; RVS = +0.104"

reproduce:
  command: "python findings/code/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/reproduce.py"
      label: "Offline 6D Galactocentric coordinate transform and dual-potential orbit verifier"
    - path: "findings/code/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/results.json"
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

While APOGEE DR20 and Gaia DR4 RVS searches for super-solar Nuclear Star Cluster (NSC) and inner-Galaxy halo ejecta (DESI-312 analogs) are largely restricted to bright giants ($G \lesssim 15.5$), **DESI DR1** extends high-precision optical stellar spectroscopy down to $G \approx 20$. In a zero-QSO cross-match (`|rr_z| <= 0.005`, `|vrad - c*rr_z| <= 40 km/s`, `rvs_warn = 0`) of DESI DR1 MWS against bias-corrected Gaia DR4 astrometry, we identified **Gaia DR4 3686630125355192832** (`DESI 2305843036677997360`, $G = 16.552$, $b = +61.13^\circ$): an uncatalogued, super-solar ($[\text{Fe/H}] = +0.22$, $[\alpha/\text{Fe}] = -0.02$) subgiant soaring **directly outbound** ($v_r = +318.3\text{ km/s}$, $v_{\text{GC}} = 329.0\text{ km/s}$) at $Z = +3.84\text{ kpc}$ on a **retrograde** ($L_z = -423.6\text{ kpc km/s}$, 99.0% retrograde across 500 MC draws) orbit that traces directly back into the inner $1.5\text{ kpc}$ of the Milky Way just $18.5\text{ Myr}$ ago.

## Forensic Verification & Anti-Impostor Checks

1. **Zero-QSO Dual-Pipeline DESI Radial Velocity Lock:** DESI DR1 MWS (`rvs_warn = 0`, $\text{SNR} = 24.3$) measures $v_{\text{rad}} = +203.3 \pm 0.5\text{ km/s}$, agreeing with the independent DESI Redrock stellar redshift template (`|vrad - c*rr_z| <= 40 km/s`) and cleanly ruling out extragalactic/QSO contamination.
2. **Astrometric vs. Spectrophotometric Distance Lock (3.0% Agreement):** Applying the Gaia DR4 `tentative_parallax_bias` ($-0.0551\text{ mas}$) to $\varpi_{\text{raw}} = 0.1743\text{ mas}$ (consistent with DR3 $\varpi = 0.1766\text{ mas}$) gives $\varpi_{\text{corr}} = 0.2294 \pm 0.0400\text{ mas}$ ($5.7\sigma$, $d_{\text{plx}} = 4.36\text{ kpc}$), which independently matches Gaia DR4 XP spectrophotometric distance ($d_{\text{XP}} = 4.23\text{ kpc}$). The implied extinction-corrected absolute magnitude ($M_{G,0} = +3.37$) matches a subgiant with DESI $T_{\text{eff}} = 5467\text{ K}, \log g = 4.05$ and Gaia XP $T_{\text{eff}} = 5184\text{ K}, \log g = 3.80$.
3. **Single-Star Astrometric Integrity:** `RUWE = 0.965`, `ipd_frac_multi_peak = 0`, `astrometric_excess_noise = 0.000`, `astrometric_gof_al = -1.05`, and 29 visibility periods rule out unresolved blending or astrometric binary wobble.
4. **Triple-Confirmed Super-Solar, Solar-$\alpha$ Chemistry:** DESI DR1 ($[\text{Fe/H}] = +0.22$, $[\alpha/\text{Fe}] = -0.02$), Gaia DR4 XP ($[\text{M/H}] = +0.150$), and Gaia DR4 RVS (`rv_atm_param_star_fe_h = +0.104`) all independently confirm super-solar metallicity. Against 1,368 high-altitude ($|Z| \ge 2.0\text{ kpc}$, $|v_{\text{rad}}| \ge 100\text{ km/s}$) Gaia DR4 RVS halo peers (median $[\text{Fe/H}] = -0.53$), only 6.1% reach $[\text{Fe/H}] \ge +0.22$ — and virtually none combine super-solar, solar-$\alpha$ abundance with an outbound retrograde $r_{\text{peri}} = 1.5\text{ kpc}$ orbit.
5. **Dual-Potential 500-Draw Monte Carlo Traceback & LMC Veto:** Integrating backward 600 Myr and forward 180 Myr yields $r_{\text{peri}} = 1.496\text{ kpc}$ ($18.5\text{ Myr}$ ago; disk crossing at $R = 2.20\text{ kpc}$, $15.2\text{ Myr}$ ago; $r_{\text{apo}} = 24.88\text{ kpc}$, $z_{\max} = 14.98\text{ kpc}$, $e = 0.887$) in `McMillan17` and $r_{\text{peri}} = 1.547\text{ kpc}$ ($r_{\text{apo}} = 29.57\text{ kpc}$, $z_{\max} = 17.86\text{ kpc}$, $e = 0.901$) in `MWPotential2014`. Across 500 Monte Carlo draws incorporating a conservative $0.020\text{ mas}$ systematic parallax floor ($\sigma_{\varpi,\text{tot}} = 0.0447\text{ mas}$), $r_{\text{peri}} = 1.27\,[1.09, 1.48]\text{ kpc}$ with **93.0% inside 2.0 kpc** and **97.0% inside 3.0 kpc**. The orbit never approaches the LMC ($d_{\min,\text{LMC}} = 49.4\text{ kpc}$).

## Interpretation & Next Steps

The combination of super-solar, solar-$\alpha$ chemistry, retrograde angular momentum ($L_z = -424\text{ kpc km/s}$), and a recent ($15\text{--}18\text{ Myr}$) outbound trajectory from $r_{\text{peri}} = 1.27\text{--}1.55\text{ kpc}$ strongly disfavors standard accreted metal-poor halo or quiescent thick-disk origins. Leading physical channels are a sub-escape Hills-mechanism / NSC ejection from the central Milky Way, a violent inner-bulge binary-supernova kick, or extreme bar-resonance scattering. Follow-up medium/high-resolution spectroscopy ($R \gtrsim 20{,}000$) to measure $[{\rm N/Fe}]$, $[{\rm Na/Fe}]$, and multi-epoch RV stability (ruling out a compact binary companion) will directly test an NSC vs. inner-bulge binary-SN origin.
