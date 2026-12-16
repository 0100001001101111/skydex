---
parent: gaia-dr4-extragalactic-lp-730-23
id: g17-27-uves-sb2-refutation
title: 'R=107,200 VLT/UVES spectra refute G 17-27 as a q=0.98 SB2 twin and expose a Gaia RVS 26 km/s blind spot (AI-assisted, unreviewed)'
kind: correction
author: "Joel Kronander (@JoelKronander)"
date: "2026-12-16"
summary: >-
  AI-assisted (unreviewed) analysis of two public R=107,200 VLT/UVES spectra refutes G 17-27
  (Gaia-ASOI-04471) as a q=0.982±0.029, f=0.902 double-lined (SB2) M-subdwarf twin whose lines
  swap across 0.565 P (dchi2=378/926), exposing a Gaia RVS <26 km/s blended-SB2 blind spot.
repo: https://github.com/JoelKronander/exoagent-toolkit
images:
  figure: findings/followups/gaia-dr4-extragalactic-lp-730-23/assets/g17-27-uves-sb2-refutation/figure.webp
  figure_caption: >-
    AI-assisted (not yet peer-reviewed) R=107,200 VLT/UVES SB2 refutation of G 17-27 (Gaia-ASOI-04471)
    and Gaia RVS 26 km/s blind-spot audit. Top (A1-A4): four sharp atomic lines (Ca I 6717.68,
    Fe I 8327.06, Fe I 8387.77, Fe I 8688.62 A) at Ep1 (MJD 54930.22, blue) and Ep2 (MJD 55068.01,
    red, dt=137.79 d = 0.565 P), showing clean double-lined splitting with primary A swapping from
    +165.2 to +155.3 km/s across Gaia DR4's +159.8 km/s RV. Bottom-left (B): 8-line median stack
    fitted with 2 Gaussians (q=0.982±0.029, f=0.902, dchi2=378 & 926 vs single-star fit) reproducing
    Gaia a_0=0.20 mas via photocenter cancellation (a_phot=0.17-0.18 mas). Bottom-middle (C): exact
    same UVES spectra convolved to Gaia RVS resolution (R=11,500, FWHM=26 km/s) collapse into one
    stationary line shifting by only -0.20 km/s, proving why 8.9σ-12σ Gaia RVS twin exclusion failed.
    Bottom-right (D): K1+K2 (q=0.95) vs a_0/a_rel showing 4/6 parent candidates (G 17-27, LP 730-23,
    LP 888-25, LP 576-37) plus Wolk ASOI-05725 lie inside the Gaia RVS <26 km/s blended-SB2 blind spot.
reproduce:
  command: python3 findings/followups/gaia-dr4-extragalactic-lp-730-23/code/g17-27-uves-sb2-refutation/verify_offline.py
  files:
    - path: findings/followups/gaia-dr4-extragalactic-lp-730-23/code/g17-27-uves-sb2-refutation/verify_offline.py
      label: Pure-stdlib zero-network verifier for UVES 2-Gaussian SB2 swap, RVS convolution, and blind-spot table
    - path: findings/followups/gaia-dr4-extragalactic-lp-730-23/code/g17-27-uves-sb2-refutation/audit_data.json
      label: Derived 8-line stacked UVES profiles, RVS-convolved profiles, 2G fits, and 6-star RVS blind-spot parameters
  data_inputs: >-
    ESO Science Archive Phase 3 VLT/UVES spectra of G 17-27 (Program 083.D-0638(B): ADP.2020-06-23T08:08:44.068
    at MJD 54930.22 and ADP.2020-06-22T06:21:00.479 at MJD 55068.01, R=107,200, SNR=34 & 32); ESO/CADC archive
    sweep across all 6 parent hosts; and ESA Gaia DR4 TAP (gaiadr4.gaia_source, nss_two_body_orbit, nss_masses).
evidence:
  - label: Review status
    value: AI-assisted audit (Antigravity + exoagent-toolkit); not yet independently peer-reviewed
  - label: Direct SB2 detection
    value: All 8 sharp red-arm UVES lines split cleanly into two equal-depth stars (1G->2G dchi2 = 378 at Ep1, 926 at Ep2; 2.9x-4.5x lower RSS)
  - label: Half-orbit velocity swap
    value: Across dt = 137.79 d (0.5645 P), deeper primary A swaps +165.21 -> +155.35 km/s (dVA=-9.86) while B swaps +155.43 -> +165.48 km/s (dVB=+10.05)
  - label: Twin parameters & photocenter
    value: Mass ratio q = 0.982 ± 0.029, flux ratio f = 0.902 (Ep1 0.907, Ep2 0.896), gamma = +160.37 km/s; cancel factor 0.0212 -> a_phot = 0.172-0.184 mas (vs Gaia a0 = 0.197 mas)
  - label: Gaia RVS blind-spot proof
    value: Convolving the same UVES spectra to Gaia RVS (R=11,500, FWHM=26 km/s) collapses the 19.9 km/s swap to -0.20 km/s (K_RVS,blended == K_1,dark = 0.41 km/s)
  - label: Batch-wide implication
    value: 4/6 parent candidates (G 17-27, LP 730-23, LP 888-25, LP 576-37) + ASOI-05725 have K1+K2 < 26 km/s & a0/a_rel = 0.023-0.066 -> require R >= 40,000 spectroscopy
---

> **AI-Assisted Audit & Review Disclosure:** This correction follow-up was produced using an AI-assisted spectroscopic and astrometric vetting workflow built alongside [`exoagent-toolkit`](https://github.com/JoelKronander/exoagent-toolkit) (directed by `@JoelKronander`). **It has not yet undergone independent scientific or human peer review.** All derived `R = 107,200` and RVS-convolved line profiles, fit parameters, and a zero-network pure-stdlib verifier are attached for independent verification.

## Summary of Correction

Building directly on Joshua Wolk's `hunt-audit` discovery of two public `R = 107,200` VLT/UVES archival spectra of **`G 17-27` (`Gaia-ASOI-04471`, `Gaia DR4 4354390509300721536`)** — a flagship Gold `15.3 M_Jup` halo brown-dwarf candidate in `gaia-dr4-extragalactic-lp-730-23` that had passed both Barber's `>12σ` and Wolk's `8.9σ` Gaia DR4 RVS twin-binary exclusion checks — we downloaded and analyzed both ESO Phase 3 spectra (`083.D-0638(B)`).

1. **Direct Refutation of `G 17-27` as an Equal-Mass `SB2` Twin Binary (`q = 0.982 ± 0.029`, `f = 0.902`):** Every isolated red-arm atomic absorption line splits cleanly into two nearly equal-depth components separated by `~10 km/s` whose deeper primary (`A`) and shallower secondary (`B`) **swap sides across `Δt = 137.79 d = 0.5645` of the `244.09 d` Gaia DR4 orbit**. Their measured `q = 0.982` and `f = 0.902` cancel astrometric photocenter motion to `a_phot = 0.172–0.184 mas` (matching Gaia DR4's `a_0 = 0.197 mas` and accounting for its `-0.7 mag` CMD overluminosity).
2. **Mathematical & Empirical Proof of a Gaia RVS `26 km/s` Blended-SB2 Blind Spot:** Convolving these exact UVES spectra to Gaia RVS resolution (`R = 11,500`, `FWHM = 26 km/s`) collapses the `19.9 km/s` twin swap into a single stationary line shifting by **only `-0.20 km/s`**, exposing why low-resolution Gaia RVS epoch-RV amplitude checks cannot rule out equal-mass twins whenever `K_1 + K_2 ≲ 26 km/s`. Across `gaia-dr4-extragalactic-lp-730-23`, **4 of 6 flagship candidates** (`G 17-27`, `LP 730-23`, `LP 888-25`, `LP 576-37`) sit inside this blind spot.

*(An ESO Phase 3/raw + CADC/CFHT/Gemini archive sweep across all 6 parent candidates plus `CD-31 1454` confirms `G 17-27` is the only target with existing public high-resolution spectra in those archives.)*

---

## 1. Direct `R = 107,200` VLT/UVES `SB2` Measurement of `G 17-27`

Both `2,078 s` UVES red-arm spectra (`6650–10426 Å`, `SPECSYS = TOPOCENT`) were barycentrically corrected for VLT Paranal (`BERV_1 = +21.774 km/s` on `2009-04-09`, `MJD 54930.2209`; `BERV_2 = -28.044 km/s` on `2009-08-24`, `MJD 55068.0087`) and telluric-zero-pointed via cross-correlation of the atmospheric `O₂ A`-band (`7596–7668 Å`, `r = 0.976`, drift `-0.160 km/s`) and `O₂ B`-band (`6868–6915 Å`, `r = 0.745`, drift `-0.172 km/s`; mean drift `-0.166 km/s`).

Stacking eight clean, unblended, chip-gap-free metal lines (`Ca I 6717.68`, `Fe I 7511.02`, `Na I 8183.26`, `Fe I 8327.06`, `Fe I 8387.77`, `Fe I 8688.62`, `Mg I 8806.76`, `Fe I 8824.22 Å`) and fitting two Gaussians vs a single Gaussian yields an unambiguous double-lined swap:

| Epoch (`ADP` Product) | MJD Mid (`Δt / P_244`) | Left Component (`km/s`, depth, FWHM) | Right Component (`km/s`, depth, FWHM) | `Δv` (`km/s`) | Depth Ratio `L/R` | 1G → 2G `Δχ²` (`RSS` Ratio) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Ep1** (`2009-04-09`, `SNR=34.0`) | `54930.2209` (`ph 0.51`) | **B:** `+155.43 ± 0.17` (`0.301`, `8.4 km/s`) | **A:** `+165.21 ± 0.16` (`0.332`, `9.0 km/s`) | `9.78` | **`0.907`** *(R deeper)* | **`378.3`** (`2.89×` lower RSS) |
| **Ep2** (`2009-08-24`, `SNR=31.8`) | `55068.0087` (`ph 0.07`, `+0.565 P`) | **A:** `+155.35 ± 0.12` (`0.347`, `8.4 km/s`) | **B:** `+165.48 ± 0.13` (`0.311`, `8.8 km/s`) | `10.14` | **`1.116`** *(L deeper = `1/0.896`)* | **`925.7`** (`4.53×` lower RSS) |

- **Mass Ratio, Flux Ratio & Systemic RV:** Identifying the deeper component (`A`) in both epochs gives `Δv_A = -9.864 km/s` and `Δv_B = +10.049 km/s`, yielding **`q = M_B / M_A = |Δv_A| / |Δv_B| = 0.982 ± 0.029`**, mean line-depth/flux ratio **`f = F_B / F_A = 0.902`** (`0.907` in Ep1, `0.896` in Ep2), and systemic velocity **`γ = +160.37 km/s`** at both epochs (agreeing with Gaia DR4 `+159.79 ± 0.62 km/s` within `0.9σ`).
- **Exact Photocenter Cancellation Match:** The measured `q = 0.982` and `f = 0.902` yield a photocenter cancellation factor `|q/(1+q) - f/(1+f)| = 0.0212`. For a metal-poor M0+M0 subdwarf pair (`M_A = 0.40–0.49 M_sun`, `P = 244.09 d`, `ϖ = 11.441 mas`, `a_rel = 8.1–8.7 mas`), this predicts **`a_phot = 0.172–0.184 mas`** — directly reproducing Gaia DR4's `a_0 = 0.197 mas` (`i = 148.0°`, `sin i = 0.530`) without any dark substellar companion. Extrapolating Gaia DR4's `P = 244.09 ± 0.88 d` orbit back `12.5` cycles to 2009 also naturally places Ep1 and Ep2 on opposite velocity phases (`f(Ep1) = -0.74`, `f(Ep2) = +0.51`, matching equal-and-opposite velocity within `~1σ` of `P`).
- **Triple-System Caveat:** Because only two high-resolution epochs exist, we cannot strictly exclude a shorter-period (`P_in < 244 d`) inner equal-mass SB2 orbited by an outer `244 d` body; a third high-resolution epoch weeks apart would directly verify `P_SB2 = 244.1 d`. In either architecture, however, **`G 17-27` is definitively refuted as a single-star `15.3 M_Jup` brown-dwarf host**.

---

## 2. The Gaia RVS `26 km/s` Blended-SB2 Blind Spot (Batch-Wide Implication)

Why did Gaia DR4 RVS (`40/41` clean transits) show flat RVs (`K_1 = 1.40 ± 0.75 km/s`) and appear to exclude `q = 0.85` twins at `8.9σ–12σ` on `G 17-27`?

When two stars of similar temperature have peak velocity separation `K_1 + K_2 ≲ FWHM_RVS ≈ 26 km/s` (`R = 11,500`), Gaia RVS does not resolve the double lines; instead, its single-template cross-correlation tracks the **flux-weighted composite centroid**:

$$v_{\rm RVS}(t) \approx \frac{v_A(t) + f v_B(t)}{1 + f} = \gamma + K_{\rm rel}\left(\frac{q}{1+q} - \frac{f}{1+f}\right)[\cos(\nu+\omega)+e\cos\omega]$$

Comparing this directly against the astrometric photocenter $a_{\rm phot} = a_{\rm rel}\left|\frac{q}{1+q} - \frac{f}{1+f}\right|$ gives an **exact cancellation identity**:

$$K_{\rm RVS,blended} \equiv \frac{2\pi (a_{\rm phot}/\varpi)\sin i}{P\sqrt{1 - e^2}} \equiv K_{1,\rm dark}$$

An unresolved photocenter-cancelling SB2 twin therefore produces the **exact same tiny `~0.4 km/s` blended RVS amplitude as a `15 M_Jup` dark companion!** Convolving our real `G 17-27` UVES 8-line stacks directly with Gaia RVS's `26 km/s` LSF confirms this empirically: the `19.9 km/s` twin swap collapses into a single unresolved line shifting by only **`-0.20 km/s`** (`+160.69 → +160.49 km/s`; analytic light-weighted centroid `-0.42 km/s`).

Mapping all 6 candidates in `gaia-dr4-extragalactic-lp-730-23` (plus Wolk's `Gaia-ASOI-05725`) against this threshold shows that **4 of 6 parent candidates sit squarely inside this Gaia RVS blind spot** (and all 6 have `a_0 / a_rel = 0.019–0.032` inside the equal-mass twin cancellation sweet spot):

| Star (`Gaia DR4`) | `G` | `P` (`d`), `e`, `i` | `a_0 / a_rel(q=0.95)` | `K_1,dark` (`km/s`) | Twin Split `K_1+K_2 (q=0.95)` | Inside RVS `<26 km/s` Blind Spot? | Status After This Audit |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`G 17-27`** (`4354390509300721536`) | `13.19` | `244.1`, `0.09`, `148.0°` | `0.0227` | `0.41` | **`17.9 km/s`** | **YES (confirmed!)** | **REFUTED: `q=0.982`, `f=0.902` SB2 twin (UVES)** |
| **`LP 730-23`** (`3760531703472052352`) | `15.13` | `1260.9`, `0.41`, `87.6°` | `0.0250` | `0.48` | **`19.2 km/s`** | **YES** | Unconfirmed; requires `R >= 40,000` SB2 check |
| **`LP 888-25`** (`5055723587443420928`) | `14.61` | `516.4`, `0.42`, `158.9°` | `0.0320` | `0.31` | **`9.8 km/s`** | **YES** | Confirmed GSE host (via `CD-31 1454`), SB2 open |
| **`LP 576-37`** (`1732989587058316800`) | `15.39` | `1776.1`, `0.72`, `64.8°` | `0.0295` | `0.43` | **`14.8 km/s`** | **YES** | Unclosed orbit + SB2 open + RVS SNR caveat |
| **`WT 697`** (`6423042162885872768`) | `14.67` | `298.0`, `0.14`, `115.6°` | `0.0318` | `0.87` | `27.5 km/s` | Borderline | High-res SB2 check still needed (Splash `[M/H]`) |
| **`LP 719-26`** (`2994823009799571584`) | `12.64` | `1670.9`, `0.79`, `77.2°` | `0.0185` | `0.60` | `32.5 km/s`* | Borderline* | *Splits only near periastron (`e=0.79`); Splash `[M/H]` |
| *`ASOI-05725` (Wolk)* (`6811096443806874368`) | `16.24` | `1219.1`, `0.67`, `129.2°` | `0.0655` | `1.05` | **`16.1 km/s`** | **YES** | High-res SB2 check needed |

**Takeaway for Follow-Up Strategy:** Low-resolution or single-line RV amplitude bounds cannot falsify equal-mass `q ≈ 0.90–0.99` subdwarf twins for `LP 730-23`, `LP 888-25`, `LP 576-37`, or `ASOI-05725`. Decisive confirmation requires **high-resolution (`R >= 40,000`, `FWHM <= 7.5 km/s`) optical/NIR spectroscopy near predicted quadrature** (just 1–2 epochs) to resolve or directly rule out `10–19 km/s` SB2 line doubling.
